# C081 A2: a current-wall quadrupole, its physical phase law, and its first nonlinear obstruction

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Mathematical model requested gpt-6-astra/ultra; hidden backend identity UNVERIFIED. This is a bounded author-side support result, not an independent verifier result. No other current task draft was read. No verifier, descendant, Git, Goal or service action was performed.

## Exact scope and dependencies

The original input is `data/c018_original/C018_NATIVE_LEAD_001.md`. Its fixed single coefficient-one plane wave, outgoing scattered field, complete complex far field and arbitrary original obstacle class are unchanged. This file studies one explicit admissible construction family starting at the actual SECOND Bernstein endpoint. It does not prove original uniqueness or a counterpair.

Read dependencies: `phase_075/COMMON_INPUT.md`; `phase_074/SUBMITTED_STATEMENT_REQ2.md`; the carrying geometric, outgoing multiplier, fixed-domain existence/regularity/uniqueness and shape-differentiation arguments in `phase_074/SUBMITTED_PROOF_REQ2.md`, specifically Sections 0,1,2,4 and Appendices F0/F; `resp2_structured.json`; the standard-library outgoing fitting source in `finite_bernstein_response_fixed_geometry.py`, `finite_bernstein_response.py`, `updated_finite_response.py`; and `REPRO.md`. A first whole-proof retrieval was truncated, followed by targeted reads of the carrying sections. Other displayed old spherical formulas were read but are not the derivative used here. The old spherical Hessian computation and its detailed Section6 certificate are not imported. No assertion from REQ4 or the excluded C080 sphere-based nonzonal line is a premise.

Four actual arXiv theorem searches and a web fallback were performed. Complete raw theorem-search responses are `ARXIV_SEARCH_RAW.json` and `SYMMETRY_SEARCH_RAW.json`. The searches returned small-perturbation boundary-measurement results with extra spectral assumptions, and unrelated transmission/elastic statements. No retrieved theorem is imported. The identities below are derived from the actual PDE and fixed-domain foundations, rather than an unexamined search statement.

## 1. Frozen starting geometry and new real direction

Work first at k=1,d=e3 and centers c±=±2e3. Let B_j^8(s)=binom(8,j)s^j(1-s)^(8-j), and

    rσ,0(mu)=6+sum_(j=0)^8 betaσ,j B_j^8((mu+1)/2).

The exact coefficient strings, interpreted as decimal rationals, are

    beta+=[-0.03787222063511271,0.8769244502230195,-0.2,-0.2,-0.2,-0.2,-0.2,-0.2,-0.2],
    beta-=[-0.2,0.6123484839476737,-0.2,-0.2,-0.2,-0.2,-0.2,1.6397690588037537,1.8].

Set, using the usual Legendre polynomials P_j,

    A+=(59 P0-42 P1+19 P2+P3-11 P4)/100,
    A-=(-59 P0+39 P1+24 P2-78 P3+35 P4)/100,
    Hσ(mu)=(1-mu²)Aσ(mu),
    vσ(omega)=Hσ(omega3)cos(2phi)
             =(omega1²-omega2²)Aσ(omega3).

This is a globally real-analytic real radial velocity, smooth at both poles. Define the actual walls

    Xσ,t(omega)=cσ+[rσ,0(omega3)+t vσ(omega)]omega.                 (1)

The two direct scattering problems remain independent. Every direct/derivative field for side σ is solved on the whole exterior of its own wall. The opposite wall is never used as an interior trace. Let Uσ,t be the actual total field for exactly exp(ix3), and fσ,t its whole far field.

The rational direction was selected after a diagnostic ten-dimensional second-variation calculation at these actual current walls. Its ten coefficients are now fixed; changes in spectral resolution never refit the geometry or the direction.

For the originally fixed k,d choose an orientation-preserving orthogonal R with Re3=d, and set D_phys=k^(-1)RD. Then U_phys(x)=U(kR^T x) has incident part exp(ik x dot d), still with coefficient one, and its outgoing far field is k^(-1)f(R^T hat_x). This follows by substituting into the PDE and the outgoing expansion. Thus all full-data equalities and all the phase restrictions transform back exactly; no incident amplitude or measurement has been changed.

## 2. Exact admissibility and finite material budget

For every |t|<=2 the walls (1) bound distinct admissible real-analytic obstacles. Each individual exterior is connected, each closure lies in B10, and each Pσ=closed B_(1/4)(σ(15/2)e3) is inside its own obstacle and outside the opposite closure. The boundaries have reach greater than 1/60. For the path t from 0 to 2, the integral of maximum material speed is less than 501/250. No assertion that the old B_(7/2) and union-B5 auxiliary core conditions persist throughout this longer path is made or needed for original admissibility.

Here are reproducible exact bounds, not sampled geometry. `exact_geometry.py` uses only rational arithmetic. It converts the polynomial rσ,0±2Hσ to Bernstein coefficients on [-1,1], then performs eight dyadic de Casteljau subdivisions. Convex-hull bounds give

    39/10 < rσ,0(mu)+t Hσ(mu)s < 8,
          -1<=mu,s<=1, |t|<=2,                                 (2)
    sup_mu |H+| < 614/1000,
    sup_mu |H-| < 501/500.                                      (3)

The exact numerators and denominators are in `EXACT_GEOMETRY.json`; the displayed floats in that file are explanatory only. The extrema in s,t occur at rσ,0±2Hσ, so the polynomial check covers the whole parameter interval and all azimuths. Positive radial functions about each own center give embedded one-sided smooth walls and connected exteriors: follow an outward ray from that center and then a sphere enclosing the body. Equation (2) also gives |Xσ,t|<2+8=10.

For a point y of Pσ, in coordinates centered at cσ, its radial distance is at most 23/4. Its polar angle satisfies

    1-mu² <= ( (1/4)/(11/2) )² =1/484.

This follows by considering the tangent cone to the radius-1/4 ball whose center has distance 11/2. Since sum|A-,j|=47/20 and the plus sum is smaller, on every such ray the radius in (1) is at least

    29/5 - 2(47/20)/484 >23/4.

Thus every point of Pσ remains strictly inside its own solid. Its distance from the opposite center is at least 37/4, whereas (2) bounds the opposite radius by 8. These fixed balls prove distinctness without a limiting argument.

For completeness a crude uniform reach bound is explicit. On a unit-speed great circle, the old Bernstein radius satisfies |r0'|<=8 and |r0''|<=64, as in the carrying geometric proof. For v=(omega1²-omega2²)A(omega3), the elementary bounds |q|<=1, |q'|<=2, |q''|<=4, |mu'|,|mu''|<=1, and the degree-at-most-four Legendre derivative formulas give

    |A|<=47/20, |A'|<=929/100, |A''|<=2817/100,
    |v'|<14, |v''|<85.

Consequently |r'|<36, |r''|<234 and |X''|<234+72+8=314 throughout |t|<=2. For distinct surface points X(omega),X(eta), let s be the shorter great-circle distance. Their chord is at least (39/10)|omega-eta| >= (39/5)s/pi. Orthogonality of the normal to X' and twice integrating the X'' bound give

    |nu_X dot (X(eta)-X(omega))| <=157 s².

Hence

    |X(eta)-X(omega)|² / [2|nu_X dot(X(eta)-X(omega))|]
       >=4(39/10)²/(314 pi²) >1/60.

If a point at distance less than 1/60 had two nearest surface points, subtracting its two equal squared distances and using its normal displacement at either minimizer would contradict this inequality. This proves the reach assertion directly. Finally (3) gives the material cost bound 2 sup|v|<501/250. All lengths and this cost divide by k after the original exact rotation/scaling normalization.

## 3. Current physical first and second radial derivatives

At each current wall abbreviate U=Uσ,0, r=rσ,0, q(mu)=U_r(r(mu),mu). All quantities include the actual scattering correction for that current wall; q is not a sphere trace.

The actual first Eulerian derivative w and second derivative z exist locally. To justify this, extend the radial velocity to a smooth compactly supported ambient field, fixing an enclosing sphere. Pull back the truncated outgoing variational problem by the resulting local diffeomorphism. The coefficients depend analytically on t in the bounded operator norm. The current fixed operator is invertible by the reproduced outgoing uniqueness/Fredholm argument, so its inverse depends analytically in a neighborhood of t=0 by a Neumann series about that inverse. Local elliptic regularity then differentiates the complete inner trace and the far field. This is a current smooth-obstacle argument; no separated spherical inverse is used and no global inverse radius is asserted.

Differentiating exactly U_t(c+[r+t v]omega)=0 gives the full boundary equations

    (Delta+1)w=0,  w|Gamma=-v U_r,  w outgoing,
    (Delta+1)z=0,  z|Gamma=-2v w_r-v² U_rr,  z outgoing.         (4)

The radial coordinate line in (1) has zero material acceleration. Its actual normal speed is h=v(omega dot nu), and U_r=(omega dot nu)partial_nu U because the entire trace U is zero. Thus the first equation is exactly the usual real physical source -h partial_nu U. Replacing U_r by partial_nu U without this factor would be wrong.

The old spherical identity U_rr=-2U_r/r is also wrong here. An explicit current-wall replacement follows from differentiating U(r(mu),mu)=0 and using the axisymmetric Helmholtz equation. With q'=d_mu[U_r(r(mu),mu)],

    [1+(1-mu²)r'²/r²] U_rr
      = [2(1-mu²)r'/r²] q'
        -[2/r-(1-mu²)r''/r²+2mu r'/r²]q.                     (5)

Indeed U_mu=-r'q, U_mumu=-r''q-2r'U_rmu-r'²U_rr, and U_rmu=q'-r'U_rr. Substituting these three relations in the PDE proves (5), including its signs. The derivative q' and the two geometric derivative terms are genuine current-wall contributions.

## 4. Exact azimuthal selection and real relative phase

Because the starting obstacles and coefficient-one incidence are invariant under rotations about e3, uniqueness implies Uσ,0 is axisymmetric. The whole outgoing solution operator on either current wall commutes with those rotations and reflection phi -> -phi. Thus for v=H cos(2phi),

    wσ(r,mu,phi)=Wσ(r,mu)cos(2phi).

Consequently J(t)=||f+,t-f-,t||² satisfies J'(0)=0 exactly. This is not stationarity in all real directions: the first response simply lies in the m=2 sector while the current residual Delta2 lies in m=0.

Projecting the second equation of (4) onto m=0 gives the actual whole-wall source

    zσ,0|Gammaσ =-Hσ partial_r Wσ -(Hσ²/2)Uσ,rr.               (6)

The same unaveraged source contains an m=4 component. Both terms in (6) must be retained. The current exterior outgoing operator must be used again to propagate (6) to infinity.

Let aσ(mu) denote the m=2 amplitude of wσ^infty, already in global coordinates, and bσ(mu) the m=0 amplitude of zσ^infty. Then

    J''(0)=2pi integral(|a+|²+|a-|²-2Re(a+ conjugate(a-)))dmu
              +4pi Re integral conjugate(Delta2)(b+-b-)dmu.   (7)

Now rotate only the minus velocity by the actual physical angle alpha about e3, replacing cos(2phi) by cos(2(phi-alpha)). The zero-mode second source (6) is unchanged, while the first-field cross pairing gains cos(2alpha). Therefore

    J_alpha''(0)=C0+C1 cos(2alpha),                            (8)
    C0=2pi integral(|a+|²+|a-|²)dmu
            +4pi Re integral conjugate(Delta2)(b+-b-)dmu,
    C1=-4pi Re integral a+ conjugate(a-)dmu.

This proves that a physical rotation is a real phase control with one cosine parameter. It cannot independently rotate the complex value of a wall source, nor choose different phases at different mu. The best second-order relative rotation is aligned or antialigned unless C1=0.

There is also an exact finite parity check: simultaneously changing t to -t rotates both walls by pi/2 about e3. Since the incident wave and surface measure are unchanged, J(-t)=J(t). Thus all odd derivatives of the actual full norm-square vanish wherever the local analytic expansion is taken at t=0. This provides a consistency test for the computation; it supplies no bound on the first omitted even coefficient.

Translation is included: if local center-coordinate far fields use incident exp(ir mu), their global amplitudes are multiplied by Eσ(mu)=exp(i cσ,3(1-mu)). These factors are retained in all code and in (7)–(8).

## 5. The exact finite-amplitude phase constraint and first new matching burden

For every fixed legal t in [-2,2], the actual geometry (1) is invariant under phi -> -phi and phi -> phi+pi. Its actual global far field has a convergent cosine expansion

    fσ,t(mu,phi)=sum_(a>=0) Fσ,a(t,mu)cos(2a phi).

The coefficients are smooth; the statement can also be interpreted directly by L2 orthogonal projection. Rotating the whole minus obstacle by alpha about e3 leaves its center and the incident wave unchanged. Outgoing uniqueness gives f-,rot(mu,phi)=f-,t(mu,phi-alpha). Orthogonality now proves the exact full-mode identity

    J(t,alpha)=2pi integral|F+,0-F-,0|² dmu
      +pi sum_(a>=1) integral[|F+,a|²+|F-,a|²
                    -2cos(2a alpha)Re(F+,a conjugate(F-,a))]dmu.  (9)

No finite angular cutoff is present in (9). A single relative rotation controls mode a through cos(2a alpha), so phases for different modes cannot be chosen independently. The axisymmetric mismatch is entirely invariant under the relative rotation. Moreover every summand is nonnegative by its original squared-norm interpretation.

For full far-field equality, the rotated minus field's sine coefficients must vanish against the plus field's sine-free expansion as well. Exactly, for every a>=1,

    F+,a = cos(2a alpha) F-,a,
    sin(2a alpha) F-,a =0,
    F+,0=F-,0,                                                (10)

as complex functions of mu. Equivalently in the signed Fourier convention one needs Fhat+,m=e^(-im alpha)Fhat-,m for all signed m. Equation (10), not a phase optimized scalar norm, is the whole-data matching constraint.

Thus the first nonlinear physical burden is already visible: an m=2 velocity changes the desired m=0 data only at order t², while it normally produces a new m=2 mismatch at order t and an m=4 mismatch at order t². A negative total Hessian is compatible with this radiation burden but does not eliminate it. Any accumulated correction must solve all these complex functional constraints jointly while its real walls remain admissible.

### 5.1. A further exact phase exclusion for this physical family

For every t!=0 in [-2,2], an exact equality between the plus far field and an alpha-rotated minus far field requires alpha/pi to be rational. More strongly, outside a finite, presently unlocated set of amplitudes, such an equality requires alpha to be a multiple of pi/2. This excludes continuously tunable relative phase as an endpoint degree of freedom; it does not exclude the aligned or sign-reversed candidates.

First prove the continuous-symmetry implication without assuming inverse uniqueness. Let D be any admissible smooth obstacle for incidence exp(ix3), and suppose its actual far field is axisymmetric. Write L=x1 partial_x2-x2 partial_x1. Since L commutes with Delta+1 and L exp(ix3)=0, LU is outgoing in G_D with far field Lf=0. Rellich and connectedness give LU=0 everywhere in G_D. On the whole smooth boundary, tangential derivatives of U vanish, so

    0=LU=(Lx dot nu)partial_nu U.

If Lx dot nu were nonzero at one boundary point, it would remain nonzero on an open patch, forcing both U and partial_nu U to vanish there. Extend U by zero into D across that patch. Integration by parts shows its distributional Helmholtz equation has neither a trace double layer nor a normal-derivative single layer on the patch, hence it solves Helmholtz weakly across the patch. Interior elliptic regularity/analyticity and unique continuation from the interior zero open set force U=0 locally outside and then throughout the connected exterior. This contradicts its coefficient-one incident plane plus outgoing scattered field: -exp(ix3) is not outgoing. Thus Lx dot nu=0 on every boundary component, which makes the rotation vector field tangent to the boundary and its complete rotation flow preserve D. In particular, the explicitly nonaxisymmetric walls (1) at t!=0 cannot have axisymmetric far field.

Now suppose equality after the relative rotation alpha. Each unrotated field is even in phi. Equations (10) show that sin(2a alpha)F-,a=0 for every a>=1. If alpha/pi is irrational, each sine is nonzero, forcing all nonzero azimuthal coefficients of the minus field to vanish. Its far field would be axisymmetric, contradicting the preceding argument. This proves the rational-angle necessity for every nonzero t.

To prove the finite-exception strengthening, let B(t)=F-,1(t,.) in L2[-1,1]. It is real analytic in t on an open interval containing [-2,2], by the same local pulled-back outgoing inverse argument at each legal real t. Positivity of the radii persists a little beyond the closed interval. At t=0, B=0, but B'(0) is nonzero. Otherwise the m=2 outgoing first derivative would have zero entire far field, hence would vanish by Rellich; its boundary source -H- U-,r would vanish. H- is nonzero on an open meridian interval and omega dot nu>0 on the radial wall, so partial_nu U- would vanish on an open wall patch, giving the same contradiction by Cauchy continuation. Thus B'(0)!=0. Choose a bounded scalar linear functional ell with ell(B'(0))!=0. The scalar real-analytic function ell(B(t)) is not identically zero, so its zeros on the compact interval [-2,2] are finite. The zero set E={t:B(t)=0} is a subset of these zeros. For t outside E, the a=1 sine equation in (10) implies sin(2alpha)=0, proving alpha in (pi/2)Z. The set E is neither computed nor assumed empty; this is an exact qualification, not a hidden genericity hypothesis on the original target.

## 6. Executed current-wall diagnostics and complete failures

Except for the explicitly identified exact point certificate (12), response numbers in this section are unvalidated binary64 outgoing trial calculations. They are not actual-field enclosures or a finite-mode endpoint. Sources, coefficients, exact geometry strings and raw logs are retained. The geometry computation of Section 2 is exact rational arithmetic.

`actual_m2_hessian.py` recomputes the entire current total field separately on each beta2 wall. It factors current whole-meridian outgoing systems in sectors m=0 and m=2, solves ten real controls H=(1-mu²)P_j, j=0,...,4, and computes both pieces of (7). It does not substitute the spherical base derivative. At M=48,Q=144 and M=72,Q=240 the minimum coefficient-space eigenvalue is approximately -24.796207162659. Agreement is a diagnostic only.

For the fixed rational direction of Section 1, `RATIONAL_DIRECTION_PHASE.json` gives

    first positive term at alpha=0:       61.3503031504735,
    self part of that term:               85.0695219704594,
    cross cosine coefficient C1:         -23.7192188199859,
    second-source pairing:             -107.506153628854,
    J'' at alpha=0:                      -46.1558504783804,
    J'' at alpha=pi/4:                   -22.4366316583945,
    J'' at alpha=pi/2:                     1.2825871615913.

The relative physical angle is alpha; code labels `theta` are 2alpha. Rotating one quadrupole by pi/2 reverses the second-order conclusion in this diagnostic. It would be incorrect to erase the positive first-field term or give the second source an artificial adjustable complex phase.

`actual_m2_finite.py` then constructs an order-eight outgoing Taylor trial on the genuine finite walls (1). If u_n is the t^n coefficient of the actual solution, the exact boundary recursion is

    u_n|Gamma0 =-sum_(s=1)^n [v^s/s!] partial_r^s u_(n-s)|Gamma0,   (11)

where u_0 is the actual total field and every u_n, n>=1, is outgoing. The diagnostic implements (11) with current fitted fields, retaining all generated azimuthal sectors up to order eight. Its entire trial far field, not a list of selected moments, is integrated. Its whole-wall error is only sampled, not certified.

At t=1/4 it reports trial full norm 15.1067479972; the two sampled wall traces are about 1.86e-10 and 1.01e-7. At t=1/2 the norm is 14.9778281754, but the minus trace grows to 1.67e-4. At t=1 the norm is 14.6152706043 while the minus trace is 1.22408. Thus extrapolating the attractive scalar norm to a physical finite step fails already in the executed wall test. No claim of divergence of the exact Taylor series follows: truncation, finite fit and their amplification are all present.

An independent repair, `actual_m2_direct.py`, fits an outgoing field directly on the actual two-variable moved boundary, coupling every retained cosine sector through that boundary. It does not use recursion (11). At M=40,Q=96 and a<=8 (physical m<=16), t=1/2 gives 14.9778281350 with independent sampled traces about 1.72e-7 and 2.84e-6. At t=1 it gives 14.6152286821 with traces 1.80e-6 and 5.45e-4. At t=3/2 it gives 14.4571079439 but the minus trace is 0.43085. At t=2 it gives 14.8511583240 but the minus trace is 494.41. The large-t scalar values are rejected as evidence about the actual physical response.

This direct repair also resolves the mode budget in its trial. At t=3/2, for aligned quadrupoles the m=0 mismatch norm is about 11.9046 while the m=2 mismatch norm is about 7.8793 and m=4 about 2.2740. The m=0 decrease is accompanied by a large nonaxisymmetric burden. Those particular numbers are not certificates, but (9) proves the exact constraint they are testing.

The failure is additionally certified at an exact point. Define the outgoing trial by interpreting every finite decimal coefficient in `DIRECT_M40_Q96_A8.json`, the minus side at t=2, as an exact rational. At mu=-3/8 and phi=0 on that actual wall, `hostile_point_certificate.py` proves

    450 < |V_minus,total| < 460.                              (12)

The omitted center phase exp(-2i) has modulus one. The source evaluates the exact terminating outgoing Hankel polynomial, rational even-m associated Legendre polynomials, interval square roots of factorial normalization ratios, and exp(iq) by its Taylor sum through degree240. Every operation is an outward dyadic interval with denominator2^256. All exponent arguments satisfy |q|<10; the omitted tail is at most 3^10 10^241/241!, since e<3. Division checks exclusion of zero and square roots use integer isqrt with outward adjustment. The final integer endpoints are strictly between 450*2^256 and 460*2^256; the exact check is retained in `HOSTILE_POINT_CERTIFICATE.json`. This is a rigorous isolated defect of a completely specified trial field, not a bound on the unknown physical total field.

The completed first refinement to M=48,Q=128,a<=10 reduces the t=1 minus sample to about 2.3781e-4, but at t=3/2 it worsens to 1.37168 despite a trial far-field norm agreeing to roughly five decimal places. A separate retained source increases azimuthal collocation from 24 to60 at M=40,Q=96,a<=8. At t=3/2 its minus sampled residual falls from0.43085 to0.00400769 while its trial norm changes only about9.7e-6. The final M=48,Q=128,a<=10 solve with72 azimuthal nodes reports trial full norm14.4571114331 and independent sampled wall maxima6.0321e-6 and1.04990e-3. The two solves took about375seconds. Thus spectral agreement of a far-field norm is a particularly poor proxy for whole-wall validity in this experiment. All repairs completed; none closes the whole-wall physical error arrow.

All failures are retained: first-order cancellation by a pure nonzonal mode is excluded by exact orthogonality; large-t extrapolation of a negative Hessian fails the moved-wall residual check; increasing a favorable finite-mode norm reduction does not imply physical progress; and independent phase tuning of the generated modes is not an admissible rotation.

## 7. First open arrow and terminal effect

The first open arrow is:

    the frozen current-wall quadrupole outgoing trials
      -> a certified complete physical response comparison
         with a whole-wall remainder and all-angular error bound.          (OPEN)

The fixed-domain identities and exact geometry do not fill this arrow. The previous beta2 response certificate does not certify a derivative or a new nonaxisymmetric endpoint automatically. A concrete next executable test is to freeze the best direct-fit coefficients at t=1/2 or t=1, enclose their value and tangential-gradient residual on the entire actual two-variable wall, and then apply the full outgoing Morawetz/Green bound. Because m is even, the residual can be written analytically in (mu,s=cos2phi), with cos(2a phi)=T_a(s); this gives a precise two-variable interval/Taylor certificate target without polar deletion or missing azimuthal tails.

Even success at that arrow would yield a finite physical step, not an endpoint with identical data. The full original alternative remains unresolved. No current full-real inverse, sufficient cumulative correction to zero, or arbitrary-topology uniqueness mechanism is proved.

## Reproduction

Use only the installed interpreter specified by the task. Run the sources from a fresh copy inside A2 if immutable outputs are to be preserved:

    python exact_geometry.py
    python actual_m2_hessian.py 48 144
    python actual_m2_hessian.py 72 240
    python actual_m2_finite.py 72 240 8
    python actual_m2_direct.py 40 96 8 0.5 1 1.5 2
    python actual_m2_direct.py 48 128 10 1 1.5
    python actual_m2_direct_oversampled.py 40 96 8 1.5
    python actual_m2_direct_oversampled.py 48 128 10 1.5
    python hostile_point_certificate.py

No installed package beyond the standard library is used. All source, actual diagnostic output and rejected evidence remain local to this assigned directory. A new full physical Hessian or finite-step certificate cannot presently be promised within20minutes: no two-variable interval enclosure implementation is available, and Hessian certification additionally needs current derivative-feedback error estimates. This is the actual implementation boundary, not an inference from the scalar diagnostics.
