# Full-read gate: not passed

Source commit: `4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f`.

| Measure | Count |
|---|---:|
| Assigned unique content entries | 2,608 |
| Assigned logical paths | 2,837 |
| Additional exact-byte aliases declared by queue | 229 |
| Unique bytes declared by queue | 309,808,802 |
| Actually fully read unique corpus files | 0 |
| Reused verifiable full-read receipts | 0 |
| Delivered corpus intervals / bytes | 0 / 0 |
| Attempted unique corpus files | 1 |
| Not attempted unique corpus files | 2,607 |
| UNREAD unique files | 2,608 |
| PARTIAL / TRUNCATED / confirmed MISSING | 0 / 0 / 0 |
| Confirmed NON_MATH | 0 |
| NEEDS_CLASSIFICATION unique files / paths | 2,608 / 2,837 |

The number of mathematical files is unknown because content could not be inspected. The classification total covers the entire queue without exclusions. Neither extensions nor supplied titles were used to classify any file as non-mathematical. Alias identity is queue metadata; corpus hashes were not recomputed.

Boundary: filesystem PermissionError on the first representative; escalated retry rejected by user. The exact queue and all aliases remain in `REMAINING_INVENTORY.json`. No full-read receipt, mathematical summary, transfer conclusion or review-verdict conclusion can be issued. W1's reading gate remains closed.
