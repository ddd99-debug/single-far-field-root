# Complete new proof: sparse angular compatibility reaches the original outgoing Cauchy data

The statement is S.md. Every geometric coordinate below describes the original x, k,d and unit plane; no incidence or field is renormalized. The appended C033 proof supplies its local finite-boundary-order lemma, common true-side jets, smooth wall regularity, Rellich on E, interior analyticity and outgoing expansion. The appended exact circular calculation supplies the specified first resonance. We prove the new Fourier and propagation arguments in full here. No theorem-search verdict is a premise. F040 is not an embedded dependency and is not invoked.

## 1. An elementary restriction estimate for increasingly separated integer frequencies

Use circle coordinate theta modulo2pi, with Fourier convention f=sum_m c_m exp(im theta) and ||f||_2^2=2pi sum|c_m|^2. Fix S as in A. All arguments first apply to finite sums and then to their L2 limits. If S is empty or finite, restriction to any arc is injective by the elementary polynomial identity theorem; compactness of the unit sphere of this finite-dimensional space gives A1. We give the argument which also covers infinite S.

### 1.1 Tail estimate on an arbitrarily short arc

Fix an arc J and choose a nonnegative, nonzero C-infinity function w supported compactly in J. Regard it as a smooth function on the circle. Let A0=int w>0. Twice integrating by parts gives

 |int w(theta) exp(i t theta)dtheta| <= C/t^2,  t in Z\{0}.

Choose a finite subset F of S so that the distinct frequencies in T=S\F have separation at least Delta, to be made large. In their increasing order, the j-th frequency on either side of a chosen one is at distance at least j Delta. Thus the absolute off-diagonal row sum in the weighted Gram matrix is at most

 2 C sum_(j>=1)(j Delta)^(-2)=C1/Delta^2.

For a finite sum g supported in T, the inequality 2|c_m c_n|<=|c_m|^2+|c_n|^2 bounds the total absolute off-diagonal form by this row bound times sum|c_m|^2. For Delta large enough,

 int w |g|^2 >= (A0/2) sum|c_m|^2.

Since w<=||w||_infinity, restriction to J is bounded below on H_T. The estimate extends to all H_T by L2 convergence. No convergence of a pointwise Fourier series has been assumed.

### 1.2 No kernel after restoring finitely many frequencies

Let f in H_S vanish almost everywhere on an arc I. Choose a smaller arc J compactly contained in I, and choose T as in1.1 for J. List the finite set S\T as lambda1,...,lambdaK. If K=0, the tail estimate gives f=0 immediately.

Otherwise choose a nonzero real h so small that theta+q h remains in I for theta in J and 0<=q<=K. Additionally require

 exp(i(m-lambda_l)h)!=1 for every m in T and every l.

This is possible: the forbidden values form a countable subset of every sufficiently small real interval. Let T_h f(theta)=f(theta+h) and apply

 D_h=product_(l=1)^K (T_h-exp(i lambda_l h)).

D_h f is in H_T, since the low frequencies have been killed. It vanishes on J, because it is a finite linear combination of translates of f evaluated within I. By1.1 it is zero globally. Its m-th coefficient is c_m product_l(exp(im h)-exp(i lambda_l h)); every product is nonzero for m in T, so every tail coefficient is zero. The remaining finite trigonometric polynomial vanishes on I and is zero. This proves injectivity on H_S. Translation is used only in this abstract circle argument, not to translate a physical obstacle or its incidence.

### 1.3 The full restriction is bounded below and has closed range

Choose a fixed tail T for I as in1.1. If the full lower bound failed, there would be f_q in H_S with ||f_q||_2=1 and ||f_q||_L2(I)->0. Pass to a weakly convergent subsequence in this Hilbert space, with limit f. Bounded restriction is weakly continuous, so f|I=0. By1.2 f=0. Consequently the projection of f_q onto the finitely many frequencies S\T tends to0 strongly. The restrictions of its tail projections also tend to0, and1.1 then makes those projections tend to0 in full L2. This contradicts ||f_q||_2=1.

Thus A1 holds. If restricted functions form a convergent sequence in L2(I), A1 makes their preimages Cauchy in H_S. Their limit maps to the given limit, so the restriction range is closed. The inverse on that range is bounded and unique. The weak-subsequence fact used here can equivalently be proved by diagonal convergence of bounded Fourier coefficients followed by the uniform l2 bound and approximation of test vectors by finite sequences.

The estimate is the relevant classical Ingham/finite-frequency-extension phenomenon. A primary contextual source, Capistrano-Filho--Komornik--Pazoto, arXiv2311.09844v2, Theorem3.1 and Section3, states a more general real-frequency version. Its definitions and complete relevant statement were read. The present restricted integer-frequency argument has just been proved rather than imported from that source. No new priority claim is made.

## 2. Analyticity on one angular arc controls the whole auxiliary angular function

Let f in H_S agree on an open arc I with a real-analytic complex function q. Choose closed subarcs I0 inside I1 inside I, each with nonempty interior. There are M>0 and r0>0 with

 sup_I1 |q^(j)| <= M j! r0^(-j),  j>=0.

For fixed j, choose |h| small enough that all j forward shifts of I0 lie in I1. The j-th difference Delta_h^j f is still in H_S. Its restriction to I0 equals Delta_h^j q, almost everywhere. Iterated integration of q^(j) gives

 ||Delta_h^j f||_L2(circle) <= C(I0,S) ||Delta_h^j q||_L2(I0)
                         <= C M sqrt(|I0|) |h|^j j! r0^(-j).

Apply Parseval, divide by |h|^(2j), and let h->0. Fatou's lemma for the nonnegative series gives

 ||partial_theta^j f||_2 <= C M sqrt(|I0|) j! r0^(-j).

In particular f has weak derivatives of every order and a smooth representative. The elementary one-dimensional Sobolev estimate ||v||_infinity<=C(||v||_2+||v'||_2), obtained for example by integrating v' from a point where |v| does not exceed its L2 average, gives uniform factorial bounds on every derivative of f. Absorbing j+1 into an exponential makes these bounds C' j! (r0/2)^(-j). Taylor's formula with remainder therefore proves real analyticity on the entire circle. This argument does not assume beforehand that derivatives preserve the restriction range in an unbounded-operator sense; finite differences and Fatou justify that passage.

Only existence of a positive analytic radius is asserted. No geometry-uniform radius or correction estimate is claimed. The auxiliary angular function is not identified with a physical value in an obstacle.

## 3. Propagation of the restriction through an arbitrary actual connected domain

Fix cylindrical coordinates about ell, away from ell. Locally a product box consists of a connected open meridian rectangle V in (rho,z), rho>0, and a connected lifted angular interval I of length less than2pi, with its closure in a slightly larger safe interval. Assume this box lies in G. The physical coordinate map is real analytic there.

For a real-analytic u on G, the map

 V -> L2(I),  b -> u(b,.)|I

is real analytic. To justify the Banach-valued assertion directly, restrict first to a compact meridian neighborhood and the compact angular closure. Joint real analyticity supplies finite local holomorphic neighborhoods and uniform factorial derivative bounds there. A finite cover gives uniform bounds for the meridian Taylor series in L2(I), proving convergence in that norm. Such neighborhoods cover V.

Let R_I denote restriction of H_S to L2(I), whose range is a closed linear subspace by1.3. If the displayed map lies in range(R_I) on a nonempty open subset V0 of V, it lies there throughout V. Indeed for every element psi orthogonal to that closed range, the scalar function

 b -> int_I u(b,theta) conjugate(psi(theta))dtheta

is real analytic and zero on V0; the real-analytic identity theorem on connected V makes it zero on all V. The orthogonal-complement characterization of a closed subspace proves the assertion. No equation in a removed solid or merely formal analytic continuation is involved.

Call a point of G\ell good if it has such a product neighborhood where all actual slices lie in range(R_I). The set of good points is open by definition. It is nonempty by the hypothesis on V0 times the full circle.

It is also relatively closed in G\ell. At a limit point take any sufficiently small safe product V times I. This product meets a good product W times J in a nonempty product O times K after shrinking, where O is open in the meridian plane and K is an angular interval. For b in O, the good property supplies f_b in H_S agreeing with u on J. By section2 f_b is real analytic around the whole circle, since u is analytic on J. On the connected interval I, u(b,.) and f_b agree on K, so the one-variable real-analytic identity theorem makes them agree on I. Thus u(b,.)|I belongs to range(R_I) for b in O. The preceding closed-range argument extends this to all b in V. Hence the limit point is good.

The removal of a line from a connected open subset of R3 leaves it connected. For completeness, connect two points outside the line by a finite polygonal path inside G, using a chain of open balls compactly contained in G. Its finitely many intermediate vertices can be perturbed inside the open overlaps so that no segment meets the line: the prohibited choices lie in a finite union of planar or lower-dimensional sets with empty interior. Equivalently each local ball minus a line is path connected, and overlaps contain points off the line. Thus G\ell is connected and all its points are good.

Finally, consider a full circular orbit contained in G. Compactness gives a meridian neighborhood all of whose full orbits remain in G. At one angular point the good property supplies an H_S representative, analytic globally by section2. The actual u is real analytic on the whole orbit and agrees with that representative on an interval. Analytic continuation along the circle gives equality on the full orbit. This proves A.

Notice what was NOT used: the complement of the rotational sweep need not be connected and need not connect the starting collar to infinity. Only the original G is used. The local auxiliary representatives on blocked orbits were not asserted to solve a PDE in the blocked angles. The overlap proof is about actual fluid values and closed linear restrictions, and has no hidden obstacle deformation or monodromy assumption.

## 4. Exact angular support forced by the actual two-sheet contact

Now assume the physical same-data hypothesis and the collar in B. Fix a smaller uniform normal tube. Because both LOCAL walls and their sides are rotationally invariant, the full circle through each meridian point on a given local exterior side lies in that individual actual Gj. Define there

 V_(j,m)(x)=(1/(2pi)) int_0^(2pi) exp(-im t) U_j(R_t x)dt,

where R_t is rotation about ell=o+R a. These are true local averages, not averages through solids. Differentiation under the integral is justified on compact subsets and up to the local wall by uniform smooth boundary regularity. Rotations commute with the Cartesian Helmholtz operator, so each V_(j,m) solves that operator on its local side and has zero trace on its actual local wall. It has the form exp(im theta) v_(j,m)(X,Y).

The full common sector belongs to E and remains so under every rotation within the collar. Therefore V_(1,m)=V_(2,m) on that sector. Their true-side limiting jets agree at the circle, by approaching from this actual open set; their two zero wall jets remain. Nothing is inferred on an inaccessible common component elsewhere.

If V_(1,m) is nonzero on its connected local side, one of its real components is a nonzero Helmholtz function with zero Dirichlet trace. The LOCAL finite-boundary-order lemma in the complete appended C033 proof applies to that component. Hence at least one finite jet at the circle is nonzero. If every transverse coefficient were zero, all tangential derivatives of those coefficients would be zero, contradicting that lemma. For this pure angular mode there is consequently a first nonzero transverse degree n, independent of theta, with leading term

 exp(im theta) c H_n(X,Y),  c!=0,  H_n=Im(X+iY)^n.

The leading two-ray harmonic equation forces n to be a positive multiple of3. This uses only finite derivatives, not convergence of a smooth wall's Taylor series.

Put a0=1-kappa X and conjugate by its positive square root, V=a0^(1/2) V_(1,m). Multiplication by a0^(1/2) preserves the first degree and its leading angular dependence. The exact circular operator and first resonance, fully reproduced in the appendix, give

For explicit closure of the operator formula: in these coordinates Delta=partial_X^2+partial_Y^2-(kappa/a0)partial_X+a0^(-2)partial_s^2. Substituting u=a0^(-1/2)V cancels the two first-X-derivative terms and leaves (kappa^2/4)a0^(-5/2)V. Hence (Delta+k^2)u=a0^(-1/2)[Delta_perp V+k^2 V+a0^(-2)(V_ss+kappa^2 V/4)]. The subsequent polynomial calculation in the appendix gives

 A''(s)+kappa^2 A(s)/4 = c_n D4 A(s),
 c_n=8(n+1)(n+2)/(kappa sin(alpha)).

The proof of that identity is local polynomial/PDE algebra, valid also for these averaged fields: the finite-order argument just supplied the nonzero first coefficient which its calculation needs. We do not import the old theorem's unit-plane independence argument into an averaged field. Here A(s)=c exp(im kappa s), so

 m^2=1/4-8D4(n+1)(n+2)/(kappa^3 sin(alpha))
    =1/4+b(n+1)(n+2).

If m is outside S_b, the supposition that its local field is nonzero is impossible. Thus every such averaged field is zero on the local side, by local connectedness/analyticity. In particular the ACTUAL angular slices U1 in an open full-circle common-sector tube have support only in S_b. All Fourier modes have been considered, not a truncation. The same conclusion is available for U2, although one actual connected exterior will suffice for the contradiction.

## 5. The whole support set is sparse; it is not assumed finite dimensional

It omits0, since b>0 and n>=3. For m>=0 satisfying B2, solve the quadratic exactly:

 n+3/2=sqrt(m^2/b+(b-1)/(4b)).

Thus n=beta m-3/2+O(1/m), beta=1/sqrt(b).

If beta is irrational and arbitrarily large distinct positive admissible m,m' had difference bounded by H, pass to a subsequence with m'-m=h a fixed integer in1,...,H. The corresponding integer n'-n is bounded and hence constant on a subsequence. The displayed asymptotic makes its limit beta h, an irrational number, a contradiction. Therefore the minimum spacing of positive tails tends to infinity. Reflection to negative m preserves that property, and opposite-sign tails are far apart.

If beta=r/s is reduced positive rational, then b=s^2/r^2 and B2 becomes

 (2rm-s(2n+3))(2rm+s(2n+3))=r^2-s^2.

If r!=s there are only finitely many integer pairs of factors of this fixed nonzero integer, so only finitely many admissible m. If r=s, reduction gives r=s=1 and the equality forces 2|m|=2n+3, impossible by parity. This proves the required spacing property in every case b>0.

For the old b=3/80, the exact equality is80m^2=20+3(n+1)(n+2). It holds for n3,m1 and for n79059,m15310, where both sides of the latter equality are18751688000. No later compatibility is inferred from these integers. The argument above neither discards this large frequency nor calls the complete local solution space two dimensional.

## 6. The exact global outgoing Cauchy obstruction

The actual U1 is real analytic on its connected exterior G1 by the constant-coefficient Helmholtz equation (the harmonic lift argument is in C033). Apply A with S=S_b and the full-circle local tube from section4. Every full circular orbit in the far exterior has actual angular trace supported in S_b, and0 is absent. Consequently the full rotational average of U1 is zero on an open exterior neighborhood of infinity. Its radial derivative, on spheres about o, has zero rotational average as well, by differentiation of this true smooth identity.

Choose L so large that the closed sphere about o of radius L and an exterior collar avoid BOTH obstacles. On this sphere the ACTUAL total field satisfies

 partial_r U1-Lambda_out U1=partial_r p-Lambda_out p.       (6.1)

Indeed s1=U1-p is the actual outgoing scattered solution, and Lambda_out is its full exterior Dirichlet-to-Neumann operator. To give its precise complete form, expand in orthonormal spherical harmonics Y_lm about o. For any smooth Dirichlet trace f,

 Lambda_out f=sum_(l>=0,m=-l..l) k h_l^(1)'(kL)/h_l^(1)(kL) f_lm Y_lm.

Separation of variables for the exterior Helmholtz equation gives the outgoing Hankel radial term for each harmonic; radiation excludes the incoming term. The real positive argument kL is not a zero of h_l^(1)=j_l+i y_l, because simultaneous zeros of its real j_l,y_l would contradict their Wronskian1/t^2. Smooth traces can be obtained as limits of their harmonic sums in Sobolev norms, and the outgoing operator is the full one given by these radial solutions, not a retained finite block. C033's outgoing expansion gives the same physical identification for s1. Its rotational commutation also follows termwise, since each complete degree-l eigenspace has the same multiplier.

Taking the rotational average of(6.1), the left side is zero. Thus its degree0 spherical harmonic coefficient is zero. We compute the corresponding coefficient on the right directly, preserving the actual coordinate phase. The mean of p(o+L omega) is exp(ik o dot d) sin(kL)/(kL), by rotating the INTEGRATION variable omega so d is the polar axis; this does not rotate or replace the physical incidence. With Y00=1/sqrt(4pi),

 p_00(L)=sqrt(4pi) exp(ik o dot d) j0(kL).

Since h0^(1)(t)=-i exp(it)/t and j0(t)=sin(t)/t,

 k[j0'(kL)-(h0^(1)'(kL)/h0^(1)(kL))j0(kL)]
 =exp(-ikL)/L.

Multiplying by sqrt(4pi)exp(ik o dot d) gives exactly B3, nonzero for every original k>0,d and finite L. This contradicts(6.1). Equivalently the rotational average of the original plane is not an outgoing solution; the calculation shows the precise inhomogeneous Cauchy datum which cannot disappear.

All angular and spherical modes were retained to derive the propagated zero-average identity and the exact outgoing operator. The degree0 test is a necessary consequence giving a contradiction, not a replacement of whole boundary matching by a finite list of moments.

## 7. Physical and dependency accounting

Both individual full exterior solutions were assumed at the outset. Their equality was used only on E and its exposed collar. The contradiction uses U1 on its entire ACTUAL connected G1, whose existence and all boundary conditions are those of the original direct problem. No local common-exterior solve is substituted for either individual problem; no inaccessible part is supplied by assumption.

No physical field was zero-extended in the proof. If one were to extend Uj by zero through Dj, Green integration would give the retained signed source

 <(Delta+k^2)Uj,0,psi>=int_(boundary Dj) (partial_nu Uj) psi,

with nu outward from the obstacle. For a nonzero trace the additional term -Uj partial_nu psi remains. Averaging such an extension would average those rotated sources, not erase them. Our use of local averages in section4 is only on genuine full-circle local fluid sets. Section3 thereafter propagates a closed restriction property using the actual analytic field on safe arcs; it does not declare the averaged zero extension source-free.

The old access-only argument would fail when a finite positive-aperture obstacle has a rotational sweep sealing a sphere. That failure is genuine, already documented in phase063, and does not falsify this proof: no sweep-access premise is used anywhere in sections1--6. A later application must still check the exact local-sheet hypotheses, not merely an aperture symmetry or finite jets.

The new conclusion concerns every globally admissible completion of the specified negative-defect LOCAL rotational collar. It is strictly more than repeating the far-plane exclusion of one entire U_*; the local field need not equal U_* or have only its two displayed phases. Conversely it gives no full-class geometry reduction, no result for arbitrary nonrotational higher wall coefficients, and no admissible physical pair. Original UNRESOLVED.


# Appendix I: complete local and physical foundation C033, exact carried text

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.



# Appendix II: complete exact circular first-resonance calculation from phase069

# A new complete periodic obstruction from the same recurrence

Complete selected proof. This is one nonorthogonal application of the unified contact mechanism, not a new construction route.

Suppose an actual exposed whole contact circle has radius R, arclength s mod 2pi R, inward radial e1 and fixed axial e2. Then kappa=1/R, kappa1=kappa, kappa2=tau=0. Assume the actual common-fluid angle is alpha=p*pi/3, p=1 or2, and both normal-plane wall graphs have f_i,2=f_i,3=0. Let a4=f_1,4, b4=f_2,4 and D4=b4-(-1)^p a4. All higher jets and all geometry away from this circle are unrestricted. This does not assert rotational symmetry of whole obstacles.

Use a=1-kappa X and V=a^(1/2) U, a real positive local multiplier. An exact product-rule calculation, not a surrogate PDE, gives

 (Delta+k^2)U=a^-1/2 [Delta_perp V+k^2 V+a^-2 L V],
 L=partial_s^2+kappa^2/4.

Let n be the first nonidentically zero transverse degree of V; 3 divides n. Write V_n=A H_n. The whole-wall traces through degree n+2 are zero on the two rays because graph coefficients2,3 vanish. The complete intermediate equations give

 V_(n+1)=0,
 V_(n+2)=-[(k^2+L)A]/[4(n+1)] * (X^2+Y^2) H_n.

There is no hidden harmonic freedom at these nonresonant degrees. At degree n+1 of the PDE,

 Delta_perp V_(n+3)=-2 kappa (L A) X H_n.

Write H_j=Im(X+iY)^j and r^2=X^2+Y^2. Since X H_n=(H_(n+1)+r^2 H_(n-1))/2, a particular solution is

 W=-kappa (L A)[r^2 H_(n+1)/(4(n+2))+r^4 H_(n-1)/(8(n+1))].

Its value at ray1 is0 and at ray2 is

 W(v2)=-kappa (L A) cos(n alpha) sin(alpha) n/[8(n+1)(n+2)].

The actual degree n+3 wall values are -n a4 A and -n cos(n alpha)b4 A. Adding the two harmonic terms of degree n+3, and using sin((n+3)alpha)=0, yields EXACTLY

 L A = c_n D4 A, c_n=8(n+1)(n+2)/(kappa sin alpha)>0.       (C)

Thus (-partial_s^2+c_n D4-kappa^2/4)A=0 periodically. Every k^2 term was retained; it cancels from this first resonant condition because the preceding radial term already has zero ray traces.

