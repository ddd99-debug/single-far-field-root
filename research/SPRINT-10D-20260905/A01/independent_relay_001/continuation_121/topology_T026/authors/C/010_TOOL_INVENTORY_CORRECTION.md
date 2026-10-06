# C010 — correction of the manual tool-count ledger before execution

The initial TOOL_CALL_INVENTORY omitted one actual shell invocation: after its entry10's C082/C083/MATH004-index read, a SEPARATE exec_command fully read A001, B001 and the three MATH004 mathematical modules. No mathematical read scope changes; this corrects the request count. Preserve the initial inventory as an erroneous first count, not as final evidence.

Exact corrected wrapper order is: 1–10 as the first inventory; actual11 is the separate A001/B001/MATH004 module read; actual12–31 correspond to its old11–30; actual32 is the first closeout apply_patch; actual33 is this correction apply_patch; actual34 is the ensuing administrative binding exec_command. No earlier mathematical draft is altered.

Through the returned actual31: 31 functions.exec calls, 25 exec_command calls, 6 apply_patch calls, 3 clock calls, 2 local metadata filters. Actual32 and actual33 add two apply_patch requests. When the administrative command is issued as actual34, the requested totals become 34 functions.exec, 26 exec_command, 8 apply_patch and 3 clock calls. Its returned result determines its completion. ACTUAL_TOOL_COUNTS.json is written with these corrected request totals. The script has not been run under the erroneous first counts.

Actual missing-path reads remain FOUR; visible truncated output batches remain FOUR. External web, arXiv, memory, branch, verify/fresh and lifecycle request counts remain zero based on the visible call inventory. No inference about hidden queues is made.
