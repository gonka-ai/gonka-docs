#!/usr/bin/env python3
"""Inject the live on-chain inference price table into the STAGED docs.

Runs in CI after buildtools/prepare-stages.sh (which copies docs/ -> _stage/docs)
and before `mkdocs build`. It edits the staged copy only, so the source tree on
`main` never changes -- no per-epoch commit litter. The published site is what
carries the table.

Data comes from the chain over HTTPS:
  GET /v1/epochs/latest      -> current epoch index + phase (trigger context)
  GET /v1/governance/pricing -> the list of governance models
  GET /chain-api/productscience/inference/inference/params
                             -> devshard_escrow_params.token_price (ngonka)

Inference is served and billed through devshard escrows. Each escrow copies
devshard_escrow_params.token_price when it is created, and a request costs
(input_tokens + output_tokens) * token_price, the same for every model. The
price_per_token in /v1/governance/pricing is the x/inference dynamic price,
which devshard does not charge, so it is not used for the table.

The displayed figure is GNK per 1M tokens:
  gnk_per_1m = token_price * 1_000_000 / 1_000_000_000

Failure handling depends on GITHUB_EVENT_NAME:
  * schedule            -> exit non-zero on fetch failure, so the deploy aborts
                           and the last-published table stays live.
  * push / dispatch / _ -> render a "temporarily unavailable" note and exit 0,
                           so routine doc deploys are never blocked by a node
                           being down.
"""

import os
import re
import sys
from datetime import datetime, timezone

import requests

# Chain endpoints, tried in order. node3 serves HTTPS + CORS; node2:8000 is a
# plain-HTTP fallback (fine here because the fetch is server-side, not a browser).
BASE_URLS = [
    "https://node3.gonka.ai",
    "http://node2.gonka.ai:8000",
]

NGONKA_PER_GONKA = 1_000_000_000
TOKENS = 1_000_000  # price is shown per 1M tokens
TIMEOUT = 20

MARK_START = "<!-- PRICES_START -->"
MARK_END = "<!-- PRICES_END -->"

# stage dir -> path of each localized pricing page, plus its language.
STAGE_DIR = os.environ.get("PRICING_STAGE_DIR", "_stage/docs")
PAGES = [
    {"lang": "en", "path": os.path.join(STAGE_DIR, "wallet", "pricing.md")},
    {"lang": "zh", "path": os.path.join(STAGE_DIR, "zh", "wallet", "pricing.md")},
]
EPOCH_FILE = os.path.join(STAGE_DIR, "wallet", "price-epoch.txt")

# Per-language strings. Header text and the "last updated" / "unavailable" lines.
STRINGS = {
    "en": {
        "header": "| Model | Price per 1M tokens (GNK) |",
        "sep": "|-------|--------------------------:|",
        "stamp": "_Per-epoch on-chain snapshot — epoch {epoch}, updated {ts} UTC. "
                 "Every model is billed at the devshard escrow token price, "
                 "charged on input plus output tokens; the **Query current pricing** "
                 "section below shows how to read it from the chain._",
        "unavailable": "_Live prices are temporarily unavailable. See the "
                       "**Query current pricing** section below._",
    },
    "zh": {
        "header": "| 模型 | 每 100 万 tokens 价格 (GNK) |",
        "sep": "|------|---------------------------:|",
        "stamp": "_按 epoch 的链上快照 —— epoch {epoch}，更新于 {ts} UTC。"
                 "所有模型均按 devshard 托管的 token 价格计费，按输入加输出 tokens 收费；"
                 "如何从链上读取该价格，请参见下方 **查询当前定价** 部分。_",
        "unavailable": "_实时价格暂时不可用。请参见下方 **查询当前定价** 部分。_",
    },
}


def is_scheduled_run() -> bool:
    return os.environ.get("GITHUB_EVENT_NAME", "") == "schedule"


def fetch_json(path: str) -> dict:
    """GET `path` from the first base URL that answers; raise if all fail."""
    last_err = None
    for base in BASE_URLS:
        url = base + path
        try:
            resp = requests.get(url, headers={"Accept": "application/json"}, timeout=TIMEOUT)
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:  # noqa: BLE001 - report and try the next node
            last_err = exc
            print(f"  ! {url} failed: {exc}", file=sys.stderr)
    raise RuntimeError(f"all endpoints failed for {path}: {last_err}")


def fmt_price(gnk: float) -> str:
    """Format GNK with enough significant digits (0.001 must not round to 0.00)."""
    if gnk == 0:
        return "0"
    s = f"{gnk:.6f}".rstrip("0").rstrip(".")
    return s or "0"


def display_name(model_id: str) -> str:
    """Strip the `org/` prefix, matching the retired landing widget."""
    if not model_id:
        return ""
    return model_id.split("/")[-1]


def render_table(lang: str, models: list, token_price: int, epoch, ts: str) -> str:
    s = STRINGS[lang]
    rows = [s["header"], s["sep"]]
    gnk = (float(token_price) * TOKENS) / NGONKA_PER_GONKA
    for m in models:
        rows.append(f"| {display_name(m.get('id'))} | {fmt_price(gnk)} GNK |")
    table = "\n".join(rows)
    stamp = s["stamp"].format(epoch=epoch, ts=ts)
    return f"{table}\n\n{stamp}"


def replace_block(path: str, body: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    if MARK_START not in text or MARK_END not in text:
        raise RuntimeError(f"markers {MARK_START}/{MARK_END} not found in {path}")
    pattern = re.compile(
        re.escape(MARK_START) + r".*?" + re.escape(MARK_END), re.DOTALL
    )
    replacement = f"{MARK_START}\n{body}\n{MARK_END}"
    new_text = pattern.sub(lambda _: replacement, text, count=1)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(new_text)
    print(f"  - injected table into {path}")


def main() -> int:
    scheduled = is_scheduled_run()
    try:
        epochs = fetch_json("/v1/epochs/latest")
        pricing = fetch_json("/v1/governance/pricing")
        params = fetch_json("/chain-api/productscience/inference/inference/params")
        token_price = int(params["params"]["devshard_escrow_params"]["token_price"])
    except Exception as exc:  # noqa: BLE001
        print(f"pricing fetch failed: {exc}", file=sys.stderr)
        if scheduled:
            # Abort the scheduled deploy; the previously published site stays up.
            print("scheduled run: aborting so last-published table is kept.", file=sys.stderr)
            return 1
        # Push/dispatch: degrade gracefully so the doc deploy still succeeds.
        for page in PAGES:
            replace_block(page["path"], STRINGS[page["lang"]]["unavailable"])
        return 0

    epoch = epochs.get("latest_epoch", {}).get("index")
    phase = epochs.get("phase")
    models = pricing.get("models") or []
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    print(f"epoch={epoch} phase={phase} models={len(models)} token_price={token_price}")

    for page in PAGES:
        replace_block(page["path"], render_table(page["lang"], models, token_price, epoch, ts))

    # Publish the epoch marker used by the deploy gate to detect a new epoch.
    if epoch is not None:
        os.makedirs(os.path.dirname(EPOCH_FILE), exist_ok=True)
        with open(EPOCH_FILE, "w", encoding="utf-8") as fh:
            fh.write(str(epoch))
        print(f"  - wrote {EPOCH_FILE} ({epoch})")

    return 0


if __name__ == "__main__":
    sys.exit(main())
