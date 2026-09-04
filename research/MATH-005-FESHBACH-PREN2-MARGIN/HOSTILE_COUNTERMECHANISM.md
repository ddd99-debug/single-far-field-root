# Hostile countermechanism

## Audit verdict

The mandated attacks do not produce an exact obstruction.  The earliest
candidate failure points were tested in proof order so that a later
argument could not conceal an earlier defect.

The owner fixed-head blockers were replayed in dependency order:

1. The meridian sector now has an explicit weighted Hilbert space, closed
   \(H_0^1\) form, self-adjoint representation, exact
   \(H^2\cap H_0^1\) operator domain, and compact resolvent.
2. The fixed-annulus inequalities (B.3b)--(B.3c), not a norm-resolvent
   slogan, give the quantitative first gap.
3. The collar map, Jacobian-unitary conjugation, common domain, and uniform
   \({\cal B}(L^2,H^2)\) Neumann-series resolvent are written in
   (H.1a)--(H.1g).
4. The full inverse-transpose/surface-cofactor trace (C.1c), same-wall
   independence proof, and Gram formula close the projector arrow.
5. The all-mode sphere DtN calculation, coercive-shift Fredholm proof,
   Rellich kernel proof, Cauchy lift, gluing regularity, strong isomorphism,
   and exterior collar close the physical-trace arrow.
6. PRIOR_ART_DELTA.md gives the exact five-field card for every
   load-bearing external theorem used in the new proof and for the imported
   `UCP-SELF-001` component reused in the repairs. Frozen owner-accepted
   predecessor identities remain explicitly outside that new-theorem gate.

No item in this replay changes the previously accepted Hadamard matrix,
control determinant, free tangent, entrywise IFT algebra, rank-two contour
logic, or stabilizer calculation.

## Attack 1: the seed has more than two modes

On the fixed annulus, min--max gives
\[
 \frac{R-b\varepsilon}{R+b\varepsilon}\lambda_j(A)
 \le\varepsilon^2\mu_{0,j}\le
 \frac{R+b\varepsilon}{R-b\varepsilon}\lambda_j(A),
\]
and the resulting explicit lower bound on
\(\mu_{0,2}-\mu_{0,1}\) proves (B.3) for small \(\varepsilon\).
Thus, for \(j\ge2\),
\(\mu_{\ell,j}\ge\mu_{0,2}>\mu_{n,1}\). For the first radial band, testing
the higher-sector ground state in the lower-sector quotient makes
\(\mu_{\ell,1}\) strictly increasing in \(|\ell|\).  Hence only
\(\ell=\pm n\) occurs at the selected value.  Scaling preserves
multiplicity.  This attack fails.

## Attack 2: the Hadamard sign or frame gauge corrupts the controls

On the moving outer wall, the shell outward normal and outer-obstacle
normal agree, so the Dirichlet formula has the sign in (H.7).  A change of
orthonormal cluster frame conjugates the matrix.  At the scalar base,
derivatives of the gauge cancel because the differentiated Gram identity
is zero.  Thus neither orientation nor analytic gauge changes the rank of
the control map.  This attack fails.

## Attack 3: the three controls miss a matrix entry

The exact images are

\[
 -\pi C_+I,\qquad
 -\frac{\pi C_+}{2}
 \begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 -\frac{\pi C_+}{2}
 \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

Their coordinate determinant is \(\pi^3C_+^3/2\).  The zero-extension
argument and accepted `UCP-SELF-001` component make \(C_+>0\): otherwise
both Cauchy traces would vanish on the outer torus and the normalized shell
eigenfunction would be zero. Thus no vanishing meridional coefficient can
destroy surjectivity. This attack fails.

## Attack 4: the nominal free mode perturbs the doublet

All three products of outer eigenfunction traces have angular support in
\(\{0,\pm2n\}\).  The proposed \(h_*\) has support in
\(\{\pm1,\pm(2n+1)\}\).  These sets are disjoint for every integer
\(n\ge1\); exact Fourier orthogonality makes every entry of
\(DM(0)[h_*]\) zero.  This attack fails, including at the edge case
\(n=1\).

## Attack 5: there is no genuine free parameter after imposing three equations

The map has four real variables \((t,a_0,a_c,a_s)\) and three equations.
The derivative in the three \(a\)-variables is an isomorphism, so the
analytic implicit-function theorem solves \(a=a(t)\) on an open interval.
Moreover \(a'(0)=0\), while
\(\partial_tH(0,a(0))=h_*\ne0\).  The resulting curve is therefore
nonconstant and has a genuine free tangent.  This attack fails.

## Attack 6: the implicit equation preserves only a cluster

The equation imposed is the full entrywise identity \(M=k^2I_2\) for the
exact restriction of the operator, not equality of two first derivatives
or vanishing of a discriminant.  It supplies two exact eigenvectors at
\(k^2\).  This attack fails.

## Attack 7: a third eigenvalue reaches \(k^2\)

The fixed contour has Riesz rank two throughout the reduced parameter
neighborhood.  Any eigenvector at \(k^2\) lies inside that contour.  A
third eigenvector would contradict the rank, and self-adjointness rules out
a hidden Jordan chain.  This attack fails.

## Attack 8: nonlinear controls restore a protecting symmetry

Every rigid motion preserving the fixed inner torus acts as
\((\alpha,\theta)\mapsto(\sigma\alpha,\eta\theta+\beta)\).  The exact
frequency-one coefficient of the full nonlinear height forces
\(\beta=0\) and \(\sigma=1\).  The exact \(2n+1\) coefficient then forces
\(\eta=1\).  Controls at frequencies zero and \(2n\) cannot enter either
comparison, regardless of their nonlinear size.  Thus the claim does not
rest merely on \(a(t)=O(t^2)\).  This attack fails.

## Attack 9: a rigid symmetry was omitted

Centroid invariance removes translations.  The unequal axial and
equatorial eigenvalues of the inner torus second-moment tensor force its
axis to be preserved.  The remaining orthogonal maps are precisely the
two sign choices and planar \(O(2)\) maps already encoded by
\((\sigma,\eta,\beta)\).  Screw motions and tilted axes are therefore not
missing cases.  This attack fails.

## Attack 10: the graph loses strict nesting or exterior connectedness

The seed walls have positive separation and the outer wall has a positive
tubular radius.  The analytic height tends to zero in every \(C^m\) norm.
After shrinking the interval it remains an embedded normal graph, stays
inside the tubular neighborhood, and remains disjoint from the fixed inner
wall. The ambient collar diffeomorphism (H.1a) itself carries the base
solid outer torus to the perturbed one and is the identity away from its
collar, so its physical exterior remains connected. This
attack fails.

## Attack 11: the trace-space projector is discontinuous

The uniform contour factorization (H.1g) makes the rank-two Riesz frame
analytic in the common \(H^2\) domain. Formula (C.1c) includes the
normalized inverse-transpose normal, derivative of the Jacobian-unitary
factor, and surface cofactor. Its two pulled outer normal traces are
therefore analytic in \(H^{1/2}\) and remain linearly independent by the
zero-extension same-wall argument. The exact Gram
formula
\(\Pi_t={\cal Q}_t({\cal Q}_t^*{\cal Q}_t)^{-1}{\cal Q}_t^*\)
then gives operator-norm continuity.  No choice of eigenvalue branches is
used.  This attack fails.

## Attack 12: the physical Neumann trace has no proved shape continuity

The proof does not import the unsupported historical sentence. For every
\(k>0\), its spherical-Hankel identities prove the exact outgoing DtN
denominators, signs, and order-one bounds mode by mode, including the low
modes. On \(V\), the shifted form is coercive; compactness makes the
unshifted map Fredholm of index zero; outgoing gluing, the exact imaginary
flux identity, and Rellich give a zero kernel. The full \(H^2\) Cauchy lift
and two-sided gluing then prove the strong map
\[
 {\mathscr L}_0:X\longrightarrow L^2(G_0)\times H^{1/2}(S_R)
\]
is onto as well as one-to-one. The exterior collar is written explicitly,
is fixed near \(S_R\), and gives an operator-norm analytic family on the
same \(X\). Its displayed Neumann series and physical-normal formula
(C.9a) make the coefficient-one trace analytic in \(H^{1/2}\). This
attack fails.

## Attack 13: the positive seed margin belongs to the wrong field

The seed trace is explicitly
\(\partial_{\nu_+}U_{D_+^0,d}\): it is the physical field for the outer
obstacle.  Axial covariance puts this trace in angular weight zero, while
the eigentrace plane has weights \(\pm n\).  Its norm is nonzero by
same-wall Cauchy uniqueness and radiation.  Hence the positive base margin
and its transported margin both concern the corrected physical datum.
This attack fails.

## Attack 14: collision is used before membership

The construction first proves exact PRE-N2 by (I.12), next proves the
strict distance (C.13), and only then invokes the imported corrected
membership/collision equivalence.  No collision hypothesis appears in the
spectral, symmetry, or continuity construction.  This attack fails.

## Surviving conclusion

No authorized hostile countermechanism refutes the construction.  The
surviving outcome is the scoped local noncollision family, not global
OPEN-18.2 nonexistence and not terminal uniqueness.
