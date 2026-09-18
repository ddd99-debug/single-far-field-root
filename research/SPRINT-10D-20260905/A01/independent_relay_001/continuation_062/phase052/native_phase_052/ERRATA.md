# Preserved operational and metadata issues

The first combined predecessor read was truncated; all required phase051 records were subsequently read in bounded batches. A broad-return memory query also produced long old entries; these were not imported as proof premises or treated as a new history audit.

The installed allowed Python has no numpy/scipy/sympy/mpmath. The attempted numpy/scipy import returned ModuleNotFoundError. Standard-library code was implemented instead; no installation, alternate interpreter or service change occurred.

The repaired_search.py and peak_search.py subclasses override Model to use44 source rings, but inherited run() records its default call argument ns=28 in the top-level JSON metadata. This is a METADATA discrepancy: the actual constructor and source list use44, and the source file proves it. Do not interpret top-level ns=28 as the actual repaired solver dimension. Raw JSON/logs are preserved unchanged. Later diagnostics explicitly record their actual source count. No submitted theorem or proof depends on these numerical counts.

All numerical minima/norms/geometry extrema in the search and feedback diagnostics are finite floating values. In particular the named nonrigorous_feedback_budget is not the certified bound from S/P. No true complete norm or geometric minimum is inferred from its sampled version.

The final req2 tool display was truncated by available model context after the script had saved the entire raw returned object. The complete saved report was subsequently read and bound. This is an output-visibility event, not a mathematical rejection, input change or repeat verifier call.
