# Current checksum snapshot scope

CHECKSUMS.sha256 covers the current result files except checksum lists
themselves and the coordinator-owned review_004 and review_005 directories.
Review005, when created, is to be bound by the coordinator's exact native
request and response records; author readiness is not a verdict. The004 review
directory is now complete and independently bound by its coordinator's
NATIVE_REQUEST_BINDING.json and ACCEPTANCE_PACKET_004.json. The exclusion
retains the scope of the author checksum snapshot; it is not a pending
review status. At04:25UTC an attempted read of its
wrapper.stdout.log and wrapper.stderr.log met live file locks; those two
reads were not retried. No complete hash of a live locked file is claimed.

The immutable PACKET_001/002/003/004 checksum lists and REVIEW_READY manifests
retain their exact original bytes. Every manifest-bound file was checked
unchanged at04:19:19UTC. These frozen carrying dependencies are not excluded
by the live-review exception. Later journal and working-document changes
require a refreshed current checksum snapshot; they do not alter old freezes.
