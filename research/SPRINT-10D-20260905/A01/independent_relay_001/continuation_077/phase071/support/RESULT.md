# Bounded arithmetic support result

Terminal verdict for the original inverse-obstacle target: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. Allowed visibility: exact original input and the parent's scoped arithmetic task. This support read neither staged comparison nor historical author notes. Configured role: gpt-6-astra / ultra; effective backend identity UNVERIFIED. No nested support or verifier calls were made.

## Scope and dependencies

The result below concerns only the arithmetic mode set

\[
S_b=\{m\in\mathbb Z:\ \exists n\in 3\mathbb Z_{>0},\quad m^2=\tfrac14+b(n+1)(n+2)\}.
\]

It uses integer arithmetic and the three residues modulo 3. No external theorem is imported. An actual native theorem search returned three inapplicable results; the raw response is preserved. Background web retrieval returned elementary congruence exposition, including [UBC PLP, Section 5.3](https://personal.math.ubc.ca/~PLP/book/sec-congruence.html). The proof below is self-contained.

The phrase “residue 0 occurs” means that a nonzero m in S_b is divisible by N. It does not mean m=0 belongs to S_b: indeed m=0 is impossible for b>0 and n>0. No nonrotational wall, common physical zero wall, global scattering solution, or obstacle pair has been constructed here.

## Exact diagnostic computation and hostile test

The program `exact_congruence_test.py` uses only Python integer arithmetic, `Fraction`, and `isqrt`. For b=7/16 it examined every n in 3Z with 3≤n≤300000 and found the positive-m pairs

\[
(n,m)=(3,3),(1146,759),(291459,192783).
\]

This finite list is diagnostic, not the proof of the all-mode result. Additional diagnostics covered N=3,6,...,30 in the family proved below.

A tempting stronger assertion, “N divides every m for every N divisible by 3 in that family,” is false. For N=9, b=323/80, n=1923 and m=3867,

\[
\frac14+\frac{323}{80}\,1924\,1925
=14\,953\,689=3867^2,
\]

but 3867≡6 (mod 9). This does not harm the stated exclusion: 3867 is still divisible by 3. The raw log also contains a corresponding N=18 witness.

## First open physical arrow

Turn the arithmetic permission for coupling modes in residue class 0 into an actual admissible smooth physical boundary/PDE construction that retains the other residue exclusions and has the required global plane-wave scattering continuation. This bounded support result does not establish that arrow.

## Reproducibility

From the current generation workspace, run:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_071/support/exact_congruence_test.py'
```

The universal proof can be checked by multiplying the defining equation by 80 and reducing modulo 3; it does not depend on this computation.

# Theorem: explicit zero-residue family with excluded representations

## Statement

For every positive integer N divisible by 3, set

\[
b_N=\frac{4N^2-1}{80}>0.
\]

Then N and −N belong to S_{b_N}, every member of S_{b_N} is divisible by 3, and consequently the image of S_{b_N} modulo N contains residue 0 but omits every residue not divisible by 3. In particular, for N=3 and b=7/16,

\[
S_{7/16}\pmod3=\{0\}.
\]

## Hypotheses

N is a positive integer divisible by 3; n is a positive integer divisible by 3; m is an arbitrary integer satisfying the displayed equation defining S_{b_N}. There is no upper bound on n or m.

## Proof

At n=3 one has (n+1)(n+2)=20, and hence

\[
\frac14+b_N(n+1)(n+2)
=\frac14+\frac{4N^2-1}{4}=N^2.
\]

Thus m=±N occurs, and residue 0 modulo N belongs to the image of S_{b_N}.

For any other permitted n and m, multiplication by 80 gives

\[
80m^2=20+(4N^2-1)(n+1)(n+2).
\]

Because n≡0 (mod 3), reduction modulo 3 yields

\[
2m^2\equiv 2+2(N^2-1)=2N^2\pmod3.
\]

Multiplication by 2 modulo 3 gives m²≡N²≡0 (mod 3). The squares of residues 0,1,2 modulo 3 are respectively 0,1,1, so m≡0 (mod 3).

Since 3 divides N, replacing m by a congruent residue modulo N does not alter its residue modulo 3. Consequently every residue represented by S_{b_N} modulo N is divisible by 3. Residue 1, for example, is absent, whereas residue 0 is present by the first part. For N=3 these statements show that the residue image is exactly {0}, and b_3=(36−1)/80=7/16. This completes the arithmetic proof.

## Limitation of the family argument

The intermediate identity m²≡N² (mod 3) holds for every positive integer N in this parameter family, including 3∤N. In the latter case it instead forces m≡±1 (mod 3), excluding zero residue modulo 3. The choice 3|N is therefore essential for the present modulo-3 permission. It is not claimed to be necessary for all conceivable moduli or other parameter choices.
