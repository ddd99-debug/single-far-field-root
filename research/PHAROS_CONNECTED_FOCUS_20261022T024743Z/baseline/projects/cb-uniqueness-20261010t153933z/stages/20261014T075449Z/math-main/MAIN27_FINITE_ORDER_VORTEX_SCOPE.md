# MAIN27 — finite transverse order: the local source mechanism and its scope limit

Main personal argument,2026-10-14. AUTHOR_UNVERIFIED. Not included in
the frozen N08 whole check, not a new assignment or accepted fact.
This tests whether moving from regular to higher-order actual vortex
curves could by itself supply the missing physical N comparison.
The calculation is quantified over the order, not an instance table.

## 1. Exact additional local hypothesis

Keep the ORIGINAL nested-pair canonical a-source and response of
ddd197d425ff2446. Suppose an ACTUAL compact embedded interior zero
arc has constant finite transverse order m>=1. In smooth orthonormal
normal coordinates X(s,y), y=r v(alpha), assume all transverse Taylor
sections below m vanish along a larger arc and

    (Re U,Im U)(X(s,r v(alpha)))
           =r^m D(s)v(m alpha)+O(r^(m+1)), detD(s)!=0. (27.1)

The remainder has the smooth Taylor control inherited from the actual
U; D is a real smooth invertible two-by-two matrix. All estimates are
on compact subarcs. This is an explicit hypothesis, not a claim about
every zero set. The leading normal harmonic equation permits the form
(27.1), but its real rank-two condition and constant order must still
hold for applicability. No regular-vortex existence is inferred.
The chart is separated from both original walls and other zero strata.

Set G=D^T D, g(alpha)=v(m alpha)^T G v(m alpha),
rho=|U|, mu=rho a, and g_a=p-e_a. With phi=phi_a bounded, write

    b=int_0^(2pi) phi(theta)(cos theta,sin theta)^T dtheta.

The current cutoff argument still gives theta_*(mu dx)=kappa dtheta
with kappa>0, since mu>0 in this punctured tube. Thus this Lebesgue
representative is well-defined. All global canonical coefficients
remain those of the SAME p and ENTIRE E.

## 2. Actual source order and its first allowed angular moment

Direct differentiation of the leading normal harmonic polynomial gives

    rho=r^m sqrt(g)+O(r^(m+1)),
    mu=m² detG r^(2m-2)/g+O(r^(2m-1)),
    a=m² detG r^(m-2)/g^(3/2)+O(r^(m-1)).              (27.2)

For example the two normal derivative columns are m r^(m-1)D v
and m r^(m-1)D v_perp, up to rotation. Subtracting |grad rho|²
from |grad U|² uses trG-g-(v_perp^T Gv)²/g=detG/g.
Longitudinal derivatives are O(r^m) and are lower order here.

For r small, alpha -> arg U(s,r v(alpha)) is a smooth covering of
the phase circle with degree m sign(detD); its angular derivative
is uniformly nonzero. Work on its m local inverse branches and sum,
changing the phase EXACTLY before integrating bounded phi. This pays
the same rough-composition issue as MAIN24 without differentiating phi.
It gives the exact weak moment

    int r^(2-m) f_a(X(s,r v(alpha)))v(m alpha)dalpha
                  =-m²|detD|D^-1 b+O(r).              (27.3)

Indeed the limiting source is
m² detG g^(-3/2)[g_a(gamma(s))-phi(arg Dv(m alpha))].
Substituting beta=m alpha cancels the m repeats with d beta/m.
The limiting angular Jacobian is g/|detD| and v/sqrt(g)=D^-1u.
The constant g_a(gamma) has zero u moment, but it is NOT deleted
from the full source or from other angular channels. The actual
bound |f_a|<=C r^(m-2) also follows. For m>=2 the source is locally
bounded; no generic bound of this kind is claimed at m=1.

## 3. The full value expansion through its first resonant normal order

Define P_(m-1)(s,y) by integrating the normal kernel Taylor coefficients
of the ACTUAL response at gamma(s), through degree m-1. For j<m,
the radial majorant of the j-th Newton-kernel coefficient against the
source is C R^(m-j-1)dR, which is integrable. The argument below proves
that these coefficients form a Peano normal jet of v_a. It does NOT
assert classical C^(m-1) regularity on a punctured neighborhood for
merely bounded angular phi. Remote sources and the full inner outgoing
correction are smooth. For Phi_k-N, the j-th kernel bound is
C_j R^(1-j) for j>=1 (plus a smooth constant); the extra two radial
powers make the same order-m remainder integrable without a logarithm.
These are kernel estimates at the curve with the full source retained,
not an assumption permitting arbitrary high pointwise derivatives.
At m=1 the polynomial is simply the continuous curve value.

The proposed full normal expansion is

    v_a(X(s,r v(alpha)))-P_(m-1)(s,r v(alpha))
       =r^m [c_m(s).v(m alpha)]log r+O(r^m),
    c_m(s)=m|detD(s)|D(s)^-1 b/(2pi).                  (27.4)

Here is a direct potential proof of the logarithmic coefficient and
remainder. Freeze s0 and its normal frame. On the real blow-up of
the source tube, change the angular variable by the inverse phase
coverings so that the rough factor is exactly
phi(arg D(s0)v(m alpha)). The resulting position map differs from
(t,r v(alpha)) by O(R²), R=sqrt(t²+r²); its volume coefficient is
1+O(R). The transformed source is its homogeneous r^(m-2) profile
plus an error bounded by C R r^(m-2). These estimates follow from
smooth Taylor coefficients on each covering chart; the branch endpoints
are matched periodically before summation. No Cartesian smoothness
of this blow-up coordinate map at r=0 is needed in the kernel estimate.

Subtract the actual Taylor polynomial through m-1 INSIDE the potential
integral and split at R=K|y|. The near potential and all subtracted
finite kernel-Taylor terms are O(|y|^m): after scaling, the source has order
|y|^(m-2), volume order |y|³ and Newton kernel order |y|^-1.
For the terms of degree j<m at the centered pole, the integrable bound
above gives the same result. The displaced pole is locally integrable;
on its small neighborhood the transverse distance is comparable to |y|.

On the far region the error after including the order-m Taylor term
is bounded by C|y|^(m+1)R^(-m-2); its source integral is O(|y|^m).
Changing the geometry or the homogeneous source in that order-m term
has an extra R factor, so its radial integral is bounded, contributing
O(|y|^m), not another logarithm. The full longitudinal variation has
the same extra factor. Lower polynomial terms are the actual P_(m-1),
not discarded or replaced by the frozen model's coefficients.

It remains to compute the flat homogeneous order-m term. Integrating
the Newton kernel in the longitudinal variable produces
-(1/(2pi))log|y-y'| plus a smooth cutoff remainder. The degree-m
Taylor coefficient for |y|<|y'| is

    (1/(2pi m)) r^m (r')^-m cos(m(alpha-alpha')).

Against the profile (r')^(m-2)F(alpha') and polar area r'dr'dalpha',
its radial integral is log(1/r)+O(1). The angular moment is exactly
(27.3), with the negative sign converted by log(1/r)=-log r.
This proves (27.4). Changing the intermediate cut from R>K r to
r'>K r costs only O(r^m), by scaling the remaining part with
r'<K r, |t|>K r. All fixed outer cutoffs add bounded coefficients.

The initial draft v01 used potentially misleading derivative terminology
for P_(m-1); the precise assertion here is the Peano jet just proved.
No pointwise m-th derivative estimate away from the curve is claimed
for merely bounded phi; the assertion is the value expansion (27.4).
For m>=2 its first derivative is bounded locally because the actual
source is bounded there. Thus a higher-order logarithm is even less
plausibly an H1 contradiction than the m=1 term.

## 4. The local trace-energy coefficient does not disappear at higher order

For a fixed bounded continuous H1 test w with normal Lipschitz modulus,
use rho_e=sqrt(rho²+e²) and the complete V_e of ddd197. The leading
potential term has normal radial integral

    int_0^r0 [m² detG r^(2m-2)/g]
                         r dr/(r^(2m)g+e²)
             =m detG/g² log(1/e)+O(1).                (27.5)

The filled-core e²|grad rho|²/(rho²+e²)² term has a bounded radial
integral by the substitution u=r^(2m); the k²e² term is bounded too.
Taylor/Jacobian and w-minus-trace errors carry an extra r and are
uniformly integrable. Therefore the complete fixed-vector logarithmic
coefficient on the arc is

    gamma_m(s)=m pi trG(s)/sqrt(detG(s)).               (27.6)

The same localized integration-by-parts identity pays the gradient
form; tangential cutoff derivatives are bounded, because
grad s . grad rho=O(r^m). For m>=2 the actual response is locally
Lipschitz by the bounded-source potential estimate, so it qualifies.
For m=1 use its proved r(1+|log r|) modulus instead.

The entire finite-dimensional E argument is unchanged in substance:
trace-invisible z=O(r) makes grad z-z grad log rho bounded, irrespective
of m; its limiting block is positive, since zero would give z=c rho
on a punctured tube but Lz=0 and Lrho=a>0. All mixed blocks are bounded.
Hence the full LOCAL varying-E minimum has leading coefficient the
curve trace-distance in weight eta gamma_m ds. This is another local
lower cost, with no global upper bound or global E coefficient bound.

## 5. A changed point-kernel domain, with the same unpaid fixed source

For m>=2, unlike m=1, an individual Green pole at x_s belongs to H_a:
its squared-kernel radial integral is bounded by

    C int_0^delta R^(m-2)dR<infinity.                  (27.7)

The angular factor from a~r^(m-2) is integrable. Remote sources use
a in L1 and separation. Thus zeta_s=Q_a conjugate(G_-(x_s,.)) is
well-defined and gives the literal ACTUAL point value

    v_a(x_s)=(p,zeta_s)_a
             =int_Gamma- q [Phi_k*(a bar zeta_s)]
             =int_Gamma+ r [Phi_k*(a bar zeta_s)].      (27.8)

The compact-source H^-1 and full-wall traces follow from ddd197's
H1-to-H_a inequality and weighted Cauchy--Schwarz. The two wall
values differ by (U,zeta_s)_a=0. This point-domain improvement is
real, but it does not determine the correlation with the fixed p.
The identical full canonical identity still reads
b=kappa^-1 int mu(p-e_a)(cos theta,sin theta), with both q/r versions.

Thus constant finite transverse order does not by itself produce the
missing N implication. It changes the singular order, point-test domain
and local trace weight in explicit ways; it neither determines the
actual trace-distance nor the outer radiation. More derivatives or
positive test norms would need an independent original-source input.
The assumption (27.1) itself is not established for every matching pair;
rank-one leading forms, varying orders, sheets and walls remain.
General N/X/CB/SC stays OPEN. No native acceptance or novelty is claimed.
