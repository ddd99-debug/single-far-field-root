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
