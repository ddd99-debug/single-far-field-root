# Exact finite audit

The six script/output files are exact copies of their project
computation/stage11a_... counterparts. SHA256SUMS.txt binds them.
All three runs used:

  pharos compute computation/stage11a_row8_audit.py

from the cb-uniqueness-20261010t153933z project root, default tier.
No other mathematical execution backend or heavy run was used.

The complex monomial implementation uses Delta=4 partial_z partial_zbar,
its harmonic-free inverse, full Q0--Q6, exact original graph substitution,
and polynomial-in-s primitives with their complete subsequent derivatives.
It is a separate representation from the real harmonic array prescription.

Data: x=1, y=2, tau=1, k^2=3, and the polynomial wall coefficients
printed in each output JSON. They are local algebraic data; they are
not asserted to form a periodic closed curve, admissible original
obstacles, or same-data fields. No roots of P were sought.

v1: 49 of the initial 50 checks passed. The sole failure was the
n=2 alternate projection in the audit, which used S2 without the
factor sigma_n. The raw polynomial residual already had the correct
sign, as did the written normalized U2 formula. The failure and exact
input remain in stage11a_row8_audit_v1.py and output_v1.json.

v2: corrected that one line; all 50 checks passed.

Current/v3: additionally checks both walls' eighth and ninth jet
responses. All 58 checks pass. For each n=2,4 these cover seven PDE
rows, fourteen wall rows, the forced-y C response, both full raw
constant responses, the independent angular projection, and four
high-wall coefficient responses. Complete z(s), y(s), and the raw
third residual polynomial are saved in the JSON output.

These finite checks support the algebra and catch implementation
mistakes. The all-positive-even and all-degree claims rely on the
written derivation; no finite-sampling proof is asserted.
