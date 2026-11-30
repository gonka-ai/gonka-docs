Gonka website (gonka.ai) | version developed by TheSoul

This version of the Gonka website was developed by TheSoul under governance
proposal #63, "TheSoul - Offer 2.1: Website and landings", passed by the
Gonka community on 4 June 2026:
  https://gonkadocs.com/proposals/proposals/2026-q2/63/
  https://node3.gonka.ai/chain-api/cosmos/gov/v1/proposals/63
  Offer document: https://github.com/ADME-CY-LTD/thesoul-gonka-proposals/issues/4

Changes made in this repository on top of the delivered export:
- index.html is the homepage draft with Gonka Foundation staff edits
  (30 Nov 2026), replacing the original demo homepage. Its inline module
  imports were pointed at ./assets/ and absolute test-host URLs made
  root-relative.
- developers/ and hosts/ carry the same bridge-pause banner as the homepage;
  links to removed homepage sections (#free-inference, #gnk) were updated.
- zh/index.html is the Chinese translation of the homepage (served at
  /landing/zh/ in preview, /zh/ when live). Footers link to the disclaimer
  and the other language.
- Design follows TheSoul's delivery: graphics scripts lost when the staff draft
  was saved from a browser are restored (hero, cards, network figures, flow,
  broker-section graphic, host-steps rail), plus the phone menu, the
  full-screen hero and the dotted horizon after the partner logos. The staff
  draft decides text and which sections are shown.
- Newsletter sits inside the hero; its field and button take the size of the
  two main hero buttons. The form is not connected to a provider yet.
- Footer links follow the current gonka.ai landing footer, plus TheSoul's
  Contribute column.
- No WGNK contract address is shown anywhere while the bridge is paused.
- Published by buildtools/build-landing.py (see LANDING_BASE in
  .github/workflows/deploy.yml). SHA256SUMS.txt reflects the files as
  committed here.

--- Original package notes ---
Gonka | Temporary conference demo | 28 November 2026

Deploy the ZIP contents directly into the document root of the test domain.
index.html, assets/, developers/ and hosts/ must be at that level.
Enable directory indexes (index.html) and the standard redirect from a
directory URL to its trailing-slash form. Serve JavaScript as text/javascript
or application/javascript, CSS as text/css and WOFF2 as font/woff2.
Use HTTPS on the test domain for the browser clipboard. If replacing an
earlier copy, refresh cached HTML, JavaScript and CSS on the test host/CDN.

Open /, /developers and /hosts. No build step or PHP backend is needed.
For a local preview from the extracted directory, run
    python -m http.server 8080 --bind 127.0.0.1
and visit http://localhost:8080/. The package is intended for a domain root.
Each page contains noindex, nofollow. robots.txt disallows crawling.

Data and links
- Prices, broker offers and usage charts use dated figures embedded in the
  public demo. /api/live.php is disabled.
- With internet access, node3.gonka.ai can refresh the epoch, participant
  and served-model counts, and governance total. If unavailable, the demo
  keeps its labelled snapshot or the last successful check.
- Documents, brokers and community links open external websites. The
  original demo leaves "Explore the network" and "Open proposals" as
  placeholders. AI-prompt links use the current hosting origin.
- This is a copy of the public Astro build at https://gnk.amprisedesign.com/
  for a temporary test domain. The developer source project is separate.

SHA256SUMS.txt covers all other files in this archive.
