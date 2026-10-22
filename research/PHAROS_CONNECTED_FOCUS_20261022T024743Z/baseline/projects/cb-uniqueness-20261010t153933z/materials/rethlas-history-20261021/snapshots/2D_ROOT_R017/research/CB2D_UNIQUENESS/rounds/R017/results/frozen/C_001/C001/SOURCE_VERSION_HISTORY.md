# Executed source versions

No historical source hash was captured before the first two edits to physical_probe.js. This gap is explicit; the reconstructed files below are NOT misrepresented as contemporaneously frozen snapshots.

1. Initial source, now `physical_probe_v1_reconstructed.js`: used for disk N128, quadratic shear N256/N512/N1024, and conformal N256. Reconstructed by reversing the exact visible later patches. It has quadratic-only geometry and no gamma field in metadata.
2. Cubic-source version, now `physical_probe_v2_reconstructed.js`: used for asymmetric N512/N1024. Reconstructed from the current source by removing the later helper exports. Its executed main body is the same as the current main body.
3. Current actual `physical_probe.js`: adds only solve/matvec exports to version 2, enabling physical_step.js. Used by physical_step N512/N1024/N2048, derivative_check.js and summarize.js. The physical-step endpoint is held fixed from its N512 record.

`bind_sources.js` preserves the exact reverse transformations and labels their status. The original visible tool patches remain the authority for what was executed; source reconstruction is for reproducibility and does not create a retroactive hash receipt. No old R016 source or denied evaluator was read, reconstructed or rerun.

All original first raw numerical JSON and redirected logs remain. Later comparisons have distinct filenames. The frozen manifest binds the actual final sources and these explicitly reconstructed earlier versions separately.
