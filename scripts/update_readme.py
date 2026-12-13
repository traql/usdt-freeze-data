#!/usr/bin/env python3
"""Update the Latest Snapshot section in README.md from data/*.json."""
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
u = json.loads((root / "data" / "usdt-freezes.json").read_text(encoding="utf-8"))
s = json.loads((root / "data" / "sanctioned-summary.json").read_text(encoding="utf-8"))

by_list = s.get("by_list", {})
by_net = s.get("by_network", {})
net_order = [("bitcoin", "Bitcoin"), ("tron", "TRON"), ("ethereum", "Ethereum"), ("bsc", "BNB Chain"), ("ton", "TON")]
net_parts = [f"{label}: {by_net[k]:,}" for k, label in net_order if by_net.get(k)]

snapshot = f"""<!-- SNAPSHOT:START -->
### Tether USDT Freezes (as of `{u['updated_at']}`)

| Metric | Count |
|---|---:|
| Active frozen USDT addresses | **{u['active_total']:,}** |
| Frozen on TRON (TRC-20) | {u['active_tron']:,} |
| Frozen on Ethereum (ERC-20) | {u['active_ethereum']:,} |
| New freezes (last 30 days) | {u['new_last_30_days']:,} |
| New freezes (current month) | {u['new_current_month']:,} |
| Total removed from blacklist (unfrozen) | {u['unfrozen_total']:,} |

### Sanctioned Crypto Addresses (as of `{s['updated_at']}`)

| Metric | Count |
|---|---:|
| Distinct sanctioned addresses | **{s['total_addresses']:,}** |
| Sanctioned entities | {s['entities_count']:,} |
| US OFAC SDN List | {by_list.get('ofac_sdn', 0):,} |
| UK Sanctions List (FCDO) | {by_list.get('uk_sanctions_list', 0):,} |
| EU Consolidated List (FSF) | {by_list.get('eu_fsf', 0):,} |

Networks: {', '.join(net_parts)}.
<!-- SNAPSHOT:END -->"""

readme_path = root / "README.md"
readme = readme_path.read_text(encoding="utf-8")
updated, n = re.subn(r"<!-- SNAPSHOT:START -->.*?<!-- SNAPSHOT:END -->", snapshot, readme, flags=re.S)
if n != 1:
    raise SystemExit("SNAPSHOT markers not found in README.md")
readme_path.write_text(updated, encoding="utf-8")
print("README.md snapshot updated.")
