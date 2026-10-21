# Exact all-mode check of a single actual disk

This is an author-side computation supporting a failed-sign diagnosis.
It is not a paired obstacle certificate, a root, or independent verification.
The stage verdict remains CHECKPOINT.

## Statement and hypotheses

For the original coefficient-one p=exp(ix1), k=1, and sound-soft disk B_2,
with material normal pointing outward, the actual q satisfies

    -0.04734456 <= Re(exp(-2i)q(2,0)) <= -0.04153556 < -0.04.

Consequently the actual scattered field has |s|>1 at points immediately
outside the forward wall. For the preassigned general k,d, use B_(2/k),
the point (2/k)d, and multiply the displayed q bounds by k. The incident
coefficient remains one. This is one legal disk, not a counterpair.

## Exact definitions and provenance

The source formula for the actual disk is reconstructed from the separated
Dirichlet solution and Wronskian in PERSONAL_DERIVATION_001 sections 4 and 2;
R015_MAIN003 section 5 was read completely, including its all-mode tail
argument. No numerical kernel or eigenvalue is used.

For integer n>=0 and x>0, the ordinary real Bessel functions are used, with
H_n^(1)=J_n+iY_n. The primary reference is NIST DLMF:

* paper_id `NIST-DLMF`, formula_id `10.2.2`: definition of J_nu by its
  absolutely convergent gamma/factorial series.
* formula_ids `10.2.3` and `10.2.4`: Y_nu=(cos(pi nu)J_nu-J_-nu)/sin(pi nu),
  with the integer-order limit interpreted by differentiation.
* formula_id `10.8.1`: integer Y_n series, principal logarithm; here x=2>0.
* formula_id `10.4.3`: H^(1)=J+iY; formula_id `10.5.2`: W(J,Y)=2/(pi*x).
* formula_id `5.4.14`: psi(n+1)=H_n-gamma.

These definitions, surrounding domains, the integer limit, and the Wronskian
derivation note were actually read in the web tool. Links:
[definitions](https://dlmf.nist.gov/10.2),
[integer series](https://dlmf.nist.gov/10.8),
[Hankel connection](https://dlmf.nist.gov/10.4),
[Wronskian](https://dlmf.nist.gov/10.5),
[digamma integer values](https://dlmf.nist.gov/5.4).
No arXiv ID applies. The referenced Olver/Watson books were not read and are
not claimed as inspected proofs. The formulas needed here are derived below
from those definitions; no external inverse-scattering theorem is imported.

## Derivation of the carried special-function formulas

Let H_m=sum_(j=1)^m 1/j, H_0=0, and gamma=lim(H_N-log N).
At x=2 the J definition immediately gives

    J_n(2)=sum_(m>=0) (-1)^m/[m!(n+m)!].                       (D1)

For completeness, differentiate the defining gamma series in nu before
taking the Y integer limit. Its locally uniform convergence in nu permits
termwise differentiation. Terms in J_-nu with m<n contribute the finite
sum through the simple zeros of 1/Gamma at the nonpositive integers.
Indeed Gamma(z+N+1)=z(z+1)...(z+N)Gamma(z) and Gamma(1)=1 give
(1/Gamma)'(-N)=(-1)^N N!. The terms m>=n contribute the logarithmic derivative
of Gamma at positive integers. Differentiating Gamma(z+1)=z Gamma(z) yields
psi(n+1)=psi(1)+H_n. Euler's limit gives

    Gamma(1+z)=lim_(N->infinity) N^z product_(m=1)^N (1+z/m)^(-1).

After taking logarithms, subtract z/m inside every sum. The remainders and
their derivatives converge locally uniformly near z=0, since each is
O(1/m^2), while H_N-log N tends to gamma. This proves Euler's product

    1/Gamma(1+z)=exp(gamma z) product_(m>=1)(1+z/m)exp(-z/m)

and its locally uniformly convergent logarithmic derivatives near zero give
psi(1)=-gamma. Thus the integer-limit definition gives

    Y_n(2)=-1/pi * [ B_n +
        sum_(m>=0) (-1)^m (H_m+H_(n+m)-2 gamma)/[m!(n+m)!] ],  (D2)
    B_n=sum_(m=0)^(n-1) (n-m-1)!/m!,  B_0=0.

This also shows every sign in the code, including the n=0 term. At a general
positive x, multiply the finite terms by (x/2)^(2m-n), the infinite terms
by (x/2)^(2m+n), and add (2/pi)log(x/2)J_n(x). Termwise differentiation
checks the Bessel ODE; the series definitions above fix its normalization.

Abel's identity for that ODE says x W(J_n,Y_n) is constant. For n>=1,
the leading terms J_n~(x/2)^n/n!, Y_n~-(n-1)!(2/x)^n/pi give constant 2/pi.
For n=0, J_0~1 and Y_0~(2/pi)log x+O(1) give the same value. Therefore
J_n H_n'-J_n'H_n=2i/(pi*x), which yields the actual q in the main proof.
The outgoing branch is the H^(1) branch already fixed in the original
fundamental solution; no incoming solution is substituted.

## Complete modal tail, independent of the arithmetic cutoff

In (D2), for n>=4 the absolute value of the infinite sum is at most

    1/n! * sum_(m>=0) (H_n+2m+2)/m!
       < (3H_n+12)/n! <= (3n+12)/n! <= (n-1)!/2.             (D3)

Here 0<gamma<1, H_(n+m)<=H_n+H_m, H_m<=m, and e<3.
The final inequality holds at n=4 and persists by multiplying factorials;
the ratio of successive left-to-right quotients is
(3n+15)/[(3n+12)n(n+1)]<1. The first term of B_n is (n-1)!, and all its
terms are positive. Hence

    |Y_n(2)| >= (n-1)!/(2pi),
    |1/H_n^(1)(2)| <= 2pi/(n-1)!.                            (D4)

For S in the main proof, truncate only its computation after n=N, not the
physical field. Its complete omitted part has modulus at most

    4pi sum_(n>N) 1/(n-1)! <= 4pi (N+1)/(N N!).              (D5)

After taking the real part of -i exp(-2i)S/pi, the omitted contribution to
Z has absolute value at most 4(N+1)/(N N!). At N=16 that is exactly

    17/83691159552000.

This controls every positive and negative integer mode and every real phase.
No high angular mode has been dropped from the actual q. The same factorial
bound ensures uniform convergence of its full boundary series.

## Rational evaluation of the retained modes

The code uses BigInt rational intervals with exact outward rounding to a
grid of denominator 10^24 after interval arithmetic. This limits denominator
growth without relying on machine floating point. All four divisions use
positive J_n^2+Y_n^2 intervals; a possible zero denominator throws an error.

In (D1) retain m=0,...,32. The alternating next term encloses the remainder.
In (D2) retain the same range. For m>=33 the positive harmonic weights have
successive ratio less than 2, whereas factorial terms have ratio at most
1/34^2. Thus the absolute tail is at most twice its first absolute term;
the code safely bounds its weight by H_33+H_(n+33)+2*gamma_upper.

The Euler constant is enclosed using

    H_1024-10log2-1/1024 < gamma < H_1024-10log2.

To see the error, a_N=H_N-log N decreases to gamma and
0<a_N-a_(N+1)=log(1+1/N)-1/(N+1)<1/N-1/(N+1); telescope.
Use log2=2 sum_(m>=0) 1/[(2m+1)3^(2m+1)] with its geometric upper tail.
Pi is enclosed by the alternating series in Machin's identity
pi=16 arctan(1/5)-4 arctan(1/239). The identity follows by the tangent
addition formula and the angle in (0,pi/2). Sine and cosine of 2 use their
alternating factorial series through index 28 with next-term bounds.

All series bounds are exact rational inequalities. The resulting outward
decimal interval is [-0.04734456,-0.04153556]. The exact rational endpoints
are saved in the raw JSON. The mathematical conclusion is the strict sign,
not the number of successful predicates.

## Reproduction, failures and limitations

Execute the file as a JavaScript function body. For example, with Node and
the working directory set to this results directory:

    node -e "const fs=require('fs'); console.log(JSON.stringify(new Function(fs.readFileSync('DISK_OVERSHOOT_CERTIFICATE_001.js','utf8'))(),null,2))"

Actual execution used the tools' V8 JavaScript context on the exact file
contents and returned the saved JSON. A preceding version without rational
rounding was terminated without a result; its source is retained. The raw
Python availability attempt also failed with no diagnostic and is not a
verification. See EXECUTION_NOTES_001.md. No approval denial was retried.

The proof from the negative wall derivative to nearby |s|>1 uses ordinary
smooth boundary regularity. It gives an existence neighborhood, not a
claimed explicit radial interval. No equality of two far fields, no second
zero wall, no spectral lock and no general branch follows.
