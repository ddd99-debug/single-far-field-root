# Lead001 — actual source/time-reversal and interior phase tests

AUTHOR_RESEARCH, preparatory tests on the same static original-p object; not a carrying new rigidity theorem or construction. No C119 endpoint-F is used.

## Full actual time reversal, with its correlated incident

Normalize k=1,d=e3. Suppose a physical matching pair exists and let U=p+w on G_A, with actual outgoing far field f. On any enclosing sphere use a REAL orthonormal spherical harmonic basis Y_lm and the FULL expansion w=sum a_lm h_l^(1)(r)Y_lm. Define the entire Herglotz wave
H_w(x)=-(i/(2pi)) integral_S2 conjugate(f(-theta)) exp(i x.theta)dtheta.
Its density is smooth (in particular L2), determined by the actual scattered field, not a free load. Plane-wave expansion and f_lm=(-i)^(l+1)a_lm give H_w=sum 2 conjugate(a_lm)j_l(r)Y_lm. The Herglotz integral provides full convergence on every bounded set; no highest multipole is chosen.

Then w^T=conjugate(w)-H_w is outgoing outside the enclosing sphere, with coefficients -conjugate(a_lm)h_l^(1). By the defining expression it is Helmholtz throughout G_A, not merely outside that sphere. Thus
conjugate(U) = [p_-+H_w]+w^T
on the complete actual exterior, and it vanishes on both real walls. This is an exact correlated companion incident p_-+H_w, not the opposite plane by itself. By own-exterior uniqueness the same statement holds for each material.

The transformation is an involution: w^TT=w and H_(w^T)=-conjugate(H_w), so a second application returns p. It does not generate an unlimited independent family of matched pure planes. In the static trace map M_A,B, M p=0 implies M(p_-+H_w)=0; it does NOT imply M p_-=0 unless the full actual H_w response is separately controlled. A finite-dimensional real shell eigenspace can contain the real and imaginary parts without an automatic infinite-rank contradiction. All source density and full angular coefficients remain correlated to w.

This test isolates a false tempting rigidity inference; it does not rule out a pair. Standard spherical/Herglotz identities are being derived here, not promoted as new source reachability. No external literature premise is imported.

## Phase-current candidate screen: precise extra hypotheses

For a hypothetical static pair suppose additionally that U has NO zeros in the open shell Omega=B\cl A and that its normal derivatives on BOTH full boundaries are nowhere zero. These are extra restrictions on the ACTUAL full field, not assertions about every physical pair.

The positive radial shell is diffeomorphic to S2 times an interval, hence simply connected. U/|U| has a global real phase phi in the shell. By the nonzero boundary normal and Taylor's formula U=r_normal q+O(r_normal^2), this phase extends locally with bounded first derivatives to both boundaries; the global lift differs only by constant multiples of2pi on overlaps. It is bounded on the closure. Put J=Im(conjugate(U)grad U)=|U|^2 grad phi. Helmholtz with real k gives div J=0. Integrate div(phi J) on a shell cut off a distance rho from its two boundaries. Boundary terms are O(rho^2); taking rho to0 yields
integral_Omega |U|^2 |grad phi|^2=0.
Thus U has constant phase throughout Omega. The corresponding real linear combination of Re U,Im U vanishes on the open shell, hence by real Helmholtz unique continuation throughout connected G_A. This contradicts U=p+w: along the ray d, w=O(1/r) whereas Im(e^(-i chi)p) takes absolute value1 along an unbounded sequence.

Consequently any static pair must have an interior complex zero or a boundary normal zero, unless some stated regularity/phase hypothesis fails. This is a standard phase-energy screen, not a complete original-p exclusion. Interior vortex curves or critical boundary points are allowed by the task; the argument cannot delete them. It is not a new terminal theorem and does not justify a review ritual.

Construction implication to test: a globally zero-free phase ansatz between the walls is too restrictive. A usable construction must handle actual phase singularities or critical normals while solving all complex wall traces. First gap: no quantitative full matching mechanism for that admissible phase structure has been produced.
