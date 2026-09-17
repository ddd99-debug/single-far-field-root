# Outer evidence binding correction

The first execution of bind_review_and_extension.py (tool97d033) stopped before creating archive files: it wrongly expected the native verification.json to include the service envelope's statement and endpoint fields. The corrected check compares every native verdict field with the returned service body, then checks the exact request statement and raw content separately. Tool209ffc completed. No mathematical source, returned verdict or existing frozen file changed.

The original first-verifier checksum manifest includes its live service log. Its log.md hash differs after service completion; every other listed file matches. The original manifest and actual log bytes are both retained, with explicit SOURCE_MANIFEST_CHECK.json and separate actual-byte ARCHIVE_PINS.json. This is not represented as a clean original-manifest pass.

Actual C048 publication and exact readback are complete at head b71d158c2cdaa426f370a068ab20f48a507acedc, Issue89 comment5720548628, required policy CI successful. This publication covers frozen038 only. Live039 is not included.