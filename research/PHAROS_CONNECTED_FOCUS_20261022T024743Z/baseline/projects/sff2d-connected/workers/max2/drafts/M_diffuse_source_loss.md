# Unequal diffuse coordinate losses: a logarithmic-gauge restriction

Author candidate, max2, 2026-10-21. **UNVERIFIED; no fact_id.**

Coordination update after completing this draft: global-memory direction
06db389391ffeeea and max3 direction dcd5e9cc4e83ae2a reveal a newly started,
stronger full singular-balance probe. Its supplied primary-paper interface,
Jones-Poltoratski (2004), Theorem 1.2, may remove the residual diffuse loss
altogether. This draft is a weaker fallback and is NOT a priority verification
request or an attempt to duplicate that branch. The logarithmic-gauge claim
below remains an author candidate, not a fact.

This is a restriction on joint escape on the ORIGINAL disk cover. It is not the
requested boundary half-moment and is not a proof of M or uniqueness. It extends
the historical same-point atom calculation to singular measures on sufficiently
small sets. A diffuse singular loss of full dimension one remains possible at
the level of this estimate. The final section tests that remaining inference.

## 1. Statement, including the complete source assumptions

Fix k>0, alpha real, lambda=(ik/2)exp(-i alpha), and
eta=(ik/2)exp(i alpha). Let D be a bounded Jordan domain with smooth embedded
complete boundary Gamma, G=C\closure(D), and G* its conjugate. Fix a0 in D and
0<rho<dist(a0,Gamma). Let q be the actual inner normal density for the original
coefficient-one plane wave in a hypothetical admissible strictly nested pair
with equal full complex far fields. All integrals below are over the COMPLETE
Gamma with arclength ds, without source truncation.

For a in Gamma set t_a=(z-a)(w-conjugate(a)) and define

    J(t)=sum_(j>=0) (-k^2t/4)^j/(j!)^2,
    h_j=sum_(l=1)^j 1/l,
    E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
         -(1/(2pi))sum_(j>=1) (-1)^(j+1)h_j(k^2t/4)^j/(j!)^2,
    E^c(t)=E(t)-i J(t)/2.

Here gamma_E is Euler's constant. Let l_a(z) be the single-valued logarithm of
(z-a)/(z-a0) on G, normalized to zero at infinity, and let l_a*(w) be its
conjugate analogue on G*. These normalized logarithms are possible because all
source points and a0 belong to the same Jordan material.

Use the SAME connected normalization S selected by the physical outer-wall
germ, its coordinates z:S->G and w:S->G*, and its canonical holomorphic R.
The exact source assumptions used in this proposition are

    exp R=(z-a0)(w-conjugate(a0)),                         (1.1)
    exp(lambda z+eta w)
      =integral [E(t_a)-J(t_a)(R+l_a(z)+l_a*(w))/(4pi)]q(a)ds,
    exp(-lambda z-eta w)
      =integral [E^c(t_a)-J(t_a)(R+l_a(z)+l_a*(w))/(4pi)]conjugate(q(a))ds.
                                                            (1.2)

Take the original universal cover pi:Delta->S at its prescribed basepoint and
write Z=z composed with pi, W=w composed with pi, and Rcal=R composed with pi.
On this SAME disk choose holomorphic logarithms

    L_z=log((Z-a0)/rho), L_w=log((W-conjugate(a0))/rho).

Their real parts u_z,u_w are positive. Define their finite positive Herglotz
measures by

    L_j(zeta)=i b_j+integral_T (xi+zeta)/(xi-zeta) d sigma_j(xi),
    b_j=Im L_j(0), j=z,w.                                (1.3)

Put sigma=sigma_z+sigma_w, u=u_z+u_w=P[sigma], and write sigma_s for the part of
sigma singular with respect to normalized angular measure m. Set

    f=d sigma_z/d sigma,
    Delta_s=sigma_z^s-sigma_w^s=(2f-1)sigma_s.

The superscript s denotes singular part with respect to m; Delta_s is a signed
measure, not a disk or a difference of boundary data. Define, for 0<t<1/2,

    L(t)=log log(e^e/t), h(t)=t L(t), h(0)=0.

Let H^h denote Hausdorff measure on the unit circle with gauge h, using chordal
diameters; extending h monotonically for t>=1/2 does not change its null sets.

**Proposition.** Under (1.1)-(1.2), at sigma_s-almost every xi for which
f(xi) differs from 1/2,

    limsup_(r->1) u(r xi)/L(1-r) <= 2/|2f(xi)-1|.         (1.4)

Moreover, the restriction of sigma_s to {f != 1/2}, and hence |Delta_s|, is
absolutely continuous with respect to H^h. In particular,

    sigma_z^s|E=sigma_w^s|E                                (1.5)

for every Borel H^h-null set E. This includes every set of Hausdorff dimension
strictly below one. If both singular parts are carried by a countable union of
such sets, they are equal. These last support assumptions are EXTRA conditions,
not properties established for the actual normalization.

No new angular measure is used in (1.3)-(1.5). Herglotz measures are auxiliary
loss measures attached to the ORIGINAL disk; they are not substituted for its
angular measure m or the arrival pushforward mu. The proposition asserts no
bound on the half-moment under mu, even when Delta_s=0.

## 2. The complete source estimate, with the actual logarithm retained

Choose A0>=1 larger than |a0| and every |a| on Gamma, and put
T=(|z|+A0)(|w|+A0). The series above give

    |J(t_a)|<=exp(k sqrt(T)),
    |E(t_a)|+|E^c(t_a)|<=C(1+T)exp(k sqrt(T)).             (2.1)

For detail, with x=k sqrt(|t|), the central binomial coefficient inequality
gives sum (x/2)^(2j)/(j!)^2<=exp x. The harmonic numbers satisfy h_j<=j+1;
shifting the index in the term with factor j bounds the corresponding sum by
(1+x^2/4)exp x. This proves (2.1) in all complex directions.

The normalized global logarithms satisfy

    sup_(z in G) integral_Gamma |l_a(z)| |q(a)|ds < infinity,       (2.2)

and the reflected/conjugate versions. Here is the needed boundary control.
Outside a large circle, l_a(z)=O(1/|z|) uniformly in a. On a bounded part of G,
the real part is log|z-a|-log|z-a0|. The second term is bounded, while a finite
smooth graph cover gives length(Gamma intersect B(z,t))<=Ct for small t,
uniformly in z. Integrating that inequality over logarithmic level sets bounds
the integral of log^-(|z-a|). The positive logarithmic part is bounded there.
The normalized imaginary parts are bounded as well: locally near z=a, exterior
vectors avoid a fixed inward cone, so a logarithm with bounded argument exists.
It differs from the normalization at infinity by a constant integer multiple
of 2pi i on each connected local chart. The branches vary continuously with a
off the boundary diagonal, including a full turn of Gamma since fixed exterior
z has winding zero around Gamma. A finite chart cover and its compact overlaps
bound the branch constants. This proves (2.2), since q is bounded.

Use (2.1)-(2.2) in BOTH identities (1.2). The reciprocal incident phases then
give, throughout the same S and for arbitrary true sheets,

    |Re(lambda z+eta w)|
       <=k sqrt(T)+C+log(1+T)+log(1+|R|).                (2.3)

Nothing here makes the mixed-side source value zero, deletes a source arc or
resets R at the boundary. This estimate is the historical M001 mechanism,
included internally so the new argument does not use an unverified earlier
candidate as a premise.

## 3. A sheet term with no singular Herglotz mass

On the disk (1.1) implies

    Rcal=L_z+L_w+2log rho+i c0

for one fixed real c0. Set Q=1+Rcal-2log rho; then Re Q=1+u>1. The principal
logarithm of Q is legitimate; this does not replace Rcal by a principal
logarithm. Its real part ell=log|Q| is a nonnegative harmonic function.

Since |arg Q|<pi/2,

    exp(ell/2)=|Q|^(1/2)<=sqrt(2) Re Q^(1/2).

The right side is harmonic. On every circle centered at zero its mean is
sqrt(2)Re Q(0)^(1/2). Consequently ell has uniformly bounded L^2 circle norms:
use x^2<=C exp(x/2) for x>=0. Its positive harmonic representing measure tau
is therefore absolutely continuous, with an L^2 density. To justify this last
step directly, bounded L^2 norms give weak L^2 subsequential limits of the
circle functions; their Fourier coefficients converge to the coefficients of
ell. Uniqueness of the Poisson representation identifies tau with this L^2
density times m.

Also 1+|Rcal|<=C_rho|Q|. Thus log(1+|Rcal|)<=C+ell. The true sheet has been
retained and its log-size is represented by a measure tau with no singular
part. This is not a bound on |Rcal| or on coordinate moments.

For completeness, (1.3) follows by weak compactness of the measures
u_j(r xi)dm(xi), whose masses are u_j(0). The Poisson formula on every smaller
disk identifies any weak limit with a representing measure; its Fourier
coefficients give uniqueness. Adding the harmonic conjugate gives (1.3).

## 4. Relative Poisson limits on singular mass, including full cones

The only external measure fact used is differentiation of finite Borel
measures on a line (and hence locally on the circle): the symmetric interval
ratio d nu/d sigma exists sigma-almost everywhere and equals the density of
the sigma-absolutely-continuous part of nu. In particular a sigma-singular
part has density zero sigma-almost everywhere. Applying the reversed ratio,
sigma(I_t(xi))/t tends to infinity at sigma_s-almost every xi.

Source: Sergey Simonov and Harald Woracek, *Spectral multiplicity of selfadjoint
Schroedinger operators on star-graphs with standard interface conditions*,
arXiv:1210.5966v1 (2012), Theorems 2.1 and 2.3 and Corollary 2.5, pp. 9-11.
Their symmetric derivative is the ratio of masses of [x-t,x+t]; their measure
decomposition is relative to the denominator measure, not a spectral-only
notion. Smooth circle charts preserve this differentiation statement.

We prove the needed nontangential Poisson consequence rather than invoke a
complex Cauchy-ratio theorem. Let nu and sigma be finite positive circle
measures, with nu=g sigma+nu_perp. At sigma-almost every xi, differentiation
gives

    integral_(I_t(xi)) |g-g(xi)|d sigma=o(sigma(I_t(xi))),
    nu_perp(I_t(xi))=o(sigma(I_t(xi))).                    (4.1)

The first assertion follows from the stated differentiation theorem applied
to |g-q|sigma for all rational q: its local average tends to |g(xi)-q|;
then use |g-g(xi)|<=|g-q|+|q-g(xi)| and let q tend to g(xi).

Fix an aperture A>1 and take zeta tending to xi with
|zeta-xi|<=A(1-|zeta|). Write t=1-|zeta|. The Poisson kernel centered at zeta
is comparable, by constants depending only on A, to the radial kernel

    K_t(theta)=P_((1-t)xi)(xi exp(i theta)).

For theta in [0,pi], this radial kernel decreases with theta. If a positive
measure beta satisfies beta(I_s(xi))<=epsilon sigma(I_s(xi)) for all 0<s<d,
integration by parts against this decreasing kernel gives

    integral_(I_d(xi)) K_t d beta
      <=epsilon integral_(I_d(xi)) K_t d sigma.          (4.2)

One may choose d avoiding endpoint atoms. Explicitly, the integral is
K_t(d)beta(I_d)+integral_0^d [-K_t'(s)]beta(I_s)ds,
and each term is bounded by the corresponding sigma term. The contribution
outside I_d is O_d(t) times the total measure.

At sigma_s-almost every xi, the differentiation fact above and the lower
kernel estimate on I_t yield P[sigma](zeta)->infinity throughout each fixed
cone. Divide the preceding estimates by P[sigma](zeta), use kernel
comparability and (4.1), and then let epsilon tend to zero. We obtain

    P[nu](zeta)/P[sigma](zeta)->g(xi)                    (4.3)

in each fixed cone at sigma_s-almost every xi. Countably many integer
apertures suffice to obtain the assertion for all finite apertures at once.

Apply (4.3) to sigma_z, sigma_w, and the absolutely continuous tau from
Section 3. On a common sigma_s-full set,

    u->infinity, u_z/u->f, u_w/u->1-f, ell/u->0          (4.4)

nontangentially. These are limits on the ORIGINAL disk. No boundary value of
a fixed-coordinate source formula has been evaluated on a moving diagonal.

## 5. Dominance forces a parabolic image in every fixed cone

Fix a point xi in the full set (4.4) with f(xi)>1/2, and choose

    (1-f(xi))/f(xi) < r0 < 1,
    a=(1+r0)/2, beta=1-a=(1-r0)/2 >0.                   (5.1)

Within any fixed truncated cone at xi, taken sufficiently short, (4.4) gives

    u_z->infinity, 0<u_w<=r0 u_z, ell<=u_z.            (5.2)

All inequalities hold throughout that cone, not just along its center radius.
Since |Z-a0|=rho exp(u_z) and |W-conjugate(a0)|=rho exp(u_w), constants
independent of the point in this cone give

    |Z|+A0<=C exp(u_z), |W|+A0<=C exp(r0 u_z),
    sqrt(T)<=C exp(a u_z), log(1+T)<=C+(1+r0)u_z.

Use these in (2.3), with the sheet bound of Section 3, and move the eta W
term to the right. For F=lambda(Z-a0), lambda!=0, this gives

    |Re F|<=C exp(a u_z)<=C' |F|^a.                    (5.3)

The constants may depend on xi, the cone and r0; no uniformity among all
arrival points is asserted. The term exp(r0 u_z) and the linear terms in u_z
are absorbed because r0<a<1. Equation (5.3) is the new local consequence of
an unequal DIFFUSE loss, using both complete source phases and the global log.

## 6. A parabolic image has only logarithmic power growth in a cone

We give the analytic step explicitly. Suppose F is holomorphic on a truncated
cone, |F| tends uniformly to infinity at its vertex inside that cone, and
|Re F|<=C|F|^(1-beta), 0<beta<1. After shortening the connected cone,
|Re F|<|F|/2 everywhere. Thus Im F has one constant sign there. Set

    H=-i F if Im F>0, and H=i F if Im F<0.

Then Re H>0 and, on that cone,

    |arg H|<=C_1|H|^(-beta).

The holomorphic principal power V=H^beta consequently satisfies

    |Im V|<=beta|H|^beta|arg H|<=C_1 beta,
    Re V>=c_beta |H|^beta.                             (6.1)

There is c>0 such that a disk of radius ct about (1-t)xi lies in the cone
for all sufficiently small t. The harmonic gradient bound for the bounded
function Im V on that disk gives |V'((1-t)xi)|<=C_2/t. It follows directly
from the Poisson formula on a disk: differentiate its kernel at the center
and bound the boundary data by the bound in (6.1). The Cauchy-Riemann equations
identify the resulting gradient magnitude with |V'|.

Integrating along the center radius from a fixed t0 down to t now gives

    |V((1-t)xi)|<=C_3+C_2 log(t0/t).

Inserting (6.1) and taking logarithms yields

    log|F((1-t)xi)|<=beta^(-1)log log(e/t)+O(1).        (6.2)

Apply this to (5.3). Because log|F|=u_z+log(|lambda|rho),

    limsup_(t->0) u_z((1-t)xi)/L(t)<=2/(1-r0).

Equation (4.4) gives u/u_z->1/f(xi). Let r0 decrease to
(1-f(xi))/f(xi), through a sequence, to obtain

    limsup u((1-t)xi)/L(t)<=2/(2f(xi)-1).

If f(xi)<1/2, use eta(W-conjugate(a0)) and exchange z,w. Its coefficient
is nonzero, and the same complete-source bound applies. This gives the right
side 2/(1-2f(xi)), proving (1.4).

## 7. Passing from radial growth to the Hausdorff-gauge restriction

Let E be the subset of the full set in (4.4) where f!=1/2. On an arc I_t(xi)
of angular radius t, the Poisson kernel at (1-t)xi is at least c/t. Thus

    sigma(I_t(xi))<=C t u((1-t)xi).                     (7.1)

For every xi in E, (1.4) and (7.1) imply sigma(I_t(xi))<=C_xi h(t) for all
sufficiently small t. Partition E into countably many measurable pieces E_n
on which sigma(I_t(xi))<=n h(t) whenever 0<t<1/n.

If A is H^h-null, cover it by countably many arcs of arbitrarily small diameter
whose sum of h(diameter) is arbitrarily small. For each covering arc meeting
A intersect E_n, choose a point xi in that intersection. An arc centered at
xi of radius a fixed multiple of the original diameter contains the original
arc. For small diameters this radius is <1/n, and
h(c t)<=C_c h(t). Summing the bounds for sigma on these centered arcs proves
sigma(A intersect E_n)=0. The countable union gives sigma_s|E << H^h.
Since |Delta_s|=|2f-1|sigma_s vanishes off E up to a null set, it too is
absolutely continuous with respect to H^h.

For dimension d<1, choose d<s<1. As t tends to zero, h(t)/t^s tends to zero.
A set of Hausdorff dimension d has H^s measure zero, and hence H^h measure
zero. Apply the result just proved to get (1.5) on that set. In particular
singletons are H^h-null, recovering equal atoms without presupposing the
historical atom proposition.

## 8. Stress test: the residual gauge permits nonzero singular mass

This tests ONLY the inference from the measure-growth conclusion to vanishing
of singular mass. It is not a source, normalized component, or physical
equal-data pair.

Begin with a closed interval of length l_0=1 on the real line. For n>=1 set

    l_n=2^(-n)/log(n+e).

In each level-(n-1) interval retain its two endpoint subintervals of length
l_n, deleting the open middle interval. The strict inequality
2l_n<l_(n-1) holds, also at n=1, so this defines a nested compact Cantor set K.
Give every level-n interval mass 2^(-n); the consistent assignments define
a nonatomic probability measure nu supported on K. Its support has Lebesgue
measure zero because the total length of the retained level-n intervals is
2^n l_n=1/log(n+e), tending to zero.

Take an interval I of length t small enough, and choose n with
l_n<=t<l_(n-1). The ratio l_(n-1)/l_n is bounded above by 4. Since the level-n
intervals are disjoint and all have length l_n, I meets at most six of them:
apart from the first and last, each interval met must lie entirely in I.
Therefore

    nu(I)<=6*2^(-n)<=6t log(n+e)<=C t log log(e^e/t).    (8.1)

The last inequality follows from t<l_(n-1)<=2^(-(n-1)), so log(1/t)
is at least (n-1)log 2. Finitely many small n are absorbed in C. Transport
this interval and measure to a short unit-circle arc by a smooth map with
bounded positive derivative. The analogous bound (8.1) is preserved.

This singular continuous probability measure obeys precisely a global
upper bound of the gauge type permitted in Section 7. In particular a proof
that removes unequal singular mass merely because of the O(t loglog(1/t))
bound is invalid. The complete source equations could impose further
restrictions on such mass, but none are established by this construction.

## 9. Scope, source audit, and next obligation

The point-atom comparison is already historical M001. What is new in this
candidate is the diffuse relative-Poisson argument and the logarithmic-gauge
restriction obtained by a parabolic-image power on Stolz cones. It handles
arbitrary true logarithmic sheets through Q and treats both coordinate losses
at the SAME disk points. It does not assume they are reflections of each other.

The literature search initially tested whether a generic boundary-transform
theorem would directly force equality of all singular losses. No such theorem
has been applied in this draft. The complex ratio theorem of Poltoratski and Simonov-Woracek
Theorem 2.14 concerning dominant real parts do not supply the missing phase
oscillation assertion. This proof needs only the elementary positive-kernel
ratio established in Section 4, plus the explicitly cited measure
differentiation theorem. The complete relevant sections 2.3-2.4 of the exact
arXiv paper were read, including the proofs present there; the differentiation
theorem itself is cited there as classical, not proved there. The arXiv page
lists only v1; a targeted correction search located no correction. This is
not a claim that no correction exists anywhere.

External-reference metadata for any future native submission:

    key: SW12-measure-differentiation
    authors: Sergey Simonov; Harald Woracek
    title: Spectral multiplicity of selfadjoint Schroedinger operators
           on star-graphs with standard interface conditions
    arxiv: 1210.5966v1
    year: 2012
    cited_for: Theorems 2.1 and 2.3 and Corollary 2.5, pp. 9-11,
               differentiation and Lebesgue decomposition of finite measures.

The exact paper is in downloads/1210.5966v1.pdf and its once-extracted .txt.
Matlas grounded the paper and its boundary-transform statements (2.13-2.15);
the measure statements used here were then read in the full paper.

First unpaid arrow: eliminate or quantitatively control diffuse unequal loss
on sets of full dimension one, and also matched-coordinate escape. Even an
equality of the whole singular parts would not give the boundary half-moment:
boundary tails and common singular losses are separate issues. The original
half-moment, the original joint-exit remainder from the prior round, and C010's
full nonlocal source correlation all remain open.
