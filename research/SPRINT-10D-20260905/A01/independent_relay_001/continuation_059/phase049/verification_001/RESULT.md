# Independent verification of phase049 S(A)-(D)

Run_id: 20260918T033352Z_2817cfe8f1ea

RH_MODE = AUDIT_RH.

Terminal verdict: PROVED.

This is a scoped acceptance of the submitted S(A)-(D), with the required verification JSON verdict `correct`. It does not promote or settle the original general inverse problem. The audit found no critical errors or gaps. No earlier author verdict, parent summary, or previous certificate was used as a premise.

## Theorem, hypotheses, and dependencies

The audited statement concerns the complete coefficient-one plane-wave far field of a three-dimensional sound-soft ball with k>0 and a>0, its holomorphic restriction to the complex unit quadric, exact square-root growth and entire order/type, explicit unit-ball all-mode inequalities and full-tail enclosures, and auxiliary source/whole-trace tests. Translations retain the same incident plane. The real unit direction e is perpendicular to the real unit incident direction d. The general obstacle assumptions establish admissibility of balls for the proposed universal-identity counterexample.

The dependencies are the radial ODE, defining Bessel series and recurrences, Legendre polynomial identities, full-series convergence, outgoing uniqueness, the signed distributional boundary source, elementary coefficient bounds, and finite-jet structure of a point-supported distribution. The proof supplies the carrying arguments. Standard integration by parts, elliptic regularity, analytic continuation and spherical-harmonic completeness are used in the stated Euclidean setting. The contextual paper is not a proof premise.

## Sequential statement audit

### Statement and proof preamble

- k>0; a>0; real unit incident direction d; bilinear complex dot product
- B_a(0) or B_a(c) in R^3; whole sound-soft boundary; coefficient-one incident plane and outgoing scattered field
- e real unit perpendicular to d; t>=1; z_t dot z_t=1; z_t dot d=t
- Unit-case all-mode constants require k=a=1,c=0; active sources are auxiliary representations
- Scope is A-D and rejection of a proposed universal leading support indicator, not original full-class uniqueness

1. Balls are bounded smooth obstacles with connected exterior, so they suffice to test a claimed universal identity.
2. General-obstacle hypotheses are used through admissibility of the example, not as an unproved general-obstacle conclusion.
3. The input is complete usable mathematical markdown with explicit source and output.

Critical errors: none. Gaps: none.

### Section 1: radial equation and equations (1)-(4)

1. Separation gives t^2 v''+2tv'+(t^2-l(l+1))v=0. Substituting t^l sum c_m t^(2m) gives c_m/c_(m-1)=-1/[2m(2l+2m+1)], exactly (1).
2. Starting j_0,j_1 and y_0,y_1 and their three-term recurrences match spherical radial solutions.
3. The Wronskian has form C/t^2; leading terms j_l~t^l/(2l+1)!! and y_l~-(2l-1)!!t^(-l-1) give C=1. Thus real j_l and y_l cannot both vanish at t>0 and h_l is nonzero.
4. The finite sum (2) has the correct l=0,1 cases, recurrence, and outgoing leading coefficient (-i)^(l+1)/t.
5. For (1), each denominator factor is at least 2l+3, giving the stated exponential upper bound on all later terms.
6. The singular Frobenius recurrence in (4) has ratio -t^2/[4m(m-l-1/2)]; half-integer factors never vanish. Its l=0,1 values and recurrence fix y_l including the otherwise possible regular solution.
7. For 1<=m<=floor(l/2), every Pochhammer factor has modulus >=l/2, so those corrections total O_t(1/l). All factors have modulus >=1/2, making the remaining factorial tail o_t(1/l).
8. Both estimates in (3), eventual signs and fixed compact positive-argument uniformity follow. Derivative estimates follow from the exact radial recurrences.

Critical errors: none. Gaps: none.

### Section 2: plane-wave identity (5) and actual exterior solution (6)-(8)

1. Rodrigues integration by parts gives integral[-1,1] exp(it mu)P_l(mu)dmu=2 i^l j_l(t); the Legendre norm 2/(2l+1) yields the coefficient in (5). Polynomial completeness and the factorial majorant give equality and the needed local derivative convergence.
2. In (6) the coefficient -j_l(x0)/h_l(x0) is defined because h_l(x0) is nonzero. At r=a the radial term equals -j_l(x0), so every plane-wave coefficient cancels on the whole sphere.
3. The high-mode ratio bound (7) follows from (3) and |h_l|>=|y_l|. In (2) the (l-p)-term divided by the l-term is (2x0)^p/p! times product (l-j)/(2l-j), bounded by (2x0)^p/p!.
4. Multiplying the uniform bound for r exp(-ikr)h_l(kr) by (7) and (2l+1) gives the stated summable factorial majorant. Fixed-order radial and angular derivatives add at most polynomial factors in l; this supports boundary smoothness, the PDE, radiation, and far-field passage.
5. For an outgoing zero-boundary difference, spherical projections solve the radial ODE, radiation selects h_l, and the imaginary Green identity gives zero far-field norm. Each harmonic far-field coefficient is a nonzero scalar times its outgoing radial coefficient, forcing the solution to vanish.
6. The far-field coefficient sign is correct: -i^l(-i)^(l+1)=i, with the factor 1/k retained in (8). This is the actual unit incident-plane ball solution.

Critical errors: none. Gaps: none.

### Section 2: complex Legendre identity and continuation, (9)-(10)

1. Expanding the integrand in (9) kills odd cosine powers; the even cosine moments reproduce the Legendre generating function. Thus the expression is a polynomial and is independent of the square-root branch.
2. Triangle inequalities give |P_l(w)| <= (|w|+sqrt(|w|^2+1))^l <= (2|w|+1)^l.
3. The whole-plane convergence justified by Section 3 is an explicit forward dependency, not a circular premise. The resulting f_a(z dot d) is holomorphic on the complex quadric and agrees with the physical far field on its real sphere.
4. The alternative boundary-integral identification uses a real analytic chart of the real sphere as a maximal totally real slice. One-variable uniqueness in each chart coordinate gives local identity, extended through the connected quadric.

Critical errors: none. Gaps: none.

### Section 3: full-mode signs, coefficient bounds, (11)-(14)

1. Multiplying i j_l/(j_l+i y_l) by the conjugate denominator gives the real and imaginary parts in (11).
2. The eventual j_l>0,y_l<0 and their asymptotics give -Re a_l and |a_l| asymptotic to (x0/k)b_l=a b_l, with relative O(1/l). The ratio j_l/(-y_l) tends to zero.
3. Consequently all sufficiently high modes are nonzero, their real parts have a common negative sign, and the two-sided constants in (13) exist. Enlarging the upper constant includes every finite low mode.
4. The central binomial coefficient is maximal in its row; binom(2l,l)>=4^l/(2l+1). Using (2l-1)!!=(2l)!/(2^l l!) yields exactly (14).

Critical errors: none. Gaps: none.

### Section 3: entire order/type and exact ray growth, (15)-(19)

1. The all-mode upper majorant sums to C[cosh(y)+y sinh(y)], y=x0 sqrt(2R+1), so the series converges normally on every complex disk.
2. Leibniz expansion of Rodrigues about t=1 gives the nonnegative coefficients in (16) for t>=1. Its highest (t-1)-power times b_l is exactly [2x0^2(t-1)]^l/(2l)!, as in (17).
3. Summing only l>=L gives a cosh lower bound; the discarded finite cosh terms and all actual low-mode contributions form a fixed real polynomial. This proves (18) even if low-mode signs vary.
4. The exponential dominates that fixed polynomial. Thus for sufficiently large t, -Re f_a(t)>0 and is at least (c/4)exp(x0 sqrt(2(t-1))); no eventual ray zero invalidates the logarithm.
5. Taking logs of the two bounds and dividing by sqrt(t) yields sqrt(2)x0. Applying the lower ray bound to M(R) and the disk upper bound gives lim log M(R)/sqrt(R)=sqrt(2)x0, hence exact order 1/2 and type sqrt(2)ka.
6. Dividing the same ray growth by kt gives zero. Since z_t dot z_t=1 and z_t dot d=t, this is exactly the characteristic-quadric path in the statement.

Critical errors: none. Gaps: none.

### Section 4: actual signed normal source, (20)-(21)

1. The fluid domain's inner outward normal is -n. With U=0 on the boundary, integration by parts gives +integral psi partial_n U, so the distributional sign in (20) is correct.
2. Because (Delta+k^2)Phi=-delta, U_ext-p+Phi*T is homogeneous everywhere and outgoing outside the ball. Distributional elliptic regularity makes it smooth; a regular spherical expansion cannot be outgoing unless zero. This proves s=-Phi*T and the negative 1/(4pi) in (21).
3. The source density is smooth. If it vanished on an open boundary patch, both Dirichlet and Neumann data would vanish there; zero extension solves the homogeneous equation across that patch. Its harmonic lift U(x)exp(ks) is analytic, giving local vanishing and continuation throughout the connected exterior, contrary to |p|=1 and s=O(1/r).
4. The boundary Fourier integral is entire in z in C^3. Its modulus bound along z_t is at most C exp(ka sqrt(t^2-1)); the established sqrt(t)-scale growth shows this upper bound is not a matching lower bound.
5. Thus nonvanishing normal density on every patch does not imply the proposed leading support indicator. The proof retains the actual source and never substitutes a finite multipole.

Critical errors: none. Gaps: none.

### Section 4: translations and geometric scope

1. The translated total field exp(ik c dot d)U_0(x-c) still has incident part exp(ik x dot d). Expanding |r theta-c| gives A_c(theta)=exp(ik c dot(d-theta))f_a(theta dot d), with holomorphic continuation to z.
2. Along z_t the exponential modulus is exactly exp(k sqrt(t^2-1)c dot e). Therefore the leading limit is c dot e and the subtracted sqrt(t)-scale limit is sqrt(2)ka.
3. The support function of the translated ball is c dot e+a; for a>0 the proposed equality fails, already for c=0.
4. The subleading limit determines the radius only within the stated ball class. No equality of traces through an unknown solid or arbitrary-obstacle uniqueness follows. Equal far fields imply equality on the unbounded common exterior by the outgoing spherical expansion and analytic continuation.

Critical errors: none. Gaps: none.

### Section 5: unit-case all-mode inequalities, (22)-(25)

1. At t=1 the relative series (1) alternates with successive magnitude ratio 1/[2m(2l+2m+1)]<1. Its first correction is <=1/6, so (5/6)/(2l+1)!!<j_l(1)<=1/(2l+1)!!.
2. Normalizing -y_l(1) by (2l-1)!! gives (23). The alternating sine/cosine bounds imply Y_1=cos1+sin1>4/3 and Y_0>1/2, with 0<Y_0<Y_1<2.
3. Telescoping (23), using already obtained 0<Y_(j-1)<=Y_1, yields Y_l>=Y_1[1/2+1/(2(2l-1))]>1/2. This supplies positivity at each induction step and then monotone decrease from l=1.
4. Combining j_l and Y_l bounds gives 5/[12(2l+1)((2l-1)!!)^2]<=r_l<=2/[(2l+1)((2l-1)!!)^2]<=2.
5. Since 1+r_l^2<=5, -(Re a_l)=(2l+1)r_l/(1+r_l^2)>=1/[12((2l-1)!!)^2]. Also |a_l|=(2l+1)r_l/sqrt(1+r_l^2)<=(2l+1)r_l, proving the upper bound 2/((2l-1)!!)^2.
6. All Legendre terms are positive for t>=1. Summing the lower bound using (17) and the upper bound using (14)-(15) proves every inequality in C for every t>=1, including t=1.

Critical errors: none. Gaps: none.

### Section 5: rigorous omitted-tail rule and certificate design

1. The actual complete summand is bounded by 2T_l with T_l=(2l+1)X^l/(2l)!, X=2t+1. The exact ratio is X(2l+3)/[(2l+2)(2l+1)^2].
2. For l>=N+1, (2l+3)/(2l+2)<=3/2 and (2l+1)^2>=(2N+3)^2. Thus rho_N=3X/[2(2N+3)^2] bounds every later ratio, proving 2T_(N+1)/(1-rho_N) bounds the complete complex omitted tail when rho_N<1.
3. Here j_l(1)>0, y_l(1)<0 and P_l(t)>0 for every mode, so -Re and Im each receive positive omitted contributions. The rational partial lower bounds need no negative tail adjustment; adding the complex tail bound to each upper endpoint is valid.
4. The program encloses trig values and j_l by consecutive alternating partial sums; the -y_l recurrence takes subtraction endpoints in the correct directions. Positive numerator and denominator enclosures in (11) yield rigorous coordinate intervals.
5. The Legendre recurrence uses exact Fraction arithmetic. ROUND_FLOOR for lower endpoints and ROUND_CEILING for upper endpoints and tail are outward in the required directions. Midpoint logarithms are explicitly non-certifying diagnostics.

Critical errors: none. Gaps: none.

### Section 6: punctured-space continuation and arbitrarily small active sources

1. For r>=r0>0, applying (2) at kr0 and multiplying (7) gives a high-mode majorant proportional to [k a^2/r0]^l/(2l+1)!!, times fixed powers of l for any fixed derivative order. It converges for every r0>0, proving a smooth homogeneous continuation throughout R^3 minus {0}.
2. A smooth radial cutoff zero near r=0 and one outside 2epsilon/3 exists. Multiplying the continued s by it and extending by zero near the origin is smooth. One can choose the transition compactly inside (epsilon/3,2epsilon/3), satisfying the stated cutoff conditions.
3. The product rule gives all source terms 2 grad chi dot grad s+(Delta chi)s, with chi(Delta+k^2)s=0. Its support is compact within 0<r<epsilon.
4. v_epsilon equals the actual s outside B_epsilon, hence has exactly the same far field and is outgoing. Because (Delta+k^2)Phi=-delta, v_epsilon+Phi*f_epsilon is entire outgoing homogeneous and therefore zero.
5. This is an active-source representation only; it does not impose a Dirichlet wall on the cutoff sphere and does not replace the actual boundary normal source.

Critical errors: none. Gaps: none.

### Section 6: exclusion of point-supported distributions

1. Distribution continuity on a fixed compact neighborhood gives a finite derivative seminorm bound of some order N. If derivatives through N vanish at 0, multiplying by a cutoff on radius r preserves its action while Taylor's remainder makes every derivative through N tend to zero after scaling. Thus the action depends only on the finite Taylor jet.
2. A distribution supported at 0 is consequently a finite linear combination of delta derivatives. Its outgoing solution is minus the corresponding derivatives of Phi, up to an entire outgoing homogeneous solution that must vanish.
3. The far field of each derivative is a polynomial in theta times 1/(4pi), with the appropriate constant powers of ik. A polynomial restricted to S^2 has only finitely many spherical harmonic degrees.
4. Section 3 proves that this ball far field has every sufficiently high Legendre/spherical degree nonzero. Thus no such point-supported distribution has this far field; zero leading indicator on the quadric does not imply point-source support.

Critical errors: none. Gaps: none.

### Section 6: concentric whole-trace test, (26)-(27)

1. On r=b the plane-wave coefficient plus the continued scattered coefficient factors exactly as (26), using h_l(kb)!=0.
2. For fixed positive ka,kb, (3) gives the ratio of the two j_l/h_l quantities as (a/b)^(2l+1)(1+O(1/l)). Both are nonzero for every sufficiently high l.
3. If a!=b, this ratio has modulus tending to zero or infinity, so it differs from one for all sufficiently high l. Hence (26) has nonzero coefficients.
4. Uniform convergence and Legendre orthogonality imply that the whole sphere trace is not the zero function. This does not claim pointwise nonvanishing at every point, and does not exclude arbitrary nonconcentric zero walls.

Critical errors: none. Gaps: none.

### Section 7: dependencies, reproduction and conclusion scope

1. The analytic carrying dependencies are proved in Sections 1-6; integration by parts, elementary power-series operations and completeness of spherical harmonics are used in their stated Euclidean setting.
2. The only named paper, Guevara Vasquez--Mauck arXiv:1708.05764, is expressly contextual. No result from it is needed for (1)-(27), the certificate tail, or the active-source test. The reference accuracy is checked separately after sequential verification.
3. The final claim matches scoped S(A)-(D), not full-class inverse uniqueness or an admissible pair. The first remaining original-problem obligation is an exact consequence/realization of two whole original zero walls that survives the demonstrated cancellation.

Critical errors: none. Gaps: none.

### Appended certificate source and actual author output

1. The exact submitted standard-library source was reproduced under C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe and exited 0.
2. An exact structural JSON comparison, including metadata, all five cutoffs, all decimal endpoint strings, all omitted-tail bounds and diagnostic strings, passed with comparator exit 0.
3. Root inspected the reproduced source and machine comparison and independently checked the interval formulas and complete-tail proof. Execution alone was not used to infer mathematical validity.

Critical errors: none. Gaps: none.

## External reference check

The required theorem-index query returned unrelated results. The built-in web fallback located the primary paper, [Approximation by Herglotz wave functions](https://arxiv.org/pdf/1708.05764). Lemma 1 treats a compactly supported bounded density convolved with j_0 as a Herglotz integral on the real frequency sphere. Lemma 2 fixes a finite spherical-degree cutoff and takes the observation-ball radius to infinity to normalize the regular spherical-wave L2 norms. This supports the submitted contextual description; neither lemma supplies the asserted inverse-obstacle lower bound. The nonmatching initial search is a retrieval outcome, not a mathematical failure.

## Computation and reproducibility

The exact submitted source was executed under the existing permitted Python. The certificate and an exact structural comparison both exited 0. All five records, all decimal strings, the complete omitted-tail bounds, and the metadata match the author output. The mathematical interval audit checked rational operations, alternating-series brackets, subtraction endpoint directions, positivity, denominator bounds, sign-based tail completion and directed decimal rounding. The logarithmic diagnostics are not used to establish limits.

From the verification workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/20260918T033352Z_2817cfe8f1ea/certificate_audit/growth_certificate.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/20260918T033352Z_2817cfe8f1ea/certificate_audit/compare_author_output.py
```

Sources, machine comparison and raw logs are in `certificate_audit/`. All statement/reference records are preserved in `audit_records.json` and the run's memory channels. `CHECKSUMS.sha256` covers the produced deliverables. No runtime, package, library or environment was installed or changed.

## Scope and first open arrow

First unproved or false line within the submitted S(A)-(D): none detected.

The counterexample concerns the proposed universal leading support indicator, not uniqueness from one incident plane. The zero linear indicator coexists with every high spherical degree being present, nonzero actual boundary density on every open patch, and absence of a point-supported distribution representation. Auxiliary compact sources do not create another obstacle. The concentric-sphere trace is a nonzero function for b!=a; pointwise nonvanishing is not asserted. Nonconcentric whole zero walls remain outside scope.

Exactly one first open arrow retained for the original problem, outside this completed audit: **two whole original zero-wall conditions -> a new exact physical consequence that survives the demonstrated characteristic-quadric cancellations.**

The audit completion conditions are: sequential checking of the entire supplied proof, required external-reference search, independent certificate reproduction, aggregation of every finding, and successful validation/write of `verification.json`. The original-terminal alternative remains unresolved; canonical state, branches, other workspaces and frozen inputs are unchanged.

