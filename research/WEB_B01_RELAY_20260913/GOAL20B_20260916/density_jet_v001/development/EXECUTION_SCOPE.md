# Development scope

The first new acceptance-script execution failed while converting JSON numerator/denominator strings to Fraction.
Its captured output is preserved in first_execution_type_error.txt. The conversion was corrected to explicit integers,
then the complete final program was rerun. No numerical acceptance was claimed from that failed execution.

Temporary floating-point probes of kernel constants and matrix row norms guided the choice of chord split 1/384 and
of the stationary-center channel. They are not certificate inputs; the final program recomputes every accepted scalar
and row bound from the original exact files using rational/512-bit outward arithmetic. No old root or field fit was run.
No unavailable transient file or stdout is reconstructed or claimed byte-identical to the final program.

The all-mode background estimate and the stationary-center error split are author derivations, not independent reviews.
The parent physical endpoint and inherited PDE bounds are not independently revalidated in this increment.
