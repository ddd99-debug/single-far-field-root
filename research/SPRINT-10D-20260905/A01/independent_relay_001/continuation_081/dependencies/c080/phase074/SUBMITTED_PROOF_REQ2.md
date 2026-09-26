# Complete proof of the finite-wavelength statement

## 0. Scope, exact data, and carrying foundations

All calculations are first at k=1,d=e3. Every decimal in the statement or trial-data appendix is the exact decimal rational written there. The finite outgoing trial coefficients are not asserted to be physical boundary densities: the whole-wall estimate below bounds their difference from the actual Dirichlet fields. Binary64 least squares selected those rational numbers, but neither optimality nor a finite residual is a premise of the proof. All final enclosures use integer outward arithmetic, full analytic mode tails, and whole-boundary norms.

The complete fixed-domain outgoing existence, uniqueness, regularity, radiation expansion, Rellich argument, and full outgoing boundary-feedback proof are reproduced in Appendix F from the exact phase052 P2 source at the stated scope. Only the fixed smooth-obstacle foundations and its Sections1–3 are used; the phase052 special construction, its old numerical searches, and its rejected req1 are not premises. The far-field error consequence used here is derived below. No prior verdict stands in for a proof.

The two responses are separate direct problems on their own complete exteriors. There are no physical interactions between the two different hypothetical obstacles; all interactions within each actual obstacle and its boundary are included. Nothing is evaluated on the part of the opposite wall lying in a solid.

## 1. Geometry, exact normalization, and actual shape differentiation

For a physical obstacle k^-1 R D, set U_phys(x)=U_D(k R^T x). Its incident part is exp(i(kR^T x)3)=exp(ikx dot d), with coefficient one. Its scattered part is outgoing, and its far field is k^-1 f_D(R^T hatx). This follows directly from |kR^T x|=k|x| and the outgoing expansion. Thus all norms divide by k and lengths by k. Scaling and rotation preserve boundedness, smooth one-sided boundaries, connected exteriors, and all distinctness certificates.

The two radius6 spheres centered at±2e3 have radial functions about0
r±(omega)=±2omega3+sqrt(32+4omega3²).
They contain closure B_(7/2), their union contains closure B5 (indeed B_sqrt32), their closures lie in B10, and the fixed balls P± are inside their own body at clearance1/4 and outside the other at clearance13/4. They are mutually noncontained. Positive radial domains about0 and their union have connected exteriors: any exterior point can move outward along its ray and then on a containing sphere. This proves the base membership and the common-domain assertion without extending fields through either solid.

For completeness, the physical shape derivative here is justified at a fixed sphere, not assumed as a nonlinear inverse. Extend a smooth normal displacement by a smooth ambient vector field supported away from a surrounding sphere. Pulling the Helmholtz variational problem in Appendix F back by Id+tV gives coefficient matrices det(DT)DT^-1 DT^-T, volume factor det(DT), unchanged outer outgoing DtN, and the pulled-back incident data. These coefficients are C2 (indeed analytic in t for a fixed V) in the bounded operator norm H1->H1*. The fixed real-frequency inverse exists by Appendix F. For small t its inverse follows from the norm-small perturbation Neumann series about that fixed inverse; this is not a low-frequency assumption. Local elliptic regularity from F upgrades derivatives to the whole smooth boundary. Differentiating in physical coordinates on common compact exterior subsets gives outgoing Eulerian fields w satisfying the homogeneous Helmholtz equation, and differentiating U_t(x+t h nu)=0 gives w=-h partial_nu U on the WHOLE original wall. The exact separated outgoing solution below then determines w uniquely. The same argument supplies second derivatives used in Section6. It supplies no uniform global inverse for arbitrary shapes.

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

## 3. Full-real dual calculation and certificate

First consider real zonal h±. The actual derivative is
A h=E K(-h+g)-E^-1 K(-h-g).
Put D+=E^-1 Delta0 and D-=E Delta0, and let D±,n=(2n+1)/2 integral D±P_n. Define real functions
q+=Re[-g sum m_n conjugate(D+,n)P_n],
q-=Re[g sum m_n conjugate(D-,n)P_n].
Orthogonality integral P_nP_l=2delta_nl/(2n+1) gives exactly
Re<Delta0,A h>=2pi integral_(−1)^1(h+q++h-q-)dmu.
No conjugate of g or of m_n has been inserted: this is the real pairing of the physical complex derivative. Surface coordinates here use angular measure; h remains normal length.

For arbitrary real nonzonal controls, average about e3. The two centered spheres, the coefficient-one incident plane, Delta0, and each direct response commute with those rotations. Averaging preserves the pointwise box, and orthogonal projection onto the zonal part cannot increase the error norm. Equivalently the same real pairing only sees the zonal averages. This proves that the resulting bounds apply to ALL smooth real controls, not only the computed basis.

Let B=2pi integral(|q+|+|q-|), I=2pi integral(q++q-). The integer certificate gives
262<||Delta0||²<263, B<154, 37<I<39.
Here is the full finite-to-infinite error accounting. Let f_N,g_N use n<=32, Fbd=(N+1)^2+Ftail and Gbd=(N+1)^2/6+Gtail. Then |D±,n|<=2(2n+1)Fbd. The high dual sum is bounded by Ktail=2Fbd*36Gtail; its total sup is bounded by Kbd=2Fbd*6(N+1)^2+Ktail. Using f_N instead of f in retained dual coefficients adds at most Klowerr=2Ftail*6(N+1)^2. Consequently each full q differs from its finite polynomial by at most
qerr=Gtail*Kbd+Gbd*(Ktail+Klowerr).
Both B and I have error at most8pi*qerr. The Delta norm-square error is at most16pi Ftail(2Fbd+Ftail). These are the exact majorants used in the source, with qerr<3*10^-12.

The retained projections are integrals of polynomials and exp(±4i mu). The exponential is summed through degree100 with absolute Taylor remainder at most3^4*4^101/101!, integrated with exact monomial moments. Coefficients and all operations use outward integer intervals with denominator2^256. The integral of each real polynomial's absolute value is enclosed by conversion to Bernstein coefficients on[-1,1] and exact dyadic de Casteljau subdivision. Same-sign cells are integrated exactly as interval polynomials; mixed cells use |integral q| below and the integrated Bernstein absolute-coefficient majorant above. Thus neither sampled quadrature nor root guesses are used. The complete source, actual output integers, and reconstruction instructions are appended.

Cauchy-Schwarz against Delta0 now gives
||Delta0+A h||/||Delta0|| >=1-HB/||Delta0||² >1-77H/131 (H>0).
Quarter contraction therefore requires H>393/308. For -ell<=h<=u, minimization of the REAL integrand on that box yields
Re<Delta0,A h> >=-[(u+ell)B-(u-ell)I]/2.
At ell=1/5,u=9/5 the cost is less than154-(4/5)37=622/5. Dividing by ||Delta0||²>262 proves the strict lower bound344/655. This proves (A)'s physical norm and (B). It is a one-base derivative obstruction, not a nonlinear no-go.

## 4. Finite endpoint geometry, complete trial fields, and actual response errors

The exact coefficients in (C) all belong to[-1/5,9/5]. Bernstein positivity and the partition of unity imply29/5<=r<=39/5. Its derivative formula gives |r_mu'|<=8 and |r_mu''|<=56. Along every unit-speed great circle, |r'|<=8 and |r''|<=64. The whole radial surface is real analytic, including at the poles. It bounds an embedded one-sided radial solid about its center with connected exterior.

For x=c+r omega, c=±2e3, the outward normal has numerator r omega-grad_S r. Therefore
x dot nu >=[r(r-2)-2|grad_S r|]/sqrt(r²+|grad_S r|²) >=(151/25)/12>0.
The origin is inside. Every ray from0 exits exactly once: every crossing is transverse with positive outward radial normal, so a later entry is impossible. Thus each body and their union are radial about0 as required. The radii and centers give support inside B_(49/5), inner core B_(19/5), and union core B_sqrt(741/25); hence the strict B_(7/2), B5 and B10 conditions hold.

A point of P+ is within distance23/4=5.75 of the plus center and at least37/4=9.25 from the minus center. Hence the own-wall clearance is at least29/5-23/4=1/20, and the opposite-body clearance at least37/4-39/5=29/20. The minus case is identical. These comparisons hold throughout both coefficient segments.

For reach, let X(omega)=c+r(omega)omega. Along a unit-speed great-circle arc, ||X''||<88, while |X(omega)-X(omega')|>=rmin|omega-omega'|>=2rmin dist_S(omega,omega')/pi. Since nu_X dot X'=0, integration gives |nu_X dot(X'-X)|<=44 dist_S². Therefore for all distinct surface points
|X'-X|²/[2|nu_X dot(X'-X)|] >=rmin²/(22pi²)>3/20.
If a point had two nearest surface points at distance less than3/20, equal-distance subtraction would contradict this inequality. Thus the reach bound follows directly from its unique-nearest-point definition. It covers inward and outward neighborhoods. The maximum material speed on a coefficient segment is at most the largest absolute coefficient increment; the two segments have total at most9/5+2=19/5. This supplies explicit finite support, clearances, reach, strict radial access and material cost, not a compactness assertion for an infinite sequence.

The proof data appendix gives exact decimal-rational coefficients c±,n^s, 0<=n<=72, defining the outgoing trial fields in center coordinates
V±^s(c±+r omega)=e^(±2i)[e^(ir mu)+sum_(n=0)^72 c±,n^s h_n(r)/h_n(6) P_n(mu)].
The common phase e^(±2i) has unit modulus. All singularities are at the center, strictly inside the corresponding solid. Every V is smooth up to the WHOLE actual boundary. There is no ring quadrature or missing azimuthal factor. The complete actual correction e=U-V is outgoing with boundary value -V on the whole same obstacle.

Let q=||V||_L2(Gamma), G1=||grad_Gamma V||2. The reproduced multiplier/Green proof F gives
||partial_nu e||2 <=C1 G1+C0 q,
C1=2R/a0+sqrt(R/a0), C0=2(1+R)/a0.
The far-field limit of its exact signed representation e=integral[g partial_nu Phi-Phi partial_nu e] gives
||e^infty||_L2S2 <=sqrt(A/(4pi))[C1 G1+(C0+1)q].
Both layer terms are retained. For the present sphere-centered star-shaped surfaces, R<8, a0>29/10, A<512pi, so C1<8,C0<7. Writing b=sup|V| and b1=sup|d_mu(V composed with the whole wall)|, the metric on the axisymmetric surface gives q<=sqrt(A)b and G1<=sqrt(A)b1/(29/5). Hence
||e^infty|| <512[(40/29)b1+8b].
This is a full physical response bound, with no small-frequency or discrete-inverse premise.

The whole trace certificates (not sample maxima) give for step1
plus: b<10^-14, b1<10^-11;
minus: b<1.55*10^-8, b1<1.22*10^-5.
They imply the sum of the two actual far-field errors is less than1/100. For step2 the corresponding bounds are
plus: b<1.3*10^-12, b1<1.8*10^-9;
minus: b<7.5*10^-11, b1<1.19*10^-7,
which imply the sum is less than1/1000.

Here is why these are WHOLE-wall bounds. At each of512 rational midpoint cells covering[-1,1], the exact trial wall function is evaluated by outward Taylor jets of order20. The interval includes both poles; smoothness there comes from the polynomial mu geometry, not a deleted cap. For a complex mu within rho=1/64 of[-1,1], Bernstein differentiation gives |r'|<=8(1+rho)^7<9, |r|>28/5, and |exp(ir)|,|exp(ir mu)|<2. The tube is contained in the Bernstein ellipse with parameter5/4, since its sum of distances to±1 is at most2+2rho<5/4+4/5. The elementary maximum principle applied to w^-n P_n((w+w^-1)/2) proves |P_n|<=(5/4)^n there. Thus a Cauchy majorant is
K=2+2 sum_n |c_n|_1 min(6,6^(n+1)/(2n-1)!!) (5/4)^n sum_(m=0)^n (n+m)!/[2^m m!(n-m)!(28/5)^(m+1)].
The exact jets use the normalized outgoing radial recurrence and the exponential-jet recursion. With delta=1/512, t0=delta/rho=1/8, the omitted value and derivative tails are bounded by
K t0^21/(1-t0),
(K/rho)t0^20[21-20t0]/(1-t0)^2.
The displayed certificates include these tails and all rounding. No geometric sample alone certifies a norm. Complete executable code and actual outputs are appended.

For finite local far-field polynomials F±, their full translated difference norm is computed exactly from
||E F+-E^-1 F-||²=2pi[ integral(|F+|²+|F-|²)-2Re(e^(4i) integral e^(-4i mu)F+conjugate(F-))].
Polynomial integrals and exponential remainders are treated by the same outward scheme. The actual finite trial norms lie in(15.327,15.329) and(15.153,15.155). Adding the full physical errors gives the asserted conservative intervals for Delta1,Delta2, and elementary squaring gives their stated contraction ratios.

For the first nonlinear error, the exact initial shape source is -h^1 g. Multiply the degree8 h^1 by g_N, project exactly (degree40), and apply the exact outgoing multipliers. The omitted initial derivative far-field norm is at most6sqrt(4pi)||h^1||infinity Gtail per body; the omitted initial f is bounded as in Section3. Their combined effect is below10^-12. The full all-angle norm of the difference between the finite endpoint trials and this linearized residual lies in(.215,.217). Adding the actual endpoint error<.01 and the complete mode tail proves1/5<||Delta1-(Delta0+A h^1)||<23/100. This is an actual finite-displacement nonlinear error, not a uniform estimate for arbitrary future controls. Statement (C) follows.

## 5. Reproducible integer arithmetic and evidence boundary

Every arithmetic interval is a pair of integer numerators over2^256. Addition is exact, multiplication takes floor/ceiling of the four endpoint products, and division takes floor/ceiling of all endpoint quotients after checking that zero is excluded. Complex rectangles are built from those real operations. Square roots use integer isqrt with outward adjustment. Pi is enclosed by Machin's arctangent identity with explicit alternating tails. The endpoint coefficient strings are converted to exact rationals. No floating output digit is used as an enclosure endpoint.

The mathematical data fixtures below contain every exact geometry/trial coefficient read by the certificates. The actual larger diagnostic files and their hashes are separately preserved; their optimizer histories and unused half-step data are not mathematical premises. The code appendix specifies the common exact prefix and every complete body, so concatenation reconstructs each actual certificate source; hashes bind the original full files. The first and updated whole-wall sources differ only by the explicitly listed input-name, row-index and output-name substitutions. This representation is deterministic source reconstruction, not a claim that a later reconstruction is a contemporaneous raw transport log. Actual source files, outputs and tool failures remain distinct.

The initial NumPy import failed and was replaced in a separate source with installed-Python standard-library code. No environment was changed. One first response-refinement source recomputed the geometry; that source/output remain diagnostic. The carrying refinement explicitly loads the exact original coefficients. These are operational/preparation facts, not mathematical rejections or carrying numerical premises.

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

## 7. Terminal reach and exact limits

The containing-ball first/second eigenvalue, slab/cylinder, and local-envelope results are screened in the separate route table using Ikehata1912.05139 and the complete Stefanov-Uhlmann primary proof. They are not being re-proved as a new inverse result. In particular the exclusive balls force a common-ball radius at least31/4, and the union B5 core prevents using a differently shaped common containing domain with second Dirichlet eigenvalue at least1. These literature-screening comments do not assert a sphere-subfamily uniqueness theorem as part of (A)-(D). No converse is inferred.

The statement supplies an actual finite-wavelength full-real amplitude-cone obstruction, two actual complete-data contractions with nonlinear error and finite legal geometry budgets, and a full physical non-rigid second-order countertest. The second step was selected after recomputing the changed outgoing response; its certificate proves its endpoint fields, not global optimality or an inverse from the finite fit. Both residuals remain positive and of order15/k. Further cumulative full-response correction, adequate control cost, and a distinct exact endpoint are not proved. None of no-contact, nesting, inaccessible contact or arbitrary original topology has been reduced to this construction family. The full original alternative remains unresolved.


# Appendix F0: complete reused outgoing multiplier and fixed-domain foundations

The following source excerpts are exact text, with only this outer heading added. Original source: results/c018_original/C018_NATIVE_LEAD_001/phase_052/P2.md. Sections4-5 of that old construction are not used. Internal references to its numerical work are historical and not premises here.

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




# Appendix D: COMPLETE exact data fixtures

For reconstruction save each JSON block under the indicated input filename alongside the Python sources. These minimal fixtures include EVERY field consumed by the certificates. A number encoded as a string denotes that exact decimal rational. The original larger files are preserved; unused optimizer output is not a proof premise. Row positions are intentionally retained. The extraction source parse_float=str prevents a new rounding step.

## Input filename FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json

```json
{"rows":[{"plus_control":["0.1010388239708876","0.24435517818900607","0.02077310557637992","-0.2","-0.2","-0.2","-0.2","-0.2","-0.2"],"minus_control":["-0.2","0.6602796505357917","-0.2","-0.2","-0.2","-0.2","-0.2","-0.2","1.8"],"plus":{"coeffs":[["0.016372611744572517","-0.00376432085544293"],["0.0815276386334919","0.49433057458979796"],["-0.27857810768267666","0.060146625373988204"],["0.03231196077203866","0.8519493954578092"],["-1.7273423466031765","0.07133303588368319"],["-0.029825094111999337","-1.757358128081541"],["1.2376384726203262","0.060227753626821916"],["-0.12871238911656754","0.6453051919220057"],["-0.23882956478264158","-0.1271897311023372"],["0.07717297101533538","-0.04342812674137226"],["-0.017141368267368985","0.026924028386560266"],["0.0005957820491775534","-0.019614901555758388"],["0.008638866120801456","0.007995966620334046"],["-0.005932944598296655","0.0009365229313758171"],["0.0015270525211007026","-0.0023275231088455317"],["0.00020009791582391442","0.0012729174245847891"],["-0.00048001883488533456","-0.00041869654377185527"],["0.00032802388953639586","-3.820325213575786e-06"],["-0.0001193516690597383","0.0001164915562121262"],["2.9215733069706905e-06","-8.235624398787306e-05"],["2.6101534803520086e-05","3.0584243044145435e-05"],["-1.9560493329384138e-05","-2.7387951891420857e-06"],["8.179930864645867e-06","-5.4051748197113075e-06"],["-1.2481371262278918e-06","4.713360057167462e-06"],["-1.0945116871702638e-06","-2.1504881378361863e-06"],["1.1067544689253254e-06","4.3459044848282e-07"],["-5.50797811665245e-07","1.9881415817339822e-07"],["1.4020007643781848e-07","-2.52510600102434e-07"],["2.9716495764562556e-08","1.3943217085859138e-07"],["-5.622304966968471e-08","-4.224844851709428e-08"],["3.457117749541636e-08","-2.4424685574753645e-09"],["-1.2093261396583602e-08","1.2046100083790016e-08"],["6.396874921194672e-10","-8.381686859106477e-09"],["2.4520680362665854e-09","3.3357307291173224e-09"],["-1.9862195272228937e-09","-4.603239702995843e-10"],["8.902593247753662e-10","-4.638977804790328e-10"],["-1.848835683138335e-10","4.582467323668742e-10"],["-7.705749249147983e-11","-2.3065253246529536e-10"],["1.0244334646737752e-10","6.186922971930179e-11"],["-5.813618483345311e-11","9.43746272979349e-12"],["1.8815280404625153e-11","-2.2046156066364767e-11"],["-5.5875774674357424e-14","1.4260880482439665e-11"],["-4.509074361355816e-12","-5.3751588591114215e-12"],["3.401395198003273e-12","5.892063981065876e-13"],["-1.4664807620139892e-12","8.568759072093703e-13"],["2.804720894669543e-13","-7.860341911475683e-13"],["1.4337665483962957e-13","3.831130674642598e-13"],["-1.752760001939898e-13","-9.698101159311283e-14"],["9.692175332051802e-14","-2.052324666000383e-14"],["-3.022819231335327e-14","3.9199748699297274e-14"],["-9.301633643253327e-16","-2.432006216128256e-14"],["7.954768763722671e-15","8.422956976446907e-15"],["-5.80334008601386e-15","-4.695503480256367e-16"],["2.401553164258189e-15","-1.4947169119970867e-15"],["-4.493970202282467e-16","1.0584097682208929e-15"],["-2.4035218377483887e-16","-7.77445395958091e-16"],["3.2122024678274866e-16","9.516474040127324e-16"],["-3.9837175691644654e-16","-1.2538032792608564e-15"],["5.364533627006744e-16","1.0666055595772987e-15"],["-6.415059338505035e-16","-9.235625570346047e-16"],["6.648186638337316e-16","3.532197000102527e-16"],["-5.298931987558039e-16","-2.6057933525593035e-16"],["3.7281366675542473e-16","-1.9912163249206566e-16"],["-4.482338427432282e-16","9.27454262257687e-17"],["4.296365847970472e-16","4.593864453377124e-17"],["-6.124736008613799e-16","-6.855321965682357e-17"],["5.413791411691623e-16","-1.369399637273194e-17"],["-2.926686737444221e-16","4.160034192886443e-16"],["1.3196847086700726e-17","-6.655970203314716e-16"],["2.665212010778237e-16","9.30840941319534e-16"],["-3.851469322653642e-16","-7.953233300358312e-16"],["2.9652344053231644e-16","7.051182976458447e-16"],["-1.0362517095850149e-16","-3.0744421582389846e-16"]]},"minus":{"coeffs":[["0.02729463110757361","-0.024037253528236713"],["0.04443070036288405","0.5513721702099852"],["-0.23428750594232495","-0.012266844210647328"],["-0.043966705697546044","0.9136361900162374"],["-1.6499030976240392","-0.03632908812905717"],["-0.04446048200153141","-1.7021904799185783"],["1.3385360179347572","0.007014079177721915"],["-0.08395419085603828","0.7801010374490975"],["-0.25159730285945664","-0.058290568939074035"],["0.0486105301113536","0.08612368022759691"],["-0.15148610138096613","0.11287773980889669"],["-0.10646057889845119","-0.0033995459070366198"],["-0.10470877493187704","0.03608281145771284"],["-0.131527553271839","-0.015547044242076074"],["-0.09817735650564412","-0.032546694811059824"],["-0.09994274190635932","-0.03482313235670616"],["-0.08829337485018257","-0.05350487264334881"],["-0.07395086028673782","-0.05462124431961844"],["-0.0667185088342117","-0.05885506614563046"],["-0.05478682498678294","-0.06093396518843271"],["-0.04632801770927196","-0.05927744077277732"],["-0.038519129087912767","-0.05850092596613752"],["-0.03105647920377519","-0.055772808923077975"],["-0.0253030318226519","-0.05277321670708141"],["-0.01997373975312136","-0.04959818787357541"],["-0.015607071024035418","-0.04599447081669032"],["-0.011983340194766337","-0.04253611834782932"],["-0.008899337900597168","-0.03904572924772059"],["-0.006431256107796617","-0.035674568914201496"],["-0.004390838933495806","-0.03248738990037419"],["-0.002752949488344541","-0.029458861032051354"],["-0.0014547018922783878","-0.02664811512493897"],["-0.00042500417807862393","-0.02403999055739843"],["0.00036679864353517843","-0.021638337502190644"],["0.0009707507488739242","-0.019442487498053804"],["0.0014183965328827242","-0.01743825568736833"],["0.0017380229313908558","-0.015619184061602755"],["0.0019561106867314053","-0.013971868438235674"],["0.002091503930383941","-0.012483930802271278"],["0.0021619591473892963","-0.011143351008447922"],["0.0021812877770950446","-0.009937031434762792"],["0.0021607442952564066","-0.008853180850336916"],["0.002109789302554011","-0.007880025189572957"],["0.002035682325059087","-0.007006463602003936"],["0.0019443588838609993","-0.006222134798278763"],["0.0018404098278818324","-0.005517230080957587"],["0.0017273659524319888","-0.004882750407888947"],["0.0016079748193879072","-0.0043104171989884164"],["0.0014843198810409596","-0.003792760923355863"],["0.0013580607209434808","-0.0033231888889533943"],["0.001230579957595478","-0.0028960186428599174"],["0.0011031331494565498","-0.002506551291507577"],["0.0009769778048185187","-0.0021510880189438324"],["0.0008534490770380736","-0.0018269196843934367"],["0.0007340027394533516","-0.0015322579939732498"],["0.0006202013639209881","-0.0012660963467677662"],["0.0005136505314839388","-0.0010280069004874322"],["0.00041589320594060113","-0.0008178791863017244"],["0.00032827628002767527","-0.0006356322736967262"],["0.00025180980797699236","-0.00048092747856168857"],["0.0001870493569135691","-0.0003529336664748782"],["0.00013402017311090093","-0.0002501738150167754"],["9.220115307988062e-05","-0.00017047914520490996"],["6.058347681541872e-05","-0.00011107366661732533"],["3.7779816031747057e-05","-6.874417026449947e-05"],["2.2184714884444583e-05","-4.009508747491738e-05"],["1.2147428286475782e-05","-2.18209227371053e-05"],["6.1205003078707e-06","-1.0933919965465855e-05"],["2.787554878211824e-06","-4.954674678569178e-06"],["1.1177635894566703e-06","-1.9774193153562974e-06"],["3.768009352772254e-07","-6.636742012777304e-07"],["9.932184286726207e-08","-1.7416819433490912e-07"],["1.6399508192439946e-08","-2.8620502879320413e-08"]]}}]}
```

## Input filename UPDATED_FINITE_RESPONSE.json

```json
{"rows":[{},{"plus_control":["-0.03787222063511271","0.8769244502230195","-0.2","-0.2","-0.2","-0.2","-0.2","-0.2","-0.2"],"minus_control":["-0.2","0.6123484839476737","-0.2","-0.2","-0.2","-0.2","-0.2","1.6397690588037537","1.8"],"plus":{"coeffs":[["-0.0074953015105317","-0.01811034531133624"],["0.14268393778193872","0.5190168147322086"],["-0.34208360208998057","0.061572673369938366"],["0.045287812872003355","0.8109717919642947"],["-1.6535891532110583","0.1175950134059757"],["-0.17166086956850002","-1.749542619027639"],["1.3758724963122715","-0.031604891949717044"],["-0.19089330822595083","0.7872718304553757"],["-0.2688667577420021","-0.24876689636557114"],["0.15724312538970575","0.008213713337993282"],["-0.08759482514081032","0.04430420530975784"],["0.02817249707225434","-0.06686309342928878"],["0.01772769349487697","0.045980181843980526"],["-0.02769808310252323","-0.013688898976229928"],["0.01848716960203285","-0.0048779389512205095"],["-0.0070377508410466635","0.010022263845150743"],["-0.0005990517940425822","-0.008048807618556746"],["0.0036251579937330936","0.003873651846591003"],["-0.00340171050228574","-0.00046832933139059825"],["0.001885306120197672","-0.0011658013085570286"],["-0.0004665103924414488","0.0013715064520522086"],["-0.00032489451496529734","-0.0008976240650891462"],["0.0005301481223004412","0.0003318453081474244"],["-0.0004038579733735681","4.356697193435409e-05"],["0.0001874728234911282","-0.0001863636808740062"],["-1.980540681473743e-05","0.00017269767168781995"],["-5.9928405672477076e-05","-9.792377998378285e-05"],["7.03497841350721e-05","2.694678647890042e-05"],["-4.70005550910773e-05","1.4200466198159622e-05"],["1.8423850930220217e-05","-2.6287670371852604e-05"],["1.1263448951042327e-06","2.1147328931136536e-05"],["-9.113597898727333e-06","-1.0635195903246696e-05"],["8.997649471796887e-06","1.938925050278008e-06"],["-5.438593795764225e-06","2.5733010597442757e-06"],["1.7835574143787208e-06","-3.5218899355375975e-06"],["4.9078654762351e-07","2.5640615751685267e-06"],["-1.2858059949019454e-06","-1.1551680755110905e-06"],["1.1332270869005131e-06","9.750663410068318e-08"],["-6.295753977427722e-07","3.989690020579868e-07"],["1.6826436888194298e-07","-4.6068278865646316e-07"],["9.693324031104255e-08","3.1016140952734444e-07"],["-1.7501627329550912e-07","-1.2550540980408214e-07"],["1.4185472834014775e-07","-3.0073265750910063e-09"],["-7.306989835363449e-08","5.7810143945530004e-08"],["1.514087153203792e-08","-5.9560293851105716e-08"],["1.5902656478715404e-08","3.755445845944537e-08"],["-2.3376152338775214e-08","-1.3614978270625102e-08"],["1.7725746874063133e-08","-2.0276341922969914e-09"],["-8.506351826377167e-09","8.087217083377086e-09"],["1.2405403192452958e-09","-7.657210858906492e-09"],["2.4081278055376695e-09","4.557575359026693e-09"],["-3.0898078563765693e-09","-1.4701520858626586e-09"],["2.2157039637445155e-09","-4.3923059515681236e-10"],["-9.927958933270559e-10","1.1088017398367003e-09"],["8.085099292298207e-11","-9.819773202679416e-10"],["3.4948679936958266e-10","5.545513571165188e-10"],["-4.05939687020962e-10","-1.5729656405568057e-10"],["2.7715976380305186e-10","-7.641832353013262e-11"],["-1.1585640287155277e-10","1.5005207735270143e-10"],["1.288375155622929e-12","-1.2565631491885499e-10"],["4.9414792768828114e-11","6.750278361295634e-11"],["-5.2866069714893946e-11","-1.6554345175037742e-11"],["3.426271859784449e-11","-1.1939635006405232e-11"],["-1.3089621037218169e-11","1.9805045557099024e-11"],["-1.058444246202435e-12","-1.5699294659095862e-11"],["6.636937158386995e-12","8.000457669058956e-12"],["-6.310819915584934e-12","-1.749420718914734e-12"],["3.6185135438277775e-12","-1.4461339156047247e-12"],["-1.0858855589595292e-12","2.129284610412696e-12"],["-2.69931735712362e-13","-1.5599430788464053e-12"],["5.609941788426992e-13","7.739925538411728e-13"],["-3.4984239453978095e-13","-2.550929870696112e-13"],["1.0647920804244791e-13","4.359185085462999e-14"]]},"minus":{"coeffs":[["0.03605967019417782","-0.024709077606105315"],["0.04856558880677555","0.5530897845979212"],["-0.22040150926742946","0.009071733468557384"],["-0.08452437555325583","0.9449049105902095"],["-1.7053552273291577","-0.07630856218905982"],["-0.022721868320658672","-1.7716785755381728"],["1.411778588587605","-0.013247053046054443"],["-0.004353679424106784","0.8599075314489129"],["-0.3130794552846511","0.09612392200895867"],["-0.15612468071306973","0.12921543381718892"],["-0.3503613885049455","-0.010039676146931822"],["-0.20685914894089283","-0.23598489861808453"],["-0.06315362298443469","-0.22991662455553621"],["0.03740335271148029","-0.2292189529004428"],["0.1452169018134747","-0.15088778930325605"],["0.16593902037233657","-0.04528088209921888"],["0.14887017778059763","0.03148985376352549"],["0.10299998637281754","0.09062242013044"],["0.041240979403383976","0.10985034990291824"],["-0.00924030472130286","0.09932716257255925"],["-0.044905294670375705","0.07160058268419492"],["-0.06034680817835571","0.035301554297020914"],["-0.057891195362768495","0.0029167528312869584"],["-0.04436523858733863","-0.020496039511377236"],["-0.02537199223514457","-0.03262514756766856"],["-0.007012115296997517","-0.03414041170549489"],["0.0070943567775534596","-0.028304471056884262"],["0.015401556601756525","-0.018502816609414753"],["0.017930866541624735","-0.00806220630655712"],["0.016061165939590998","0.0006611938456708975"],["0.011559637008295322","0.006474183760794766"],["0.006186319939972381","0.009118644322438193"],["0.001316214327214452","0.009102063190058903"],["-0.002245079673111964","0.007292971261405136"],["-0.004207664852959124","0.004635507988591985"],["-0.004704899777753879","0.0019381029053940732"],["-0.0041187755844270995","-0.00025501500935940196"],["-0.002919637143634972","-0.0016774866285811222"],["-0.0015456433909736417","-0.00230479323363928"],["-0.0003231714009821807","-0.0022777675852576904"],["0.0005591278461847845","-0.0018184267267571971"],["0.0010420437572170305","-0.0011599162143840478"],["0.0011643505538497562","-0.0004962286312129762"],["0.0010220364917947293","4.244847750273371e-05"],["0.0007306018751778513","0.0003937372929104374"],["0.00039585516027907487","0.0005525261803788291"],["9.660450534983525e-05","0.0005525930229562159"],["-0.00012153148758362105","0.0004470128760110894"],["-0.00024382219178784525","0.00029136856932446834"],["-0.0002788432042614989","0.0001321674445915658"],["-0.00024897056054611663","9.50112533848274e-07"],["-0.00018140804207378595","-8.673490392257598e-05"],["-0.00010131555537814518","-0.00012890942159335687"],["-2.7670278461225152e-05","-0.00013295137002586978"],["2.827159883541894e-05","-0.00011100148270808142"],["6.248372456493225e-05","-7.600296191570751e-05"],["7.643355521941728e-05","-3.892921335052377e-05"],["7.48633639044851e-05","-7.334110830159568e-06"],["6.369148686778228e-05","1.493445400343111e-05"],["4.841670521446881e-05","2.7190571603993466e-05"],["3.31796859795863e-05","3.092134729787571e-05"],["2.0450551769887456e-05","2.8700830101910498e-05"],["1.1188936480233704e-05","2.326353049777346e-05"],["5.27053590843679e-06","1.6878874211304204e-05"],["1.983854056544973e-06","1.1058593392024465e-05"],["4.525752448014979e-07","6.544939770848739e-06"],["-8.982978358675972e-08","3.479408460309725e-06"],["-1.8065204503335597e-07","1.6424504131192266e-06"],["-1.2591438538026403e-07","6.755378759643741e-07"],["-6.041412434152815e-08","2.3483605421540404e-07"],["-2.126755311209893e-08","6.553151752376792e-08"],["-5.192057014382896e-09","1.3290886810982368e-08"],["-6.875682633347085e-10","1.502292190709838e-09"]]}}]}
```

# Appendix C: COMPLETE executable certificates

Use the installed Python standard library; no third-party dependency or package installation. Each body below is prefixed by exactly the following COMMON_PREFIX block (including its final newline). This deterministic concatenation reconstructs the corresponding original executed source byte-for-byte. Execute each .py in a directory containing the preceding two input fixtures. The updated whole-wall source is included in full body form. The five full-source hashes are in the separate dependency binding.

## COMMON_PREFIX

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
```

## Complete body: sphere_real_dual_and_curvature_certificate.py

```python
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

## Complete body: finite_whole_trace_certificate.py

```python

# Standalone whole-boundary verification of exact decimal-rational trial fields.
from fractions import Fraction
NJ=20;CELLS=512;RHO=I.rat(1,64)
source=json.loads((out/'FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json').read_text(encoding='utf-8'))
def dec(v):
 f=Fraction(str(v));return I.rat(f.numerator,f.denominator)
def crabs(c):return c.r.abs()+c.i.abs()
def jzero():return [C() for _ in range(NJ+1)]
def jc(c):r=jzero();r[0]=cc(c);return r
def ja(a,b):return [x+y for x,y in zip(a,b)]
def js(a,c):return [x*c for x in a]
def jm(a,b):return [sum((a[j]*b[n-j] for j in range(n+1)),C()) for n in range(NJ+1)]
def ji(a):
 b=jzero();b[0]=C(1)/a[0]
 for n in range(1,NJ+1):b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),C())/a[0]
 return b
def exp_ireal(q):
 term=C(1);s=C(1)
 for m in range(1,121):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # |q|<10 at every real center; absolute tail <=3^10*10^121/121!
 tail=I.rat(3**10*10**121,math.factorial(121))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def je(a):
 if a[0].r.l!=0 or a[0].r.h!=0:raise ValueError('exponent constant is not pure imaginary')
 b=jzero();b[0]=exp_ireal(a[0].i)
 for n in range(1,NJ+1):b[n]=sum((a[j]*j*b[n-j] for j in range(1,n+1)),C()).scale(I.rat(1,n))
 return b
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
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw
def radial_jet(pw,x0):
 return [C(sum((pw[m]*math.comb(m,j)*power(x0,m-j) for m in range(j,9)),I())) if j<=8 else C() for j in range(NJ+1)]
def power(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def cauchy_bound(co,h):
 # Every radius graph in beta box[-.2,1.8] has |r(z)|>28/5 on the rho tube.
 # |exp(ir)|,|exp(ir z)|<2 and |P_n(z)|<=(5/4)^n there.
 K=I(2)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[]
for side in ['plus','minus']:
 row=source['rows'][0];beta=[dec(v) for v in row[side+'_control']];co=[C(dec(z[0]),dec(z[1])) for z in row[side]['coeffs']];M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 K=cauchy_bound(co,hc);ratio=I.rat(64,CELLS)
 rem=K*power(ratio,NJ+1)/(1-ratio)
 # Sum_(m>NJ) m ratio^(m-1) =ratio^NJ[(NJ+1)-NJ ratio]/(1-ratio)^2
 drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
 maxv=0;maxd=0;largest_cell=None
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  p=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  val=ja(p,ja(js(R0,co[0]),js(jm(R1,P1),co[1])))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   val=ja(val,js(jm(R2,P2),co[n+1]));R0,R1=R1,R2;P0,P1=P1,P2
  delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
  db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
  if vb.h>maxv:maxv=vb.h;largest_cell=cell
  maxd=max(maxd,db.h)
 records.append({'side':side,'M':M,'K':K.record(),'tail_value':rem.record(),'tail_derivative':drem.record(),'sup_value_upper':I(0,maxv,True).record(),'sup_dmu_upper':I(0,maxd,True).record(),'largest_cell':largest_cell})
 print(json.dumps(records[-1]),flush=True)
result={'scope':'Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','source':'FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json','records':records}
(out/'FINITE_WHOLE_TRACE_CERTIFICATE.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
```

## Complete body: updated_whole_trace_certificate.py

```python

# Standalone whole-boundary verification of exact decimal-rational trial fields.
from fractions import Fraction
NJ=20;CELLS=512;RHO=I.rat(1,64)
source=json.loads((out/'UPDATED_FINITE_RESPONSE.json').read_text(encoding='utf-8'))
def dec(v):
 f=Fraction(str(v));return I.rat(f.numerator,f.denominator)
def crabs(c):return c.r.abs()+c.i.abs()
def jzero():return [C() for _ in range(NJ+1)]
def jc(c):r=jzero();r[0]=cc(c);return r
def ja(a,b):return [x+y for x,y in zip(a,b)]
def js(a,c):return [x*c for x in a]
def jm(a,b):return [sum((a[j]*b[n-j] for j in range(n+1)),C()) for n in range(NJ+1)]
def ji(a):
 b=jzero();b[0]=C(1)/a[0]
 for n in range(1,NJ+1):b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),C())/a[0]
 return b
def exp_ireal(q):
 term=C(1);s=C(1)
 for m in range(1,121):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # |q|<10 at every real center; absolute tail <=3^10*10^121/121!
 tail=I.rat(3**10*10**121,math.factorial(121))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def je(a):
 if a[0].r.l!=0 or a[0].r.h!=0:raise ValueError('exponent constant is not pure imaginary')
 b=jzero();b[0]=exp_ireal(a[0].i)
 for n in range(1,NJ+1):b[n]=sum((a[j]*j*b[n-j] for j in range(1,n+1)),C()).scale(I.rat(1,n))
 return b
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
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw
def radial_jet(pw,x0):
 return [C(sum((pw[m]*math.comb(m,j)*power(x0,m-j) for m in range(j,9)),I())) if j<=8 else C() for j in range(NJ+1)]
def power(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def cauchy_bound(co,h):
 # Every radius graph in beta box[-.2,1.8] has |r(z)|>28/5 on the rho tube.
 # |exp(ir)|,|exp(ir z)|<2 and |P_n(z)|<=(5/4)^n there.
 K=I(2)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[]
for side in ['plus','minus']:
 row=source['rows'][1];beta=[dec(v) for v in row[side+'_control']];co=[C(dec(z[0]),dec(z[1])) for z in row[side]['coeffs']];M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 K=cauchy_bound(co,hc);ratio=I.rat(64,CELLS)
 rem=K*power(ratio,NJ+1)/(1-ratio)
 # Sum_(m>NJ) m ratio^(m-1) =ratio^NJ[(NJ+1)-NJ ratio]/(1-ratio)^2
 drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
 maxv=0;maxd=0;largest_cell=None
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  p=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  val=ja(p,ja(js(R0,co[0]),js(jm(R1,P1),co[1])))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   val=ja(val,js(jm(R2,P2),co[n+1]));R0,R1=R1,R2;P0,P1=P1,P2
  delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
  db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
  if vb.h>maxv:maxv=vb.h;largest_cell=cell
  maxd=max(maxd,db.h)
 records.append({'side':side,'M':M,'K':K.record(),'tail_value':rem.record(),'tail_derivative':drem.record(),'sup_value_upper':I(0,maxv,True).record(),'sup_dmu_upper':I(0,maxd,True).record(),'largest_cell':largest_cell})
 print(json.dumps(records[-1]),flush=True)
result={'scope':'Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','source':'UPDATED_FINITE_RESPONSE.json','records':records}
(out/'UPDATED_WHOLE_TRACE_CERTIFICATE.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
```

## Complete body: finite_all_angle_norms_certificate.py

```python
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
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw

from fractions import Fraction
N=72
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def dec(v):
 q=Fraction(str(v));return I.rat(q.numerator,q.denominator)
ha=hconstants(N)
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
etail=I.rat(81*4**101,math.factorial(101));mom=[]
for r in range(2*N+1):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
 mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def osc(poly):return sum((v*mom[n] for n,v in enumerate(poly)),C())
def ataninv(q):
 r=I(0)
 for n in range(160):r=r+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return r.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)
def normpair(fp,fm):
 a=integ(pmul(fp,[v.conj() for v in fp])).r+integ(pmul(fm,[v.conj() for v in fm])).r
 cross=(e4*osc(pmul(fp,[v.conj() for v in fm]))).r
 return (2*pi*(a-2*cross)).sqrt()
def trialpoly(data):
 co=[C(dec(z[0]),dec(z[1]))*cip(-(n+1))/ha[n] for n,z in enumerate(data['coeffs'])]
 return pcomb(Ps,co)
s1=json.loads((out/'FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json').read_text(encoding='utf-8'))['rows'][0]
s2=json.loads((out/'UPDATED_FINITE_RESPONSE.json').read_text(encoding='utf-8'))['rows'][1]
f1p=trialpoly(s1['plus']);f1m=trialpoly(s1['minus']);f2p=trialpoly(s2['plus']);f2m=trialpoly(s2['minus'])
n1=normpair(f1p,f1m);n2=normpair(f2p,f2m)
# Exact initial physical derivative at the stored finite first displacement.
fco=[C(0,2*n+1)*ha[n].r/ha[n] for n in range(33)]
gco=[cip(n-1).scale(I.rat(2*n+1,36))/ha[n] for n in range(33)]
f0=pcomb(Ps[:33],fco);g=pcomb(Ps[:33],gco)
def linear_poly(control):
 rp=radial_power([dec(v) for v in control]);rp[0]=rp[0]-6
 prod=pmul([C(v) for v in rp],g)
 b=[(-integ(pmul(Ps[n],prod))).scale(I.rat(2*n+1,2)) for n in range(41)]
 co=[v*cip(-(n+1))/ha[n] for n,v in enumerate(b)]
 return padd(f0,pcomb(Ps[:41],co))
lp=linear_poly(s1['plus_control']);lm=linear_poly(s1['minus_control'])
linorm=normpair(lp,lm);remainder=normpair(padd(f1p,pscale(lp,-1)),padd(f1m,pscale(lm,-1)))
rec={'scope':'Exact decimal-rational finite outgoing fields and all-angle translated norm integrals; actual response error supplied separately by whole-wall certificate','step1_trial_norm':n1.record(),'step2_trial_norm':n2.record(),'step1_linear_norm_truncated_g':linorm.record(),'step1_trial_remainder_norm_truncated_g':remainder.record(),'checks':{'step1_between_15_327_and_15_329':n1.l>I.rat(15327,1000).h and n1.h<I.rat(15329,1000).l,'step2_between_15_153_and_15_155':n2.l>I.rat(15153,1000).h and n2.h<I.rat(15155,1000).l,'remainder_between_0215_and_0217':remainder.l>I.rat(215,1000).h and remainder.h<I.rat(217,1000).l}}
(out/'FINITE_ALL_ANGLE_NORMS_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
if not all(rec['checks'].values()):raise SystemExit(2)
```

## Complete body: nonzonal_shape_hessian_certificate.py

```python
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

# Appendix O: COMPLETE actual certificate output objects

The integer lo_num/hi_num and denominator_power_two fields are the bounds. The display_lo/display_hi fields are nearest-rounded diagnostics only. These saved output objects resulted from actual execution; no private verifier run is claimed.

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

## FINITE_WHOLE_TRACE_CERTIFICATE.json

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 256,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json",
  "records": [
    {
      "side": "plus",
      "M": 72,
      "K": {
        "lo_num": "356085887486327583919964434076877474342328107949286032317987395949911793164038973",
        "hi_num": "367081744628167117161677897677556044144553467644192812731753490202156351589920351",
        "denominator_power_two": 256,
        "display_lo": 3075.2177444223207,
        "display_hi": 3170.179820106986
      },
      "tail_value": {
        "lo_num": "44122182034754887320186137962352374299235866230925020371693657",
        "hi_num": "45484665714928906910381286359668189481288725842169899453506259",
        "denominator_power_two": 256,
        "display_lo": 3.810466010707032e-16,
        "display_hi": 3.928132397862514e-16
      },
      "tail_derivative": {
        "lo_num": "477628923695083763082060684319316216414128142787796334812208366671",
        "hi_num": "492378004173493264291578907884316675162019212773752328712698602965",
        "denominator_power_two": 256,
        "display_lo": 4.124883891819086e-12,
        "display_hi": 4.252259436863283e-12
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1075657985037346666114122967975018493229003177585224352591628688",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 9.289563666415784e-15
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "1142150723575857970150940852559557457285820884026340660356538342782",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 9.863806164124192e-12
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 72,
      "K": {
        "lo_num": "19511394969986962018663009170902571216861312953814419440494019457700130589366801117455",
        "hi_num": "19511405965844147789222095547517253304246706872926675373330840678298559380359795523429",
        "denominator_power_two": 256,
        "display_lo": 168503695.70582932,
        "display_hi": 168503790.6679054
      },
      "tail_value": {
        "lo_num": "2417633921678012320447465211749150146398755409783502654829569838396",
        "hi_num": "2417635284161697937908616584112501623076904151813852451328758303654",
        "denominator_power_two": 256,
        "display_lo": 2.0879094052125317e-11,
        "display_hi": 2.087910581876408e-11
      },
      "tail_derivative": {
        "lo_num": "26171232578439008799175303412214800213358869990250671024623640582049119",
        "hi_num": "26171247327519546134709047182529846141467927001120926193126855602521742",
        "denominator_power_two": 256,
        "display_lo": 2.2601917584197826e-07,
        "display_hi": 2.2601930321752383e-07
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1791922078553069895547987353115271483391817406711628216669446792605260",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.54753411079795e-08
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "1410960593396616810056995473039724709084425422723543584012437883162292049",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.2185293509169261e-05
      },
      "largest_cell": 511
    }
  ]
}
```

## UPDATED_WHOLE_TRACE_CERTIFICATE.json

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 256,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "UPDATED_FINITE_RESPONSE.json",
  "records": [
    {
      "side": "plus",
      "M": 72,
      "K": {
        "lo_num": "1145777265782992666943884295475401509823630000592616624585908329429883725136775723",
        "hi_num": "1156773122926641489554050963820705782928155142933819174143654733532033654103701563",
        "denominator_power_two": 256,
        "display_lo": 9895.125593897172,
        "display_hi": 9990.087669597462
      },
      "tail_value": {
        "lo_num": "141971908656733928352366928761719779133181806539673476415886061",
        "hi_num": "143334392337132134852725721830495076343324471624958831591616719",
        "denominator_power_two": 256,
        "display_lo": 1.2260933332480263e-15,
        "display_hi": 1.2378599719655106e-15
      },
      "tail_derivative": {
        "lo_num": "1536866192910381450689850913406868283370854938907185335555740319738",
        "hi_num": "1551615273391217807228592042489656414998822165978982917526621203117",
        "denominator_power_two": 256,
        "display_lo": 1.3272635488600349e-11,
        "display_hi": 1.3400011033665505e-11
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "148062624622619657292047464864185654799101438817964836446906071421",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.2786937829506204e-12
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "206128031880493012650440737759537533319578121260663391841985720186911",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.780156427249819e-09
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 72,
      "K": {
        "lo_num": "1994736012454015092822017989207558505007033089145696513398300627630641584970636045301",
        "hi_num": "1994747008312322623374189785116616732216937836519282781563330690890629210932867926928",
        "denominator_power_two": 256,
        "display_lo": 17226876.426469844,
        "display_hi": 17226971.388555598
      },
      "tail_value": {
        "lo_num": "247165384941453187711906677974724587512502888933145360458852778744",
        "hi_num": "247166747425277801129802111598765030915763795398714374200471273244",
        "denominator_power_two": 256,
        "display_lo": 2.134561925339192e-12,
        "display_hi": 2.134573691979155e-12
      },
      "tail_derivative": {
        "lo_num": "2675600601331936678865348632887532906192488415971146119161432594588700",
        "hi_num": "2675615350413978665487412115501145568953273908590425774202130171607201",
        "denominator_power_two": 256,
        "display_lo": 2.3106937779214658e-08,
        "display_hi": 2.3107065154773206e-08
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "8602432067423173601924918800718311646135822019895070963108275328472",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 7.42920533180161e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13710421776768025709169479974679341559200439845155387662422506947430117",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.1840551342560613e-07
      },
      "largest_cell": 511
    }
  ]
}
```

## FINITE_ALL_ANGLE_NORMS_CERTIFICATE.json

```json
{
  "scope": "Exact decimal-rational finite outgoing fields and all-angle translated norm integrals; actual response error supplied separately by whole-wall certificate",
  "step1_trial_norm": {
    "lo_num": "1774832235146389519754076924073657300957459808244107085684982155027761055124336",
    "hi_num": "1774832235146389519754076924073657300957459808244114137261403207308392864680371",
    "denominator_power_two": 256,
    "display_lo": 15.327750339739238,
    "display_hi": 15.327750339739238
  },
  "step2_trial_norm": {
    "lo_num": "1754644161587213055132368024899170851398447832253402200757132834209951691387924",
    "hi_num": "1754644161587213055132368024899170851398447832253410391531352369315544066971627",
    "denominator_power_two": 256,
    "display_lo": 15.153402733679545,
    "display_hi": 15.153402733679545
  },
  "step1_linear_norm_truncated_g": {
    "lo_num": "1784992167250279232922124558701713061606149656727312554943011873571449777778965",
    "hi_num": "1784992167250279232922124558701713061606149656727312554943227127210664780701014",
    "denominator_power_two": 256,
    "display_lo": 15.415493225896745,
    "display_hi": 15.415493225896745
  },
  "step1_trial_remainder_norm_truncated_g": {
    "lo_num": "24956979348199625339027100755567862864153024036848150708737247972285358622911",
    "hi_num": "24956979348199625339027100755567862864153024036917702862935357529280565169862",
    "denominator_power_two": 256,
    "display_lo": 0.21553268027706304,
    "display_hi": 0.21553268027706304
  },
  "checks": {
    "step1_between_15_327_and_15_329": true,
    "step2_between_15_153_and_15_155": true,
    "remainder_between_0215_and_0217": true
  }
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
