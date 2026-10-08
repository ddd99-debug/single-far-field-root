# Lead repaired review read scope
The first combined R2 report/read-scope/exposure/binding tool output (chunk29839d) was truncated in the middle of INITIAL_REPORT. It was treated as PARTIAL. The report was then read separately in complete bounded ranges1–170 (chunk36ecb5) and171–272 (chunk2ddba1), with no omitted lines. M now has FULL INITIAL_REPORT coverage. READ_SCOPE, EXPOSURE and HASH_BINDING were displayed fully in the earlier combined return. No report byte was changed.
R2 itself records an initially lost concurrent read-log entry, then a complete sequential PROOF reread. That is a logging issue repaired by actual reread, not a missing mathematical proof or forged initial event.

