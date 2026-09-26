# C084 additive errata

2026-09-26T10:54:06.153Z

1. Lead hostile attack against R2 outer-contact angle used the wrong vertical normal orientation. The actual outward normals are (eA,-1) and (eB,+1). R2 choice cos(theta)=1/3 is valid. Original author files and exact correction are preserved in tasks/R2/PHYSICAL_REPAIR_ADDENDUM_V1.md. This is an author reasoning repair, not a verifier rejection.

2. A memory record about this attack accidentally used a future hand-entered 10:54:00Z field. The MCP receipt itself records the actual append at10:53:19.099072Z. Treat that receipt as authoritative; no timing inference is made from the erroneous record field. All further records use machine timestamps.

3. R4 v2 has two wording omissions repaired in v3: the boundary-source formula assumes homogeneous Helmholtz w; bounded coefficient ratios exclude the separately balanced zero coefficient. Frozen v2 remains. No mathematical rejection has occurred.


2026-09-26T11:09:22.951Z — Actual nonauthor follow-through rejection/repair: POST_LOCAL_FOLLOWTHROUGH_DRAFT omitted the centered farfield phase for an offset rotation axis. This raw-f claim is false (centered physical ball/shifted axis countertest). V2 corrects f_o=exp(ik theta dot o)f and the source-interior condition. Draft preserved; frozen req1 already has correct centered amplitudes and is unchanged. Not a service rejection.

2026-09-26T11:10:30.759Z — GEOMETRY follow-through wording correction: V3 calls Uj total fields with outgoing scattered parts, replacing V2's imprecise outgoing-fields label. The actual equations and frozen request already distinguish total/scattered fields correctly. V2 preserved.

2026-09-26T11:20:04.260Z — Final all-completed list_agents confirmation recorded. The earlier11:17 child receipt combined actual terminal notifications with the preceding list observation; this final receipt supplies the direct all-completed list snapshot. Counts remain6completed/0running, not reset.

2026-09-26T11:22:49.582Z — Actual archival preparation failure: first final inventory had0payload files due to reused REPL accumulator closure. Failed inventory/manifest preserved; repaired recursion returns arrays directly. Mathematical evidence and request bindings unchanged. See MANIFEST_FAILURE_AND_REPAIR.md.
