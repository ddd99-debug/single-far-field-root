# The original Xi has index -1 and must meet b_s=B_t

AUTHOR_RESEARCH, after the review004 freeze. No independent verdict is inherited. This is an exact test on the actual retained cycle and its original Green root, not a physical counterexample or a proof that continuation is impossible. The physical wavenumber and both Green terms are unchanged; an auxiliary closed form is used only to measure the cycle's topology.

## Statement and hypotheses

Use the actual C149 endpoint cycle Xi_mu=C_g-C_out, its full root lift and all orientations. At a target Y write source-relative null coordinates

alpha=a_s-A_t, beta=b_s-B_t, s=s_s,
q=alpha beta+s^2=R^2, R!=0.

The oriented Cartesian volume is dV=(1/(2i))dalpha wedge dbeta wedge ds. Put v=(alpha,beta,s), regarded as the radial vector in these linear coordinates, and define on the root cover

Omega=(1/(4pi R^3)) i_v dV.

Then the actual original Xi has integral Omega=-1. Every complete root-cover continuation of that cycle, including any genuinely homologous compensated replacement, has the same index. Since Omega has a global primitive wherever beta!=0, every such continued cycle must have a source point with b_s=B_t. There s_s=+R or -R and in particular s_s!=0. This is a required coordinate-pole locus, not a Green incidence.

## 1. Closedness and the exact primitive

In Cartesian relative coordinates q=v.v and v(q)=2q. Thus

d(i_v dV/R^3)=(3/R^3-3q/R^5)dV=0.

This calculation is valid on the whole nonzero root cover. In the chart beta!=0, alpha=(R^2-s^2)/beta and

dalpha=(2R/beta)dR-(alpha/beta)dbeta-(2s/beta)ds.

Substituting in the contraction gives

Omega=(1/(4pi i))[
 dbeta wedge ds/(beta R)
 -dR wedge ds/R^2
 +s dR wedge dbeta/(beta R^2)].

Consequently

Omega=d Lambda,
Lambda=(1/(4pi i))[(s/R^2)dR-(s/(beta R))dbeta].       (I1)

Lambda is a single-valued rational one-form on this entire chart of the original root cover. It requires no logarithm or newly chosen square root. Thus a closed finite smooth chain contained in beta!=0 has zero Omega integral, even if beta or R winds and even if its projection has several components. The same conclusion follows patchwise for the original piecewise smooth chains because the globally defined Lambda gives the same boundary values on every side.

On an outward real sphere with its positive physical R, Omega integrates to 1 by the ordinary radial area formula. The deck flip changes the sign of Omega, consistently with the original root label. We never reset that label.

## 2. The actual original calibration is -1

The original complete soft-graph calibration supplies the actual homotopy

source F_tau(Z)=Z+i tau theta_e(Z)t,
target Y_tau=X*+i tau b t, 0<=tau<=1,

on either entire wall, with its original strictly positive kernel margin and root continued from the physical positive root. At tau=0, X* lies outside the wall. The sphere-flux form on the real wall therefore has integral zero: it is the flux of the smooth divergence-free vector field (Z-X*)/(4pi|Z-X*|^3) on its enclosed real region. Pulling back Omega by the relative-coordinate map F_tau(Z)-Y_tau gives a closed form on the full swept parameter chain, so Stokes yields

integral_(Gamma_g) Omega=0.                            (I2)

For the original outside cap, the complete left real region has boundary

S_R^- -Gamma_mu^- +A_h.

Its original positive kernel clearance pays its full root lift. Since Z_out=Gamma_mu^-+S_R^+-A_h, this gives Z_out-S_R as the negative boundary of that region. Hence their Omega integrals agree. The chosen original radius R_sph>2b gives a root-preserving target contraction from Y*=A+b(nu+i t) to A on the whole real sphere: Re q>=R_sph^2-2b R_sph>0. At A the outward sphere with its positive root has index 1. Therefore

integral_(Z_out) Omega=1.                             (I3)

Finally, the actual accepted chain identity is

Gamma_g=Z_out+Xi_mu+partial J_mu^-.

All roots and sides in this equation are the original compatible ones. Closedness of Omega and (I2)-(I3) give

integral_(Xi_mu) Omega=-1.                            (I4)

This proof uses the completed old soft-graph and left-region calibrations and their exact root histories. It does not infer an index merely from the nonzero physical period. Both wall versions give the same answer. The two physical phase periods remain I_sigma(Xi_mu)=-U_sigma^G; Omega is an additional topological test, not a substituted physical Green field.

For a moving target and a complete continued source chain, use the same relative-coordinate map on the actual three-chain in source-target parameter space. Its root is nonzero throughout each paid overlap. Stokes again preserves (I4). Thus this also covers a sequence of finite target windows and full accumulated compensations. It does not cover a projected replacement that crosses q=0 or discards a side; those are precisely forbidden shortcuts.

## 3. Necessary negative-b cost and the failed arc repair

By (I1), a closed continued Xi cannot avoid beta=0. Therefore, for every target actually reached by the full class, at least one retained source point satisfies

b_s=B_t,  Re b_s=Re B_t,  s_s^2=R^2!=0.              (I5)

Whenever Re B_t<0, some part of the full carrier must reach at least that negative real b depth. In particular a proposed source history wholly contained in Re b_s>Re B_t is impossible for this class, irrespective of how its charts are switched. For a fixed strip Re b_s>-delta, the whole class cannot remain in that strip at a target with Re B_t<=-delta. This is a necessary condition for that strip proposal, not a no-go for the full actual atlas, which includes other charts.

The pointwise a-chart arc was as follows. Near an axial initial point with b_s=-d, q-s^2=g d and g=2(b-h)>0, one can rotate b_s-B_t=d exp(i phi) from -d to +d. Then a_s=A_t+g exp(-i phi), and at the endpoint-scale crossing its real part remains positive. This does remove a pole for that individual source trajectory at O(d) transverse cost.

It cannot remove the poles for the entire closed Xi. If it did, the resulting complete cycle would contradict (I1)-(I4). A full construction must instead retain the beta=0 faces or an explicitly accounted compensation carrying the same index. This is the first exact failed implication of the arc attempt: pointwise pole detours do not assemble into an everywhere beta!=0 closed representative of the original class. No change of Green root or omission of seams repairs it.

## 4. The mandatory faces are already present on the actual soft wall

At Y*, B_t=0. On the original soft right cap,

a_s=h+theta_e-i xi, b_s=h-theta_e+i xi, s_s=eta.

Thus beta=0 means xi=0 and theta_e=h. The defining quadratic of the softplus function gives exactly

d=b-h+epsilon_cap^2/(4h),
eta^2=(b-h)epsilon_cap^2/(2h)+epsilon_cap^4/(16h^2),   (I6)

together with the actual real wall equation P(A+h nu+eta l)=-mu. Near the axial wall point h_mu, write h=h_mu(eta). Since P_h>0, this is a real analytic graph. Setting eta=epsilon_cap z and passing to epsilon_cap=0 gives

z^2=(b-h_mu)/(2h_mu)>0.

The two roots are simple; the implicit function theorem gives both actual small-cap intersections for every sufficiently small admitted positive original cap. No root scan or generic intersection assertion is used. At each such point q=eta^2>0 and the physical root is R=|eta|. In particular these are not q=0 incidences, not source-Q projection roots, and not zeros caused by characteristicity chi.

For an arbitrary originally fixed admitted cap, (I4)-(I5) still proves a beta=0 point without relying on the small-cap expansion. Equation (I6) remains the exact membership test wherever h>0. The calculation does not change the frozen cap size.

## 5. One justified same-object repair: retain beta=0 in the b chart

At any actual point of (I6), fix its original a_0=2h>0, s_0=eta!=0 and original R_0=|eta|. The b chart has the exact trajectory

a_s(B)=a_0, b_s(B)=B_t(B), s_s(B)=s_0.                (I7)

Then q_B=s_0^2 and R=R_0 along the moving center. It starts at the correct original point. The denominator for the b chart is a_0-A_t(B): at B=b it is -2(b-h)!=0; on the C0!=0 real postcontact path its imaginary part is -w(B)!=0. Hence it has a positive lower bound on the entire compact original interval. A sufficiently small actual patch around this point has a well-defined common b-chart map on that interval, with its same original roots; no source-coordinate square root is introduced.

For an initial neighboring source (a_0,b_0,s_0), the exact patch formula is

b_s(B)=B_t(B)+(a_0-A_t(b))b_0/(a_0-A_t(B)),
a_s(B)=a_0, s_s(B)=s_0.                              (I8)

Its source-domain payment remains substantive. Claiming that (I7) is paid for all B merely because the boundary atlas has a positive collar would repeat the original error. The accompanying BOUNDARY_LEAF_ATLAS_AND_REQUIRED_FACE.md supplies the new actual boundary charts and the exact collar test. If that test fails to be established, (I7)-(I8) remain root-preserving formulas with an unpaid source trajectory, not a new carrying interval.

## Scope, dependencies and first unpaid implication

Dependencies actually used: proof2 sections 0--3 of the embedded C149 review001 calibration, and E6--E10 of its review002 cap/left-region construction. Those full sections were read and are retained immutable; their exact source SHA-256 is 1087225c5822841937956ae63727845133899775b2c2b9868f519f988bedc676. C0!=0 is needed for the stated whole-interval b-chart denominator fact; endpoint index (I4) itself uses no such condition. The new whole-boundary field consequence uses the new review004 source theorem as author research pending its own adjudication, not an already inherited verdict.

The first unpaid implication is actual source-field coverage of the complete index-carrying beta=0 faces and their neighboring patches through the original interval, followed by their common gluing to every other face and side. Formula (I1) is an explicit finite computation reproducible by exterior differentiation; no external theorem is imported.
