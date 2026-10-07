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
