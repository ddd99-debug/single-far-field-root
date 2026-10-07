# Scope of the byte-exact native export

The native continuation directory is exported selectively. EXPORT_INVENTORY.json binds every copied file to its private source and SHA256. Native source notes and native CHECKSUMS.sha256 retain their original text: their private relative paths may refer to source PDFs, extracted full texts, or full private session state that are intentionally not published. Those native checksums are provenance evidence for the original private tree, not the publication inventory.

The actual published inventory is independently enumerated from Git and checked against continuation_007/CHECKSUMS.sha256 and the enclosing relay/CHECKSUMS.sha256. A local file alone does not count as published.

Full source-paper PDFs and text extracts are excluded, specifically including stress_helper/Martin_2019.txt, rotation_helper/Kress_2000.txt and sources/colton_kress_survey.txt. Source citations, precise applicability records, complete newly written proofs, failed attempts and actual structured responses remain available. Public native TXT is explicitly restricted to the author's patch_error_001.txt execution error.

Selected structured verifier audit memory is published as mathematical audit evidence. Complete private memory and full session transcripts are not exported. Selected own-author stdout and own numerical replay logs are exported byte-exactly under TXT filenames, with their original private hashes recorded. HTTP and MCP responses retain distinct true transport labels. The prepared standalone stress request has no standalone execution claim; its complete proof is embedded in the actual physical_variations request.

All newly published files must decode as UTF-8 (optionally BOM). This is checked before export/freeze and again on the actual selected Git blobs. No decoder replacement or unrecorded re-encoding is permitted. Older immutable Git blobs are preserved byte-for-byte under their prior recorded conventions.
