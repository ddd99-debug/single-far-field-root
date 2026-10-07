# Resonator literature and the actual tapered-neck test

Status AUTHOR_ONLY, outside req1 and req2. No external resonance theorem is imported into either submitted proof. This is a downstream applicability test, not a claim of a physical pair or nonexistence.

Public primary retrieval: arXiv:1504.05425v1, Duyckaerts--Grigis--Martinez, Resonance widths for general Helmholtz Resonators with straight neck. The exact PDF and extracted text are downloads/R.pdf and R.txt; successful retrieval/extraction and hashes are in LIT2_FETCH.json. The complete assumptions, Theorem2.2 and its proof through section6 were read, including the boundary term in Lemma5.2 and the use of ground-state positivity. Theorem search first returned unrelated transmission/plasmon/piezoelectric statements, none used. The primary web search then located this Dirichlet paper.

The paper's setting is a smooth connected cavity inside a smooth contractible enclosing body, joined to the exterior by a straight tube with cross-section epsilon D1. The axis meets both boundaries transversally. For the resonance rho(epsilon) tending to the lowest Dirichlet cavity eigenvalue, and alpha0 the square root of the first transverse Dirichlet eigenvalue, Theorem2.2 gives, for each delta>0 and sufficiently small epsilon, |Im rho(epsilon)| >= C_delta^{-1} exp[-2 alpha0(1+delta)L/epsilon]. Together with its quoted upper bound this fixes the exponential width. Here rho is a complex-scaled outgoing spectral pole and the resonant state is normalized; it is not the fixed real-k, coefficient-one forced plane field.

The full proof propagates smallness toward the mouth, uses a neck Carleman identity, and compares with a positive closed-cavity eigenfunction. Several earlier results remain cited dependencies in that paper; those parents were not obtained in this phase, so no carrying import is made. More directly, neither a pole-width estimate nor a normalized resonant state identifies the specified plane's residue or provides a second whole zero wall. The actual proof R.md instead obtains a field estimate using the full Sigma trace and the actual fixed load.

## Exact geometry/sign diagnostic for a direct straight-neck transfer

Use d=e_z only as coordinates and write r=|x|, mu=z/r, g(r)=(r-R)(L-r). The actual fluid passage inside the annulus is F=g(r)(1-mu)<epsilon^2. Its outward normal toward the solid on the passage wall is n=grad F/|grad F|.

On the actual wall F=epsilon^2,
 F_z=(1-mu)[mu g'(r)-g(r)(1+mu)/r],
and hence the sign of F_z is the sign of
 Q_epsilon(r)=r g'(r)-2g(r)+epsilon^2[1-r g'(r)/g(r)].
Since
 r g'(r)-2g(r)=2RL-(R+L)r,
the fluid normal has n_z>0 on each fixed compact radial interval inside (R,2RL/(R+L)), for all sufficiently small epsilon, and n_z<0 on fixed compact intervals inside (2RL/(R+L),L). These are actual wall points: for small epsilon, mu=1-epsilon^2/g(r) lies in(-1,1), with positive transverse radius r sqrt(1-mu^2). The full gradient is nonzero by P section2. The conclusion uses no planar replacement or assumed spherical operator.

In the paper's integration-by-parts identity, the linear/convex longitudinal weight leaves the boundary term
 -2 integral_(boundary fluid) n_z phi'(z) |partial_n w|^2.
For its straight neck n_z=0 there, and at the selected outer mouth it has the favorable sign. In our actual converging inner passage n_z>0, so a positive longitudinal derivative gives a negative boundary contribution. Dropping it is invalid. This does not refute a suitable estimate: a new weight, a justified coordinate change with its full metric, or an actual trace bound could control it. None has been supplied here, and the actual normal density cannot be replaced by an arbitrary load or discarded.

This identifies the first failed direct literature transfer on the real geometry, in addition to the already separate complex-frequency/forced-field distinction. No theorem about actual amplitude failure follows from this sign calculation.

## Physical conclusion of the executed test

The proposed ground-resonance repair is addressed directly in submitted R.md: if no complete cavity eigenfield has the additional whole Sigma zero trace, the actual wall residual controls the actual field and J->0 forces M->0. In particular the lowest cavity eigenmode cannot preserve the shell mass in this vanishing-residual design. For excited modes with a full additional zero wall, actual forced amplitude, aperture coupling and exact positive-aperture boundary realization remain undetermined. A nonzero member of that bounded-cavity kernel is necessary in the specified limit, not a counterpair.
