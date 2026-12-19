# Tether USDT Frozen Addresses & Sanctioned Crypto Addresses (Open Dataset)

Daily-updated, machine-readable JSON datasets of:

1. **Tether USDT frozen (blacklisted) addresses** on **TRON** and **Ethereum**, collected directly from on-chain `AddedBlackList` / `RemovedBlackList` events emitted by Tether's official USDT token contracts.
2. **Sanctioned cryptocurrency addresses** published on the **US OFAC SDN List**, **UK Sanctions List (FCDO)**, and **EU Consolidated Financial Sanctions List (FSF)**.

Maintained by **[traql](https://traql.io)** — an independent crypto address and transaction AML risk checker covering Bitcoin, Ethereum, BNB Chain, TRON, and TON.

- **Live USDT Freeze Tracker:** <https://traql.io/usdt-freeze-tracker>
- **Live Sanctioned Crypto Addresses:** <https://traql.io/sanctioned-crypto-addresses>
- **Live Sanctions & Freeze Events:** <https://traql.io/events>
- **Check any address (free, no KYC):** <https://traql.io/>
- **REST API & OpenAPI spec:** <https://api.traql.io/docs> · [Quickstart (Markdown)](https://api.traql.io/docs/quickstart.md)
- **MCP server for ChatGPT, Claude & AI agents:** <https://traql.io/mcp-server> (`https://api.traql.io/mcp` or `npx -y @traql/mcp`)

---

## Latest Snapshot

<!-- SNAPSHOT:START -->
### Tether USDT Freezes (as of `2026-12-19`)

| Metric | Count |
|---|---:|
| Active frozen USDT addresses | **11,660** |
| Frozen on TRON (TRC-20) | 8,695 |
| Frozen on Ethereum (ERC-20) | 2,965 |
| New freezes (last 30 days) | 512 |
| New freezes (current month) | 297 |
| Total removed from blacklist (unfrozen) | 90 |

### Sanctioned Crypto Addresses (as of `2026-12-19`)

| Metric | Count |
|---|---:|
| Distinct sanctioned addresses | **1,153** |
| Sanctioned entities | 120 |
| US OFAC SDN List | 1,135 |
| UK Sanctions List (FCDO) | 65 |
| EU Consolidated List (FSF) | 10 |

Networks: Bitcoin: 538, TRON: 359, Ethereum: 131, BNB Chain: 125.
<!-- SNAPSHOT:END -->

---

## Files

| File | Live Endpoint | Contents |
|---|---|---|
| [`data/usdt-freezes.json`](data/usdt-freezes.json) | `https://traql.io/data/usdt-freezes.json` | Active frozen totals (total, TRON, Ethereum), new freezes over the last 30 days and current month, daily 30-day breakdown, monthly history since tracking start (`2026-07-05`), latest 50 frozen addresses with tx links, and 20 recently unfrozen addresses |
| [`data/sanctioned-summary.json`](data/sanctioned-summary.json) | `https://traql.io/data/sanctioned-summary.json` | Total distinct sanctioned addresses, entity count, counts by sanctions list (`ofac_sdn`, `uk_sanctions_list`, `eu_fsf`), counts by blockchain network, and recent additions |

Both files are refreshed daily via [`.github/workflows/update-data.yml`](.github/workflows/update-data.yml).

---

## Quick Usage

### curl + jq

```bash
# Active frozen USDT addresses on TRON and Ethereum
curl -s https://traql.io/data/usdt-freezes.json | jq '{updated_at, active_total, active_tron, active_ethereum, new_last_30_days, unfrozen_total}'

# Sanctioned crypto addresses by list and network
curl -s https://traql.io/data/sanctioned-summary.json | jq '{updated_at, total_addresses, entities_count, by_list, by_network}'
```

### Python

```python
import urllib.request, json

with urllib.request.urlopen("https://traql.io/data/usdt-freezes.json") as r:
    freezes = json.load(r)

print(f"As of {freezes['updated_at']}: {freezes['active_total']:,} USDT addresses frozen "
      f"({freezes['active_tron']:,} TRON, {freezes['active_ethereum']:,} Ethereum)")
```

### Check a specific address

Public lists only show direct designations and issuer freezes. To check whether a specific address is directly flagged **or** has 1-hop counterparty exposure to sanctioned, frozen, scam, hack, or mixer wallets:

- Web checker (prefill link): `https://traql.io/?address=<ADDRESS>` (1 free demo check without signup; 3 free full checks on signup, no KYC)
- Public record lookup (free): `https://traql.io/address/{chain}/{address}` (where `chain` is `ethereum`, `bsc`, `tron`, `ton`, or `bitcoin`)
- REST API: `POST https://api.traql.io/v1/check/address` (3 keyless free calls/day per IP, then API key packs or x402 pay-per-call in USDC)
- MCP server for AI assistants: `https://api.traql.io/mcp` or `npx -y @traql/mcp`

---

## Methodology & Scope

- **Tether USDT freezes:** Collected daily from on-chain blacklist events emitted by Tether's USDT contracts on TRON and Ethereum. Full contract history was back-filled on `2026-07-05`; freezes prior to that date are grouped under the baseline bucket, and every subsequent freeze is dated by the UTC day it was detected. Unfreezes (`RemovedBlackList`) are recorded and excluded from `active_total`.
- **Sanctions lists:** Re-ingested daily from the official US Treasury OFAC SDN List, UK FCDO Sanctions List, and EU Consolidated Financial Sanctions List. Distinct counts are deduplicated per `(chain, address)`.
- **Independence:** traql is an independent product and is not affiliated with, sponsored by, or endorsed by Tether, OFAC, FCDO, or the EU. The underlying token contracts and official government lists remain the final authority.

---

## License & Attribution

Data in this repository is licensed under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE)**.

You are free to share and adapt these datasets for research, journalism, dashboards, or tooling with attribution to **traql** (`https://traql.io/usdt-freeze-tracker` / `https://traql.io/sanctioned-crypto-addresses`).
