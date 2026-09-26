# Independent repair of two carrying-proof omissions

Scope: the exact finite degree-72 trials and the coefficient box used by A1. This is a nonauthor calculation and derivation, not a verifier-service response or an original-problem solution. The assembled author proof asserts the common tube estimates and uses a reciprocal Hankel majorant without supplying their full proofs. The inequalities are valid; their omission is distinct from a false inequality.

## Reciprocal Hankel majorant

The finite outgoing radial formula supplied in the candidate is

\[
h_n(r)=e^{ir}\sum_{j=0}^n i^{j-n-1}
\frac{(n+j)!}{2^j j!(n-j)!r^{j+1}}.
\]

At real r=6, put the finite sum equal to a_n+i b_n. Both a_n and b_n are exact rational numbers, and |h_n(6)|^2=a_n^2+b_n^2 because |e^{6i}|=1. Let

\[
M_n=\min\{6,6^{n+1}/(2n-1)!!\},\qquad (-1)!!=1.
\]

The standalone standard-library program `exact_majorants.py` calculates every rational a_n,b_n,M_n and the rational

\[
C_n=(a_n^2+b_n^2)M_n^2-1
\]

for all 73 integers 0<=n<=72. `exact_majorants_output.json` records every numerator and denominator; all C_n>=0, with C_0=0. Hence |h_n(6)|^{-1}<=M_n for every mode actually used. This does not rely on the absent general positive-amplitude identity or an asymptotic extrapolation. The source's upper dyadic enclosure of M_n is consequently a valid multiplier in its Cauchy majorant. The input parameter `h` to `cauchy_bound` is unused, but this is harmless once this finite bound is supplied.

## Complex tube

Take z within delta=1/64 of x in [-1,1], and beta_j in [-1/5,9/5]. The elementary Bernstein identities give

\[
\sum_{j=0}^m |B_j^m(z)|
=\left(\frac{|1+z|+|1-z|}{2}\right)^m
\le(1+\delta)^m,
\]

and

\[
r'(z)=4\sum_{j=0}^7(\beta_{j+1}-\beta_j)B_j^7(z),
\qquad |r'(z)|\le8(65/64)^7.
\]

Integrating along the straight segment x to z gives |r(z)-r(x)|<=D=delta*8*(65/64)^7<1/5. The real radius is in [29/5,39/5]; therefore |r(z)|>28/5. Moreover |Im r(z)|<=D<1/2 and

\[
|\operatorname{Im}(zr(z))|
\le (65/64)D+(39/5)\delta<1/2.
\]

Since e^(1/2)<2, both |exp(ir(z))| and |exp(izr(z))| are less than 2. Also |z exp(izr(z))|<2*(65/64)<3. For any real Bernstein control coefficients of absolute value at most H, the same Bernstein identity gives |eta(z)|<=H*(65/64)^8. All rational inequalities in this paragraph are checked by the standalone certificate.

## Legendre polynomial estimate on the same tube

The ellipse parameter q=5/4 has semiaxes a=(q+q^-1)/2=41/40 and b=(q-q^-1)/2=9/40, with a^2-b^2=1. The delta tube around [-1,1] is strictly inside this ellipse. Indeed the largest value of X^2/a^2+Y^2/b^2 over that tube is obtained by considering X=1+u, Y^2<=delta^2-u^2. Its derivative in u is 2/a^2+2u(1/a^2-1/b^2), positive on [-delta,delta] because delta<b^2; its maximum is (1+delta)^2/a^2<1. These two rational comparisons are in the certificate.

For c_j=binom(2j,j)/4^j, the Legendre generating identity yields

\[
P_n((w+w^{-1})/2)=\sum_{j=0}^n c_jc_{n-j}w^{2j-n}.
\]

This follows by multiplying (1-wt)^(-1/2)(1-w^-1 t)^(-1/2) and comparing coefficients with (1-2zt+t^2)^(-1/2). The c_j are nonnegative and sum_j c_j c_{n-j}=1, as follows by setting w=1. On |w|=q, every |w^(2j-n)|<=q^n, so |P_n(z)|<=q^n on the ellipse boundary. The maximum-modulus principle extends the estimate throughout the ellipse, in particular throughout the required tube. Thus |P_n(z)|<=(5/4)^n.

## Consequence and reproduction

Together with the finite outgoing polynomial formula, the preceding estimates justify every factor in A1's Cauchy majorants for V, W, and partial_r V. Differentiating a radial term e^(ir)r^(-m-1) adds the factor 1+(m+1)/|r|<=1+5(m+1)/28. Taylor order 20 on radius 1/64 and cell halfwidth 1/512 then has ratio 1/8, giving the value tail K*(1/8)^21/(1-1/8) and derivative tail (K/rho)*(1/8)^20*(21-20/8)/(1-1/8)^2.

Reproduce from the generation workspace with the already installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/reviews/R_ANALYSIS/exact_majorants.py'
```

The finite exact check supplies only the modes actually present; no claim about a general all-n amplitude identity is required or made. Bounds for the difference from the complete actual fields still require A1's exterior PDE estimates and whole-wall certificates.
