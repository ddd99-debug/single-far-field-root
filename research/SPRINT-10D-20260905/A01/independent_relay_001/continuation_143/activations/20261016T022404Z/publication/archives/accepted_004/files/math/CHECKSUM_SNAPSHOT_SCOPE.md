# Current checksum snapshot scope

CHECKSUMS.sha256 covers the current result files except checksum lists
themselves and the coordinator's ACTIVE review_004 directory. That review
directory is being written by its native wrapper and is bound separately
by the coordinator after completion. At04:25UTC an attempted read of its
wrapper.stdout.log and wrapper.stderr.log met live file locks; those two
reads were not retried. No complete hash of a live locked file is claimed.

The immutable PACKET_001/002/003/004 checksum lists and REVIEW_READY manifests
retain their exact original bytes. Every manifest-bound file was checked
unchanged at04:19:19UTC. These frozen carrying dependencies are not excluded
by the live-review exception. Later journal and working-document changes
require a refreshed current checksum snapshot; they do not alter old freezes.
