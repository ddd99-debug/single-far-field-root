# Independent audit of sections 1--3 and the exact certificate

Terminal verdict: **PROVED**

This verdict is confined to the stated formal theorem S(A), its local coordinate reduction in section 1, and the exact sixth-increment identity. It is not an adjudication of S(B), S(C), or any broader inverse-scattering conjecture. No actual existence or convergence of a nonzero compatible formal series is concluded.

RH_MODE = AUDIT_RH. Allowed history was only the current run's `prompt.md`, local AGENTS.md, and the required verification skills. No previous runs, research state, branches, canonical control files, or external workspaces were used. The proof was read in its written order. Only the explicitly named appended Python source blocks were extracted by code.

## Statement and hypotheses

For K>0 and m an integer, M=1-4m^2, consider formal complex series in the real coordinates x,y (equivalently independent w=x+iy and wbar=x-iy) satisfying (Delta+V)v=0 with the supplied potential and vanishing formally on y=+/-x/sqrt(3). The necessary resonance relation, dimension bound, and real spanning series asserted in S(A) are the audited conclusion.

## Sequential checks and dependencies

1. The full rotation-invariant local tube permits a complete azimuthal Fourier integral at each fixed meridian point. Differentiation and periodic integration by parts give the displayed modal equation, with the angular term -m^2/rho^2. Smoothness on the compact phi circle permits passing all meridian derivatives through the integral. Equal ambient jets give equal modal jets. Composing each zero boundary trace with its own meridian curve supplies the two formal trace constraints. This reasoning is local and does not analytically extend a field across a boundary.

2. Substitution f=rho^(-1/2)g gives Delta_(rho,z)g+[k^2+(1/4-m^2)/rho^2]g=0: the first derivative cancels and 3/(4rho^2)-1/(2rho^2)=1/(4rho^2). The conformal derivative is 2r0/(1-w)^2=R/(1-w)^2. Also rho=r0(1-|w|^2)/|1-w|^2. Multiplying the potential by the conformal metric factor gives K/|1-w|^4+(1-4m^2)/(1-|w|^2)^2, with no omitted factor of 4.

3. The meridian circle equation is |zeta|^2 +/- 2sqrt(3) Im(zeta)-1=0. Substitution of zeta=(1+w)/(1-w) gives 4 Re(w) +/- 4sqrt(3) Im(w)=0, so the unordered pair of lines is correct. The gauge and coordinate map have nonsingular real Taylor expansions at the contact.

4. The coefficient expansion V_pq=K(p+1)(q+1)+M(p+1)1_(p=q) follows directly from the two geometric-series derivatives. In the formal ring, the lowest-degree PDE term is Delta H_n=0 because multiplication by analytic V cannot affect degree n-2. The two zero traces force n>0 and sin(n*pi/3)=0. Thus n is a positive multiple of 3, with leading harmonic w^n+epsilon*wbar^n and the supplied parity epsilon.

5. Reflection y -> -y commutes with the equation because V_pq=V_qp; it exchanges the trace lines. Therefore both reflection parts separately satisfy every condition. A nonzero part can be normalized to have coefficient 1 at w^n in its leading harmonic.

6. Writing q=exp(i*pi/6), q^(2n)=-epsilon gives

   [q^(n+a-b)+epsilon*q^(-n-a+b)]/(2i*q^n)
   = [q^(a-b)-q^(-a+b)]/(2i)
   = sin((a-b)*pi/6).

   This verifies the sign and its independence of the reflection parity. This normalization is nonzero. At even increments, division by sqrt(3)/2 leaves rational sine weights, including the zero weight at increment 6.

7. Multiplication of a parity pair by symmetric V and swapping p,q in the companion sum gives precisely the displayed paired recurrence. Applying 4*d_w*d_wbar to its inverse cancels 4(n+a+p+1)(b+q+1), which is nonzero for n>0. All particular monomials have positive exponents in both variables. The kernel of this homogeneous Laplacian step is the two-dimensional harmonic space; its epsilon-parity subspace is exactly the one-dimensional correction written in the proof.

8. At increments 1 through 5, sin(j*pi/6) is nonzero and determines that sole same-parity harmonic correction uniquely. The free zero-trace harmonic at increment 3 has opposite parity. Hence no free same-parity parameter was discarded. At increment 6 the available harmonic has zero trace and cannot repair a nonzero particular trace.

9. The paired representation remains an additive identity at small n. If an original monomial equals its companion, it contributes twice for epsilon=+1 and zero for epsilon=-1, as both the PDE action and trace rule require. Distinct pair keys representing overlapping actual monomials must be added, not selected as an independent basis. The recurrence does exactly that. As an independent check, the additional script expands actual unpaired monomials, including all overlaps, at n=3,6,9,12,15,18; every corrected trace, parity relation, and final signed trace agrees exactly.

10. The submitted alg.py and check.py execute successfully using the allowed installed interpreter and standard library only. Their rational polynomial arithmetic uses exact Fractions; zero numerators and Euclidean gcd normalization are handled correctly. The final assertions check polynomial rational-function identities, including absence of every unlisted K,M monomial, rather than evaluating a finite selection of n.

11. A separate arithmetic implementation was built without importing alg.py. It stores denominator factors (n+i), uses exponentwise lcm for addition and synthetic division for cancellation, and first assembles the PDE source before its Laplacian inverse. This independently yields the denominator D=(n+1)(n+2)(n+4)(n+5) and coefficient numerators

    K: -(3/2)n^3-9n^2-(21/2)n;
    KM: (3/16)n;
    K^2: (1/4)n.

    They sum exactly to nK(4K+3M-24n^2-144n-168)/(16D). No floating point or interpolation is involved in this all-n identity. The unpaired fixed-n checks use the separate cyclotomic arithmetic Q[q]/(q^4-q^2+1); they supplement rather than establish the all-n claim.

12. Every intermediate Laplacian denominator is positive for positive n; sine correction denominators are nonzero. Hence the symbolic identity specializes legitimately to every positive multiple of 3. Since n>0 and K>0, vanishing of the resonance implies 4K+3M-24n^2-144n-168=0. Substituting M=1-4m^2 gives K=3m^2+6n^2+36n+165/4, exactly as stated.

13. For fixed K,m the right-hand side increases strictly with n>0. Each nonzero reflection part has a least degree satisfying that equation, but the two parities cannot have the same least harmonic degree. Thus only one reflection part can occur. If two compatible jets have the same leading coefficient, a nonzero difference would have a larger least degree satisfying the same strictly increasing relation, a contradiction. This proves the complex dimension is at most one.

14. The equation and traces are real in x,y. The leading harmonic is real for epsilon=+1; multiplication by 1/i makes it real for epsilon=-1. After scaling a nonzero jet to have that real leading term, its coefficientwise imaginary part is a compatible jet with that degree absent. Uniqueness of the possible least degree forces its imaginary part to vanish. This proves the real spanning-series conclusion without an existence or convergence assertion.

## Findings and first unsupported line

Critical errors: none. Gaps: none in the audited material.

There is no first unsupported deduction in sections 1--3 or in the appended certificate. The next dependency outside this audit is the section 4 passage from a flat or constant-phase formal boundary jet to an actual modal field, using the finite-boundary-order lemma. That dependency was assigned to the parent verifier and is not asserted proved by this audit.

## Reproduction and evidence

From this directory run the installed interpreter, with -B to suppress bytecode:

```
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B check.py
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B independent_audit.py
```

Both commands returned exit code 0. `submitted_reproduction.log` is the raw submitted-certificate output and `check.json` its written result. `independent_reproduction.log` and `independent_check.json` record the independent symbolic identity, stages, and ordinary-monomial checks. `independent_audit.py` is the complete independent source. `CHECKSUMS.sha256` covers the produced evidence except itself.
