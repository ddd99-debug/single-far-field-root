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
