# C094 checksum scope

CHECKSUMS.sha256 covers every regular stage file present at final safe save except itself, LOCAL_READBACK.json (which records the manifest hash), and root-owned mutable ROOT_CONTROL.md. No symlink is followed. Child first-packet manifests retain their original scopes; later supplements have separate bindings and are included here. The original MCP memory is append-only outside this stage and its actual exposed final tool receipts are saved in MEMORY_FINAL_RECEIPTS.json.
