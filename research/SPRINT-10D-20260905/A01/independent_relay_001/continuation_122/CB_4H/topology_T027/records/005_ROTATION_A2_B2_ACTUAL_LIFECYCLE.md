# Actual first rotation receipts and one lifecycle qualification

A1 normal final notification was observed; close_agent returned previous_status.completed containing that final. A2 was then spawned fresh, gpt-6-astra/max, forkfalse, UUID 01a11448-ae3c-79d0-906e-75e89a90b7d8.

B1 normal final notification was observed with HANDOFF_005. However the lead had sent steer03 (the ROOT source increment and finish request) shortly before that notification. The subsequent close_agent returned previous_status="running", NOT completed. This suggests the queued message may have reactivated the context after its first final; its exact in-progress activity is UNKNOWN. The record must not call this a completed-status close receipt. The full first-wave proof/handoff artifacts already existed and were read; no new carrying step from the possible last activity is presumed. B2 spawn was accepted after this close request, UUID 01a11449-ad57-7682-914b-c38ef730e5b7, requested Astra/max/forkfalse. A later owned-handle status observation will distinguish closure from pending status; no historical/unknown handle will be probed.

This is an operational qualification, not a mathematical rejection or proof repair. There is no service/certificate request associated with B1. No frozen file was changed. All exact tool args/returns are in prompt_lineage.
