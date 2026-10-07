# Preclose metadata script repair

The original PRECLOSE_METADATA_CHECK.ps1 failed with an empty-string Replace oldValue while constructing path labels. The JavaScript string had removed its intended backslash. The original script and actual failure return are preserved. The separate _002 script uses character92/47 and successfully checks metadata. This is no mathematical or service rejection. Frozen packet bytes are untouched.
