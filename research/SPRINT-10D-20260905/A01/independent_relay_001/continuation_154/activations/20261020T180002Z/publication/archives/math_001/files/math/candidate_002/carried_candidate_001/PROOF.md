# C154 source estimate and complete physical consequences

AUTHOR_RESEARCH. Independent verification is coordinator-owned and has not
been invoked. The theorem is the scoped statement in STATEMENT.md.

## Fixed hypotheses and dependencies

All objects, frequency, direction, incidence coefficient, boundary conditions,
and radiation normalization are those in STATEMENT.md. The ordinary fixed
smooth-obstacle exterior Dirichlet theorem, all-mode Rellich implication,
interior analytic unique continuation, Green representation, and smoothness
of the actual normal traces are used with their exact scope in DEPENDENCIES.md.
No high-frequency theorem, old verdict, arbitrary density, or inverse
Herglotz map is a premise. Every new geometric and source estimate is below.

## Lemma 1: real and complex quartic geometry

Write \(P(z)=\sum(z_j^4+z_j^2)-1\) with bilinear complex squares.
On real space its Hessian is \(\operatorname{diag}(12x_j^2+2)>0\).
The real zero surface is compact, smooth, strictly convex, and encloses zero;
its dilates and their shells have connected exteriors and connected shells.
Its radial function \(R(\theta)>0\) satisfies
\[
 A(\theta)R^4+R^2=1,\qquad A(\theta)=\sum\theta_j^4\in[1/3,1].
\]
Thus \(r_*^2\le R^2\le R_{\max}^2\), with the constants in STATEMENT.md.
Equality \(R=R_{\max}\) occurs only at the eight body-diagonal directions,
because equality in \(\sum\theta_j^4\ge(\sum\theta_j^2)^2/3\) requires equal
coordinate squares.

The complex surface \(Q=\{P=0\}\) is smooth: simultaneous vanishing of all
\(P_j=2z_j(2z_j^2+1)\) would make each \(z_j^2\) either \(0\) or \(-1/2\).
Then \(P=-1-m/4\), \(m\in\{0,1,2,3\}\), never zero.
No global connectedness of \(Q\) is needed.

If \(\xi\in\rho\partial K\) and \(\xi_1=\xi_2=\tau\), the actual inner-wall
equation gives
\[
 2[(\tau/\rho)^4+(\tau/\rho)^2]
 +(\xi_3/\rho)^4+(\xi_3/\rho)^2=1.
\]
Consequently \(|\tau|\le\rho q\). Equality at the positive end is attained
only at \((\rho q,\rho q,0)\). This uses the actual homothetic source wall.

## Lemma 2: a global path and its exact minimum

For \(b\ge0\), define
\[
 D(b)=32b^4-8b^2+3,\qquad
 a(b)=\sqrt{\frac{6b^2-1+\sqrt{D(b)}}2},\qquad
 Z(b)=(a(b)+ib,a(b)-ib,0).
 \tag{1}
\]
Both roots in (1) are positive real roots. First \(D\ge5/2\).
Further
\[
 a(b)^2-b^2=\frac{4b^2-1+\sqrt{D(b)}}2>0.
\]
For \(b^2\ge1/4\) this is immediate; for \(b^2<1/4\), square positive
quantities and use \(D-(1-4b^2)^2=16b^4+2>0\).
Thus \(a>b\), and the roots define a real analytic path, holomorphic in a
neighborhood of each finite real parameter. Direct substitution gives
\[
 2(a^4-6a^2b^2+b^4)+2(a^2-b^2)-1=0,\quad P(Z(b))=0.
 \tag{2}
\]
At \(b=0\), \(a=q\), so the path starts on the original real wall.
As \(b\to\infty\),
\[
 a(b)=(1+\sqrt2)b+O(b^{-1}),\qquad a(b)-b=\sqrt2 b+O(b^{-1}).
 \tag{3}
\]

Let \(v(b)=a(b)-b>0\). It tends to infinity, while \(v(0)=q\) and
\(v'(0)=-1\). Therefore its global minimum is attained at an interior
stationary point. At any such point put \(u=a+b\), \(v=a-b\).
Equation (2) becomes
\[
 F(u,v)=-u^4/2+3u^2v^2-v^4/2+2uv-1=0.
 \tag{4}
\]
There \(v'=0\) means \(a'=1\), hence \(u'=2\), and differentiation gives
\[
 F_u=0,\qquad u^3=3uv^2+v.
 \tag{5}
\]
For \(w=u/v>1\), (5) implies \(w>\sqrt3\) and
\(v^2=1/[w(w^2-3)]\). Substituting this expression into (4) gives
\[
 2w^6-15w^4+24w^2+1=0.
 \tag{6}
\]
For \(s=w^2>3\), \(G'(s)=6(s-1)(s-4)\). The function is negative on
\([3,4]\), increases strictly for \(s>4\), and
\[
 G(3)=-8,\quad G(4)=-15,\quad G(5)=-4,\quad
 G(129/25)=3628/15625>0.
\]
It has exactly one root \(s_*>3\). Equations (5)-(6) determine uniquely
the positive \(v=c_*\), then \(u=\sqrt{s_*}c_*\), and then \(b=(u-v)/2\).
Every stationary point is therefore this same point. Since an interior
minimum exists, this proves
\[
 \min_{b\ge0}(a(b)-b)=c_*.
 \tag{7}
\]
In particular \(0<c_*<q\), and \(0<\rho_*<1\).
This argument checks all stationary possibilities; it does not infer a
global minimum from a plot or a selected numerical root.

For an explicit conservative bound set \(c=9/20\). Substitution of
\(a=b+c\) into the left side of (2) gives \(-f(b)\), where
\[
 f(b)=8b^4+\frac{36}5b^3-\frac{2529}{1000}b+\frac{41039}{80000}.
\]
The exact identity
\[
 f(b)=\left(b-\frac{23}{80}\right)^2
       \left(8b^2+\frac{59}5b+\frac{4899}{800}\right)
       +\frac{269}{16000}b+\frac{1397}{204800}>0
       \quad(b\ge0)
 \tag{8}
\]
is a positive rational certificate. For fixed \(b\), the left side of (2)
is a quadratic in \(a^2\) with positive leading coefficient, whose larger
root is \(a(b)^2\). A negative value at \((b+c)^2\) is strictly between
the two roots, hence \(a(b)>b+c\). Taking the attained minimum proves
\(c_*>9/20\), not merely a non-strict bound.

## Lemma 3: a legal source domain for the entire path

Fix \(0<\rho<\rho_*\) and the true inner wall \(\Gamma=\rho\partial K\).
For a real source \(\xi\in\Gamma\) write
\[
 Q_\xi(z)=(z-\xi)\cdot(z-\xi).
\]
Along (1),
\[
 Q_\xi(Z(b))
 =2(a^2-b^2)-2a(\xi_1+\xi_2)+|\xi|^2
   -2ib(\xi_1-\xi_2).
 \tag{9}
\]
At \(b=0\), all these numbers are positive real squared distances:
\((q,q,0)\notin\overline{D_\rho}\).
For \(b>0\), a radicand can be real only if \(\xi_1=\xi_2=\tau\).
Then Lemma 1 and (7) give
\[
 a-\tau\ge a-\rho q>b,\qquad
 Q_\xi(Z(b))=2(a-\tau)^2+\xi_3^2-2b^2>0.
 \tag{10}
\]
Thus no source radicand on this entire path lies in \((-\infty,0]\).

Define, without reference to a formally inverted operator,
\[
 \mathcal T_\Gamma=
 \{z\in\mathbb C^3: Q_\xi(z)\notin(-\infty,0]\text{ for every }\xi\in\Gamma\}.
 \tag{11}
\]
This is open: a compact source image disjoint from the closed cut has
positive distance from it, stable in a neighborhood of the target.
On it use the principal square root of every \(Q_\xi\). The choices are
holomorphic, jointly continuous in the real source, and agree with the
positive physical distance at real exterior points. On each compact target
subset, the radicands and roots stay uniformly away from their singular
sets, so the kernels and any fixed number of target derivatives are
uniformly bounded over the full source surface.

The signed coordinate permutation group preserves both \(K\) and \(\Gamma\).
Hence every \(H Z(b)\), with \(H\) in that group, also lies in
\(\mathcal T_\Gamma\): replace \(\xi\) by \(H^{-1}\xi\) in (9)-(10).
This changes the path only, not the incident wave or physical experiment.

## Lemma 4: the actual source representation and its zero propagation

Let \(\gamma=\partial_{\nu_D}U_D|_\Gamma\) be the actual normal derivative
of the fixed physical field. It is smooth, hence has finite \(L^1(\Gamma)\)
norm, for every fixed positive \(k,\rho\); interior Dirichlet resonances do
not invalidate the exterior problem.

With \(\Phi_k(z)=e^{ik\sqrt{z\cdot z}}/(4\pi\sqrt{z\cdot z})\), the exterior
Green formula and the bounded-domain Green identity for the entire \(p\) give
\[
 u_D^s=-D_kp-S_k\gamma+S_k\partial_{\nu_D}p,\quad
 D_kp-S_k\partial_{\nu_D}p=0\quad\hbox{outside }\overline D,
\]
and therefore
\[
 U_D(x)=p(x)-\int_\Gamma\Phi_k(x-\xi)\gamma(\xi)\,dS_\xi.
 \tag{12}
\]
The convention is \((\Delta+k^2)\Phi_k=-\delta\), with \(\nu_D\) outward
from the obstacle. Thus both original Green terms and their incident-wave
compensation have been retained. The density in (12) is never chosen freely
and no resonant single-layer inverse is used.

Use the principal roots from (11) to define the right side of (12) as a
single holomorphic function \(\mathcal U\) on \(\mathcal T_\Gamma\).
The uniform compact-set bounds in Lemma 3 and \(\|\gamma\|_{L^1}<\infty\)
justify holomorphy and differentiation under the complete integral.
It equals the physical total field on real exterior points.

Suppose the original complete far fields coincide. Their difference is
outgoing; the all-mode Rellich implication gives \(U_D=U_K\) outside \(K\).
The actual \(U_D\) is smooth across \(\partial K\), so its trace there is zero.
At \(HZ(0)\), the implicit function theorem represents \(Q\) by two complex
coordinates, with real parameter values describing an open real wall patch.
The restriction of \(\mathcal U\) to this graph vanishes on that real patch.
Applying the one-variable holomorphic identity theorem successively in the
two coordinates proves vanishing on an open complex surface neighborhood.

Now \(Q\cap\mathcal T_\Gamma\) is a complex manifold, and the continuous
image of \(b\in[0,\infty)\mapsto HZ(b)\) lies in one connected component.
The identity theorem for a holomorphic function on that component yields
\[
 \mathcal U(HZ(b))=0\qquad\hbox{for every }b\ge0.
 \tag{13}
\]
This uses a full complex surface zero germ, not one value at a curve endpoint.
It uses no extension across an unpaid source contact and no unproved global
connectedness or single-valuedness assertion.

## Lemma 5: the whole-source tail at the fixed original frequency

Put \(\alpha=1+\sqrt2\) and
\[
 V=(\alpha+i,\alpha-i,0),\qquad
 s_0=\sqrt{V\cdot V}=2\sqrt{1+\sqrt2}>0.
\]
By (3), \(HZ(b)=bHV+O(b^{-1})\). Uniformly for the fixed compact real
source surface,
\[
 Q_\xi(HZ(b))=b^2s_0^2-2b(HV)\cdot\xi+O(1),
\]
\[
 \sqrt{Q_\xi(HZ(b))}
   =bs_0-\frac{(HV)\cdot\xi}{s_0}+O(b^{-1}).
 \tag{14}
\]
To justify the branch and uniformity, divide the first identity by
\(b^2s_0^2\). It is \(1+O(b^{-1})\) uniformly; its analytic square-root
series near 1 has a uniform quadratic remainder. Since \(bs_0>0\), this
is precisely the same principal root as in (11), not a new tail branch.
In particular for some fixed \(B,C>0\), all \(b\ge B\) and \(\xi\in\Gamma\)
obey
\[
 |\sqrt{Q_\xi(HZ(b))}|\ge s_0 b/2,\qquad
 |\Im\sqrt{Q_\xi(HZ(b))}|\le C.
\]
Consequently the **complete actual source** satisfies
\[
 \left|\int_\Gamma \Phi_k(HZ(b)-\xi)\gamma(\xi)\,dS_\xi\right|
 \le \frac{e^{kC}}{2\pi s_0 b}\|\gamma\|_{L^1(\Gamma)}.
 \tag{15}
\]
All constants may depend on the fixed \(k,\rho\) and its actual response.
They are finite by the real exterior theorem and the displayed geometry;
no effective numerical density bound is needed for this contradiction.
There is no modal truncation and no \(k\to\infty\) limit.

Choose distinct indices \(i,j\) with at least one of \(d_i,d_j\) nonzero.
Choose a signed permutation \(H\) so
\[
 d\cdot H(e_1-e_2)=-|d_i|-|d_j|=-\beta<0.
\]
This is possible by choosing the two column signs independently, including
when one coordinate of \(d\) vanishes. Along this path the unchanged original
plane has modulus
\[
 |p(HZ(b))|=\exp(k\beta b).
 \tag{16}
\]
Equations (12)-(13) would equate (16) to the source in (15), impossible as
\(b\to\infty\). This proves the regional physical exclusion.

The extra structure is used exactly at (10) and (14): the homothetic quartic
source-plane bound excludes every kernel cut, and the quartic escape has
positive real leading squared radius. Estimate (15) avoids Hankel inversion
altogether. It does not assert that analytic angular decay pays a factorial loss.

## Lemma 6: strict complete-shell lower bound

For \(w\in C_c^\infty(\Omega_\rho)\), fix \(\theta\) and put
\(A=\rho R(\theta)\), \(B=R(\theta)\), \(h(r)=rw(r\theta)\).
Integration by parts, with \(h(A)=h(B)=0\), gives
\[
 \int_A^B r^2|\partial_rw|^2\,dr=\int_A^B|h'|^2\,dr,\qquad
 \int_A^B r^2|w|^2\,dr=\int_A^B|h|^2\,dr.
\]
The cross term \(-\int (|h|^2)'/r\) cancels the \(|h|^2/r^2\) term.
The one-dimensional Dirichlet inequality, integrated in \(\theta\), yields
\[
 \int_{\Omega_\rho}|\nabla w|^2
 \ge\int_{\Omega_\rho}
       \frac{\pi^2}{(1-\rho)^2R(\widehat x)^2}|w(x)|^2\,dx.
 \tag{17}
\]
Density extends (17) to \(H^1_0\); the weight is bounded and positive since
\(r_*\le R\le R_{\max}\).
By Lemma 1, this weight is strictly greater than
\(\pi^2/[(1-\rho)^2R_{\max}^2]\) away from finitely many rays, a set of full
three-dimensional measure in the shell. A nonzero \(L^2\) function cannot
be supported on those rays. Thus (17) is strictly greater than that constant
times \(\|w\|^2\) for every nonzero \(w\in H^1_0\).

Under a physical collision, \(w=U_D|_{\Omega_\rho}\) has zero values on both
walls and solves Helmholtz. It is nonzero: otherwise analytic unique
continuation gives \(U_D=0\) on the connected exterior, contradicting
\(p=-u_D^s=O(|x|^{-1})\) on real infinity. Green's identity gives its Rayleigh
quotient \(k^2\). Therefore
\[
 k(1-\rho)>\pi/R_{\max}.
 \tag{18}
\]
For \(0<k\le k_*\), (18) is incompatible with \(\rho\ge\rho_*\);
the complementary \(\rho<\rho_*\) range is excluded by Lemma 5.
This proves the closed frequency endpoint in STATEMENT.md. Strictness is
newly justified here, not silently inherited from an older non-strict bound.

## Lemma 7: all eigenspace multiplicities and the signed pairing

Let \(f=U_D|_{\partial K}\), \(h=\partial_{\nu_K}U_D|_{\partial K}\).
For any \(w\) in the complete Dirichlet eigenspace \(E_{\rho,k}\), Green's
identity in \(\Omega_\rho\) for \(\overline{U_D}\) and \(w\) gives
\(\int_{\partial K}\overline f\,T_\rho w=0\). On the inner wall both
Dirichlet values vanish; on the outer wall \(w=0\). The inner shell normal
is \(-\nu_D\) and the outer normal is \(\nu_K\).
The imaginary part of the energy identity for \(U_D\) in this shell is
\[
 \Im\int_{\partial K}\overline f\,h=0.
\]
In the exterior of \(K\), \(V_0=U_D-U_K\) is outgoing, has value \(f\),
normal derivative \(h-g_K\), and complete far field \(F_D-F_K\).
Green's identity in a large truncated exterior, whose inner normal is
\(-\nu_K\), and the differentiated outgoing asymptotic give
\[
 \Im\int_{\partial K}\overline f\,(h-g_K)
       =k\|F_D-F_K\|_{L^2(S^2)}^2.
\]
Subtracting proves the negative pairing in STATEMENT.md. It is strictly
negative because of Lemmas 5-6, not because a residual has been named.
If \(f=0\), exterior uniqueness for \(V_0\) would make the far-field
difference zero, so \(f\ne0\). Cauchy-Schwarz applied to
\(\ell(g_K-T_\rho w)=\ell(g_K)\), where
\(\ell(h)=\int\overline f h\), gives the stated distance bound.
This holds for every vector in the full eigenspace, including all crossings,
accidental multiplicities, and low angular channels.

## Theorem: regional original-plane-wave exclusion and frequency corollary

### statement

The complete scoped statement is STATEMENT.md, reproduced there with all
constants and quantifiers; it is not the unresolved full C154 target.

### proof

Lemmas 1-5 prove its regional physical exclusion and its explicit subrange.
Lemma 6 proves the strict complete-shell bound and the closed all-ratio
frequency corollary. Lemma 7 proves its complete-space strict pairing.

## Scope limitations, first open arrow, and reproduction

This proof is complete only for its declared regional theorem and corollary.
For the original main target the first open arrow is an actual source
continuation/tail estimate beyond the paid source domain for the remaining
\(\rho\ge\rho_*, k>k_*\) regime. A fixed-source kernel contact does not prove
an actual field singularity or exclude another path. UNPROVED.md gives the
precise estimate and the required further attack.

Reproduce the geometric identities and rational certificate directly from
(1)-(10); `node results/c154/scripts/exact_checks.cjs` independently checks
the polynomial identities using BigInt fractions and verifies restored
input hashes. Its computation is not a substitute for the analytic proof
and is not independent mathematical verification. No numerical optimization
or external paper theorem is needed for the theorem above.
