/* Live Explore Gonka figures from the gonka.gg embed API.
   The key is loaded from embed-config.js and is not part of this file. */
(function () {
  var section = document.getElementById("network");
  var key = window.GONKA_EMBED_KEY;
  if (!section || !key) return;

  var base = section.getAttribute("data-endpoint") || "https://gonka.gg/api/embed/v1";
  var headers = { Accept: "application/json", "X-API-Key": key };
  var zh = (document.documentElement.lang || "").toLowerCase().indexOf("zh") === 0;

  function getJSON(path) {
    return fetch(base.replace(/\/$/, "") + path, { headers: headers }).then(function (response) {
      if (!response.ok) throw new Error(path + " " + response.status);
      return response.json();
    });
  }

  function compact(value) {
    var n = Number(value) || 0;
    var units = [[1e12, "T"], [1e9, "B"], [1e6, "M"], [1e3, "K"]];
    for (var i = 0; i < units.length; i++) {
      if (Math.abs(n) >= units[i][0]) {
        var scaled = n / units[i][0];
        var digits = Math.abs(scaled) < 10 ? 2 : 1;
        var text = scaled.toFixed(digits).replace(/\.0+$/, "").replace(/(\.\d)0$/, "$1");
        return text + units[i][1];
      }
    }
    return Math.round(n).toLocaleString("en-US");
  }

  function commas(value) {
    return Math.round(Number(value) || 0).toLocaleString("en-US");
  }

  function setK(name, text) {
    var node = section.querySelector('[data-k="' + name + '"]');
    if (!node) return;
    node.textContent = text;
    node.setAttribute("data-v", text);
  }

  function shortModel(id) {
    var known = {
      "deepseek-ai/DeepSeek-V4-Flash-0731": "DeepSeek V4 Flash",
      "MiniMaxAI/MiniMax-M2.7": "MiniMax M2.7",
      "zai-org/GLM-5.3-Flash": "GLM-5.3 Flash",
    };
    if (known[id]) return known[id];
    var leaf = String(id || "").split("/").pop() || id;
    return leaf.replace(/[-_]\d{4}$/, "").replace(/-/g, " ");
  }

  function fillRows(tileName, rows, field) {
    var tile = section.querySelector('[data-tile="' + tileName + '"]');
    if (!tile) return;
    var items = tile.querySelectorAll("li");
    rows.slice(0, items.length).forEach(function (row, index) {
      var name = items[index].querySelector("[data-name]");
      var val = items[index].querySelector("[data-val]");
      if (name) name.textContent = shortModel(row.model);
      if (val) val.textContent = compact(row[field]);
    });
  }

  function installSwitch(h100, physical) {
    var value = section.querySelector('[data-k="h100"]');
    if (!value) return;
    var unit = value.parentNode.querySelector("[data-unit]");
    var label = value.closest("[data-astro-cid-obi7v4qg]") && value.parentNode.parentNode.previousElementSibling;
    var h100Label = label ? label.textContent : "";
    var physicalLabel = zh ? "物理 GPU" : "Physical GPUs";
    var note = section.querySelector("[data-served]") && section.querySelector("[data-served]").parentNode.nextElementSibling;
    var h100Note = "";
    var noteNode = null;
    section.querySelectorAll("p").forEach(function (p) {
      if (/physical GPU count|物理/.test(p.textContent) && /H100|等效/.test(p.textContent)) noteNode = p;
    });
    if (noteNode) h100Note = noteNode.textContent;

    var bar = document.createElement("div");
    bar.className = "gk-gpu-switch";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", zh ? "GPU 计数" : "GPU count");
    [["h100", "H100"], ["physical", zh ? "GPU" : "GPUs"]].forEach(function (item) {
      var button = document.createElement("button");
      button.type = "button";
      button.textContent = item[1];
      button.setAttribute("data-gpu-mode", item[0]);
      button.setAttribute("aria-pressed", item[0] === "h100" ? "true" : "false");
      bar.appendChild(button);
    });
    if (label) label.appendChild(bar);

    function show(mode) {
      var usePhysical = mode === "physical" && physical != null;
      bar.querySelectorAll("button").forEach(function (button) {
        button.setAttribute("aria-pressed", button.getAttribute("data-gpu-mode") === (usePhysical ? "physical" : "h100") ? "true" : "false");
      });
      if (usePhysical) {
        setK("h100", commas(physical));
        if (unit) unit.textContent = zh ? "块" : "GPUs";
        if (label) {
          var text = label.childNodes[0];
          if (text && text.nodeType === 3) text.nodeValue = physicalLabel;
        }
        if (noteNode) noteNode.textContent = zh
          ? "主机自报的全部显卡数量，不是 H100 等效。"
          : "Self-reported inventory of every card type. This is not an H100 equivalent.";
      } else {
        setK("h100", commas(h100));
        if (unit) unit.textContent = "H100";
        if (label && label.childNodes[0] && label.childNodes[0].nodeType === 3) {
          label.childNodes[0].nodeValue = h100Label;
        }
        if (noteNode && h100Note) noteNode.textContent = h100Note;
      }
    }

    function onSwitch(event) {
      event.preventDefault();
      event.stopPropagation();
      var button = event.target.closest("button");
      if (!button || event.type !== "click") return;
      show(button.getAttribute("data-gpu-mode"));
    }
    bar.addEventListener("pointerdown", onSwitch);
    bar.addEventListener("click", onSwitch);
    var mode = "h100";
    var originalShow = show;
    show = function (next) {
      mode = next === "physical" && physical != null ? "physical" : "h100";
      originalShow(mode);
    };
    new MutationObserver(function () {
      var current = value.textContent.replace(/,/g, "");
      var wanted = mode === "physical" ? String(Math.round(Number(physical) || 0)) : String(Math.round(Number(h100) || 0));
      if (current !== wanted) originalShow(mode);
    }).observe(value, { childList: true, characterData: true, subtree: true });
    show("h100");
  }

  var style = document.createElement("style");
  style.textContent = [
    ".gk-gpu-switch{position:relative;z-index:3;display:inline-flex;margin-left:.7rem;border:1px solid var(--s-subtle,#3a3a42);border-radius:999px;overflow:hidden;vertical-align:middle}",
    ".gk-gpu-switch button{appearance:none;background:transparent;color:var(--t-muted,#9a9aa3);border:0;font:600 11px/1 var(--head,inherit);letter-spacing:.06em;text-transform:uppercase;padding:.4rem .6rem;cursor:pointer}",
    ".gk-gpu-switch button[aria-pressed='true']{background:var(--t-primary,#f4f4f5);color:var(--b-surface,#16161a)}"
  ].join("");
  document.head.appendChild(style);

  Promise.all([
    getJSON("/charts/network"),
    getJSON("/models/usage"),
    getJSON("/usage"),
  ]).then(async function (parts) {
    var charts = (parts[0] && parts[0].charts) || {};
    var models = parts[1] || {};
    var usage = parts[2] || {};
    var gpu = charts.gpu_h100 || {};
    var byTokens = (models.models || []).slice().sort(function (a, b) { return b.total_tokens - a.total_tokens; });
    var byRequests = (models.models || []).slice().sort(function (a, b) { return b.requests - a.requests; });

    setK("tokens", compact(charts.ai_tokens && charts.ai_tokens.headline));
    setK("requests", compact(models.requests_24h));
    setK("participants", commas(charts.participants && charts.participants.headline));
    setK("served", String(byTokens.length || usage.live_models || 0));
    fillRows("tokens", byTokens, "total_tokens");
    fillRows("requests", byRequests, "requests");

    var served = section.querySelector("[data-served]");
    if (served) served.textContent = byTokens.slice(0, 3).map(function (row) { return shortModel(row.model); }).join(" // ");

    var status = section.querySelector("[data-status]");
    var weight = charts.total_weight && charts.total_weight.headline;
    var physical = gpu.physical_gpus;
    if (physical == null) {
      try {
        var snap = await fetch("https://gonka.gg/api/v1/snapshot/summary", { headers: { Accept: "application/json" } }).then(function (response) { return response.json(); });
        physical = snap && snap.summary && snap.summary.total_gpus;
      } catch (err) {
        physical = null;
      }
    }
    var when = parts[0].updated_at ? new Date(parts[0].updated_at) : new Date();
    var months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
    var dayLabel = when.getUTCDate() + " " + months[when.getUTCMonth()] + " " + when.getUTCFullYear();
    var stamp = when.toLocaleString("en-GB", { hour12: false, timeZone: "UTC" }) + " UTC";
    if (status) {
      status.textContent = zh
        ? ("实时数据 " + stamp + " // 纪元 " + (usage.epoch || "") + " // 权重 " + commas(weight))
        : ("Live from gonka.gg " + stamp + " // epoch " + (usage.epoch || "") + " // weight " + commas(weight));
    }
    var snap = section.querySelector("[data-snap]");
    if (snap) {
      snap.textContent = zh
        ? ("实时 " + when.getUTCFullYear() + " 年 " + (when.getUTCMonth() + 1) + " 月 " + when.getUTCDate() + " 日：token、请求数、H100")
        : ("Live " + dayLabel + ": tokens, requests, H100");
    }
    installSwitch(gpu.headline, physical);
  }).catch(function () {
    /* Keep the baked snapshot when the embed API is unavailable. */
  });
})();
