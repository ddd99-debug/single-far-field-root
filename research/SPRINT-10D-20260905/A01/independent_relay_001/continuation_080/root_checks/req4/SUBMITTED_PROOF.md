# Moving-domain repair: actual first and second derivatives at the spherical base

This section supplies the dependency missing from rejected req3. It is a local differentiability argument for the two specified real radial paths, with the full fields and every angular mode. Frequency analyticity for a fixed obstacle is not used as shape analyticity. The fixed-domain inverse and outgoing foundations it uses are proved in Appendix F below.

## R1. Actual far-field analytic dependence on the real shape parameter

Treat either center c=+2e3 or -2e3 separately. Put a=6 and choose a smooth real ambient field V(x)=chi(|x-c|)h((x-c)/|x-c|)(x-c)/|x-c|, with chi=1 near a and chi=0 near the center and for |x-c|>=8. This is smooth on all of R3, compactly supported inside B10, and equals h omega on the whole original wall. For sufficiently small |t|, T_t=Id+tV is a smooth global diffeomorphism: its Lipschitz perturbation of the identity has norm<1/2, hence it is injective and its inverse follows by the contraction mapping applied to x=y-tV(x); its derivative is invertible. It maps the base solid exactly to D(t), since it maps its entire boundary to c+(6+th)omega and preserves the bounded side. It is identity in a collar of Sigma=partial B12.

Let X=B12 minus the closed base ball and let H be the complex H1(X) functions with zero trace on the whole inner boundary. For the PULLED TOTAL field v_t=U_t composed with T_t, define
 J_t=det DT_t, A_t=J_t DT_t^-1 DT_t^-T,
 B_t(v,w)=integral_X[A_t grad v dot grad conjugate(w)-J_t v conjugate(w)]-<Lambda_out gamma v,gamma w>.
The exact right side is
 L(w)=<partial_r p-Lambda_out p,gamma w>, p=exp(ix3).
It is unchanged because T_t is the identity near Sigma. In particular the total field is not assigned a homogeneous outgoing condition. All original boundary conditions are retained by the zero inner trace in H.

The matrices A_t,J_t are analytic in t in every fixed smooth-coefficient norm near0, and therefore B_t is analytic as a bounded operator H->H*. At t=0 this is exactly the invertible fixed-domain operator proved in Appendix F. Factor B_t=B_0[I+B_0^-1(B_t-B_0)] and use the norm-convergent inverse series for sufficiently small |t|. This proves v_t=B_t^-1 L analytic into H1. For real t, change of variables gives the actual physical solution, by that same exterior uniqueness. Complex t is used only for a fixed-domain coefficient perturbation, not as a physical complex obstacle.

The outer trace gamma v_t is analytic in H^(1/2)(Sigma). Since T_t is identity there, it is the actual trace of U_t. The exterior scattered field has trace gamma v_t-p and is obtained by the fixed full outgoing spherical expansion at radius12. Its far-field map H^(1/2)(Sigma)->L2(S2) is bounded and linear (its coefficients contain the factorially decaying reciprocal h_l(12), as proved in Appendix F). Thus the ACTUAL far field is analytic in t near0. This step needs no moving-boundary high-regularity assertion and no truncation of the actual incident field.

## R2. Full annular fields identifying the derivatives

Use the complete spherical total field U0 and g=partial_r U0 from Appendix S, including the translation factor exp(plus or minus2i). Let W be the full outgoing solution at the base sphere with trace -h g, and set
 Z|_(r=6)=-2h partial_r W+(2/6)h^2 g.
Let Z be the full outgoing spherical solution with this trace. Both are uniquely specified genuine outgoing fields on the base exterior. We next justify the annular estimates needed to use their explicit formulas as trials for D(t), without assuming a physical continuation through a solid.

In an orthonormal spherical-harmonic basis, the degree-l coefficient norms of g are bounded by C(l+1)^s 6^(l+1)/(2l-1)!! for fixed C,s, by the complete formula for g and the positive Hankel amplitude identity in Appendix S. Here and below finitely many low modes are absorbed in C. Multiplication by our fixed h is multiplication by a spherical polynomial of degree at most5. It couples degree j only to degrees l with |l-j|<=5. Indeed the product has degree at most j+5; conversely its pairing with degree l is zero for j>l+5, since h times a degree-l harmonic is a spherical polynomial of degree at most l+5. Orthogonal projection has L2 norm at most one and multiplication has norm at most ||h||infinity. Thus the degree-l norms of -hg obey the same factorial bound with a larger fixed polynomial power of l: shifting the factorial index a bounded number of places changes that bound only by a fixed polynomial factor.

The complete DtN bound |Lambda_l|<=1+(l+1)/6 from Appendix S shows that partial_r W at6 has the same type of factorial decay, again with a larger polynomial power. Multiplication by h or h^2 has bounded degree shifts. Hence Z's boundary coefficients also have this type of bound. These are full infinite sequences, not the order6 finite trial coefficients used later.

For any compact radial annulus 0<r0<=r<=r1, the exact finite Hankel formula gives
 |h_l(r)/h_l(6)| <= exp(2r1)(6/r0)^(l+1).
To see the numerator bound, the ratio of its inverse-power term indexed l-q to the top term is
 (2r)^q l!(2l-q)!/[(l-q)!q!(2l)!] <=(2r)^q/q!.
Summing gives exp(2r1); the denominator is at least(2l-1)!!/6^(l+1) by the positive amplitude identity. A fixed number of radial derivatives changes this bound only by a constant and a fixed power of l+1, using the same finite formula. A fixed number of angular derivatives of a normalized harmonic has at most polynomial growth in l, from the addition identity and its derivatives (equivalently repeated rotation vector fields, whose degree-l norms are bounded by powers of l+1).

It follows that the full W and Z series converge with every fixed number of derivatives on that annulus: their majorants are a fixed polynomial in l times C0^l/(2l-1)!!, which is summable for every fixed C0. The same holds for the complete base scattered series because |j_l(6)|<=3*6^l/(2l+1)!!; the regular incident plane is entire. Consequently the explicit formulas for U0,W,Z define smooth Helmholtz trial functions on every such punctured annulus, with outgoing scattered parts and singularities only at c. This is a construction from the full explicit series. It does not assign the unknown physical U_t values inside either obstacle. The center is strictly inside D(t) for all parameters being used, so these functions are legitimate trials on the WHOLE actual exterior of D(t).

## R3. Whole-wall residual and identification with the actual derivative

On the fixed spherical wall, U0=0, partial_r U0=g, and the radial Helmholtz equation gives partial_r^2 U0=-(2/6)g, since the whole trace and its surface Laplacian vanish. Consider the explicit total trial
 V_t=U0+tW+(t^2/2)Z.
On the actual wall r=6+th, Taylor expansion of these smooth annular formulas gives
 V_t|_(r=6+th)=U0|6+t[h g+W|6]
  +(t^2/2)[h^2 partial_r^2 U0+2h partial_r W+Z|6]+O(t^3)=O(t^3).
All equalities are whole functions on S2. The annular derivative convergence just proved, smooth h, and Taylor's integral remainder show this residual is O(t^3) in C1(S2), with a finite constant independent of sufficiently small real t of either sign. The incoming part of V_t is the original coefficient-one plane; W and Z are outgoing. The actual difference U_t-V_t is therefore outgoing and has whole boundary value minus that residual.

The uniform actual boundary-feedback estimate established in Section5 below applies to every |t|<=1/5. The radial metric and area bounds convert the C1(S2) residual into the needed whole physical L2 trace and tangential-gradient bounds, with constants uniform near0. It follows that
 ||f_t-f_0-tW^infinity-(t^2/2)Z^infinity||_L2=O(|t|^3).
Unlike the finite order6 certificate, this argument uses FULL U0,W,Z and has no t-independent tail allowance. Combining it with the actual analytic dependence from R1 identifies
 f'_0=W^infinity, f''_0=Z^infinity.
Apply the argument separately to both actual obstacles and subtract, retaining their phases. This proves A h=Delta'(0) used in E2 and the complete second shape variation used in Appendix H. It supplies only local differentiability at the spherical base; it is neither a uniform inverse for shapes nor an extension of a physical field across an unknown solid.

This repair is a classical moving-domain/annular-trial dependency. The new finite-response inequalities and the later uniform-path conclusion are the carrying stage content. The genuine req3 gap is retained as a rejection, not erased by this repair.


# Complete proof of E1-E3

## 1. Exact physical domain and geometry

All quantities below are at k=1,d=e3. The exact scaling U_phys(x)=U(kR^T x) sends the incident wave to the original coefficient-one exp(ikx dot d), the scattered part remains outgoing, and its far field becomes k^-1 f(R^T hatx). Lengths and L2 far-field norms divide by k. The two fields are solutions on their OWN whole exterior domains. No opposite intersecting-wall trace is used.

The full fixed-domain variational existence/uniqueness, smooth-boundary regularity, outgoing expansion and signed Green proof are reproduced in AppendixF below. The geometry here is finite, smooth and uniformly star-shaped, so those actual direct problems apply without a layer-representation nonresonance assumption.

The elementary Legendre bounds |P_l|<=1, |P_l'|<=l(l+1)/2 and |P_l''|<=(l-1)l(l+1)(l+2)/8 follow from the generating-function derivative identities (or direct differentiation for l<=4 here). They give |H±|<=3/2, |H±'|<=49/10, |H±''|<=51/5. For h=omega1 H(omega3), |h|<=3/2, |grad_S h|<7, and every unit-speed great-circle second derivative has modulus<27: differentiate twice, use omega_j''=-omega_j, and bound by |H|+3|H'|+|H''|<=26.4.

For |t|<=1/5, r=6+th satisfies 57/10<=r<=63/10, |grad r|<=7/5, and |r''|<27/5. Its radial surface about c± is embedded, analytic and one-sided. At x=c+r omega,
x dot nu=[r²+r c dot omega-c dot grad r]/sqrt(r²+|grad r|²)>0,
since its numerator is at least(57/10)(37/10)-14/5>0. The origin lies inside, and every ray from it exits exactly once because every crossing has positive outward radial normal. Thus both solids and their union are radial about0 and their exteriors are connected by radial escape. They contain B_(37/10), their union contains B_sqrt((57/10)²-4), and their support lies in B_(83/10). This gives all strict B_(7/2), B5 and B10 conditions.

For the own exclusive-ball clearance use its closed1/10-neighborhood: in center coordinates it lies in the closed ball of radius7/20 about ±(11/2)e3. Every such point has radius<=117/20 and |omega1|<=7/103. On those rays r>=6-(1/5)(3/2)(7/103)=6-21/1030>117/20. Hence that ENTIRE neighborhood is strictly inside the corresponding obstacle. The clearance is at least1/10. The distance of P+ from the opposite center is at least37/4; subtracting rmax63/10 gives59/20. The other case is identical. In particular the obstacles remain mutually noncontained.

For reach, along any unit-speed great circle the parametrization X=c+r omega has ||X''||<27/5+14/5+63/10<15. Let s be the spherical distance of omega,eta. Then |X(omega)-X(eta)|>=2rmin s/pi and |nu_X dot(X(eta)-X(omega))|<15s²/2, by integrating the second derivative after the first derivative's normal component vanishes. Thus the squared chord divided by twice the absolute normal chord is greater than4rmin²/(15pi²)>4/5. If a point had two nearest boundary points closer than4/5, equal-distance subtraction would contradict this inequality. This proves the stated reach via its nearest-point definition. The material parametrization has speed |h|<=3/2, so the total cost through t=3/20 is at most9/40. This proves E1, including a uniform open exterior and distinctness, without a limiting argument.

## 2. Complete initial response and the real direction

The exact sphere-response proof is reproduced in AppendixS. At a=6 its actual local normal trace and far field are
 g=sum_(l>=0) i^(l-1)(2l+1)/(36 h_l(6)) P_l,
 f=i sum_(l>=0)(2l+1)j_l(6)/h_l(6) P_l.
For outgoing boundary data the full harmonic multiplier is m_l=(-i)^(l+1)/h_l(6), and the DtN is Lambda_l=h_l'(6)/h_l(6). The complete translated residual is Delta0=(E-E^-1)f, E=exp(2i(1-mu)). The moving-domain repair R1-R3 above proves that the initial ACTUAL shape derivative has each whole trace -h± g in local coordinates and retains both translation phases.

The normal controls have azimuthal frequency1. Each spherical outgoing response preserves that frequency, whereas Delta0 and E are zonal. Thus Re<Delta0,A h>=0 exactly. The finite exact first-field computation reproduced in AppendixH gives 57<2||A_N h||²<58 for the l<=32 truncation of g. All omitted modes satisfy ||g-g_N||infinity<10^-19, and ||K||L2->L2<=6. The full difference of the two omitted first far fields is less than2*6*sqrt(4pi)*(3/2)*10^-19<10^-16. Therefore 5<||A h||<6. It follows directly that ||Delta0+t A h||²=||Delta0||²+t²||A h||²>||Delta0||² for real t!=0. This is a physical real direction, not independently tunable complex data. AppendixS's full-tail base certificate also gives ||Delta0||>16.198 by an exact rational comparison of its norm-square enclosure.

## 3. Exact finite outgoing trial generated by the same field

Write omega=(sin(theta)cos(phi),sin(theta)sin(phi),cos(theta)), mu=cos(theta). Use the real angular basis
 Y_lm=sin(theta)^m Q_lm(mu)cos(m phi), Q_lm=(-1)^m d^m P_l/dmu^m,
0<=m<=l, with cos(0phi)=1. It is the usual real associated Legendre basis. Its weighted mu squared norm is 2(l+m)!/[(2l+1)(l-m)!], and its phi squared norm is pi for m>0 and2pi for m=0. These identities follow from Rodrigues' formula and repeated integration by parts; the endpoints vanish because of (1-mu²)^m. Consequently projection of sin^m(theta)p(mu)cos(mphi) is
 b_lm=(2l+1)(l-m)!/[2(l+m)!] integral_(−1)^1 (1-mu²)^m Q_lm(mu)p(mu)dmu.
All integrals used in the finite construction are polynomial integrals evaluated exactly by integer outward arithmetic.

Let R_l(r)=h_l(r)/h_l(6). For any radial solution c_n=[(r-6)^n]v, the ODE gives
 c_(n+2)=-[12(n+1)^2 c_(n+1)+(n(n+1)+36-l(l+1))c_n+12c_(n-1)+c_(n-2)]/[36(n+2)(n+1)],
with negative-index terms zero. This identity follows by substituting the Taylor series into r²v''+2rv'+(r²-l(l+1))v=0. For R_l take c0=1,c1=Lambda_l. For a zero-wall total radial mode take c0=0,c1=g_l. Only finite derivatives are taken; no infinite series for an unknown physical moving solution is assumed.

The initial retained scattered field is
 W0=sum_(l=0)^32 [-i^l(2l+1)j_l(6)] R_l(r) P_l(mu).
Together with the retained regular-plane modes l<=32 it has zero wall trace at r=6 and normal coefficients g_l. Recursively for q=1,...,6 define the complete polynomial boundary datum
 b_q=-sum_(j=0)^(q-1) h^(q-j) [radial Taylor coefficient_(q-j) U_j at6],
where U0 is that retained TOTAL field and U_j (j>=1) is the outgoing field with whole spherical trace b_j. Solve each exactly by the multipliers R_l and the finite angular projections above. Multiplication uses cos(mphi)cos(nphi)=[cos((m+n)phi)+cos((m-n)phi)]/2, with the factors sin^(2min(m,n)) when lowering the angular character; the m=0 cases retain their full factor. Thus every generated mode is included. The degree bound is l<=32+5q, and m<=q. The plus trial at order6 has l<=62, the minus trial l<=56. No unknown tail of a fitted boundary density is discarded.

The actual finite trial in the local center chart is
 V_t(c±+r omega)=e^(±2i)[ exp(ir mu)+W0(r,omega)+sum_(q=1)^6 t^q U_q(r,omega)].
The SAME complete incoming plane is retained, and every added term is outgoing and singular only at the center, strictly inside the actual solid. Each V_t is smooth up to the whole current wall. Its coefficients are fixed exact expressions in the spherical Bessel values and rational h; there are no adjustable complex loads. The recursion cancels the boundary Taylor coefficients0,...,6 of the retained total field. Higher regular-plane modes are kept in V_t and bounded separately. The field V_t is not called the actual response: that identification is supplied only by the complete error estimate below.

For t away from0 the material velocity is h omega, whose actual normal part is h omega dot nu_t, and any current Eulerian derivative would use the current U_t. We do not use the old -h g as a current boundary condition. We evaluate V_t on every current wall and estimate its difference from the current full direct problem separately at each t.

## 4. Whole-wall residual, all angular channels, and parameter remainder

The finite trial evaluated on r=6+t h is analytic as a scalar function of complex t for |t|<=1/2: |r|>=21/4 and there is no radial pole. This statement concerns finite explicit kernels, not the inverse of a complex moving-domain scattering problem. The angular variable remains real on the WHOLE sphere.

The finite Hankel formula from AppendixS gives the bounds
 Rbound_l=3 min(6,6^(l+1)/(2l-1)!!) sum_(j=0)^l (l+j)!/[2^j j!(l-j)!(21/4)^(j+1)],
 Rderbound_l=the same sum with each term multiplied by[1+(j+1)/(21/4)].
Indeed |exp(ir)|<3 on the parameter disk. The real associated basis satisfies |Y_lm|<=sqrt((l+m)!/(l-m)!) and |grad_S Y_lm|<=sqrt(l(l+1))*sqrt((l+m)!/(l-m)!). These follow by differentiating the spherical-harmonic addition identity: the sums of squared normalized harmonics and their gradients are (2l+1)/(4pi) and l(l+1)(2l+1)/(4pi); rotational invariance makes these sums constant, and integration fixes the constants. Each individual term is bounded by the sum.

The complete regular plane has modulus<=3 on the disk and angular gradient<=3(27/4+7/2). The omitted regular-plane modes l>=33 have value and composed angular gradient less than1 there by the explicit factorial-tail comparison in the compact check. Therefore4 and45 respectively bound the retained regular plane and its gradient. Summing the absolute modal coefficients times Rbound_l and Rderbound_l, including factors |t|^q and |t grad h|<=7/2, gives the exact computable bounds K± and KG± for the retained trial boundary function and its whole angular gradient on |t|<=1/2. These are the 'broad_shape_disk' values in the output.

Using K for all omitted orders7+ gave an actual executed but unusable error bound, about207 at t=.1. The repair does not change V_t. Compute its residual coefficients a_n(omega), n=7,...,18, from the SAME radial Taylor formula and SAME multiplication rule, now retaining all generated angular terms. To bound their entire real angular functions, substitute
 cos(theta)=(w+w^-1)/2, sin(theta)=(w-w^-1)/(2i), |w|=1.
Each sin^m(theta)p(mu)cos(mphi) becomes a finite Laurent polynomial in w times cos(mphi). The sum of absolute Laurent coefficients bounds its value. The sum weighted by |frequency| bounds its theta derivative. For the phi part of the spherical gradient, cancel the existing sin factor algebraically:
 (1/sin(theta))partial_phi[sin^m(theta)p(mu)cos(mphi)]
 =-m sin^(m-1)(theta)p(mu)sin(mphi), m>=1.
The m=0 part contributes zero. The corresponding Laurent absolute sums bound this expression, including both poles by continuity. This is an exact identity and not division across a possible zero of a physical normal derivative. Adding the two derivative bounds bounds |grad_S a_n|. All angular characters and all polynomial coefficients are included.

Let B_n,G_n be those computed coefficient bounds. For real0<=t<=1/5, with z=2t, define
 b±(t)=sum_(n=7)^18 t^n B±,n + K± z^19/(1-z)+10^-15,
 gamma±(t)=sum_(n=7)^18 t^n G±,n + KG± z^19/(1-z)+10^-15.
Cauchy's coefficient inequality on the parameter disk bounds the remaining19+ tail. The added10^-15 bounds the COMPLETE higher regular-plane value and composed-gradient tail at all real r<=6.3; the proof uses |j_l(r)|<=3r^l/(2l+1)!!, j_l'=l j_l/r-j_(l+1), |P_l'|<=l(l+1)/2, and decreasing factorial ratios. The compact program checks these inequalities by exact fractions. Thus b± and gamma± are whole-wall bounds, with no sample quadrature, deleted polar cap or angular truncation.

## 5. From those trial bounds to the two actual responses

For each current body, e_t=U_t-V_t is a genuine outgoing homogeneous field with whole boundary trace -V_t. From AppendixF, with radius bound R0<6.3, star constant a0>5.5 and area<168pi, one has
 ||partial_nu e||2<=C1||grad_Gamma V||2+C0||V||2,
 C1=2R0/a0+sqrt(R0/a0)<3.5, C0=2(1+R0)/a0<3.
These numerical geometric bounds follow from r>=5.7, |grad r|<=1.4 and a0=r/sqrt(1+|grad r/r|²)>5.5. The area formula gives area<=4pi rmax sqrt(rmax²+|grad r|²)<168pi.

The exact signed Green formula, retaining BOTH layers, is
 e(x)=integral_Gamma[g(y)partial_nu_y Phi(x,y)-Phi(x,y)partial_nu e(y)]dS_y,
with g=e|Gamma and normals outward from the solid. Its far-field limit gives
 ||e^infty||2<=sqrt(area/(4pi))[C1||grad_Gamma V||2+(C0+1)||V||2].
The radial metric gives ||grad_Gamma V||2<=sqrt(area) gamma/rmin and ||V||2<=sqrt(area)b. Since3.5/5.7<7/11 and area/sqrt(4pi)<200, the complete physical error is bounded by
 ||e^infty||2 <200[(7/11)gamma+4b].
This is the exact uniform expression used for both obstacles in the follow-through program. It retains every induced exterior correction and the original plane; it is not a boundary-sample identification or a free-space inverse.

The finite trial far-field polynomials for character m are F±,m(mu), with the factor sin^m(theta)cos(mphi) outside. Their complete translated norm-square is the sum over ALL generated m of
 c_m integral_(−1)^1 (1-mu²)^m [|F+,m|²+|F-,m|²-2Re(exp(4i(1-mu))F+,m conjugate(F-,m))]dmu,
where c0=2pi and c_m=pi for m>0. Exact polynomial moments and the all-term exponential Taylor remainder evaluate these integrals. Thus the trial norm is an all-sphere quantity. Add the sum of both whole physical error bounds to obtain the actual norm enclosure, separately at t=.1,.15,.2.

The actual integer computations and exact comparisons give:
 t=.1: trial norm about16.1928856487, total error bound<10^-5;
 t=.15: trial norm about16.1860760831, total error bound<.003;
 t=.2: trial norm about16.1766166321, explicit error majorant in(.7,.701).
The full actual enclosures lie respectively inside(16.19,16.195), (16.18,16.19), and(15,17). The first two strict contractions follow, including comparison with ||Delta0||>16.198 from AppendixS. At .2 the upper enclosure is greater than16.19, so this particular estimate does not prove the next contraction. The explicit majorant means the rational upper endpoint returned by the specified outward arithmetic; it is not a lower bound for the unknown actual trial error.

Together with Section2 this proves the genuine nonlinear effect in E2: the same fixed real direction has an increasing initial linearized norm and decreasing actual finite norms. It makes no claim of all-direction stationarity, a full nonlinear inverse, or an exactification path. The next step was tested at .2 and its certificate does not justify further descent. It does not exclude a better estimate, another direction, this full endpoint family, or isolated original pairs. E3 follows.

## 6. Exact reproduction and proof boundary

The complete sources below define every kernel, coefficient, outward operation and remainder. They use only the installed Python standard library. Integer intervals use denominator2^2048 in the new nonrigid finite calculation, with400 exponential terms and300 regular-Bessel terms; the inherited certificates retain their original256-bit parameters. Every truncation has an explicit analytic tail. Output display floats are diagnostic only. The compact comparison program reads the full generated integer objects and checks the claimed rational inequalities without float comparisons.

Run the base dual certificate and the inherited first-field certificate, then nonzonal_finite_taylor_test_v4.py, nonzonal_finite_followthrough.py, and nonzonal_finite_compact_checks_v2.py in the same directory. No input dataset is needed: all exact parameters are defined in the code. Redirect verbose stdout if desired; the full JSON output files remain authoritative for the executed arithmetic. The compact output is reproduced below, and the full original output objects and source hashes are separately preserved. Source code plus the complete inequalities and remainders supply the standalone certificate; no unprovided optimizer or fitted coefficients are premises.

Two initial interval runs failed with a negative square-root enclosure. Their exact sources and errors are preserved. Increasing dyadic precision alone did not fix unchanged transcendental remainders; a separate repair tightened those as well. The next broad parameter-disk error bound was valid but unusably large. The final real-angular residual-coefficient calculation repairs that bound on the SAME order6 field. These are not concealed mathematical successes or verification rejections. Req3 containing E1-E3 was actually rejected for its missing shape-differentiability dependency. The new R1-R3 proof supplies that dependency in this repaired complete request; no favorable portion of the rejected return is treated as a separate acceptance.

The field-expansion method is classical. Targeted primary context (Zribi arXiv2007.11220, definitions/Theorem1.1/formal3D derivation and Section4 proof) is recorded separately and is not a carrying theorem here: its measurement and nonresonance assumptions are different. No priority, whole-family inverse theorem or original solution is asserted.


# F. Uniform actual nonattainment on the entire tested path

# Complete proof of the uniform actual path bound

## New step and exact dependency
The complete E1-E3 statement and proof are supplied in this same request, with all source code and outgoing foundations, to make this argument standalone. They provide the SAME actual fields, a complete finite order6 outgoing trial and a whole-boundary actual-response estimate. No verdict is used as a mathematical premise. This is a new uniform-in-t conclusion, not a replay of E's three endpoint norm enclosures.

Let Delta_trial(t) be that full far field of the two finite outgoing trial fields. By its exact definition,
Delta_trial(t)=Delta_base,N+sum_(q=1)^6 t^q d_q,
where N=32 and d_q is the COMPLETE translated far-field difference of the qth finite outgoing coefficient fields generated by the two real controls. The incoming plane is complete in each trial and cancels only in this actual far-field difference. These d_q are trial coefficient fields, not assertions of independently prescribed physical loads or exact higher derivatives of the full moving solution.

The same all-sphere formula used in E evaluates every norm ||d_q||, retaining all azimuthal channels and both translation phases. The additional standalone code below reuses the exact recursion, sets the selected coefficient fields as its entire input to that norm calculation, and performs outward integer evaluation. The actual resulting norm enclosures are strictly below, respectively,
6, 3, 1, 1, 1, 1.
Every generated harmonic is included. The base difference has ||Delta0-Delta_base,N||<10^-20 by the complete outgoing f-tail from AppendixS of E. No individual incoming pole or inaccessible crossing-wall value is used.

For all |t|<=1/5, the E trial boundary value and gradient bounds are monotone in |t|: each coefficient enters through a nonnegative absolute bound, the remainder is K(2|t|)^19/(1-2|t|), and the complete regular-plane tail bound is uniform. E's actual real geometry bounds apply throughout this interval. Consequently the sum of the two ACTUAL far-field errors is bounded uniformly by the explicit majorant at1/5, which is less than701/1000. Both signed layers and every induced wall correction are retained by the supplied outgoing proof.

The reverse triangle inequality in the full complex Hilbert space therefore gives
||Delta(t)|| >= ||Delta0||-10^-20-sum_(q=1)^6 |t|^q||d_q||-701/1000
>16.198-10^-20-[6/5+3/25+1/125+1/625+1/3125+1/15625]-.701
>14.
The final inequality is exact rational arithmetic. The extra actual output gives a sharper lower expression about14.33896, but only the conservative14 is asserted. The proof holds for both signs of t directly by absolute values; no physical field is continued through a solid. Original k,d and amplitude follow from the exact scaling in E.

This is a data-specific cumulative correction bound on the ENTIRE tested path, not a uniform inverse claim for arbitrary residuals. It explains why improving its error certificate or extending the list of contractions inside this fixed range cannot produce the original endpoint. Other controls or paths remain open. The uniform-path result does not promote the lower bound to the full permitted family or to original-class uniqueness.

## Reproduction
Execute the complete E programs as instructed in E, then nonzonal_uniform_path_bound.py and nonzonal_uniform_path_compact_checks.py. The latter compares exact integer interval endpoints with rational thresholds; display floats are not proof bounds. All data are defined by the source or generated by the supplied prior programs. The exact full output objects and source hashes are preserved separately. The compact output below is from actual execution, not an asserted future result.


# Appendix S: complete carrying sphere/multiplier argument

This is exact Section2 of the earlier C080 proof, reused as a dependency, not as a new contribution.

## 2. Exact all-mode radius6 response and multiplier bounds

Put a=6, mu=omega3, and h_n=j_n+i y_n for the spherical Hankel function. The spherical Bessel ODE is
z²v''+2zv'+[z²-n(n+1)]v=0.
The regular solution j_n has the convergent series
j_n(z)=z^n/(2n+1)!! sum_(s>=0) (-1)^s z^(2s)/[2^s s! product_(r=1)^s(2n+2r+1)].
This follows by a Frobenius substitution and the regular leading coefficient; at n=0 it is sin(z)/z. The outgoing solution is the terminating expression
h_n(z)=e^(iz) sum_(m=0)^n i^(m-n-1)(n+m)!/[2^m m!(n-m)! z^(m+1)].
Substitution in the ODE fixes its coefficients and outgoing leading coefficient (-i)^(n+1). Its real and imaginary parts have Wronskian j_n y_n'-j_n' y_n=1/z², fixed at n=0 and preserved by the recurrence. Consequently h_n(a) is nonzero.

We need bounds at ALL n, not just a checked cutoff. The finite expression gives z²|h_n(z)|² as a real polynomial in z^-2 with constant1. To compute its coefficients, put v=z h_n and L=n(n+1). Then v''+(1-L/z²)v=0. For S=v conjugate(v), direct differentiation gives
S'''+4(1-L/z²)S'+4L S/z³=0.
Writing S=sum c_m z^-2m gives c0=1 and
c_(m+1)=[(2m+1)(L-m(m+1))/(2(m+1))]c_m.
Thus
|h_n(z)|²=z^-2 sum_(m=0)^n [(n+m)!/(n-m)!] binom(2m,m)/(2z)^(2m), z>0.
All coefficients are positive; the last coefficient is ((2n-1)!!)^2. This derives, rather than assumes, the identity also recorded at NIST DLMF10.49.17–18. Hence
|1/h_n(a)|<=min(a,a^(n+1)/(2n-1)!!).
The same positive coefficients increase with n, so |h_(n-1)(a)/h_n(a)|<=1, and the radial recurrence gives
|Lambda_n|=|h_n'(a)/h_n(a)|<=1+(n+1)/a.

The plane expansion and its actual Dirichlet correction are
U0(r,mu)=sum i^n(2n+1)[j_n(r)-j_n(a)h_n(r)/h_n(a)]P_n(mu).
The expansion of the plane follows, for example, by projecting its power series onto the Legendre polynomials using their generating function; the coefficients are the displayed regular Bessel series. The scattered part is outgoing, vanishes against the plane on the whole sphere, and uniqueness in F identifies it with the physical response. On r=a its actual normal trace and far field are
f(mu)=i sum_(n>=0)(2n+1)j_n(a)/h_n(a) P_n(mu),
g(mu)=sum_(n>=0)i^(n-1)(2n+1)/(a²h_n(a))P_n(mu).
The expression for g follows from the Wronskian. Uniform convergence with every required derivative follows from the factorial bounds below. Translation of this actual solution by±2e3 gives the far fields E±1 f, where E=exp(2i(1-mu)); both the shifted incidence and radiation phase are retained. Therefore Delta0=(E-E^-1)f exactly.

For boundary datum b on the radius-a sphere, its outgoing far field is Kb, with Legendre multiplier
m_n=(-i)^(n+1)/h_n(a).
The same multiplier applies to every azimuthal mode of degree n. Its L2 operator norm is at most a=6. The outgoing DtN is Lambda_n=h_n'(a)/h_n(a), so
||Lambda v||2 <=(7/6)||v||2+(1/6)||grad_S v||2.
These are full spaces, not finite matrices.

The bound |P_n|<=1 on[-1,1] follows from its generating-function integral representation. The regular Bessel series implies
|j_n(a)|<=[a^n/(2n+1)!!] exp[a²/(2(2n+3))].
With N=32 and n0=33 define
Gfirst=(2n0+1)6^(n0-1)/(2n0-1)!!,
rG=6(2n0+3)/(2n0+1)^2,
Ffirst=3*6^(2n0+1)/((2n0-1)!!)^2,
rF=36/(2n0+1)^2,
Gtail=Gfirst/(1-rG), Ftail=Ffirst/(1-rF).
The ratios decrease for n>=n0; the factor3 bounds the exponential above. Thus these majorize the sup tails of g and f. The outward code encloses Gtail<10^-19 and Ftail<10^-30 (in fact the latter is below8*10^-40). No higher mode is discarded.



# Appendix H: complete initial derivative and its full-tail accounting

The following exact Section6 is supplied to make the first-field norm dependency independently checkable. Its second-curvature conclusions were already submitted separately and are not the new E claim.

## 6. Full physical non-axisymmetric second variation

Let h±=omega1 H±(mu) as in (D). Bounds |H+|<=1,|H-|<=3/2 and |grad_S h±|<=7 show that |t|<=1/10 keeps radius at least5.85, strict star-shapedness about0, both fixed exclusive balls, the union B5 core and all original conditions. These are finite analytic real geometry paths. Their own actual fields exist and are twice differentiable by Section1.

The actual first Eulerian field w has trace -hg. The actual second derivative z has trace
z=-2h partial_r w-h² U_rr=-2h Lambda(-hg)+(2/a)h²g,
because the whole original spherical trace U=0 implies U_rr=-(2/a)g. The term(2/a)h²g cannot be deleted. The second derivative of the norm-square is
J''(0)=2||w+^infty-w-^infty||²+2Re<Delta0,z+^infty-z-^infty>.
The first derivative vanishes by azimuthal orthogonality, not by all-direction stationarity.

For exact computation use P_n^1(mu)=-sqrt(1-mu²)P_n'(mu), with squared norm integral(P_n^1)^2=2n(n+1)/(2n+1). If h=sqrt(1-mu²)H(mu)cos(phi), the boundary coefficients of -hg are
b_n=(2n+1)/[2n(n+1)] integral(1-mu²)P_n' H g.
Write the first far-field and radial-derivative amplitudes as sqrt(1-mu²)W(mu)cos(phi) and sqrt(1-mu²)R(mu)cos(phi), where
W=-sum m_n b_n P_n', R=-sum Lambda_n b_n P_n'.
The zonal part of the second boundary trace is
(1-mu²)[-H R+(1/a)H²g].
Only this zonal part pairs with Delta0; the complete positive first-field norm is retained. Its phi integral is pi rather than2pi. The code evaluates exactly both terms using polynomials, their full phase factors, and the correct projection norms. The specified rational H± gives the positive term between57 and58 and the second pairing between-93 and-92; the precise enclosing sum is between-40 and-30.

The omitted-mode error is explicit. Besides Gtail<10^-19, the weighted derivative tail satisfies sum_(n>=33)n(n+1)G_n/2<10^-16: its first term and ratio are bounded by the same decreasing-ratio argument, now with an extra factor(n+2)/n. Hence ||delta g||2<4*10^-19 and ||grad_S delta g||2<4*10^-16. Since |h|<=3/2,|grad h|<7, the bound for Lambda in Section2 gives ||Lambda(h delta g)||2<2*10^-16. Each omitted second far field has norm<5*10^-15 and each omitted first far field<4*10^-18. The finite first-field norm is<6. A crude bound from retained g and its derivatives gives the finite second-field difference norm<10^7, while the omitted Delta0 has norm<8*10^-30 (indeed far smaller). These bounds make the total Hessian error less than10^-10, the amount explicitly added outward in the code. This proves the negative full physical curvature.

For comparison, on the actual opposite transverse-translation curve the complete norm-square is
J_trans(t)=2 integral_S2 |f(mu)|²[1-cos(4(1-mu)-2t omega1)]domega.
Thus J_trans'(0)=0 and
J_trans''(0)=8pi integral_(−1)^1(1-mu²)cos(4(1-mu))|f(mu)|² dmu.
Its enclosed value lies between8 and9, with the same complete f-tail majorant. This curve has its own second material acceleration when expressed as a sphere normal graph and cannot stand in for all non-rigid m=1 controls. The negative-curvature result is a genuine hostile test of a proposed nonlinear extension of (B), but it establishes no prescribed finite large step or zero. This completes (D).



# Appendix F: full fixed-obstacle outgoing feedback and foundations

Exact source excerpts from phase052/P2.md Sections1-3 and completeAppendixF. No old construction or numerical result is used.

## 1. The outgoing multiplier, including its infinity term

Write r=|x|, e_r=partial_r e. For a homogeneous Helmholtz field define the real vector

 Q=2 Re[(x dot grad(conjugate e)+conjugate e+ik r conjugate e) grad e]
       -x (|grad e|^2-k^2|e|^2).

Product differentiation and Delta e=-k^2 e give, in dimension three,

 div Q=|grad e|^2+k^2|e|^2-2k Im(conjugate e e_r)
      =|e_r-ik e|^2+|grad_tan^r e|^2 >=0.                         (3)

For clarity, the x dot grad term together with the last vector has divergence -|grad e|^2+3k^2|e|^2; the conjugate e term contributes 2|grad e|^2-2k^2|e|^2; and the ikr term contributes -2k Im(conjugate e e_r). Thus no volume term was dropped. The origin is in D, so r is smooth everywhere integrated.

On a sphere S_L,

 Q dot x/r = L|e_r-ik e|^2-L|grad_tan^r e|^2+2 Re(conjugate e e_r).

The genuine outgoing expansion from Appendix F is e=e^(ikr)F(omega)/r+O_C1(r^-2), with radial differentiated remainder of the corresponding order after removal of e^(ikr). In particular e_r-ik e=O(r^-2), grad_tan^r e=O(r^-2), and Re(conjugate e e_r)=O(r^-3). Integration over S_L is O(L^-1), tending to zero. This is where outgoing radiation is essential: the estimate is not applied to the total plane-plus-outgoing field.

Integrating (3) over B_L minus closure(D), whose inner outward normal is -nu, gives

 0<=integral_(B_L minus D) div Q=integral_S_L Q dot e_r-integral_Gamma Q dot nu.

Taking the limit (or first retaining the nonnegative left side) gives integral_Gamma Q dot nu<=0. No sign is attributed to a total-field plane flux at infinity.

## 2. Full Dirichlet-to-Neumann bound

Put a=x dot nu, x_T=x-a nu, h=partial_nu e, and g=e|Gamma. Decomposing grad e=h nu+grad_Gamma g yields exactly

 Q dot nu=a|h|^2-a|grad_Gamma g|^2+a k^2|g|^2
          +2 Re[(x_T dot grad_Gamma(conjugate g)+(1+ikr)conjugate g)h].

Set H=(integral_Gamma a|h|^2)^(1/2), and

 B0=||a^(-1/2)[x_T dot grad_Gamma(conjugate g)+(1+ikr)conjugate g]||_L2.

Since a>=a0, a<=R and |x_T|<=R, Cauchy--Schwarz, the preceding boundary inequality and the NONPOSITIVE term -integral a k^2|g|^2 give

 H^2<=R G1^2+2 B0 H,
 B0<=[R G1+(1+kR)q]/sqrt(a0).

The positive root of the first quadratic bounds H by B0+sqrt(B0^2+R G1^2), hence by 2B0+sqrt(R)G1. Dividing by sqrt(a0) proves (1) with exactly the stated C1,C0. All quantities are full boundary norms. No finite harmonic truncation or small frequency is used.

## 3. Exact feedback on every exterior target

Use Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), with (Delta_x+k^2)Phi_k=-delta_y. Green's second identity on a truncated exterior, followed by the outgoing limit (or the full harmonic expansion supplied in F), gives

 e(x)=integral_Gamma [g(y) partial_nu_y Phi_k(x,y)-Phi_k(x,y)h(y)]dS_y,
 x in G.                                                         (4)

The sign uses nu from the obstacle into its exterior. For example, it is the negative of the outward normal of the truncated exterior at its inner boundary. The outer sphere limit in the outgoing Green identity vanishes. Smooth traces justify all integrals. For |x-y|>=delta,

 |Phi_k|<=1/(4pi delta),
 |partial_nu_y Phi_k|<=(k/delta+1/delta^2)/(4pi).

Cauchy--Schwarz in (4), followed by (1), proves (2). It controls the COMPLETE complex field, not an optical scalar or an eigenfunction moment.

Now V=p_d+s, with s smooth up to the WHOLE Gamma as stipulated in (B), has exactly the same incoming part as U_D. Therefore e=U_D-V is a genuine outgoing homogeneous solution in the entire actual exterior G, with trace -V on the WHOLE Gamma. The assumptions of (A) apply directly. There is no need to identify an approximate source coefficient with a physical normal derivative. The target identity and lower/upper consequences in (B) are the triangle inequalities applied to this exact e.

For the source statements, test against a smooth compactly supported function phi. Integration by parts on G gives

 <(Delta+k^2)(1_G V),phi>
 =integral_Gamma [(partial_nu V)phi-(V|Gamma)partial_nu phi].

This is precisely (partial_nu V)delta_Gamma+div((V|Gamma)nu delta_Gamma). The same calculation for e has boundary trace -V, giving the second displayed source formula. Addition cancels the double-layer terms, not the actual normal layer. No sources at any interior ring belong to the exterior zero extension; those rings are inside D. The physical original solution retains its nonzero normal source. Formula (4) also makes explicit that an old-wall correction necessarily contributes at the target.


# Appendix F: complete fixed-domain carrying proof

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




# Appendix C: COMPLETE standalone executable sources

Save each source under the exact indicated filename in one directory. Execute in displayed order. Standard library only. The first two are the unmodified earlier certificates. The third generates the full integer coefficient-bound file read by the fourth; the fifth performs exact rational comparisons. Verbose stdout may be redirected to files; no hidden data file, package or solver is needed. Every function and all data are included below.

## sphere_real_dual_and_curvature_certificate.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=256;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
e6=expi(6);ys=[-e6.r/6,-e6.r/36-e6.i/6]
for n in range(1,N):ys.append(ys[-1]*I.rat(2*n+1,6)-ys[-2])
js=[]
for n in range(N+1):
 term=I(1);summ=I(1)
 for m in range(1,T+1):term=term*I.rat(-36,2*m*(2*n+2*m+1));summ=summ+term
 nextterm=term*I.rat(-36,2*(T+1)*(2*n+2*(T+1)+1))
 js.append(summ.enlarge(nextterm.abs())*I.rat(6**n,odddf(2*n+1)))
hs=[C(j,y) for j,y in zip(js,ys)]
fco=[C(0,2*n+1)*js[n]/hs[n] for n in range(N+1)]
gco=[cip(n-1).scale(I.rat(2*n+1,36))/hs[n] for n in range(N+1)]
mult=[cip(-(n+1))/hs[n] for n in range(N+1)]
f=pcomb(Ps,fco);g=pcomb(Ps,gco)
# Integral moments of exp(-4 i x), full infinite exponential enclosed.
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
exp_tail=I.rat(81*4**(T+1),math.factorial(T+1))
mom=[]
for r in range(2*N+3):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
 mom.append(C(v.r.enlarge(2*exp_tail),v.i.enlarge(2*exp_tail)))
def osc(poly,conjugate=False):return sum((v*(mom[n].conj() if conjugate else mom[n]) for n,v in enumerate(poly)),C())
e4=expi(4)
Dp=[];Dm=[]
for n in range(N+1):
 pol=pmul(Ps[n],f);base=integ(pol)
 Dp.append((base-e4.conj()*osc(pol,True)).scale(I.rat(2*n+1,2)))
 Dm.append((e4*osc(pol)-base).scale(I.rat(2*n+1,2)))
kp=pcomb(Ps,[m*d.conj() for m,d in zip(mult,Dp)])
km=pcomb(Ps,[m*d.conj() for m,d in zip(mult,Dm)])
qp=[-v.r for v in pmul(g,kp)];qm=[v.r for v in pmul(g,km)]
# Machin pi; arctan alternating remainders.
def ataninv(q):
 r=I(0)
 for n in range(160):r=r+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return r.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239)
fabs=pmul(f,[v.conj() for v in f])
D2=4*pi*(integ(fabs).r-(e4*osc(fabs)).r)
Isigned=2*pi*(integ([C(v) for v in qp]).r+integ([C(v) for v in qm]).r)
# Bernstein transform of real polynomial from x in[-1,1] to t in[0,1].
def bern(poly):
 d=len(poly)-1;power=[]
 for j in range(d+1):power.append(sum((poly[k]*math.comb(k,j)*((-1)**(k-j))*2**j for k in range(j,d+1)),I()))
 return [sum((power[j]*I.rat(math.comb(i,j),math.comb(d,j)) for j in range(i+1)),I()) for i in range(d+1)]
def split(b):
 l=[b[0]];r=[b[-1]];v=b
 while len(v)>1:
  v=[(v[i]+v[i+1])*I.rat(1,2) for i in range(len(v)-1)];l.append(v[0]);r.append(v[-1])
 return l,list(reversed(r))
def absint(poly):
 stack=[(bern(poly),I(2),0)];total=I();nodes=0;maxdepth=0
 while stack:
  b,length,depth=stack.pop();nodes+=1;maxdepth=max(maxdepth,depth)
  integ_b=sum(b,I())*length/I(len(b))
  if all(v.l>=0 for v in b):total=total+integ_b
  elif all(v.h<=0 for v in b):total=total-integ_b
  else:
   upper=(sum((v.abs() for v in b),I())*length/I(len(b))).h
   lower=integ_b.abs().l
   if depth>=22 or upper-lower<=S//(1<<25):total=total+I(lower,upper,True)
   else:
    l,r=split(b);stack.append((l,length/2,depth+1));stack.append((r,length/2,depth+1))
 return total,dict(nodes=nodes,maxdepth=maxdepth)
bp,statp=absint(qp);bm,statm=absint(qm);B=2*pi*(bp+bm)
# Full omitted-mode majorants. n starts at33.
n=N+1
Gfirst=I.rat((2*n+1)*6**(n-1),odddf(2*n-1));Gratio=I.rat(6*(2*n+3),(2*n+1)**2);Gtail=Gfirst/(1-Gratio)
Ffirst=I.rat(3*6**(2*n+1),odddf(2*n-1)**2);Fratio=I.rat(36,(2*n+1)**2);Ftail=Ffirst/(1-Fratio)
Fbound=I((N+1)**2)+Ftail;Gbound=I.rat((N+1)**2,6)+Gtail
Ktail=2*Fbound*36*Gtail
Kbound=2*Fbound*6*(N+1)**2+Ktail
Klowerror=2*Ftail*6*(N+1)**2
qerror=Gtail*Kbound+Gbound*(Ktail+Klowerror)
D2error=16*pi*Ftail*(2*Fbound+Ftail)
Berror=8*pi*qerror
D2full=D2.enlarge(D2error);Bfull=B.enlarge(Berror);Ifull=Isigned.enlarge(Berror)
curvature=8*pi*(e4*osc(pmul(fabs,[C(1),C(0),C(-1)]))).r
curvature_full=curvature.enlarge(D2error)
checks={'curvature_gt_8':curvature_full.l>8*S,'curvature_lt_9':curvature_full.h<9*S,'D2_gt_262':D2full.l>262*S,'D2_lt_263':D2full.h<263*S,'B_lt_154':Bfull.h<154*S,'I_gt_37':Ifull.l>37*S,'I_lt_39':Ifull.h<39*S,'qerror_lt_1e-7':qerror.h<S//10**7,'Ftail_lt_1e-30':Ftail.h<S//10**30}
rec={'scope':'Outward integer dyadic finite arithmetic plus explicit full-mode majorants; no acoustic discretization premise','P':P,'N':N,'Taylor_terms':T,'curvature_full':curvature_full.record(),'D2_full':D2full.record(),'B_full':Bfull.record(),'I_full':Ifull.record(),'Gtail':Gtail.record(),'Ftail':Ftail.record(),'qerror':qerror.record(),'D2error':D2error.record(),'Berror':Berror.record(),'bernstein':{'plus':statp,'minus':statm},'checks':checks,'all_checks':all(checks.values())}
(out/'SPHERE_REAL_DUAL_AND_CURVATURE_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps(rec,indent=2))
if not rec['all_checks']:raise SystemExit(2)
```

## nonzonal_shape_hessian_certificate.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=256;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h

N=48;Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def pdiff(p):return [p[j]*j for j in range(1,len(p))] or [C()]
ha=hconstants(N);mult=[cip(-(n+1))/ha[n] for n in range(N+1)]
lam=[C(0,1)-I.rat(1,6)]+[ha[n-1]/ha[n]-I.rat(n+1,6) for n in range(1,N+1)]
f=pcomb(Ps[:33],[C(0,2*n+1)*ha[n].r/ha[n] for n in range(33)])
g=pcomb(Ps[:33],[cip(n-1).scale(I.rat(2*n+1,36))/ha[n] for n in range(33)])
Hps=[I.rat(-4,10),I.rat(3,10),I.rat(-2,10),I(0),I.rat(1,10)]
Hms=[I.rat(4,10),I.rat(-1,10),I.rat(-4,10),I.rat(6,10),I(0)]
Hp=pcomb(Ps[:5],Hps);Hm=pcomb(Ps[:5],Hms);weight=[C(1),C(0),C(-1)]
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
err=I.rat(81*4**101,math.factorial(101));mom=[]
for r in range(2*N+1):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C());mom.append(C(v.r.enlarge(2*err),v.i.enlarge(2*err)))
def osc(p,conj=False):return sum((v*(mom[n].conj() if conj else mom[n]) for n,v in enumerate(p)),C())
def ataninv(q):
 s=I()
 for n in range(160):s=s+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return s.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)
def wz(H):
 hg=pmul(H,g);b=[C()]+[integ(pmul(weight,pmul(pdiff(Ps[n]),hg))).scale(I.rat(2*n+1,2*n*(n+1))) for n in range(1,38)]
 W=[C()];Rad=[C()]
 for n in range(1,38):
  W=padd(W,pscale(pdiff(Ps[n]),-mult[n]*b[n]));Rad=padd(Rad,pscale(pdiff(Ps[n]),-lam[n]*b[n]))
 zboundary=pmul(weight,padd(pscale(pmul(H,Rad),-1),pscale(pmul(pmul(H,H),g),I.rat(1,6))))
 zcoef=[integ(pmul(Ps[n],zboundary)).scale(I.rat(2*n+1,2))*mult[n] for n in range(43)]
 return W,pcomb(Ps[:43],zcoef)
Wp,Zp=wz(Hp);Wm,Zm=wz(Hm)
wabs=padd(pmul(Wp,[v.conj() for v in Wp]),pmul(Wm,[v.conj() for v in Wm]));wcross=pmul(Wp,[v.conj() for v in Wm])
first=2*pi*(integ(pmul(weight,wabs)).r-2*(e4*osc(pmul(weight,wcross))).r)
fc=[v.conj() for v in f];p=pmul(fc,Zp);m=pmul(fc,Zm)
second=4*pi*(integ(padd(p,m))-e4*osc(p)-e4.conj()*osc(m,True)).r
curv=(first+second).enlarge(I.rat(1,10**10))
rec={'scope':'Full physical second normal variation for specified rational real m1 wall direction, with analytic infinite-g tail error less than1e-10 supplied in proof','Hplus_P_coeffs':['-4/10','3/10','-2/10','0','1/10'],'Hminus_P_coeffs':['4/10','-1/10','-4/10','6/10','0'],'first_positive_term':first.record(),'second_pairing_term':second.record(),'curvature_full':curv.record(),'checks':{'curvature_lt_minus30':curv.h<-30*S,'curvature_gt_minus40':curv.l>-40*S}}
(out/'NONZONAL_SHAPE_HESSIAN_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
if not all(rec['checks'].values()):raise SystemExit(2)
```

## nonzonal_finite_taylor_test_v4.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=2048;S=1<<P;N=32;T=400
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r

# C080 dependent fixed-positive non-rigid step, all terms generated from actual base.
# Exact interval trial and conservative full parameter-Cauchy error; no fit.
Q=6;JET=18;LMAX=128;STEP=I.rat(1,10);TAU=I.rat(1,2)
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,LMAX):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def pdiff(p):return [p[j]*j for j in range(1,len(p))] or [C()]
def pwI(x,n):
 v=I(1)
 for _ in range(n):v=v*x
 return v
def crabs(z):return z.r.abs()+z.i.abs()
def zeroC(z):return z.r.l==z.r.h==z.i.l==z.i.h==0
def trim(p):
 while len(p)>1 and zeroC(p[-1]):p.pop()
 return p
weight=[C(1),C(0),C(-1)]
weights=[[C(1)]]
for m in range(1,JET+1):weights.append(pmul(weights[-1],weight))
AP={}
for m in range(JET+1):
 for l in range(m,LMAX+1):
  v=Ps[l]
  for j in range(m):v=pdiff(v)
  AP[l,m]=pscale(v,(-1)**m)
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for j in range(1,301):term=term*I.rat(-36,2*j*(2*n+2*j+1));su=su+term
  nxt=term*I.rat(-36,602*(2*n+603));jn=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(jn,y[n]))
 return h
ha=hconstants(LMAX);lam=[C(0,1)-I.rat(1,6)]+[ha[l-1]/ha[l]-I.rat(l+1,6) for l in range(1,LMAX+1)];mult=[cip(-(l+1))/ha[l] for l in range(LMAX+1)]
def rjet(l,c0,c1):
 c=[cc(c0),cc(c1)]
 for n in range(JET-1):
  rhs=12*(n+1)**2*c[n+1]+(n*(n+1)+36-l*(l+1))*c[n]
  if n>=1:rhs=rhs+12*c[n-1]
  if n>=2:rhs=rhs+c[n-2]
  c.append(-rhs.scale(I.rat(1,36*(n+2)*(n+1))))
 return c
RJ=[rjet(l,1,lam[l]) for l in range(LMAX+1)];FJ=[rjet(l,0,1) for l in range(33)]
gco=[cip(l-1).scale(I.rat(2*l+1,36))/ha[l] for l in range(33)]
bzero={(l,0):-cip(l).scale(2*l+1)*ha[l].r for l in range(33)}
def aadd(a,b):
 r={m:list(p) for m,p in a.items()}
 for m,p in b.items():r[m]=trim(padd(r.get(m,[C()]),p))
 return r
def ascale(a,c):return {m:pscale(p,c) for m,p in a.items()}
def amul(a,b):
 r={}
 for m,p in a.items():
  for n,q in b.items():
   pq=pmul(p,q)
   if m==0 or n==0:terms=[(max(m,n),pq)]
   else:terms=[(m+n,pscale(pq,I.rat(1,2))),(abs(m-n),pscale(pmul(pq,weights[min(m,n)]),I.rat(1,2)))]
   for z,v in terms:r[z]=trim(padd(r.get(z,[C()]),v))
 return r
def project(a):
 outm={}
 for m,p in a.items():
  w=pmul(weights[m],p);top=len(p)-1+m
  if top>LMAX:raise ValueError(('degree overflow',m,top))
  for l in range(m,top+1):outm[l,m]=integ(pmul(AP[l,m],w)).scale(I.rat((2*l+1)*math.factorial(l-m),2*math.factorial(l+m)))
 return outm
def radialang(co,j):
 ans={}
 for (l,m),b in co.items():ans[m]=padd(ans.get(m,[C()]),pscale(AP[l,m],b*RJ[l][j]))
 return ans
def baseang(j):return {0:pcomb(Ps[:33],[gco[l]*FJ[l][j] for l in range(33)])}
def derive(side,Hcoef):
 H=pcomb(Ps[:5],[I.rat(v,10) for v in Hcoef]);h={1:H};hp=[{0:[C(1)]}]
 for q in range(1,Q+1):hp.append(amul(hp[-1],h))
 bs=[bzero]
 for q in range(1,Q+1):
  source={}
  for j in range(q):source=aadd(source,amul(hp[q-j],baseang(q) if j==0 else radialang(bs[j],q-j)))
  bs.append(project(ascale(source,-1)))
  print(json.dumps({'side':side,'order':q,'modes':len(bs[-1]),'max_l':max(l for l,m in bs[-1])}),flush=True)
 return bs
bp=derive('plus',[-4,3,-2,0,1]);bm=derive('minus',[4,-1,-4,6,0])
# Uniform complex-shape disk |t|<=1/2, rmin21/4, |exp(ir)|<3.
RB=[];RDB=[];SB={}
for l in range(LMAX+1):
 p=I();dp=I()
 for j in range(l+1):
  term=I.rat(math.factorial(l+j)*4**(j+1),2**j*math.factorial(j)*math.factorial(l-j)*21**(j+1))
  p=p+term;dp=dp+term*(1+I.rat(4*(j+1),21))
 inv=min(I(6).h,I.rat(6**(l+1),odddf(2*l-1)).h)
 RB.append(3*I(inv,inv,True)*p);RDB.append(3*I(inv,inv,True)*dp)
 for m in range(min(Q,l)+1):SB[l,m]=I.rat(math.factorial(l+m),math.factorial(l-m)).sqrt()
def bound(bs):
 K=I(4);KG=I(45)
 for q,co in enumerate(bs):
  for (l,m),b in co.items():
   c=crabs(b)*pwI(TAU,q)*SB[l,m]
   K=K+c*RB[l];KG=KG+c*(RDB[l]*I.rat(7,2)+RB[l]*I(l*(l+1)).sqrt())
 ratio=STEP/TAU;tv=K*pwI(ratio,Q+1)/(1-ratio);tg=KG*pwI(ratio,Q+1)/(1-ratio)
 # All regular-plane modes l>=33 at real r<=123/20. Overbound derivative separately.
 R=I.rat(123,20);l=33;first=(2*l+1)*3*pwI(R,l)/odddf(2*l+1);rat=R/I(2*l+1);plane_tail=first/(1-rat)
 gradfirst=first*(l*(l+1)/2+I.rat(7,10)*(I.rat(20*l,117)+R/I(2*l+3)))
 gradratio=rat*I.rat((l+2)*(l+2),l*l);gradtail=gradfirst/(1-gradratio)
 tv=tv+plane_tail;tg=tg+gradtail
 error=160*(I.rat(20,29)*tg+4*tv)
 return {'K':K.record(),'K_gradient':KG.record(),'whole_trace_error':tv.record(),'whole_gradient_error':tg.record(),'physical_farfield_error':error.record()},error
brp,ep=bound(bp);brm,em=bound(bm)

# Real angular Fourier bounds for the explicit order6 trial's parameter jets.
# This computes the residual, not additional response/correction modes.
cosP=[];sinP=[]
for n in range(LMAX+1):
 cosP.append({n-2*j:C(I.rat(math.comb(n,j),2**n)) for j in range(n+1)})
 if n<=JET:sinP.append({n-2*j:cip(-n).scale(I.rat((-1)**j*math.comb(n,j),2**n)) for j in range(n+1)})
def lmul(a,b):
 c={}
 for j,v in a.items():
  for k,w in b.items():c[j+k]=c.get(j+k,C())+v*w
 return c
def lp(p):
 c={}
 for n,v in enumerate(p):
  if zeroC(v):continue
  for j,w in cosP[n].items():c[j]=c.get(j,C())+v*w
 return c
def angular_bounds(a):
 vb=I();gb=I()
 for m,p in a.items():
  pp=lp(p);z=lmul(pp,sinP[m]);vb=vb+sum((crabs(v) for v in z.values()),I())
  gb=gb+sum((abs(j)*crabs(v) for j,v in z.items()),I())
  if m:gb=gb+m*sum((crabs(v) for v in lmul(pp,sinP[m-1]).values()),I())
 return vb,gb
def ir(rec):return I(int(rec['lo_num']),int(rec['hi_num']),True)
def refined_bound(side,bs,Hco,old):
 H=pcomb(Ps[:5],[I.rat(v,10) for v in Hco]);hp=[{0:[C(1)]}]
 for n in range(1,JET+1):hp.append(amul(hp[-1],{1:H}))
 vb=I();gb=I();rows=[]
 for n in range(Q+1,JET+1):
  rr=amul(hp[n],baseang(n))
  for q in range(1,Q+1):rr=aadd(rr,amul(hp[n-q],radialang(bs[q],n-q)))
  v,g=angular_bounds(rr);vb=vb+pwI(STEP,n)*v;gb=gb+pwI(STEP,n)*g
  rows.append({'order':n,'coefficient_value_bound':v.record(),'coefficient_gradient_bound':g.record()})
  print(json.dumps({'side':side,'residual_jet':n,'weighted_value':(pwI(STEP,n)*v).record()['display_hi'],'weighted_gradient':(pwI(STEP,n)*g).record()['display_hi']}),flush=True)
 ratio=STEP/TAU;tailv=ir(old['K'])*pwI(ratio,JET+1)/(1-ratio);tailg=ir(old['K_gradient'])*pwI(ratio,JET+1)/(1-ratio)
 # Same complete regular-plane n>=33 remainder, with conservative fixed bound.
 # At r<=6.15 both composed value and gradient tails are less1e-15.
 vb=vb+tailv+I.rat(1,10**15);gb=gb+tailg+I.rat(1,10**15)
 err=160*(I.rat(20,29)*gb+4*vb)
 return {'method':'exact order7-18 residual jets with whole angular Laurent bounds; Cauchy tail19+','broad_shape_disk':old,'jet_rows':rows,'tail_value':tailv.record(),'tail_gradient':tailg.record(),'whole_trace_error':vb.record(),'whole_gradient_error':gb.record(),'physical_farfield_error':err.record()},err
brp,ep=refined_bound('plus',bp,[-4,3,-2,0,1],brp)
brm,em=refined_bound('minus',bm,[4,-1,-4,6,0],brm)

def ff(bs):
 a={}
 for q,co in enumerate(bs):
  for (l,m),b in co.items():a[m]=padd(a.get(m,[C()]),pscale(AP[l,m],b*mult[l]*pwI(STEP,q)))
 return a
fp=ff(bp);fm=ff(bm)
terms=[C(1)]
for j in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,j)))
err=I.rat(81*4**401,math.factorial(401));mom=[]
for r in range(2*LMAX+1):
 v=sum((v.scale(I.rat(2,r+j+1)) for j,v in enumerate(terms) if (r+j)%2==0),C());mom.append(C(v.r.enlarge(2*err),v.i.enlarge(2*err)))
def osc(p):return sum((v*mom[n] for n,v in enumerate(p)),C())
def ataninv(q):
 s=I()
 for n in range(160):s=s+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return s.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4);norm2=I()
for m in sorted(set(fp)|set(fm)):
 pp=fp.get(m,[C()]);pm=fm.get(m,[C()]);ab=padd(pmul(pp,[v.conj() for v in pp]),pmul(pm,[v.conj() for v in pm]));cross=pmul(pp,[v.conj() for v in pm])
 norm2=norm2+(2 if m==0 else 1)*pi*(integ(pmul(weights[m],ab)).r-2*(e4*osc(pmul(weights[m],cross))).r)
(out/'NONZONAL_FINITE_V4_PRE_SQRT.json').write_text(json.dumps({'norm2':norm2.record(),'plus':brp,'minus':brm},indent=2),encoding='utf-8')
norm=norm2.sqrt();totalerror=ep+em
rec={'scope':'AUTHOR_RESEARCH fixed t=1/10 nonrigid finite Taylor trial; whole-response error bound, not finite fit','order':Q,'shape_disk_radius':'1/2','step':'1/10','plus':brp,'minus':brm,'trial_norm':norm.record(),'combined_actual_error_upper':totalerror.record(),'actual_norm_enclosure':norm.enlarge(totalerror).record(),'claims':'No descent inferred unless full actual enclosure supports it; no exact endpoint'}
(out/'NONZONAL_FINITE_TAYLOR_TEST_V4.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
```

## nonzonal_finite_followthrough.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=2048;S=1<<P;N=32;T=400
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r

# C080 dependent fixed-positive non-rigid step, all terms generated from actual base.
# Exact interval trial and conservative full parameter-Cauchy error; no fit.
Q=6;LMAX=64;STEP=I.rat(1,10);TAU=I.rat(1,2)
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,LMAX):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def pdiff(p):return [p[j]*j for j in range(1,len(p))] or [C()]
def pwI(x,n):
 v=I(1)
 for _ in range(n):v=v*x
 return v
def crabs(z):return z.r.abs()+z.i.abs()
def zeroC(z):return z.r.l==z.r.h==z.i.l==z.i.h==0
def trim(p):
 while len(p)>1 and zeroC(p[-1]):p.pop()
 return p
weight=[C(1),C(0),C(-1)]
weights=[[C(1)]]
for m in range(1,Q+1):weights.append(pmul(weights[-1],weight))
AP={}
for m in range(Q+1):
 for l in range(m,LMAX+1):
  v=Ps[l]
  for j in range(m):v=pdiff(v)
  AP[l,m]=pscale(v,(-1)**m)
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for j in range(1,301):term=term*I.rat(-36,2*j*(2*n+2*j+1));su=su+term
  nxt=term*I.rat(-36,602*(2*n+603));jn=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(jn,y[n]))
 return h
ha=hconstants(LMAX);lam=[C(0,1)-I.rat(1,6)]+[ha[l-1]/ha[l]-I.rat(l+1,6) for l in range(1,LMAX+1)];mult=[cip(-(l+1))/ha[l] for l in range(LMAX+1)]
def rjet(l,c0,c1):
 c=[cc(c0),cc(c1)]
 for n in range(Q-1):
  rhs=12*(n+1)**2*c[n+1]+(n*(n+1)+36-l*(l+1))*c[n]
  if n>=1:rhs=rhs+12*c[n-1]
  if n>=2:rhs=rhs+c[n-2]
  c.append(-rhs.scale(I.rat(1,36*(n+2)*(n+1))))
 return c
RJ=[rjet(l,1,lam[l]) for l in range(LMAX+1)];FJ=[rjet(l,0,1) for l in range(33)]
gco=[cip(l-1).scale(I.rat(2*l+1,36))/ha[l] for l in range(33)]
bzero={(l,0):-cip(l).scale(2*l+1)*ha[l].r for l in range(33)}
def aadd(a,b):
 r={m:list(p) for m,p in a.items()}
 for m,p in b.items():r[m]=trim(padd(r.get(m,[C()]),p))
 return r
def ascale(a,c):return {m:pscale(p,c) for m,p in a.items()}
def amul(a,b):
 r={}
 for m,p in a.items():
  for n,q in b.items():
   pq=pmul(p,q)
   if m==0 or n==0:terms=[(max(m,n),pq)]
   else:terms=[(m+n,pscale(pq,I.rat(1,2))),(abs(m-n),pscale(pmul(pq,weights[min(m,n)]),I.rat(1,2)))]
   for z,v in terms:r[z]=trim(padd(r.get(z,[C()]),v))
 return r
def project(a):
 outm={}
 for m,p in a.items():
  w=pmul(weights[m],p);top=len(p)-1+m
  if top>LMAX:raise ValueError(('degree overflow',m,top))
  for l in range(m,top+1):outm[l,m]=integ(pmul(AP[l,m],w)).scale(I.rat((2*l+1)*math.factorial(l-m),2*math.factorial(l+m)))
 return outm
def radialang(co,j):
 ans={}
 for (l,m),b in co.items():ans[m]=padd(ans.get(m,[C()]),pscale(AP[l,m],b*RJ[l][j]))
 return ans
def baseang(j):return {0:pcomb(Ps[:33],[gco[l]*FJ[l][j] for l in range(33)])}
def derive(side,Hcoef):
 H=pcomb(Ps[:5],[I.rat(v,10) for v in Hcoef]);h={1:H};hp=[{0:[C(1)]}]
 for q in range(1,Q+1):hp.append(amul(hp[-1],h))
 bs=[bzero]
 for q in range(1,Q+1):
  source={}
  for j in range(q):source=aadd(source,amul(hp[q-j],baseang(q) if j==0 else radialang(bs[j],q-j)))
  bs.append(project(ascale(source,-1)))
  print(json.dumps({'side':side,'order':q,'modes':len(bs[-1]),'max_l':max(l for l,m in bs[-1])}),flush=True)
 return bs
bp=derive('plus',[-4,3,-2,0,1]);bm=derive('minus',[4,-1,-4,6,0])
# Uniform complex-shape disk |t|<=1/2, rmin21/4, |exp(ir)|<3.
RB=[];RDB=[];SB={}
for l in range(LMAX+1):
 p=I();dp=I()
 for j in range(l+1):
  term=I.rat(math.factorial(l+j)*4**(j+1),2**j*math.factorial(j)*math.factorial(l-j)*21**(j+1))
  p=p+term;dp=dp+term*(1+I.rat(4*(j+1),21))
 inv=min(I(6).h,I.rat(6**(l+1),odddf(2*l-1)).h)
 RB.append(3*I(inv,inv,True)*p);RDB.append(3*I(inv,inv,True)*dp)
 for m in range(min(Q,l)+1):SB[l,m]=I.rat(math.factorial(l+m),math.factorial(l-m)).sqrt()
def bound(bs):
 K=I(4);KG=I(45)
 for q,co in enumerate(bs):
  for (l,m),b in co.items():
   c=crabs(b)*pwI(TAU,q)*SB[l,m]
   K=K+c*RB[l];KG=KG+c*(RDB[l]*I.rat(7,2)+RB[l]*I(l*(l+1)).sqrt())
 ratio=STEP/TAU;tv=K*pwI(ratio,Q+1)/(1-ratio);tg=KG*pwI(ratio,Q+1)/(1-ratio)
 # All regular-plane modes l>=33 at real r<=123/20. Overbound derivative separately.
 R=I.rat(123,20);l=33;first=(2*l+1)*3*pwI(R,l)/odddf(2*l+1);rat=R/I(2*l+1);plane_tail=first/(1-rat)
 gradfirst=first*(l*(l+1)/2+I.rat(7,10)*(I.rat(20*l,117)+R/I(2*l+3)))
 gradratio=rat*I.rat((l+2)*(l+2),l*l);gradtail=gradfirst/(1-gradratio)
 tv=tv+plane_tail;tg=tg+gradtail
 error=160*(I.rat(20,29)*tg+4*tv)
 return {'K':K.record(),'K_gradient':KG.record(),'whole_trace_error':tv.record(),'whole_gradient_error':tg.record(),'physical_farfield_error':error.record()},error

refined=json.loads((out/'NONZONAL_FINITE_TAYLOR_TEST_V4.json').read_text(encoding='utf-8'))
def ir(r):
 if r['denominator_power_two']!=P:raise ValueError('precision mismatch')
 return I(int(r['lo_num']),int(r['hi_num']),True)
def endpoint_bound(rec,t):
 vb=I();gb=I()
 for row in rec['jet_rows']:
  vb=vb+pwI(t,row['order'])*ir(row['coefficient_value_bound'])
  gb=gb+pwI(t,row['order'])*ir(row['coefficient_gradient_bound'])
 ratio=t/TAU;K=ir(rec['broad_shape_disk']['K']);KG=ir(rec['broad_shape_disk']['K_gradient'])
 vb=vb+K*pwI(ratio,19)/(1-ratio)+I.rat(1,10**15)
 gb=gb+KG*pwI(ratio,19)/(1-ratio)+I.rat(1,10**15)
 # Uniform actual geometry |t|<=1/5: R<6.3, a0>5.5, area<168pi;
 # C1<3.5,C0<3, rmin5.7, giving this conservative complete far-field error.
 err=200*(I.rat(7,11)*gb+4*vb)
 return {'trace_bound':vb.record(),'gradient_bound':gb.record(),'physical_error_bound':err.record()},err

def ff(bs):
 a={}
 for q,co in enumerate(bs):
  for (l,m),b in co.items():a[m]=padd(a.get(m,[C()]),pscale(AP[l,m],b*mult[l]*pwI(STEP,q)))
 return a
fp=ff(bp);fm=ff(bm)
terms=[C(1)]
for j in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,j)))
err=I.rat(81*4**401,math.factorial(401));mom=[]
for r in range(2*LMAX+1):
 v=sum((v.scale(I.rat(2,r+j+1)) for j,v in enumerate(terms) if (r+j)%2==0),C());mom.append(C(v.r.enlarge(2*err),v.i.enlarge(2*err)))
def osc(p):return sum((v*mom[n] for n,v in enumerate(p)),C())
def ataninv(q):
 s=I()
 for n in range(160):s=s+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return s.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)

def normstep(t):
 global STEP
 STEP=t;fp=ff(bp);fm=ff(bm);norm2=I()
 for m in sorted(set(fp)|set(fm)):
  pp=fp.get(m,[C()]);pm=fm.get(m,[C()]);ab=padd(pmul(pp,[v.conj() for v in pp]),pmul(pm,[v.conj() for v in pm]));cross=pmul(pp,[v.conj() for v in pm])
  norm2=norm2+(2 if m==0 else 1)*pi*(integ(pmul(weights[m],ab)).r-2*(e4*osc(pmul(weights[m],cross))).r)
 return norm2.sqrt()
rows=[]
for numerator,denominator in [(1,10),(3,20),(1,5)]:
 t=I.rat(numerator,denominator);nn=normstep(t);pp,ep=endpoint_bound(refined['plus'],t);mm,em=endpoint_bound(refined['minus'],t);er=ep+em;actual=nn.enlarge(er)
 rows.append({'t':str(numerator)+'/'+str(denominator),'trial_norm':nn.record(),'plus':pp,'minus':mm,'total_physical_error_bound':er.record(),'actual_norm_enclosure':actual.record()})
 print(json.dumps({'t':rows[-1]['t'],'trial_norm':nn.record()['display_hi'],'error':er.record()['display_hi'],'actual_lower':actual.record()['display_lo'],'actual_upper':actual.record()['display_hi']}),flush=True)
rec={'scope':'AUTHOR_RESEARCH three actual finite nonrigid geometries; exact generated outgoing trial, same full angular residual coefficient enclosure, conservative complete actual-response errors','source':'NONZONAL_FINITE_TAYLOR_TEST_V4.json','rows':rows,'uniform_geometry':'|t|<=1/5; own exclusive balls clearance>=1/10, opposite>=59/20; radius5.7..6.3, origin-star, reach>4/5; proved in companion derivation','trial_correction_order':6,'residual_jet_order':18}
(out/'NONZONAL_FINITE_FOLLOWTHROUGH.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
```

## nonzonal_finite_compact_checks_v2.py

```python
import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).resolve().parent
def gt(r,a):
 a=F(a);return int(r['lo_num'])*a.denominator>a.numerator*(1<<r['denominator_power_two'])
def lt(r,a):
 a=F(a);return int(r['hi_num'])*a.denominator<a.numerator*(1<<r['denominator_power_two'])
d=json.loads((p/'SPHERE_REAL_DUAL_AND_CURVATURE_CERTIFICATE.json').read_text(encoding='utf-8'))
h=json.loads((p/'NONZONAL_SHAPE_HESSIAN_CERTIFICATE.json').read_text(encoding='utf-8'))
a=json.loads((p/'NONZONAL_FINITE_FOLLOWTHROUGH.json').read_text(encoding='utf-8'))['rows']
checks={
'base_norm_gt_16_198':gt(d['D2_full'],F('16.198')**2),
'first_truncated_derivative_norm_between5and6':gt(h['first_positive_term'],50) and lt(h['first_positive_term'],72),
'step01_actual_between16_19and16_195':gt(a[0]['actual_norm_enclosure'],'16.19') and lt(a[0]['actual_norm_enclosure'],'16.195'),
'step015_actual_between16_18and16_19':gt(a[1]['actual_norm_enclosure'],'16.18') and lt(a[1]['actual_norm_enclosure'],'16.19'),
'step02_actual_between15and17':gt(a[2]['actual_norm_enclosure'],15) and lt(a[2]['actual_norm_enclosure'],17),
'error01_lt_1e_5':lt(a[0]['total_physical_error_bound'],'0.00001'),
'error015_lt_003':lt(a[1]['total_physical_error_bound'],'0.003'),
'computed_majorant02_between_07and_0701':gt(a[2]['total_physical_error_bound'],'0.7') and lt(a[2]['total_physical_error_bound'],'0.701'),
'bound02_does_not_certify_next_contraction':not lt(a[2]['actual_norm_enclosure'],'16.19')}
# Complete regular-plane tail at all real radii<=6.3, angular derivative included.
import math
n=33;R=F(63,10);first=(2*n+1)*3*R**n/math.prod(range(1,2*n+2,2));rat=R/(2*n+1)
gfirst=first*(F(n*(n+1),2)+F(7,5)*(F(10*n,57)+R/(2*n+3)))
gratio=rat*F((n+2)**2,n*n)
checks['full_regular_plane_value_tail_lt1e15']=first/(1-rat)<F(1,10**15)
checks['full_regular_plane_composed_gradient_tail_lt1e15']=gfirst/(1-gratio)<F(1,10**15)
R=F(27,4);first=(2*n+1)*3*R**n/math.prod(range(1,2*n+2,2));rat=R/(2*n+1)
gfirst=first*(F(n*(n+1),2)+F(7,2)*(F(4*n,21)+R/(2*n+3)))
gratio=rat*F((n+2)**2,n*n)
checks['complex_disk_regular_plane_tail_lt1']=first/(1-rat)<1
checks['complex_disk_regular_plane_gradient_tail_lt1']=gfirst/(1-gratio)<1
r={'scope':'Exact rational comparisons of full physical response enclosure and full-tail bounds; explicit error majorant is NOT actual error lower bound','checks':checks,'all_checks':all(checks.values())}
(p/'NONZONAL_FINITE_COMPACT_CHECKS_V2.json').write_text(json.dumps(r,indent=2),encoding='utf-8');print(json.dumps(r,indent=2))
if not r['all_checks']:raise SystemExit(2)
```


# Appendix O: actual compact comparison and reused norm outputs

The full new integer JSON objects are generated by the included source and preserved separately; this compact output comes from exact integer comparisons of those actual objects. The proof uses no rounded display float. The requested inequalities are verified by the complete source, not by assuming a reported boolean.

## SPHERE_REAL_DUAL_AND_CURVATURE_CERTIFICATE.json

```json
{
  "scope": "Outward integer dyadic finite arithmetic plus explicit full-mode majorants; no acoustic discretization premise",
  "P": 256,
  "N": 32,
  "Taylor_terms": 100,
  "curvature_full": {
    "lo_num": "996055384692893782246172454042699607905916594426303340157051492006184213404520",
    "hi_num": "996055384692893782246172454042699627602516616540685135381514404893298683249358",
    "denominator_power_two": 256,
    "display_lo": 8.60210219241727,
    "display_hi": 8.60210219241727
  },
  "D2_full": {
    "lo_num": "30382342519987418170587943409230533129837097079268232074419952775318611679273125",
    "hi_num": "30382342519987418170587943409230533149533697101382613869644415687786776048104687",
    "denominator_power_two": 256,
    "display_lo": 262.38703110122424,
    "display_hi": 262.38703110122424
  },
  "B_full": {
    "lo_num": "17731318772793792621638785606461480881650951024414553681375511274363058520093020",
    "hi_num": "17731318804064022125500036557583524572641177131551845759140158936828523064155926",
    "denominator_power_two": 256,
    "display_lo": 153.13065762595758,
    "display_hi": 153.13065789601254
  },
  "I_full": {
    "lo_num": "4396988282150131063325924624889832716639027927489198284925865117626084884866529",
    "hi_num": "4396988282163464862452571923100321689797099149867738300321993307032992050230239",
    "denominator_power_two": 256,
    "display_lo": 37.9731319394237,
    "display_hi": 37.97313193953885
  },
  "Gtail": {
    "lo_num": "9320024449002059350609801498056716949084942546007132895237",
    "hi_num": "9320024449002059350609801498056716949084942546007132895239",
    "denominator_power_two": 256,
    "display_lo": 8.048930207918302e-20,
    "display_hi": 8.048930207918302e-20
  },
  "Ftail": {
    "lo_num": "89956704993785550006794982238097101254",
    "hi_num": "89956704993785550006794982238097101256",
    "denominator_power_two": 256,
    "display_lo": 7.768812669872381e-40,
    "display_hi": 7.768812669872381e-40
  },
  "qerror": {
    "lo_num": "265267505150039309451559634193607498348300593163802349828880482493",
    "hi_num": "265267505150039309451559634193607498348300593163802349828942150568",
    "denominator_power_two": 256,
    "display_lo": 2.2908948866651233e-12,
    "display_hi": 2.2908948866651233e-12
  },
  "D2error": {
    "lo_num": "9848300011057190897612231456099666607184612",
    "hi_num": "9848300011057190897612231456099666607404591",
    "denominator_power_two": 256,
    "display_lo": 8.505157887662838e-35,
    "display_hi": 8.505157887662838e-35
  },
  "Berror": {
    "lo_num": "6666899563323649105244486579035611189270007696237486505914314101911",
    "hi_num": "6666899563323649105244486579035611189270007696237486505915863989683",
    "denominator_power_two": 256,
    "display_lo": 5.757646836874858e-11,
    "display_hi": 5.757646836874858e-11
  },
  "bernstein": {
    "plus": {
      "nodes": 125,
      "maxdepth": 16
    },
    "minus": {
      "nodes": 89,
      "maxdepth": 16
    }
  },
  "checks": {
    "curvature_gt_8": true,
    "curvature_lt_9": true,
    "D2_gt_262": true,
    "D2_lt_263": true,
    "B_lt_154": true,
    "I_gt_37": true,
    "I_lt_39": true,
    "qerror_lt_1e-7": true,
    "Ftail_lt_1e-30": true
  },
  "all_checks": true
}
```

## NONZONAL_SHAPE_HESSIAN_CERTIFICATE.json

```json
{
  "scope": "Full physical second normal variation for specified rational real m1 wall direction, with analytic infinite-g tail error less than1e-10 supplied in proof",
  "Hplus_P_coeffs": [
    "-4/10",
    "3/10",
    "-2/10",
    "0",
    "1/10"
  ],
  "Hminus_P_coeffs": [
    "4/10",
    "-1/10",
    "-4/10",
    "6/10",
    "0"
  ],
  "first_positive_term": {
    "lo_num": "6601991662833090685214202048547471908098526494667152194598976260136066017426234",
    "hi_num": "6601991662833090685214202048547471908098526494667152194608872240348695950878253",
    "denominator_power_two": 256,
    "display_lo": 57.015912799554826,
    "display_hi": 57.015912799554826
  },
  "second_pairing_term": {
    "lo_num": "-10723580342035363103671829858972066505637053848420311087177707203150040983008422",
    "hi_num": "-10723580342035363103671829858936774222158037298717532300963985027647787671282005",
    "denominator_power_two": 256,
    "display_lo": -92.61064734791474,
    "display_hi": -92.61064734791474
  },
  "curvature_full": {
    "lo_num": "-4121588679213851627381359429966951696039396144538485891045294999417920723982980",
    "hi_num": "-4121588679190693209533896190846945215558642013265053107888548730895145962002960",
    "denominator_power_two": 256,
    "display_lo": -35.59473454845991,
    "display_hi": -35.59473454825991
  },
  "checks": {
    "curvature_lt_minus30": true,
    "curvature_gt_minus40": true
  }
}
```

## NONZONAL_FINITE_COMPACT_CHECKS_V2.json

```json
{
  "scope": "Exact rational comparisons of full physical response enclosure and full-tail bounds; explicit error majorant is NOT actual error lower bound",
  "checks": {
    "base_norm_gt_16_198": true,
    "first_truncated_derivative_norm_between5and6": true,
    "step01_actual_between16_19and16_195": true,
    "step015_actual_between16_18and16_19": true,
    "step02_actual_between15and17": true,
    "error01_lt_1e_5": true,
    "error015_lt_003": true,
    "computed_majorant02_between_07and_0701": true,
    "bound02_does_not_certify_next_contraction": true,
    "full_regular_plane_value_tail_lt1e15": true,
    "full_regular_plane_composed_gradient_tail_lt1e15": true,
    "complex_disk_regular_plane_tail_lt1": true,
    "complex_disk_regular_plane_gradient_tail_lt1": true
  },
  "all_checks": true
}
```


# Additional COMPLETE uniform-path certificate sources

## nonzonal_uniform_path_bound.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=2048;S=1<<P;N=32;T=400
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r

# C080 dependent fixed-positive non-rigid step, all terms generated from actual base.
# Exact interval trial and conservative full parameter-Cauchy error; no fit.
Q=6;LMAX=64;STEP=I.rat(1,10);TAU=I.rat(1,2)
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,LMAX):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def pdiff(p):return [p[j]*j for j in range(1,len(p))] or [C()]
def pwI(x,n):
 v=I(1)
 for _ in range(n):v=v*x
 return v
def crabs(z):return z.r.abs()+z.i.abs()
def zeroC(z):return z.r.l==z.r.h==z.i.l==z.i.h==0
def trim(p):
 while len(p)>1 and zeroC(p[-1]):p.pop()
 return p
weight=[C(1),C(0),C(-1)]
weights=[[C(1)]]
for m in range(1,Q+1):weights.append(pmul(weights[-1],weight))
AP={}
for m in range(Q+1):
 for l in range(m,LMAX+1):
  v=Ps[l]
  for j in range(m):v=pdiff(v)
  AP[l,m]=pscale(v,(-1)**m)
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for j in range(1,301):term=term*I.rat(-36,2*j*(2*n+2*j+1));su=su+term
  nxt=term*I.rat(-36,602*(2*n+603));jn=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(jn,y[n]))
 return h
ha=hconstants(LMAX);lam=[C(0,1)-I.rat(1,6)]+[ha[l-1]/ha[l]-I.rat(l+1,6) for l in range(1,LMAX+1)];mult=[cip(-(l+1))/ha[l] for l in range(LMAX+1)]
def rjet(l,c0,c1):
 c=[cc(c0),cc(c1)]
 for n in range(Q-1):
  rhs=12*(n+1)**2*c[n+1]+(n*(n+1)+36-l*(l+1))*c[n]
  if n>=1:rhs=rhs+12*c[n-1]
  if n>=2:rhs=rhs+c[n-2]
  c.append(-rhs.scale(I.rat(1,36*(n+2)*(n+1))))
 return c
RJ=[rjet(l,1,lam[l]) for l in range(LMAX+1)];FJ=[rjet(l,0,1) for l in range(33)]
gco=[cip(l-1).scale(I.rat(2*l+1,36))/ha[l] for l in range(33)]
bzero={(l,0):-cip(l).scale(2*l+1)*ha[l].r for l in range(33)}
def aadd(a,b):
 r={m:list(p) for m,p in a.items()}
 for m,p in b.items():r[m]=trim(padd(r.get(m,[C()]),p))
 return r
def ascale(a,c):return {m:pscale(p,c) for m,p in a.items()}
def amul(a,b):
 r={}
 for m,p in a.items():
  for n,q in b.items():
   pq=pmul(p,q)
   if m==0 or n==0:terms=[(max(m,n),pq)]
   else:terms=[(m+n,pscale(pq,I.rat(1,2))),(abs(m-n),pscale(pmul(pq,weights[min(m,n)]),I.rat(1,2)))]
   for z,v in terms:r[z]=trim(padd(r.get(z,[C()]),v))
 return r
def project(a):
 outm={}
 for m,p in a.items():
  w=pmul(weights[m],p);top=len(p)-1+m
  if top>LMAX:raise ValueError(('degree overflow',m,top))
  for l in range(m,top+1):outm[l,m]=integ(pmul(AP[l,m],w)).scale(I.rat((2*l+1)*math.factorial(l-m),2*math.factorial(l+m)))
 return outm
def radialang(co,j):
 ans={}
 for (l,m),b in co.items():ans[m]=padd(ans.get(m,[C()]),pscale(AP[l,m],b*RJ[l][j]))
 return ans
def baseang(j):return {0:pcomb(Ps[:33],[gco[l]*FJ[l][j] for l in range(33)])}
def derive(side,Hcoef):
 H=pcomb(Ps[:5],[I.rat(v,10) for v in Hcoef]);h={1:H};hp=[{0:[C(1)]}]
 for q in range(1,Q+1):hp.append(amul(hp[-1],h))
 bs=[bzero]
 for q in range(1,Q+1):
  source={}
  for j in range(q):source=aadd(source,amul(hp[q-j],baseang(q) if j==0 else radialang(bs[j],q-j)))
  bs.append(project(ascale(source,-1)))
  print(json.dumps({'side':side,'order':q,'modes':len(bs[-1]),'max_l':max(l for l,m in bs[-1])}),flush=True)
 return bs
bp=derive('plus',[-4,3,-2,0,1]);bm=derive('minus',[4,-1,-4,6,0])
# Uniform complex-shape disk |t|<=1/2, rmin21/4, |exp(ir)|<3.
RB=[];RDB=[];SB={}
for l in range(LMAX+1):
 p=I();dp=I()
 for j in range(l+1):
  term=I.rat(math.factorial(l+j)*4**(j+1),2**j*math.factorial(j)*math.factorial(l-j)*21**(j+1))
  p=p+term;dp=dp+term*(1+I.rat(4*(j+1),21))
 inv=min(I(6).h,I.rat(6**(l+1),odddf(2*l-1)).h)
 RB.append(3*I(inv,inv,True)*p);RDB.append(3*I(inv,inv,True)*dp)
 for m in range(min(Q,l)+1):SB[l,m]=I.rat(math.factorial(l+m),math.factorial(l-m)).sqrt()
def bound(bs):
 K=I(4);KG=I(45)
 for q,co in enumerate(bs):
  for (l,m),b in co.items():
   c=crabs(b)*pwI(TAU,q)*SB[l,m]
   K=K+c*RB[l];KG=KG+c*(RDB[l]*I.rat(7,2)+RB[l]*I(l*(l+1)).sqrt())
 ratio=STEP/TAU;tv=K*pwI(ratio,Q+1)/(1-ratio);tg=KG*pwI(ratio,Q+1)/(1-ratio)
 # All regular-plane modes l>=33 at real r<=123/20. Overbound derivative separately.
 R=I.rat(123,20);l=33;first=(2*l+1)*3*pwI(R,l)/odddf(2*l+1);rat=R/I(2*l+1);plane_tail=first/(1-rat)
 gradfirst=first*(l*(l+1)/2+I.rat(7,10)*(I.rat(20*l,117)+R/I(2*l+3)))
 gradratio=rat*I.rat((l+2)*(l+2),l*l);gradtail=gradfirst/(1-gradratio)
 tv=tv+plane_tail;tg=tg+gradtail
 error=160*(I.rat(20,29)*tg+4*tv)
 return {'K':K.record(),'K_gradient':KG.record(),'whole_trace_error':tv.record(),'whole_gradient_error':tg.record(),'physical_farfield_error':error.record()},error

refined=json.loads((out/'NONZONAL_FINITE_TAYLOR_TEST_V4.json').read_text(encoding='utf-8'))
def ir(r):
 if r['denominator_power_two']!=P:raise ValueError('precision mismatch')
 return I(int(r['lo_num']),int(r['hi_num']),True)
def endpoint_bound(rec,t):
 vb=I();gb=I()
 for row in rec['jet_rows']:
  vb=vb+pwI(t,row['order'])*ir(row['coefficient_value_bound'])
  gb=gb+pwI(t,row['order'])*ir(row['coefficient_gradient_bound'])
 ratio=t/TAU;K=ir(rec['broad_shape_disk']['K']);KG=ir(rec['broad_shape_disk']['K_gradient'])
 vb=vb+K*pwI(ratio,19)/(1-ratio)+I.rat(1,10**15)
 gb=gb+KG*pwI(ratio,19)/(1-ratio)+I.rat(1,10**15)
 # Uniform actual geometry |t|<=1/5: R<6.3, a0>5.5, area<168pi;
 # C1<3.5,C0<3, rmin5.7, giving this conservative complete far-field error.
 err=200*(I.rat(7,11)*gb+4*vb)
 return {'trace_bound':vb.record(),'gradient_bound':gb.record(),'physical_error_bound':err.record()},err

def ff(bs):
 a={}
 for q,co in enumerate(bs):
  for (l,m),b in co.items():a[m]=padd(a.get(m,[C()]),pscale(AP[l,m],b*mult[l]*pwI(STEP,q)))
 return a
fp=ff(bp);fm=ff(bm)
terms=[C(1)]
for j in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,j)))
err=I.rat(81*4**401,math.factorial(401));mom=[]
for r in range(2*LMAX+1):
 v=sum((v.scale(I.rat(2,r+j+1)) for j,v in enumerate(terms) if (r+j)%2==0),C());mom.append(C(v.r.enlarge(2*err),v.i.enlarge(2*err)))
def osc(p):return sum((v*mom[n] for n,v in enumerate(p)),C())
def ataninv(q):
 s=I()
 for n in range(160):s=s+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return s.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)

def normstep(t):
 global STEP
 STEP=t;fp=ff(bp);fm=ff(bm);norm2=I()
 for m in sorted(set(fp)|set(fm)):
  pp=fp.get(m,[C()]);pm=fm.get(m,[C()]);ab=padd(pmul(pp,[v.conj() for v in pp]),pmul(pm,[v.conj() for v in pm]));cross=pmul(pp,[v.conj() for v in pm])
  norm2=norm2+(2 if m==0 else 1)*pi*(integ(pmul(weights[m],ab)).r-2*(e4*osc(pmul(weights[m],cross))).r)
 return norm2.sqrt()

# Actual full-residual uniform bound for the ENTIRE tested path |t|<=1/5.
original_bp=bp;original_bm=bm;coefficient_norms=[];change=I()
for q in range(1,Q+1):
 bp=[original_bp[q]];bm=[original_bm[q]];v=normstep(I(0));change=change+pwI(I.rat(1,5),q)*v
 coefficient_norms.append({'q':q,'full_farfield_coefficient_norm':v.record()})
 print(json.dumps({'order':q,'coefficient_norm':v.record()['display_hi']}),flush=True)
bp=original_bp;bm=original_bm
base=json.loads((out/'SPHERE_REAL_DUAL_AND_CURVATURE_CERTIFICATE.json').read_text(encoding='utf-8'))['D2_full']
base_interval=I.rat(int(base['lo_num']),1<<base['denominator_power_two']);base_upper=I.rat(int(base['hi_num']),1<<base['denominator_power_two']);base_norm=I(base_interval.l,base_upper.h,True).sqrt()
fdata=json.loads((out/'NONZONAL_FINITE_FOLLOWTHROUGH.json').read_text(encoding='utf-8'))['rows'][2]
err=ir(fdata['total_physical_error_bound'])
# Complete difference between the true base scattered field and its n<=32 truncation.
change=change+I.rat(1,10**20)
lower=base_norm-change-err
rec={'scope':'AUTHOR_RESEARCH uniform actual full-data lower bound for every |t|<=1/5 on the specified fixed nonrigid path; not general-family uniqueness','coefficient_norms':coefficient_norms,'uniform_trial_change_upper':change.record(),'uniform_physical_error_upper':err.record(),'uniform_actual_norm_lower_expression':lower.record(),'check_lower_gt12':lower.l>12*S}
(out/'NONZONAL_UNIFORM_PATH_BOUND.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps({'change':change.record()['display_hi'],'error':err.record()['display_hi'],'lower':lower.record()['display_lo'],'lower_gt12':rec['check_lower_gt12']}))
if not rec['check_lower_gt12']:raise SystemExit(2)
```

## nonzonal_uniform_path_compact_checks.py

```python
import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).resolve().parent
r=json.loads((p/'NONZONAL_UNIFORM_PATH_BOUND.json').read_text(encoding='utf-8'))
def lt(a,b):
 b=F(b);return int(a['hi_num'])*b.denominator<b.numerator*(1<<a['denominator_power_two'])
def gt(a,b):
 b=F(b);return int(a['lo_num'])*b.denominator>b.numerator*(1<<a['denominator_power_two'])
u=[6,3,1,1,1,1]
checks={'coefficient_norms_below_6_3_1_1_1_1':all(lt(x['full_farfield_coefficient_norm'],b) for x,b in zip(r['coefficient_norms'],u)),'uniform_trial_change_lt_116':lt(r['uniform_trial_change_upper'],'1.16'),'uniform_physical_error_lt_0701':lt(r['uniform_physical_error_upper'],'0.701'),'actual_uniform_lower_gt14':gt(r['uniform_actual_norm_lower_expression'],14)}
s=sum(F(b,5**q) for q,b in enumerate(u,1))+F(1,10**20)
checks['coarse_symbolic_lower_gt14']=F('16.198')-s-F('0.701')>14
rec={'scope':'Exact comparison for uniform actual nonrigid path lower bound; no general-family exclusion','checks':checks,'all_checks':all(checks.values())}
(p/'NONZONAL_UNIFORM_PATH_COMPACT_CHECKS.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
if not rec['all_checks']:raise SystemExit(2)
```

# Actual compact uniform-path comparison output

```json
{
  "scope": "Exact comparison for uniform actual nonrigid path lower bound; no general-family exclusion",
  "checks": {
    "coefficient_norms_below_6_3_1_1_1_1": true,
    "uniform_trial_change_lt_116": true,
    "uniform_physical_error_lt_0701": true,
    "actual_uniform_lower_gt14": true,
    "coarse_symbolic_lower_gt14": true
  },
  "all_checks": true
}
```
