# Reproduce R026/v004

Use Python 3.10+ standard library:

```sh
python verify_spectral_block.py --out NEW_DIRECTORY
```

The output refuses an existing spectral_block_checks.json. INPUT binds four unmodified full proofs; no predecessor script is run. Compare the generated JSON with run1/spectral_block_checks.json and stdout with checks.txt. REPLAY records the already executed same-author copy replay. This verifies only exact algebra and byte identity, not the PDE, spectral perturbation, or full-zero claims in RESULT.
