# Hostile countermechanism

## Audit verdict

The mandated attacks do not produce an exact obstruction.  The earliest
candidate failure points were tested in proof order so that a later
argument could not conceal an earlier defect.

## Attack 1: the seed has more than two modes

For \(j\ge2\), min--max comparison gives
\(\mu_{\ell,j}\ge\mu_{0,2}>\mu_{n,1}\).  For the first radial band, the
strictly ordered potentials \(\ell^2r^{-2}\) make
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

Their coordinate determinant is \(\pi^3C_+^3/2\).  The Hopf lemma makes
\(C_+>0\), so no vanishing meridional coefficient can destroy
surjectivity.  This attack fails.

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
wall.  The isotopy extension theorem carries the base solid outer torus to
the perturbed one, so its physical exterior remains connected.  This
attack fails.

## Attack 11: the trace-space projector is discontinuous

The rank-two Riesz frame is analytic in the common \(H^2\) domain.  Its
two pulled outer normal traces are analytic in \(H^{1/2}\) and remain
linearly independent by same-wall Cauchy uniqueness.  The exact Gram
formula
\(\Pi_t={\cal Q}_t({\cal Q}_t^*{\cal Q}_t)^{-1}{\cal Q}_t^*\)
then gives operator-norm continuity.  No choice of eigenvalue branches is
used.  This attack fails.

## Attack 12: the physical Neumann trace has no proved shape continuity

The proof does not import the unsupported historical sentence.  It places
the coefficient-one exterior problem in a fixed ball with the exact
outgoing Dirichlet-to-Neumann condition, pulls it to a fixed \(H^2\)
space, proves invertibility from Fredholm theory and Rellich uniqueness,
and applies analytic inversion.  The transformed normal trace is then
analytic in \(H^{1/2}\).  This attack fails.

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
