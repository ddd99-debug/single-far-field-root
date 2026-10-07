# Exact static input-sensitivity countertest with two independent phases

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE nonauthor physics-review lane. Required model/reasoning: gpt-6-astra/ultra; effective backend UNVERIFIED. The complete phase080 COMMON_INPUT, new terminal_stage_20260926f USER_ATTACHMENT and exact original input were read before this analysis. No C086 author candidate was read. The strengthened l=1 test was suggested by the root after this reviewer's independent radial test. This file is therefore REVIEWER-AUTHORED AUXILIARY MATHEMATICS, requiring a separate reviewer if carried. It is not this reviewer's approval of an author proof.

## Statement and precise scope

At every fixed original k>0 there are two explicit distinct legal smooth balls and one explicitly specified entire COMPLEX auxiliary incident wave for which the actual full outgoing scattered fields agree, are nonzero, and the actual total field has two complex-linearly independent restrictions U and conjugate(U) on the fluid annulus between the balls. The complete annular Dirichlet eigenspace at k² has dimension exactly three. The actual phase has winding one and a nonzero tangential current.

These SAME two balls have DIFFERENT complete far fields for EVERY coefficient-one traveling plane exp(ik x·d), including the original fixed d. This is proved by one exact nonzero angular projection of the actual plane response; no approximate radius or truncated matching is used.

Thus positivity/reciprocity, full Cauchy relations, two independent phases, complete whole walls and nonzero outgoing scattering do not together provide an incidence-independent static exclusion. A proof for the original target must use an additional property of its traveling plane. This is an auxiliary countertest to a possible proof bridge, NOT an original counterpair and NOT a theorem about arbitrary retained C.

## Elementary formulas and exact radii

Use t>0 and

    j1(t)=sin(t)/t²-cos(t)/t,
    y1(t)=-cos(t)/t²-sin(t)/t,
    h1(t)=j1(t)+i y1(t)=-exp(it)(t+i)/t².

Direct differentiation verifies r''+2r'/t+(1-2/t²)r=0 for j1 and y1. Their Wronskian is j1 y1'-j1' y1=t^-2. In particular h1 has no positive-real zero; indeed |h1(t)|²=(1+t²)/t⁴.

Put psi(t)=t-arctan(t). Since arctan(1/t)=pi/2-arctan(t), an unwrapped argument of h1 is 3pi/2+psi(t). Therefore the actual Dirichlet scattering coefficient for a unit regular l=1 radial input is

    c1(t)=-j1(t)/h1(t)
         =-(1+conjugate(h1(t))/h1(t))/2
         =(exp(-2i psi(t))-1)/2.                         (1)

The unwrapped Hankel phase 3pi/2+psi(t) is strictly increasing because

    psi'(t)=t²/(1+t²)>0,
    psi(0+)=0,   psi(t)→infinity.

Define beta as the unique positive real solution

    beta-arctan(beta)=1+3pi/4=psi(1)+pi.                (2)

Existence, finiteness and uniqueness follow from those exact properties. Equation (2), beta>1 and arctan(beta) between pi/4 and pi/2 give

    1+pi < beta < 1+5pi/4.                             (3)

No floating-point approximation is the definition of beta. Set

    a=1/k,   b=beta/k,   D_a=B_a(0),   D_b=B_b(0).

These bounded open balls have complete analytic boundaries and connected exteriors. Their common exterior is r>b. Their filled union is the connected closed ball r<=b, their retained external common material is C=empty, and the true individual fluid defect for D_a is the annulus a<r<b. Nothing is deleted or reinterpreted in these domains.

## Actual fields and complete boundary conditions

Choose fixed orthogonal coordinate axes e1,e2. Write theta=x/|x| and Y(theta)=theta_1+i theta_2. This is an unnormalized complex degree-one spherical harmonic: its angular Laplacian is -2Y. The auxiliary incident field is

    v(x)=j1(k|x|)Y(x/|x|).

It is an entire Helmholtz solution: j1(t)=t/3+O(t³), and its full Taylor series contains only odd powers, so j1(kr)(x1+i x2)/r has a convergent power series in Cartesian coordinates. It is not a plane wave.

For any radius R>0 its actual sound-soft total field is

    U_R(x)=[j1(kr)+c1(kR)h1(kr)]Y(theta), r>=R.        (4)

The radial equation proves Helmholtz in the entire exterior, (1) proves zero trace on the WHOLE physical sphere, and h1(kr) is outgoing. Thus the scattered part is outgoing and ordinary exterior Dirichlet uniqueness identifies (4) as the actual solution. The normal density is the actual derivative

    q_R(theta)=k[j1'(kR)+c1(kR)h1'(kR)]Y(theta),       (5)

not a chosen density in a first-kind equation. The Wronskian gives the radial factor in (5) as -ik/[(kR)²h1(kR)], which is nonzero.

By (1)-(2), c1(beta)=c1(1)=:c. Also 0<psi(1)=1-pi/4<pi, so c is nonzero. Consequently U_a and U_b are the SAME expression on r>b, with identical values, gradients, full Cauchy data on every outer sphere, and complete outgoing far field

    f(theta)=-(c/k)Y(theta) != 0.                     (6)

Here h1(kr)=-exp(ikr)/(kr)+O(r^-2), fixing the sign and normalization. No active source, nonphysical density or partial angular match was introduced. All physical walls have been checked.

For an outer sphere r=R>b, these common traces also obey exactly

    g-Lambda_out f_trace=partial_r v-Lambda_out v.

Thus the two complete interior Cauchy relations really intersect the affine outgoing relation for this NONZERO forcing. Indeed the explicit forcing on the outer sphere is -ik Y/[(kR)²h1(kR)], by the same Wronskian. This conclusion does not depend on choosing a single-valued interior DtN at a possibly resonant frequency.

## Two phases, whole-wall sources and exact multiplicity

Set

    F(t)=j1(t)+c h1(t),
    R(t)=j1(t)y1(1)-j1(1)y1(t).

Then F(t)=i R(t)/h1(1), with R real. The argument formula for h1 shows

    R(t)=|h1(t)| |h1(1)| sin(psi(1)-psi(t)).

It is nonzero on 1<t<beta and zero exactly at the endpoints in that closed interval. Those endpoint zeros are simple by the Wronskian or ODE uniqueness. Hence F has one constant radial phase, but the WHOLE field does not: Y has two independent real angular parts. If alpha U_a+gamma conjugate(U_a)=0 on the annulus, divide by the nonzero real R(t). The resulting relation between theta_1+i theta_2 and theta_1-i theta_2 forces alpha=gamma=0. Thus the two complex vectors are independent, equivalently the two real phases are independent after a fixed phase rotation.

Away from the axis and endpoint spheres, the phase winds once around the e3 axis. In Cartesian coordinates its actual current is

    Im(conjugate(U_a) grad U_a)
       =|F(kr)|²(-x2,x1,0)/r²,

which is nonzero and tangent to azimuthal circles. The current is zero on both whole zero walls. It is therefore not enough to replace 'two phases' by 'nonzero current' in a proposed incidence-independent exclusion.

For completeness the complete defect multiplicity can be determined exactly. In dimensionless radius t, spherical harmonic degree l reduces the Dirichlet problem to

    -z''+l(l+1)t^-2 z=lambda z,
    z(1)=z(beta)=0,

with z=t times the radial field, and physical eigenvalue k² corresponds to lambda=1. Degree one has a real eigenfunction z=tR(t) with one strict sign in the interval. The ground-state identity

    integral(|v'|²+(2/t²-1)|v|²)
       =integral z² |(v/z)'|² >=0

holds first for compactly supported smooth v by integration by parts. Density extends the nonnegative quadratic form to H0¹. Since z itself is a nonzero Dirichlet eigenfunction, lambda=1 is the lowest degree-one eigenvalue. Its radial eigenspace is one-dimensional by uniqueness for the second-order ODE with a fixed initial derivative.

For l>=2, the extra potential [l(l+1)-2]/t² is bounded below by the positive number [l(l+1)-2]/beta². Hence no such channel has eigenvalue1. For l=0 the eigenvalues are (n pi/(beta-1))². The exact interval (3) puts the first below1 and every n>=2 above1. Thus only degree one contributes, with its full angular multiplicity three:

    dim_C E_k({a<r<b})=3.                              (7)

Let W_a,W_b be the actual total fields extended by zero into their OWN balls. Their compact difference w=W_b-W_a is -U_a on the annulus and zero elsewhere. Distributional integration by parts, with material-to-fluid normals, gives exactly

    (Delta+k²)w=q_b dS_(r=b)-q_a dS_(r=a).             (8)

Both densities are the nonzero actual expressions (5), and both complete original spheres are retained. This source is nonzero; it is not an eigensolution on a containing ball. Its outgoing radiation and pairings with entire Helmholtz tests vanish because w is compactly supported. This supplies a concrete full-wall source cancellation with actual densities and nonzero scattering, not merely a free nonradiating source.

## Tested alternative: the ORIGINAL plane separates the same balls

For any fixed original d, the angular mean of exp(ik r theta·d) is j0(kr)=sin(kr)/(kr), by integrating exp(ikr s) over -1<s<1. Rotational averaging of the actual ball solution therefore has this l=0 incident part. Its radial outgoing coefficient is

    c0(t)=-j0(t)/h0(t)=(exp(-2it)-1)/2,
    h0(t)=-i exp(it)/t.                                (9)

If the two complete original-plane far fields agreed, their l=0 projections would agree, hence c0(beta)=c0(1). Equation (9) would require beta-1 to be an integer multiple of pi. The strict interval pi<beta-1<5pi/4 proves this impossible.

Thus the same exact pair that defeats an incidence-independent two-phase argument is distinguished by the actual prescribed plane. The argument uses its actual nonzero l=0 component and exact physical response. It is not a numerical finite-mode equality or an assertion that a projected equality implies full equality.

## Initial radial test and why the stronger version matters

Before the root's suggestion, the reviewer derived the simpler pair b=a+pi/k for incident j0(kr). Its actual total field is

    U_a(r)=exp(-ika)sin(k(r-a))/(kr),

which coincides with U_b for r>b. Taking ka=pi/4 gives nonzero scattered coefficient (exp(-2ika)-1)/2. Complete Cauchy data and all walls agree for this auxiliary illumination, but the radial field has constant phase. The original plane separates that pair in its degree-one channel, since for x>0

    j1(x)y1(x+pi)-j1(x+pi)y1(x)=pi/[x²(x+pi)²]>0.

The stronger test above removes the constant-global-phase weakness, retains nonzero outgoing scattering, and fixes an exact complete spectral multiplicity. It still does not replace the original incidence.

## Arbitrary retained background: exact limit of a positivity argument

The examples take C=empty, an allowed subcase for a purported universal incidence-independent mechanism. They do NOT authorize deleting C from an original pair. For a genuine hypothetical one-active same-plane pair with arbitrary retained C, its actual compact difference w and source zeta in K obey Lw=zeta; w vanishes near C. If G_C is the complete outgoing Dirichlet Green operator for that C with LG_C=-delta, exterior uniqueness gives

    G_C zeta=-w.

All feedback from C is included in G_C. The radiation identity is

    Im <zeta,G_C zeta>=k ||(G_C zeta)^infinity||²=0.

Here <zeta,v> means the pairing conjugate-linear in zeta, formally integral conjugate(zeta) v. The identity follows by the imaginary Green formula for LG_C zeta=-zeta and is valid in the H^-1/H1 pairing for actual surface sources. It is positive semidefinite, not coercive on this signed two-wall source class. Strict positivity at a point-source diagonal does not remove its compact-source nullspace. This is an automatic consequence of the hypothesized pair, not a new static necessary condition or a proof that a pair exists. Values in hidden fluid are retained through the actual W_j; they are never equated merely because the external far fields agree.

## Sources, historical exposure and first unsupported arrow

Native theorem searches were executed and their actual returns saved in EARLY_SEARCH_1_RAW.json, EARLY_SEARCH_2_RAW.json and L1_SEARCH_RAW.json. None supplied a directly applicable result; no returned snippet or unrelated theorem is a premise.

The NIST DLMF primary reference, https://dlmf.nist.gov/10.49, equations 10.49.3, 10.49.5 and 10.49.6, supplies the elementary explicit spherical-Bessel formulas and their definitions. The source context was read; the formulas, radial equation, Wronskian and coefficients needed here are explicitly derived or directly differentiable above, rather than imported scattering theorems. DLMF_WEB_RAW.json preserves the actual retrieval. No external-paper theorem is used.

Native memory was searched for the precise mechanism. The retrieval exposed historical full-proof records as well as nearby tests; this reviewer does not claim pristine blindness. Exact-string inspection of returned records did not locate the present t-arctan(t), j1/h1 finite nonzero-load construction. It DID locate antecedents: C082 B2's complex degree-two entire zero-scattering old-wall example with phase winding, and an older real degree-one zero-scattering shell example with multiplicity three. These are credited, not claimed new. This test's additional explicit content is the nonzero outgoing phase load, exact monotone phase-selected radii, and exact original-plane separation of those same endpoints. It is not claimed mathematically novel in the literature.

First unsupported ORIGINAL arrow: none of these auxiliary intersections proves an intersection for the fixed affine forcing b_p of the coefficient-one traveling plane. Conversely, the exact tested plane separation is confined to these spheres and does not exclude an arbitrary unchanged single-active pair with retained C.

Useful next check for a candidate static proof: identify its first step that uses the full traveling-plane forcing, beyond selfadjointness, radiation positivity, complete walls, nonzero outgoing scattering and the existence of two independent phases. Test that precise step on (1)-(9), preserving which hypotheses change. If this reviewer-authored diagnostic is carried, obtain a separate full review; this lane must not self-approve it.

Terminal verdict: CHECKPOINT
