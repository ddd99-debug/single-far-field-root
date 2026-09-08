Run_id: 20260908T154926Z_41159d0d016d. Statement: Let \(S^2\) be the unit sphere with area measure, and let \(\Pi_l\) be the
orthogonal projector onto spherical harmonics of degree \(l\). Let \(T\) be
the real spherical multiplier
\[
 T=\sum_{l\geq0}a_l\Pi_l,\qquad a_l\in\mathbb R,
 \tag{1.1}
\]
where, for some \(0<\rho<1\), the multipliers are nonzero for all sufficiently
large \(l\) and
\[
 \frac{a_{l-1}}{a_l}\longrightarrow\rho^{-1},
 \qquad
 \frac{a_{l+1}}{a_l}\longrightarrow\rho.
 \tag{1.2}
\]
The finitely many initial multipliers may vanish. These assumptions imply
exponential decay of \(|a_l|\), so \(T\) has a real smooth zonal kernel
\[
 K(\theta\cdot q)
 =\sum_{l\geq0}a_l\,\frac{2l+1}{4\pi}P_l(\theta\cdot q).
 \tag{1.3}
\]
The series and every fixed number of derivatives converge uniformly.

Fix linearly independent vectors \(a,b\in\mathbb R^3\), and put
\[
 u(\theta)=a\cdot\theta,\quad v(\theta)=b\cdot\theta,\quad
 Y=u+iv,\quad
 q_\pm=\pm\frac{a\times b}{|a\times b|}.
 \tag{1.4}
\]
Thus the zero set of \(Y\) on the sphere is exactly \(\{q_+,q_-\}\).
For a complex distribution \(\mu=\mu_R+i\mu_I\), with real distributions
\(\mu_R,\mu_I\), define
\[
 \mathcal R_T\mu
 =\operatorname{Im}(\overline Y\,T\mu)
 =u\,T\mu_I-v\,T\mu_R.
 \tag{1.5}
\]
All point-supported distributions below are finite sums of finite jets.
This includes every distribution supported on a finite set.

For a tangent vector \(w\in T_qS^2\), use the source-position derivative
convention
\[
 \langle D_w\delta_q,\phi\rangle=w\cdot\nabla_{S^2}\phi(q).
 \tag{1.6}
\]
In ordinary distribution-derivative notation this has the opposite sign
from a coordinate derivative of \(\delta_q\). Set
\[
 \eta_q=D_a\delta_q+iD_b\delta_q
 \quad(q=q_+\text{ or }q_-).
 \tag{1.7}
\]
The vectors \(a,b\) are tangent at these two points. The spherical Laplacian
has eigenvalues \(-l(l+1)\), and its action on distributions is defined by
duality with the same differential operator on test functions.

**Theorem 1 (complete finite-jet classification).**
For a complex distribution \(\mu\) supported on a finite subset of \(S^2\),
the following statements are equivalent:

1. There is a complex \(z\in C^\infty(S^2)\) such that
   \(\mathcal R_T(\mu-z)=0\).
2. \(\mathcal R_T\mu=0\).
3. There are real polynomials \(p_+,p_-\) such that
   \[
   \mu=p_+(\Delta_{S^2})\eta_{q_+}
       +p_-(\Delta_{S^2})\eta_{q_-}.
   \tag{1.8}
   \]

In particular, if the support of \(\mu\) avoids \(\{q_+,q_-\}\), the existence
of such a smooth \(z\) forces \(\mu=0\). No separation from antipodal points
is assumed, and the orders of the finite jets are arbitrary.

This is a stronger off-zero result than the atomic obstruction, but an
extension excluding all nonzero finite jets is false. Formula (1.7) is an
explicit nonzero dipole exception.

Also check the application to the specified reduced spherical transfer and matched-load centers in section 7. No actual aperture-moment limit is asserted by this statement.. Proof:
# Exact finite-jet kernel of a spherical phase-transfer operator

Contract: A_INDEPENDENT_RELAY_V1_20260908. Bounded independent A-only author
candidate, 2026-09-08. No native verifier is called by this packet. No original
sound-soft uniqueness or counterexample claim is made.

## 1. Statement and conventions

Let \(S^2\) be the unit sphere with area measure, and let \(\Pi_l\) be the
orthogonal projector onto spherical harmonics of degree \(l\). Let \(T\) be
the real spherical multiplier
\[
 T=\sum_{l\geq0}a_l\Pi_l,\qquad a_l\in\mathbb R,
 \tag{1.1}
\]
where, for some \(0<\rho<1\), the multipliers are nonzero for all sufficiently
large \(l\) and
\[
 \frac{a_{l-1}}{a_l}\longrightarrow\rho^{-1},
 \qquad
 \frac{a_{l+1}}{a_l}\longrightarrow\rho.
 \tag{1.2}
\]
The finitely many initial multipliers may vanish. These assumptions imply
exponential decay of \(|a_l|\), so \(T\) has a real smooth zonal kernel
\[
 K(\theta\cdot q)
 =\sum_{l\geq0}a_l\,\frac{2l+1}{4\pi}P_l(\theta\cdot q).
 \tag{1.3}
\]
The series and every fixed number of derivatives converge uniformly.

Fix linearly independent vectors \(a,b\in\mathbb R^3\), and put
\[
 u(\theta)=a\cdot\theta,\quad v(\theta)=b\cdot\theta,\quad
 Y=u+iv,\quad
 q_\pm=\pm\frac{a\times b}{|a\times b|}.
 \tag{1.4}
\]
Thus the zero set of \(Y\) on the sphere is exactly \(\{q_+,q_-\}\).
For a complex distribution \(\mu=\mu_R+i\mu_I\), with real distributions
\(\mu_R,\mu_I\), define
\[
 \mathcal R_T\mu
 =\operatorname{Im}(\overline Y\,T\mu)
 =u\,T\mu_I-v\,T\mu_R.
 \tag{1.5}
\]
All point-supported distributions below are finite sums of finite jets.
This includes every distribution supported on a finite set.

For a tangent vector \(w\in T_qS^2\), use the source-position derivative
convention
\[
 \langle D_w\delta_q,\phi\rangle=w\cdot\nabla_{S^2}\phi(q).
 \tag{1.6}
\]
In ordinary distribution-derivative notation this has the opposite sign
from a coordinate derivative of \(\delta_q\). Set
\[
 \eta_q=D_a\delta_q+iD_b\delta_q
 \quad(q=q_+\text{ or }q_-).
 \tag{1.7}
\]
The vectors \(a,b\) are tangent at these two points. The spherical Laplacian
has eigenvalues \(-l(l+1)\), and its action on distributions is defined by
duality with the same differential operator on test functions.

**Theorem 1 (complete finite-jet classification).**
For a complex distribution \(\mu\) supported on a finite subset of \(S^2\),
the following statements are equivalent:

1. There is a complex \(z\in C^\infty(S^2)\) such that
   \(\mathcal R_T(\mu-z)=0\).
2. \(\mathcal R_T\mu=0\).
3. There are real polynomials \(p_+,p_-\) such that
   \[
   \mu=p_+(\Delta_{S^2})\eta_{q_+}
       +p_-(\Delta_{S^2})\eta_{q_-}.
   \tag{1.8}
   \]

In particular, if the support of \(\mu\) avoids \(\{q_+,q_-\}\), the existence
of such a smooth \(z\) forces \(\mu=0\). No separation from antipodal points
is assumed, and the orders of the finite jets are arbitrary.

This is a stronger off-zero result than the atomic obstruction, but an
extension excluding all nonzero finite jets is false. Formula (1.7) is an
explicit nonzero dipole exception.

## 2. Exact harmonic reduction for distributions

Define two real point-supported distributions
\[
 F=u\mu_I-v\mu_R,\qquad
 W=-\operatorname{div}_{S^2}
       \big(\nabla u\,\mu_I-\nabla v\,\mu_R\big).
 \tag{2.1}
\]
The sign of \(W\) means explicitly that
\[
 \langle W,\psi\rangle
 =\langle\mu_I,\nabla u\cdot\nabla\psi\rangle
  -\langle\mu_R,\nabla v\cdot\nabla\psi\rangle.
 \tag{2.2}
\]
For \(l\geq1\), set
\[
 A_l=\frac{l a_{l-1}+(l+1)a_{l+1}}{2l+1},
 \qquad B_l=\frac{a_{l-1}-a_{l+1}}{2l+1}.
 \tag{2.3}
\]
Then
\[
 \Pi_l\mathcal R_T\mu=A_l\Pi_lF+B_l\Pi_lW.
 \tag{2.4}
\]

To verify (2.4), let \(\psi_l\) be a real degree-\(l\) harmonic, represented
by a homogeneous harmonic polynomial \(H_l\). Multiplication by \(u\) has
only degrees \(l-1\) and \(l+1\). Its two projections are
\[
 \Pi_{l-1}(u\psi_l)
 =\frac{\nabla u\cdot\nabla\psi_l+l u\psi_l}{2l+1},
 \quad
 \Pi_{l+1}(u\psi_l)
 =\frac{(l+1)u\psi_l-\nabla u\cdot\nabla\psi_l}{2l+1}.
 \tag{2.5}
\]
Indeed the first numerator is \(a\cdot\nabla_{\mathbb R^3}H_l\) on the
sphere; subtracting its multiple of \(|x|^2\) from
\((a\cdot x)H_l(x)\) gives the homogeneous harmonic part of degree \(l+1\).
Consequently
\[
 T(u\psi_l)=A_l u\psi_l+B_l\nabla u\cdot\nabla\psi_l.
 \tag{2.6}
\]
The same formula holds for \(v\). Pairing with the distributions and using
the real self-adjoint kernel of \(T\) proves (2.4). At degree zero,
\[
 \Pi_0\mathcal R_T\mu=a_1\Pi_0F,\qquad \Pi_0W=0.
 \tag{2.7}
\]
Thus \(F=W=0\) implies \(\mathcal R_T\mu=0\) at every degree, including any
degrees for which a multiplier vanishes.

The asymptotic constants needed below are
\[
 \frac{A_l}{a_l}\longrightarrow c=\frac{\rho^{-1}+\rho}{2}>0,
 \qquad
 \frac{l B_l}{a_l}\longrightarrow d=\frac{\rho^{-1}-\rho}{2}>0.
 \tag{2.8}
\]

For every smooth complex \(z\), the normalized blocks of
\(\mathcal R_Tz\) decrease faster than every inverse power:
\[
 \left\|\frac{\Pi_l\mathcal R_Tz}{a_l}\right\|_{L^2}
 =O_N(l^{-N})\quad\text{for every }N.
 \tag{2.9}
\]
To see this without treating \(T^{-1}\) as an operator on arbitrary smooth
functions, observe that multiplication by \(u\) or \(v\) connects only
adjacent harmonic degrees. The left side is bounded by a fixed constant
times
\[
 \left|\frac{a_{l-1}}{a_l}\right|\|\Pi_{l-1}z\|_2
 +\left|\frac{a_{l+1}}{a_l}\right|\|\Pi_{l+1}z\|_2.
\]
The two ratios are bounded for large \(l\), and the harmonic coefficients
of a smooth function have the asserted rapid decay.

## 3. Separation lemma for two finite-jet distributions

**Lemma 2.**
Let \(F,W\) be real distributions supported on a finite subset of \(S^2\).
Suppose
\[
 \left\|
 \frac{A_l\Pi_lF+B_l\Pi_lW}{a_l}
 \right\|_2=O_N(l^{-N})\quad\text{for every }N.
 \tag{3.1}
\]
Then \(F=W=0\).

We give the local and off-diagonal estimates used in this lemma, so that
the possible cancellation of derivative principal symbols is resolved
explicitly.

### 3.1 Diagonal jet asymptotics

The degree-\(l\) reproducing kernel is
\[
 \mathcal K_l(x,y)=C_lP_l(x\cdot y),\qquad C_l=\frac{2l+1}{4\pi}.
 \tag{3.2}
\]
Use geodesic normal coordinates at a fixed point \(q\), identified with
\(\mathbb R^2\). For every finite Taylor order at \((x,y)=(0,0)\),
\[
 \frac{\mathcal K_l(\exp_q(x/l),\exp_q(y/l))}{C_l}
 \longrightarrow
 J_0(|x-y|)
 =\frac1{2\pi}\int_{S^1}e^{i\omega\cdot(x-y)}\,d\omega.
 \tag{3.3}
\]
Here the integral uses angular measure of total mass \(2\pi\).

For completeness, finite Taylor convergence follows directly from
\[
 P_l^{(r)}(1)=\frac{(l+r)!}{2^r r!(l-r)!},
 \qquad
 \exp_q(x/l)\cdot\exp_q(y/l)
 =1-\frac{|x-y|^2}{2l^2}+O(l^{-4})
 \tag{3.4}
\]
as a finite Taylor expansion in \(x,y\). For any chosen total Taylor
degree only finitely many \(r\) contribute. The limiting sum is
\(\sum_{r\geq0}(-1)^r|x-y|^{2r}/(4^r(r!)^2)\), which equals the integral
in (3.3) by expansion under that integral.

Represent a jet of exact order \(N\) at \(q\) by a sum of evaluation
derivatives in these coordinates, and let \(P_N(\xi)\) be its nonzero top
homogeneous polynomial. Differentiating (3.3) gives
\[
 \frac{\|\Pi_l J\|_2^2}{C_l l^{2N}}
 \longrightarrow
 \frac1{2\pi}\int_{S^1}|P_N(i\omega)|^2\,d\omega>0.
 \tag{3.5}
\]
Positivity holds because a nonzero homogeneous polynomial cannot vanish
on all of the real unit circle: homogeneity would make it vanish on all
of \(\mathbb R^2\). A mixed pairing of top jets of degrees \(N\) and \(N+1\),
normalized by \(C_l l^{2N+1}\), tends to zero. The integrand is a polynomial
of odd total degree in \(\omega\), so its integral is zero. This parity
fact is what prevents cancellation between the two principal symbols.

### 3.2 Off-diagonal jet estimates

If \(q\ne r\) and \(q\ne-r\), applying coordinate derivatives of total
order \(D\) in the two variables of the reproducing kernel gives
\[
 \partial^D\mathcal K_l(q,r)=O_D(l^{D+1/2}).
 \tag{3.6}
\]
One direct proof uses, for \(0<\vartheta<\pi\),
\[
 P_l(\cos\vartheta)
 =\frac1\pi\int_0^\pi
      (\cos\vartheta+i\sin\vartheta\cos\phi)^l\,d\phi.
 \tag{3.7}
\]
In a fixed neighborhood of the given two points,
\[
 |\cos\vartheta+i\sin\vartheta\cos\phi|^2
 =1-\sin^2\vartheta\sin^2\phi.
\]
After \(D\) derivatives, the absolute value of the integrand is bounded
by a constant times \(l^D\) times this base to a power at least \(l-D\).
The two endpoint Gaussian bounds give an integral \(O(l^{-1/2})\).
Multiplication by \(C_l=O(l)\) proves (3.6).

### 3.3 Proof first without antipodal pairs

Take the order of the zero distribution to be \(-\infty\). If \(F,W\)
are not both zero, put
\[
 n=\max(\operatorname{ord}F,\operatorname{ord}W-1)\geq-1.
 \tag{3.8}
\]
At each support point \(q\), let \(P_q\) denote the top polynomial of
degree \(n\) of \(F\), or zero if no such term exists; let \(Q_q\) denote
the top polynomial of degree \(n+1\) of \(W\), or zero if absent.
When \(n=-1\), all \(P_q\) are zero and the \(Q_q\) are constants.

Equations (2.8), (3.3), and the odd-degree cancellation imply that the
diagonal contribution to the squared norm in (3.1), divided by
\(C_l l^{2n}\), tends to
\[
 \sum_q\frac1{2\pi}\int_{S^1}
       \big(c^2|P_q(i\omega)|^2+d^2|Q_q(i\omega)|^2\big)\,d\omega.
 \tag{3.9}
\]
Every lower-order term contributes \(o(1)\) after this normalization.
For distinct nonantipodal support points, (3.6) shows that the
off-diagonal terms are \(O(l^{-1/2})\) after normalization. This includes
the \(W,W\) terms, since their two coefficients \(B_l/a_l\) contribute
\(O(l^{-2})\), and the mixed terms, whose one coefficient contributes
\(O(l^{-1})\).

At least one polynomial \(P_q\) or \(Q_q\) is nonzero by the definition
of \(n\), so (3.9) is strictly positive. This contradicts (3.1). Even
when \(n=-1\), the norm has positive leading squared size proportional
to \(C_l l^{-2}\), which is of order \(l^{-1}\), rather than rapid decay.

### 3.4 Antipodal pairs

Let \(\iota(\theta)=-\theta\), and use distribution pushforward
\(\langle\iota_*J,\phi\rangle=\langle J,\phi\circ\iota\rangle\).
The parity of degree-\(l\) harmonics gives the exact identity
\[
 \Pi_l(\iota_*J)=(-1)^l\Pi_lJ.
 \tag{3.10}
\]
Choose one representative from each antipodal class of the support.
Write \(F=F_q+F_{-q}\) in each such pair, allowing zero terms, and
move the latter distribution to \(q\) by \(\iota_*\). On even degrees,
its contribution is represented at \(q\) by
\(F_q+\iota_*F_{-q}\); on odd degrees it is represented by
\(F_q-\iota_*F_{-q}\). Do the same for \(W\).

The chosen representatives are pairwise nonantipodal. The preceding
proof works along either parity subsequence, since (2.8), (3.3), and
(3.6) hold on both. It therefore makes both the plus and minus
distributions vanish at each representative. Adding and subtracting
shows that the original \(F\) and \(W\) vanish. This proves Lemma 2.

## 4. Solving the exact distributional equations away from the poles

Suppose \(F=W=0\). Near a point where \(u\ne0\), division by the smooth
nonzero function \(u\) gives a real distribution
\(\lambda=\mu_R/u\). The equation \(F=0\) gives
\(\mu_I=v\lambda\), hence
\[
 \mu=Y\lambda.
 \tag{4.1}
\]
The same representation follows using \(v\) wherever \(v\ne0\).
Substituting into \(W\) yields
\[
 W=\operatorname{div}_{S^2}(X\lambda),\qquad
 X=u\nabla v-v\nabla u=(a\times b)\times\theta.
 \tag{4.2}
\]
The vector field \(X\) vanishes exactly at \(q_\pm\).

A nonzero finite jet \(\lambda\) supported at a point where \(X(q)\ne0\)
cannot satisfy \(\operatorname{div}(X\lambda)=0\). In any local chart,
if its top polynomial is \(P_N\), the top polynomial of that divergence
is, up to the distribution sign convention,
\[
 (X(q)\cdot\xi)P_N(\xi).
 \tag{4.3}
\]
This is a nonzero polynomial of degree \(N+1\), since the real polynomial
ring has no zero divisors. Lower-order terms cannot cancel it.
Because distinct support points can be tested in disjoint neighborhoods,
this excludes every part of \(\mu\) supported away from \(q_\pm\).

This argument is local. It does not assume that the original source
points, the screen, or any physical domain are rotationally invariant.

## 5. Exact solution at a polar point

Fix \(q=q_+\) or \(q_-\). Choose an orthonormal basis \(e_1,e_2\) of the
plane spanned by \(a,b\). In an orthographic chart around \(q\), set
\[
 x=e_1\cdot\theta,\qquad y=e_2\cdot\theta.
 \tag{5.1}
\]
The remaining coordinate is either \(+\sqrt{1-x^2-y^2}\) or its negative.
There is an invertible real matrix \(A\) such that
\[
 \binom u v=A\binom x y,\qquad
 \binom{\mu_R}{\mu_I}=A\binom{\nu_R}{\nu_I}.
 \tag{5.2}
\]
Substitution shows that \(F=W=0\) is equivalent to the same two equations
for \(x,y,\nu_R,\nu_I\), each multiplied by the nonzero number \(\det A\).

Represent the two real distributions at the chart origin as
\[
 \nu_R=P(D_x,D_y)\delta,\qquad
 \nu_I=Q(D_x,D_y)\delta,\qquad P,Q\in\mathbb R[\xi,\eta],
 \tag{5.3}
\]
where \(D_x,D_y\) mean positive evaluation derivatives, as in (1.6).
Multiplication of a jet by \(x\) or \(y\) corresponds to differentiation
of its polynomial with respect to \(\xi\) or \(\eta\). Thus
\[
 x\nu_I-y\nu_R=0
 \quad\Longleftrightarrow\quad
 Q_\xi-P_\eta=0.
 \tag{5.4}
\]
The spherical gradient formulas in this chart are
\[
 \nabla x\cdot\nabla\phi
 =(1-x^2)\phi_x-xy\phi_y,\qquad
 \nabla y\cdot\nabla\phi
 =-xy\phi_x+(1-y^2)\phi_y.
 \tag{5.5}
\]
Using (5.4), the terms with \(x^2,xy,y^2\) cancel as distributions:
\[
 \langle W/\det A,\phi\rangle
 =\langle\nu_I,\phi_x\rangle-\langle\nu_R,\phi_y\rangle.
 \tag{5.6}
\]
More explicitly, the removed terms equal the pairing of
\(-x\nu_I+y\nu_R\) with \(x\phi_x+y\phi_y\).
Therefore the second equation is precisely
\[
 \xi Q-\eta P=0.
 \tag{5.7}
\]
Since \(\xi,\eta\) are relatively prime, (5.7) gives
\[
 P=\xi H,\qquad Q=\eta H
 \tag{5.8}
\]
for a real polynomial \(H\). Equation (5.4) then reduces to
\[
 \eta H_\xi-\xi H_\eta=0.
 \tag{5.9}
\]
Its polynomial solutions are exactly \(H=h(\xi^2+\eta^2)\), with
\(h\in\mathbb R[t]\). For example, in the independent complex polynomial
coordinates \(\zeta=\xi+i\eta,\ \bar\zeta=\xi-i\eta\), the rotation
generator in (5.9) is diagonal on the monomials
\(\zeta^j\bar\zeta^k\), and its kernel consists of \(j=k\). Reality gives
real coefficients in \(h\).

Returning through (5.2), the complete kernel at this point consists of
real linear combinations of the jets
\[
 J_m=(D_a+iD_b)(D_x^2+D_y^2)^m\delta_q,\qquad m=0,1,2,\ldots.
 \tag{5.10}
\]
The directional operators in this formula are the constant coefficient
operators in the orthographic chart. In particular \(J_0=\eta_q\).

To express the answer intrinsically, the spherical Laplacian in this chart is
\[
 \Delta_{S^2}\phi
 =(\delta_{ij}-x_i x_j)\phi_{ij}-2x_i\phi_i,
 \qquad (x_1,x_2)=(x,y).
 \tag{5.11}
\]
For every homogeneous constant coefficient derivative polynomial of degree
\(N\), evaluating its action on \(x_i\phi_i\) at the origin multiplies its
action on \(\phi\) by \(N\); the summed expression \(x_i x_j\phi_{ij}\)
multiplies it by \(N(N-1)\). Applying this to (5.10), where \(N=2m+1\),
gives the exact distributional recurrence
\[
 \Delta_{S^2}J_m=J_{m+1}-(2m+1)(2m+2)J_m.
 \tag{5.12}
\]
Thus
\[
 J_m=
 \prod_{r=0}^{m-1}
   \big(\Delta_{S^2}+(2r+1)(2r+2)\big)\eta_q.
 \tag{5.13}
\]
The polynomials in this product are monic and have distinct degrees as
\(m\) varies. Their real span is the set of all real polynomials in
\(\Delta_{S^2}\). This proves exactly (1.8) as the solution set of \(F=W=0\).

## 6. Completion of Theorem 1 and explicit countertests

If \(\mathcal R_T(\mu-z)=0\) with smooth \(z\), (2.4) and (2.9) meet the
hypothesis of Lemma 2. Hence \(F=W=0\). Sections 4 and 5 prove (1.8).
Conversely, the calculation in Section 5 shows \(F=W=0\) for every
distribution in (1.8), and (2.4), (2.7) imply \(\mathcal R_T\mu=0\).
Taking \(z=0\) gives the remaining implication. Theorem 1 is proved.

The basic nonzero polar countertest also has a direct kernel calculation:
\[
 T\eta_q(\theta)
 =(a\cdot\theta+i b\cdot\theta)K'(\theta\cdot q)
 =Y(\theta)K'(\theta\cdot q).
 \tag{6.1}
\]
This sign is positive under convention (1.6). If the symbol
\(\nabla_q\delta_q\) is instead used for ordinary negative evaluation
derivatives, then \(\eta_q=-(a+i b)\cdot\nabla_q\delta_q\).
Since \(K'\) is real,
\(\operatorname{Im}(\overline Y T\eta_q)=0\) identically.
The source is nonzero: its evaluation on \(\phi(\theta)=a\cdot\theta\)
is \(|a|^2+i(a\cdot b)\), whose real part is positive.
The transferred field is also nonzero. Otherwise its degree-\(l\)
coefficients would vanish wherever \(a_l\ne0\), making \(\eta_q\) a
finite harmonic sum, hence a smooth distribution. A smooth distribution
supported at one point is zero, contradicting the preceding test.
Equivalently \(K'\) is not identically zero because infinitely many
nonconstant Legendre coefficients of \(K\) are nonzero.

Real polynomial Laplacians of this example remain in the exact kernel.
At the level of functions, if \(t=\theta\cdot q\), then
\[
 \Delta_{S^2}\big(YH(t)\big)
 =Y\big((1-t^2)H''(t)-4tH'(t)-2H(t)\big),
 \tag{6.2}
\]
which preserves a real scalar factor \(H\). This also checks the
classification's sufficiency directly, since \(T\) commutes with the
spherical Laplacian.

There are no nonzero atomic terms in this kernel. Among sources of order
at most two, the only possibilities are real multiples of \(\eta_{q_+}\)
and \(\eta_{q_-}\); a genuine quadrupole cannot occur. Higher exceptions
have odd top order \(1,3,5,\ldots\), with the lower-order terms fixed by
(5.12). Thus an arbitrary complex tangential dipole at a polar point
does not automatically escape the obstruction: its two real vector
coefficients must be the same real multiple of \(a\) and \(b\).

## 7. Application to the resonant spherical transfer and exact scope

For the synchronous radial construction, let \(\alpha\) and \(\beta\)
be the first and second positive zeros of \(j_1\), and use the regular
inner-sphere transfer
\[
 a_1=0,\qquad
 a_l=\frac{j_l(\alpha)}{j_l(\beta)}\quad(l\ne1).
 \tag{7.1}
\]
The parent pole theorem establishes that the denominators in (7.1)
are nonzero. For fixed positive \(x\), the power series for spherical
Bessel functions gives
\[
 j_l(x)=\frac{x^l}{(2l+1)!!}
       \left(1-\frac{x^2}{2(2l+3)}+O(l^{-2})\right).
 \tag{7.2}
\]
The remainder follows by bounding the terms of order at least two in
the fixed-\(x\) series by a constant times \(l^{-2}\). Consequently
(1.2) holds with \(\rho=\alpha/\beta\in(0,1)\). Theorem 1 therefore
applies to this exact regular transfer. Its proof did not require any
information about the exceptional finite degrees.

In particular, suppose two fixed window centers \(q_1,q_2\) satisfy
\[
 Y(q_i)=g_i\ne0,\quad i=1,2,
 \qquad \operatorname{Im}(\overline{g_1}g_2)\ne0.
 \tag{7.3}
\]
The independence of these two complex values also guarantees that the
real vectors defining the degree-one function \(Y\) are independent.
For every nonzero finite-jet distribution \(\mu\) supported at these
centers and every smooth complex correction \(z\),
\[
 \operatorname{Im}\big(\overline Y\,T(\mu-z)\big)
 \not\equiv0.
 \tag{7.4}
\]
In particular \(z=hY\), for any real smooth wall correction \(h\), cannot
compensate such a finite-jet source in the phase equation. The support
points need not satisfy a nonantipodality hypothesis for this theorem.

The sole new conclusion about the original window problem in this
packet is the exact implication (7.4), conditional on obtaining a
nonzero finite-jet limit and the stated degree-one limiting field.
This packet does not prove a distributional aperture moment expansion,
the normalization or nonvanishing of its limit, uniform control of a
moving-wall remainder, or a closed-zero-domain exclusion for every dark
or critical family. Those are separate analytic arrows. The controller
is developing the actual dark-layer moment bridge independently.

For audit clarity, no physical counterexample is contained here:
(6.1) is a counterexample to an overextended finite-jet phase lemma.
It is supported exactly where \(Y=0\), while (7.3) places the relevant
matched-load window centers away from those two exceptional points.

## 8. Dependency and verification record

The new proof uses the exact adjacent-degree product formula, elementary
Legendre reproducing kernels and parity, their finite diagonal Taylor
limit, the off-diagonal integral estimate (3.7), and explicit polynomial
algebra for point-supported distributions. Their load-bearing steps are
expanded above. No numerical experiment or numerical quadrature is used.

The application (7.1) additionally uses the already frozen pole theorem
only to identify its operator and exclude other vanishing denominators.
The abstract Theorem 1 is independent of that pole theorem and independent
of the unverified physical moving-window bridge.

Status: complete bounded author candidate, awaiting any fresh independent
verification arranged by the controller. Original A remains open; B is
untouched.


# Complete denominator-isolation appendix

Here alpha and beta are the first and second positive j1 zeros; r_*=alpha/k, R_*=beta/k.


The positive j_1 zeros solve tan z=z and are simple. At either root z,

    j_0(z)=cos z!=0,       j_1'(z)=j_0(z).

At beta, recurrence gives

    j_2(beta)=-cos beta,
    j_3(beta)=-5 cos beta/beta,
    j_4(beta)=cos beta(1-35/beta^2)>0.                           (2.1)

Here cos beta>0 and beta>2pi>6.

For angular degree l, the squared radial Dirichlet zeros are the eigenvalues on (0,1) of

    -w''+l(l+1)w/r^2,

with the regular Dirichlet condition at zero and Dirichlet condition at one. The forms have common H^1_0 domain by Hardy's inequality. Min-max and the strictly larger centrifugal potential show that each fixed-index zero increases strictly with l.

In particular the second zero of j_4 is larger than beta. Since j_4 is positive near zero and at beta, and its zeros are simple, its first zero cannot be below beta: that would require two sign changes before beta. Hence its first zero is above beta. Every degree l>=4 has its first zero still larger. Together with (2.1) and j_0(beta)!=0, only degree one is resonant at beta.

Choose a small closed interval I about R_* on which j_1'(kR)!=0, all other angular denominators stay nonzero, and the only degree-one zero is R_*. The same reasoning shows j_l(alpha)!=0 for l!=1: for l>=2 the first zero is larger than alpha, and j_0(alpha)!=0.



Use AGENTS.md to verify the above proof for the statement.