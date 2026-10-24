# Reading gate accounting: INCOMPLETE

This filename records gate accounting and is not a completion assertion.

| Measure | Count |
| --- | ---: |
| Assigned unique contents | 2608 |
| Assigned logical paths | 2837 |
| Known mathematical contents fully read now | 8 |
| Covered logical aliases | 10 |
| Prior full-read receipts reused | 0 |
| Partially read contents at closure | 0 |
| Unread contents / NEEDS_CLASSIFICATION | 2600 |
| Non-math exclusions | 0 |
| Duplicate aliases in original queue | 229 |
| Duplicate aliases covered without rereading | 2 |
| Observed missing attempted files | 0 |
| Observed truncated source deliveries | 0 |
| Original native review returns read | 0 |

Unique classification reconciles as 8 MATH + 2600 NEEDS_CLASSIFICATION = 2608. Logical classification reconciles as 10 covered mathematical aliases + 2827 unclassified aliases = 2837. The total number of mathematical files, and availability of unattempted staged files, remain UNKNOWN. None was marked NON_MATH from its title or extension.

The finite role stopped at a context-capacity boundary after queue position 8. Every delivered source interval was explicitly acknowledged as read and completed to EOF. No prior-role receipt or summary was substituted for original bytes. READ_INCOMPLETE remains in force; the full-reading gate and any W1 transition are not satisfied. Exact remainder is in REMAINING_INVENTORY.jsonl.
