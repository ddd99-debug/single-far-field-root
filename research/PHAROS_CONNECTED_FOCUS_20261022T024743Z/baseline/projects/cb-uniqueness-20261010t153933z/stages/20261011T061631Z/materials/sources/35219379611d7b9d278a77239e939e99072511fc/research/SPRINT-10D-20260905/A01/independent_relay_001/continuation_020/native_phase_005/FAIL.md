# Preserved phase005 failures and limits

No mathematical verifier rejection has occurred in phase005 as of req1/resp1 and req2/resp2. req3 remains live; its actual verdict will be retained when returned. Earlier phase004 rejection resp2 is unchanged in its frozen directory.

Research failures are in ACTUAL_TEST.md and REPAIR.md: the fixed-shell Schur inverse and direct density estimate do not give an all-radius entire-incidence bound; complex mixing reduces to the same real admissible tail subspace; the actual flat-bump family fails physical extension; the separate analytic-wall external-pole construction has a different, stationary jet. Neither test decides the analytic canonical family's tail.

Operational failure: a functions.exec call appending full proof strings to native memory saved submissions 1 and 2, then attempted to read phase5req3 from the cross-call store while its producing cell was still running. It returned undefined and caused a TypeError. No proof, request, verifier or filesystem output was changed. The actual req3.json was then read from the permitted phase005 directory and its full exact content appended once to native memory. The active verification was not restarted or resubmitted.
