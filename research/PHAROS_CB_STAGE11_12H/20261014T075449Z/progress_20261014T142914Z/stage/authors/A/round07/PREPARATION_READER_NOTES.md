# Reader and file-parser notes before native submission

No mathematical object changed during preparation. Two orchestration checks initially stopped before native submission and were corrected:

- gm_get returns the full object inside an entry member. The first comparison looked for evidence at the wrapper root; after selecting entry.evidence the entire 333530-byte source matched exactly. There was one gm_add and no duplicate publication.
- The first raw-graph parser included the separate trailing `## intuition` section in the proof comparison. The parser was corrected to stop at that section. All six full native statement and proof fields then matched the actual graph sections after final-LF removal. This was a local audit-script boundary error, not a native fact reader truncation or a proof edit.

The current worker CLI rejects `pharos status` because it is role-restricted. No change of working directory was used to bypass that control. The authoritative current A07 allocation, dispatch, B08 terminal binding, and observations of the specifically named old process IDs supplied the preflight. The inherited 13:48 actor registry is explicitly stale; the newer 14:04 dispatch records the free review slot. The old checker sub51, B08 author, and B08 verifier PIDs were absent on direct named-PID readback. No other project was inspected.
