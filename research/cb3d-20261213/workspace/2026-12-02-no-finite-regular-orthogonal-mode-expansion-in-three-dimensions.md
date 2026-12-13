# The physical field has no finite regular orthogonal Helmholtz expansion

## Statement

Fix any of the original three-dimensional CB bodies, \(k>0,d\in S^2\), and let \(U=e^{ikd\cdot x}+s\) be the true total at that single experiment. On any nonempty open patch of its connected fluid, \(U\) belongs to no finite spectral subspace for any operator
\[
 T=m\mathcal L+2\mathcal K_w+\sum_{ij}C_{ij}\partial_i\partial_j,\qquad
 \mathcal L=\sum_{j=1}^3\Omega_j^2,\quad
 \mathcal K_w=(w\cdot x)\Delta-(x\cdot\nabla)(w\cdot\nabla)-w\cdot\nabla, \tag{1}
\]
unless \(m=0,w=0\) and \(C\) is scalar. Here \(\Omega_j=(x\times\nabla)_j\), \(w\in\mathbb R^3\), \(m\in\mathbb R\), \(C\) is any constant real symmetric matrix. Explicitly, \(q(T)U\) cannot vanish on that patch for any nonzero complex polynomial \(q\) in all other cases. In the scalar case \(T\) is a constant multiple of the Laplacian. The assertion is valid in any translated and rotated Cartesian frame.

Hence the true total field agrees on no open patch with a finite sum of separated modes of **any one of the eleven classical real regular orthogonal Euclidean Helmholtz coordinate systems**, in any placement or orientation and with arbitrary complex separation constants. No rotational symmetry of the body or of the incident plane is assumed. A separated mode here has the classical separated ODEs, equivalently the two joint eigenvalue equations. The assertion also rules out finite sums of their fixed finite-order generalized eigenvectors. For the special axial meridian equation there is a stronger conclusion for arbitrary finite product decompositions, proved in the [meridian classification](2026-12-02-no-separable-meridian-double-wall-or-finite-physical-mode-expansion.md).

## Proof

The operator in (1) is intrinsic to Euclidean quadratic separation. For example if \(L=A+w\otimes x+x\otimes w+mx\otimes x\) is a Euclidean concircular tensor, then \(\operatorname{div}[(\operatorname{tr}L)I-L]\nabla\) is exactly (1) with \(C=(\operatorname{tr}A)I-A\). This identity follows by differentiating the coefficients and is unnecessary for the following direct argument.

Each operator in (1) commutes with \(\Delta\). In coordinates with \(w=|w|e_3\),
\[
 \mathcal K_w=\frac{|w|}{2}
   \{\Omega_y\partial_x+\partial_x\Omega_y-\Omega_x\partial_y-\partial_y\Omega_x\}.
\]
Translations and rotations preserve outgoing exterior solutions, with angular far-field actions \(ik\omega_j\) and \(\Omega_j^{S^2}\). This follows directly by differentiation of the compact-surface representation outside an enclosing ball. The identity \(q(T)U=0\) on an open patch would continue through the connected exterior. There \(q(T)s=O(1/r)\), while \(q(T)e^{ikd\cdot x}\) is a polynomial in \(x\) times the incident plane. A polynomial decaying at infinity is zero. Both \(q(T)e^{ikd\cdot x}=0\) and \(q(T)s=0\) therefore hold separately. The true scattered amplitude \(F\) is nonzero by exterior Rellich and the nonzero Dirichlet trace of the incident plane.

If \(m\ne0\), let \(N=\deg q\) and \(c_N\ne0\) its leading coefficient. The top-degree homogeneous term of the incoming polynomial is
\[
           c_N[-m k^2 |x\times d|^2]^N .
\]
Indeed conjugation of \(T\) by the incident plane increases the degree of a polynomial by at most two. Its degree-two gain is entirely multiplication by \(-mk^2|x\times d|^2\); when a rotation differentiates the input polynomial rather than the plane that gain is at most one. The mixed operator increases degree by at most one, and the constant quadratic part cannot increase it. Iteration gives the displayed expression, nonzero, contradicting the incoming identity.

If \(m=w=0\) and \(C\) is nonscalar, the outgoing identity gives \(q(-k^2\omega^TC\omega)F(\omega)=0\). The real quadratic on the sphere is constant precisely for scalar \(C\). It takes a nontrivial interval of values on each open patch by analyticity, and \(F\ne0\) on some open patch. This is impossible.

Suppose \(m=0,\ w\ne0\), and rotate \(w\) as above. In \((\mu,\phi)=(\omega_z,\arg(\omega_x+i\omega_y))\) the outgoing angular operator is
\[
             T_\infty=2ik|w|[\,\mu-(1-\mu^2)\partial_\mu\,]
                                -k^2\omega^TC\omega.                         \tag{2}
\]
The term \(\mu\) comes from differentiating the angular multipliers in the symmetrized products. In particular (2) holds for nonaxial \(F\). Set \(h=\operatorname{artanh}\mu\). Under the unitary \(F(\mu,\phi)\mapsto \operatorname{sech}h\,F(\tanh h,\phi)\), from \(L^2(d\mu\,d\phi)\) to \(L^2(dh\,d\phi)\), (2) becomes
\[
          -i b\partial_h+V(h,\phi),\qquad b=2k|w|>0,\quad
          V=-k^2\omega(\tanh h,\phi)^T C\omega(\tanh h,\phi)\in\mathbb R .
\]
This is unitarily equivalent to \(-ib\partial_h\): multiplication by \(e^{i\theta}\), \(\theta(h,\phi)=-b^{-1}\int_0^h V(\tau,\phi)\,d\tau\), intertwines the free operator on the input with the displayed operator on the output. The conjugations are smooth on the open cylinder, where the distributional differential identities hold; the transformed amplitude is square integrable on the entire cylinder. Fourier transform in \(h\) of the transformed outgoing polynomial identity now gives \(q(b\xi)\widehat v(\xi,\phi)=0\). The finitely many real roots have zero measure. Hence \(F=0\), a contradiction. This proves (1) without invoking a separation classification. Reality of \(C\) is used in the unitary gauge.

For the stated application use the joint differential operators from Table 1 and §2 of [Boyer, Kalnins and Miller, *Symmetry and separation of variables for the Helmholtz and Laplace equations*](https://doi.org/10.1017/S0027763000017165). The table provides at least one operator of the nontrivial types above for every classical web, up to a nonzero real factor or scalar Laplacian:

| Coordinate systems | One separating operator of type (1) |
|---|---|
| Cartesian, circular cylindrical, parabolic cylindrical, elliptic cylindrical | \(\partial_z^2\) |
| Spherical and conical | \(\mathcal L\) |
| Prolate spheroidal, oblate spheroidal and triaxial ellipsoidal | \(\mathcal L\) plus a constant real quadratic in translations |
| Rotational parabolic and paraboloidal | A nonzero multiple of \(\mathcal K_{e_3}\) plus a constant real quadratic in translations |

Each mode is an eigenfunction of the indicated fixed operator on the local coordinate patch. The product of the corresponding linear factors over a finite sum annihilates that sum, with powers inserted for generalized eigenvectors. This contradicts (1). The use of the classification is confined to this application. Its conclusion concerns regular separated modes of a single web. Nonregular cyclidic fields and the physical failure of a local two-wall construction from them are treated by the [normal-intensity theorem](2026-12-02-infinite-normal-intensity-rank-on-every-analytic-enclosing-wall.md).

**Checks.** A spherical standing wave \(j_0(kr)\) is an \(\mathcal L\)-eigenfunction with complete spherical zero walls, but it has a distributed incoming component. A pure plane is an eigenstate of every translation derivative and has no sound-soft wall. Nontrivial finite azimuthal content about a true rotation axis is allowed, since \(\Omega_z^2\) alone is not an operator of form (1) modulo the Helmholtz equation. No polynomial obstruction in this note is asserted for arbitrary shell eigenfunctions or for an arbitrary nonseparated compact common zero wall.
