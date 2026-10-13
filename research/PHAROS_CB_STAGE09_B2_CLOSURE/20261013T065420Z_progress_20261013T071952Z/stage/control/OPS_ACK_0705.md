# Ops guard and service clarification — main ACK

Read live ops relay07:05. Correct Stage09 assignment has already succeeded
through native pharos assign after the accidental old round37 was killed
using native pharos stop --force. No worker status was hand-edited and no
old report fabricated. The start was gated on assign returncode0; exact
TASK SHA readback then passed, recorded AUTHOR_TASK_BINDING.json. Hash was
read AFTER start, transparently recorded. Future starts must use checked
subprocess and prestart TASK hash as instructed. Highest actual old/aborted
round37 made the correct controlled round38; cap38, timeout6200s.

VERIFY_SERVICE_READY.json is read: actual8191 serviceUP, no model call.
No call is authorized before independent freeze/comparison and actual fourth
slot available. Rootops remains reserved. Same hardstop08:54:20.2648752Z.
