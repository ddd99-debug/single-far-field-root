# Independent sequential audit of Part 3

Run: 20260910T101454Z_0a1dce9c3f6f. RH_MODE=AUDIT_RH.
Allowed history: supplied packet, public primary mathematical sources, fresh work only.
Requested mathematical role: gpt-6-astra / ultra. Effective backend unverified.
This helper reports findings to the root verifier; it does not issue the combined verification.json or promote the original problem.

## Assumptions and scope

The field is the outgoing sound-soft physical total field for the open ball centered at the origin with radius a>0, for the fixed real k>0, fixed d in S^2, and exactly incident amplitude one. The target lower bound is for 0<ka<=9/14 and every direction on the sphere, including the poles. The all-mode formula and general geometric tail estimate assert validity for every fixed finite x=ka>0. Numerical searches supply no mathematical absence theorem.

## Sequential findings

1. Section 1 states only the limited lower bound and explicitly distinguishes it from an arbitrary-radius or inverse-uniqueness conclusion. No scope mismatch.

2. Section 2: rotation invariance about d follows by applying a rotation to the unique exterior Dirichlet radiating solution. The incident field is unchanged by those rotations. The plane-wave expansion has precisely the coefficient (2l+1)i^l. At r=a, the scattered radial coefficient is -j_l(x)/h_l(x); h_l^(1) is the outgoing radial mode. There is no change of incident amplitude.

3. The Wronskian convention W(f,g)=fg'-f'g gives W(j_l,y_l)=x^-2 and W(j_l,h_l)=i x^-2. Thus k[j_l'(x)-j_l(x)h_l'(x)/h_l(x)]=-i k/(x^2 h_l(x))=-i/(ka^2 h_l(x)). The supplied sign is correct. Real j_l,y_l cannot both vanish because their Wronskian is nonzero; therefore h_l(x) cannot vanish for real x>0.

4. Boundary differentiation can be made coefficientwise by projecting the already smooth physical solution onto each Legendre mode, and then differentiating that single smooth radial coefficient. No unjustified differentiation of an infinite series is necessary. Once the proposed normal trace series is proved uniformly convergent, its Legendre coefficients agree with those of the physical normal trace; completeness and continuity identify them pointwise. This is the coefficient-reconstruction reasoning explicitly indicated in the supplied proof.

5. Since h_l(x)=e^(ix)g_l(x)/x, substitution gives q_a=-i e^(-ix)S/a, so |q_a|=|S|/a. The phase has modulus one; the coefficient-one physical incidence is preserved.

6. Section 3's full positive modulus identity is exactly the standard spherical-Bessel sum-of-squares identity with all coefficients and powers matching. For real x>0, j_l and y_l are real, so j_l^2+y_l^2=|h_l^(1)|^2. The top coefficient equals ((2l-1)!!)^2. The stated reciprocal estimate and convention at l=0 follow.

7. For real mu in [-1,1], |P_l(mu)|<=1. Hence the mode is bounded by b_l=(2l+1)x^l/(2l-1)!!. The exact ratio is x(2l+3)/(2l+1)^2. It decreases strictly in l>=0: for the continuous extension t>=0, the derivative of (2t+3)/(2t+1)^2 equals -2(2t+5)/(2t+1)^3<0. It tends to zero. The Weierstrass test gives uniform absolute convergence for each fixed finite x. For the tail beginning at l=N+1, the largest subsequent ratio is x(2N+5)/(2N+3)^2, exactly the supplied rho. Summing a geometric majorant proves (4).

8. Section 4: g_0=-i and g_1=-(1+i/x). Thus S_01=i-3x mu/(1+x^2)-3i x^2 mu/(1+x^2). Its squared modulus is 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), which equals the stated completed square centered at mu=1/3. The first-two-mode bound is uniform on the full physical interval, including the endpoints.

9. The tail begins with b_2=5x^2/3 and its largest ratio is 7x/25, so (6) is correct for 0<x<25/7. The leading lower bound decreases in x. The tail increases there, because the derivative of x^2/(1-cx) is x(2-cx)/(1-cx)^2>0 for c=7/25 and 0<x<1/c. The reverse triangle inequality has the required lower-bound direction.

10. At x=9/14, the tail is 3375/4018 and the squared leading bound is 196/277. The supplied exact rational difference is correct and positive. The compared quantities are positive; therefore the squared comparison implies 14/sqrt(277)-3375/4018>1/1000. The final inequality is strictly greater than 1/(1000a), including the endpoint ka=9/14.

11. Section 5's historical Newton counts, availability descriptions, and historical run identity are not independently certified by this helper. They are explicitly labeled diagnostic/provenance and are not dependencies of any mathematical conclusion. The supplied arithmetic identity was independently rerun using the prescribed installed interpreter; raw output is retained separately. No historical search is promoted to a root-absence claim.

12. Section 6: the ball has bounded open interior, analytic boundary, and connected exterior. For each fixed k, choosing a=x/k changes no fixed incidence parameter. If the assertion is read for a ball centered at c, its coefficient-one solution is e^(ik d.c) times the origin-ball solution in X-c; that unit-modulus phase preserves the normal-derivative modulus. A hypothetical interior-latitude zero produces a circle by axial symmetry, and zero Dirichlet trace makes all tangent derivatives zero, so q=0 also makes the full boundary gradient zero. This still would not produce two same-far-field obstacles. The text does not assert such a zero exists.

13. Section 7 and the exact script: computational arithmetic does not become an independent proof assistant, and the text correctly disclaims native verifier/Lean certification. The imports not needed for arithmetic do not affect its mathematical validity. Fresh verification here used standard-library exact rational arithmetic and records the actual installed Python version.

## Independent all-degree check of the modulus coefficients

This is a fresh analytic check of the identity, in addition to the exact standard-source match. It does not rely on finite computations.

Put L=l(l+1), f=x h_l^(1)(x), and B=f conjugate(f). The reduced spherical-Bessel equation is f''+(1-L/x^2)f=0. With Q=1-L/x^2 and Q real, direct product differentiation gives B'''+4QB'+2Q'B=0. The exact finite Hankel expression shows B is an even polynomial in x^-1 of degree at most 2l with constant term one. Write B=sum_(n=0)^l c_n x^(-2n), c_0=1. Comparing the coefficient of x^(-2n-3) gives

    c_(n+1) = (2n+1)(l-n)(l+n+1)c_n/[2(n+1)].

Multiplying this recurrence yields

    c_n = (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!].

All c_n are nonnegative, and positive for n<=l. This also checks termination at n=l and the top coefficient used by the proof. No all-order conclusion relies on the finite recurrence test in the Python script.

## Public-source checks

The required arXiv-theorem search was called first with the full all-degree modulus identity. Its three returns concerned P-splines, Heun functions, and Hermite expansions; none matched. DLMF was then read directly through the built-in web tool.

- NIST DLMF 10.49.17 and 10.49.18: the exact coefficient and sum-of-squares identity match the supplied formula after replacing the source degree n by l and summation index k by n. Source functions are the spherical Bessel j_n,y_n; x>0 makes the square sum equal the squared modulus. https://dlmf.nist.gov/10.49#E17 ; https://dlmf.nist.gov/10.49#E18
- NIST DLMF 10.49.1 and 10.49.6: the finite outgoing Hankel representation checks g_0,g_1 and supports the independent recurrence derivation. https://dlmf.nist.gov/10.49#E1 ; https://dlmf.nist.gov/10.49#E6
- NIST DLMF 10.50.1: W(j_n,y_n)=z^-2, matching the sign convention and the explicit proof in the packet. https://dlmf.nist.gov/10.50#E1
- NIST DLMF 10.60.7: the exact coefficient-one plane-wave expansion used by the packet. https://dlmf.nist.gov/10.60#E7
- NIST DLMF 10.47.1 and the surrounding scope: spherical-Bessel equation and nonnegative integer degrees. https://dlmf.nist.gov/10.47#E1

Because the identity is an exact checked standard identity, its concise invocation in the supplied proof is not classified as a gap. No new hypothesis or changed statement is needed to instantiate it.

## Error and gap lists

Critical errors: empty.
Mathematical gaps in Part 3: empty.
Repair hints needed for Part 3: none.
Provenance limitation: the historical search scripts/logs and effective backend are not verified; neither is used as proof evidence.

First remaining mathematical question in this mechanism: whether S(x,mu)=0 occurs for any real x>9/14 and -1<mu<1. No claim about its truth follows from this audit. Neither unrestricted obstacle uniqueness nor a physical equal-far-field counterexample is established.

## Reproduction

Run the existing interpreter, without installing packages:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'

The exact endpoint arithmetic and finite coefficient consistency checks must print PASS. Read the independent arbitrary-degree derivation and the listed primary formulas for the analytic parts. The actual computation printed Python 3.12.14 and the prescribed executable path.
