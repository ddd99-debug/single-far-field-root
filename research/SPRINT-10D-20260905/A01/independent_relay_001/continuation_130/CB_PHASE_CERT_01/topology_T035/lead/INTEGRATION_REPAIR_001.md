# Fixed-scheme arithmetic precision repair

Run001 actually returned exit1 at the first radial denominator separation assertion. Its exact script, stderr and ERROR.txt are preserved. This is not a mathematical zero of H or a sign rejection.

The uniform absolute dyadic grid 2^-240 underresolves upper angular coefficients at degree64 while the Hankel functional grows strongly. Rounding an extremely small coefficient to a 2^-240 enclosure and multiplying by its large h_l produces a useless radial enclosure. The correlated Schur-ratio method itself has not been contradicted.

Run002 keeps the fixed object, angular cutoff64/65, outputN20 and modes0..17. It raises only the exact outward absolute grid to768bits, recomputes pi, and writes a new output directory. The original code is imported unchanged; this file records the precise repaired parameter. All denominator assertions remain active. No floating arithmetic, geometry scan or discarded computation.
