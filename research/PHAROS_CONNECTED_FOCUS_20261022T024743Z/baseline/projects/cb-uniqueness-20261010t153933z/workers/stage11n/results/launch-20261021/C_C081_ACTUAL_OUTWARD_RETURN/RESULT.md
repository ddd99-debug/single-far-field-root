# Result: no credible complete return in the tested C081 band

AUTHOR / UNVERIFIED numerical diagnostic. One default-tier pharos compute
job completed successfully in26.11 seconds. Both finite-source fields
were freshly solved; there was no historical coefficient/program replay,
shape optimization, new actor or fact_submit.

For the exact C4 inner geometry and unit oblique plane, the fixed
reference zeta=p_0(X_a) gives no credible complete scalar return graph
in a+1/5<=r<=14/5. Missing returns occur across most sampled angles,
including four predetermined complete side fibers. This is a scoped
negative diagnostic; the actual full-response correction is not certified.

The sampling count is133120 per main field:64 longitudes,
32 meridional angles and65 radial levels. The complete arrays, not
only selected meridians, are retained in the linked output directory.

| Main-grid diagnostic |64x20 sources|80x24 sources|
|---|---:|---:|
| strictly positive at all radial samples |1455/2048|1455/2048|
| strictly negative at all radial samples |327/2048|327/2048|
| no sampled scalar sign change |1782/2048|1782/2048|
| upward crossing brackets |33|33|
| downward crossing brackets |233|233|
| maximum sampled crossings on one fiber |1|1|
| whole-band sampled W range |[-1.766440,1.853644]|[-1.766443,1.853640]|
| whole-band sampled partial_r W range |[-1.155832,1.030437]|[-1.155834,1.030438]|

The nominally shifted fine32x16x65 grid has437/512 fibers without
a sampled sign change:356 positive,81 negative,11 upward crossings
and64 downward crossings. **Post-run coverage audit:** its half-cell
shift makes its angular nodes exactly the odd-index subset of the
main64x32 grid: (j+1/2)/32=(2j+1)/64, and similarly for theta.
It adds NO independent angular coverage. The pre-run intended
independence was a sampling-design error; the source and raw output
are preserved unchanged, and no second job was run to hide or fix it.
The main full-period64x32x65 diagnostic and both1025-level side-ray
checks are unaffected, but remain finite sampling, not a continuum
certificate. The independent shifted160x64 wall grid is distinct
from both collocation grids.

The prescribed side fibers, each tested at1025 radial levels in BOTH
models, show the following fine-model minima:

| (phi,theta) | starting r | min sampled W | min sampled modulus of U_N |
|---|---:|---:|---:|
| (pi/2,0) |1.12|0.1495775732|0.1948431619|
| (pi/2,pi) |1.12|0.0818454190|0.2376299999|
| (3pi/2,0) |0.88|0.1651186273|0.2099234013|
| (3pi/2,pi) |0.88|0.0931472579|0.2498784085|

Their fine-model radial real derivative sample minima are respectively
0.38176037,0.09932210,0.29776946,0.01078057. The first side ray has
p_0=zeta=1 identically. Every full graph in the band must intersect
that ray, so this cannot be repaired by patching together roots from
other angular regions. PROOF.md section5 gives a whole-geometric
conditional certificate: if the finite sums certify sampled Re V_N
>=0.149 and sum|c_j|<=400, the exact finite-source fiber has margin
>0.057; a full actual correction <=0.05 there would retain >0.007.
Those certification hypotheses have NOT been proved. They identify
the precise missing quantitative arrow, rather than calling the
floating line an actual obstruction.

There is no full scalar graph on which to define a whole-torus second
phase. For completeness, EVERY detected upward crossing on the main
two-angle grid was bisected16 times, and its complex value and radial
derivative were stored. For the fine model these33 partial roots have
r in[1.319185648,2.793838236], positive sampled derivative in
[0.021020726,0.226814725], and scalar error at most4.10e-8. Their
remaining imaginary values range from-1.112682359 to-0.045516103;
sample RMS is0.474322574 and maximum modulus is1.112682359.
These are values over the entire detected partial set, not a norm of
a nonexistent full-torus residual. The tiny scalar errors are only
bisection accuracy. They neither imply small complex trace nor pay
the correction e_N. No near-root of the original two-wall problem
was obtained. Individual roots below pi/2 are not promoted to a thin
complete wall; the complete outer-body slab screen remains in force.

The fresh whole-wall and original-amplitude diagnostics are:

| Quantity |64x20|80x24|
|---|---:|---:|
| sources |1280|1920|
| estimated reciprocal matrix1-norm condition |4.33e-7|2.75e-8|
| sum of coefficient moduli |389.334599|389.300601|
| collocation max residual |2.55e-15|2.18e-15|
| shifted whole-wall sampled max residual |3.14820e-4|3.35466e-5|
| shifted whole-wall residual L2 quadrature |5.88075e-4|6.05047e-5|
| sampled max phi derivative of wall residual |9.94824e-3|1.59281e-3|
| sampled max theta derivative of wall residual |7.71676e-4|8.54238e-5|
| sampled q_N minimum modulus |0.0151630|0.0152146|
| q_N L2 wall quadrature |14.225940|14.226298|
| F_N full FF4 L2 sphere quadrature |116.682231|116.683671|

The positive sampled q_N minimum does NOT prove q_N or actual q is
nonzero on the complete wall. All points were retained, including the
patches of the historical candidate q zeros; no q phase normalization,
winding conclusion or deletion was used. The larger far-field numbers
use the original FF4 amplitude, not a rescaled or unit-norm response.

The two approximations differ by at most9.22313e-5 in U_N and
1.14883e-4 in its radial derivative on the main band samples;
6.99695e-5 and9.87732e-5 respectively on the prescribed side samples;
and2.64470e-3 in F_N at the sphere samples. Agreement is useful
diagnostically but is not an estimate of U-U_N. The finite-source
Taylor48 uniform-tail expression is9.67265e-33 for the fine model,
and the corresponding analytic L2 quadrature-tail expression is
6.85773e-32. These omit floating evaluation error AND the separate
unpaid full physical correction F_eN; they are not actual far-field
accuracy claims. The optical-identity defect decreased from5.32768e-4
to6.70921e-5 but is only another scalar diagnostic, not a full-source
inverse or tail bound.

Route decision: **no** for continuing this exact inner seed, fixed
reference and band into small shape corrections. The first full scalar
entrance is absent in the diagnostic, and even its partial upward
returns carry order-one second phase. There is no basis for invoking
a full residual derivative or a small-inner-wall family. General C081
actual non-return is still unproved; other references, larger bands,
finite inner-body changes and general CB matching remain open. A
different phase reference alone cannot cure an actual complex nonzero
fiber if the conditional certificate is eventually established.

A useful next action, only if the main wants a rigorous exclusion of
this exact band, is to certify the first side fiber and its full
response correction under PROOF.md section5. Otherwise this bounded
diagnostic is complete; do not launch another parameter or phase scan.

Artifacts from this worker directory:

* [full computation summary](../../../../../computation/stage11n_c081_outward_20261022/summary.json)
* [single fresh source](../../../../../computation/stage11n_c081_outward_20261022/outward.py)
* [progress log](../../../../../computation/stage11n_c081_outward_20261022/progress.log)

The source/array manifest lists every output and its hash. The principal
arrays are band_main_64x20.npz, band_main_80x24.npz,
band_shifted_80x24.npz, wall_*.npz, witness_*.npz,
partial_roots_*.npz, far_*.npz and sources_*.npz. All are numerical
diagnostics and remain inside computation/.
