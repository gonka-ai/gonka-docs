import './hosts-hardware.CwgczigU.js';
import { r as fetchJSON, t as nodeOrigin } from './gonka-node.D5OJjifI.js';
import { n as formatUTC } from './network.BTRpdd2B.js';

const badge = document.querySelector('[data-proposals]');
const endpoint = '/chain-api/cosmos/gov/v1/proposals?proposal_status=2&pagination.count_total=true&pagination.limit=1';

async function updateProposals() {
  try {
    const result = await fetchJSON(nodeOrigin + endpoint, 8000);
    const value = result?.pagination?.total;
    if (value == null || !/^\d+$/.test(String(value))) return;
    const count = Number(value);
    if (!Number.isSafeInteger(count)) return;
    const noun = count === 1 ? 'proposal' : 'proposals';
    badge.querySelector('span').textContent =
      count + ' ' + noun + ' in voting // checked ' + formatUTC(new Date());
    badge.dataset.state = 'checked';
  } catch {
    // Keep the labelled demo snapshot or the last successful check.
    badge.dataset.state = 'snapshot';
  }
}

if (badge) {
  updateProposals();
  setInterval(() => {
    if (!document.hidden) updateProposals();
  }, 300000);
}
