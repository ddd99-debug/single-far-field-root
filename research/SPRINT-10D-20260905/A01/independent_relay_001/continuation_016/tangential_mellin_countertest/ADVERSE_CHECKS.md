# Analytic adverse checks

These are explicit proof checks, not reports of a numerical solver or a fresh verifier.

1. **n=0 and bounded coefficients.** The integral equals T at n=0, giving a_0=2+T. Equation (2) is restricted to n>=1. The uniform bound 2+T includes this first coefficient.
2. **Reality and positivity.** The conjugate weights iq and -iq combine to q^n cos(pi n/2). The full coefficients satisfy a_n>=1-q>0 for n>=1; no complex-coefficient loophole is needed.
3. **Nonzero analytic germ.** K is identically 1, so the example does not rely on a flat or zero germ. The polynomial is the fixed P=1.
4. **Every small cutoff.** Equation (3) uses the same K and P for all 0<S<=T and holds also at n=0. Its constants are explicit. This is stronger than one fixed cutoff but does not extend to all large cutoffs.
5. **All inverse powers.** The difference from 1+1/n is exponentially small for n>=1. This stronger coefficient accuracy does not control the exact tangential main term.
6. **Borel normalization.** The convention is sum N! h_N zeta^(-N-1). Summing the exponential's k-index supplies m!/(zeta-b)^(m+1), leaving the (m!)^2 denominator, not (m!)^3.
7. **Actual convergence at the ray.** Absolute sums converge whenever |zeta|>b, including b+iy for every y!=0. The explicit formula also continues to both punctures' complement.
8. **Sign and rotations.** For y>0, z=R exp(i pi/4); for y<0, z=R exp(-i pi/4). The error arguments are respectively {it,t} and {t,-it}. Evenness of I_0 makes their sum identical for both signs.
9. **No omitted reflection.** The complete second term has denominator zeta+b and is bounded near b because b>0. It includes the same error and n=0 contribution. Its relative error is explicitly estimated in equation (20).
10. **Sector asymptotic.** The proof uses only the sector |arg z|<=pi/4, proves the uniform Gaussian estimate there, and does not use the positive-real asymptotic outside its justified sector. I_0(it) is controlled directly by its exact integral.
11. **Base integral.** Equation (13) integrates the full interval and gives an O(1/R) relative contribution. The base main term is established with the nonzero K integral present.
12. **No cancellation shortcut.** The positive-real I_0(lambda R) is exponentially larger than the complete modulus bound for the base, the oscillatory I_0(it) term and the reflected term. Equation (21) is a complex relative estimate, so the nonzero main term and logarithm are justified.
13. **Finite heads.** Equation (25) gives the exact rational Borel contribution of any finite change. It cannot alter the exponential scale. The original construction already retains the full head.
14. **Precise failure.** The counterexample changes the leading constant from sqrt(2tau) to 2 exp(-T/2)sqrt(tau). It increases growth; it does not refute every lower bound or any claimed physical endpoint.
15. **Threshold restraint.** The general absolute error estimate gives a sufficient gap for cutoff greater than log(2) for this base. The proof makes no universal conclusion at equality and no classification of alternative locally analytic kernels.

No failed mathematical execution occurred: the proof is analytic and no solver was run. The exact symbolic phases and the example q=2/3 require no finite numerical test. No unreported numerical success is used as a premise.
