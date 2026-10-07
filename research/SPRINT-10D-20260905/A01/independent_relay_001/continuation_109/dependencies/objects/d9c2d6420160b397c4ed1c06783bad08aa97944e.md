# H005: exact repair of the seed coefficient bound

This is an author repair prompted by the lead/root's author-level algebra observation. It is not a nonauthor review or a verifier receipt.

## Preserved failed version

Before editing, H_OPERATOR_DERIVATION.md was copied byte for byte to
`revisions/H_OPERATOR_DERIVATION_v001_FAILED_SEED_BOUND.md`.
Its SHA256 is `49587dc52b71e33fc63cdb598508f677ead25b1b6128b205beb2c48ae77afa8d`.
That file is retained unchanged. Its section 6 upper bound is wrong.

The failure is precise: the coefficients of z^-4 and z^-6 contain
|alpha/beta| Qbar^3, not constants times Qbar^4 and Qbar^6 respectively.
The old displayed majorant cannot be justified termwise. No prior claim of
author completion or solved branch state should be read as validating it.

## Correct calculation

The exact source constants satisfy alpha<0<beta. Set a_seed=|alpha|/beta,
Q=Qbar and x=exp(-sigma). The complete seed symbol is

    lambda_seed = (16/5) Q^3 x^3 z^-3
                   [a_seed P3(mu_sigma)+P3(mu_H)]/(1+a_seed Q^3).

Use the identity

    16 P3((w+w^-1)/2)=5(w^3+w^-3)+3(w+w^-1).

Multiplying by 5(1+a_seed Q^3) gives exactly

    5(1+a_seed Q^3)
      +3 x^2(Q^2+a_seed Q^3) z^-2
      +3 x^4(a_seed Q^3+Q^4) z^-4
      +5 x^6(a_seed Q^3+Q^6) z^-6.

Thus the constant is 1 and the other three coefficients are positive.
Using a_seed<21/800=A, Q<21/200, 0<x<1, their sum is at most

    (3/5)(Q^2+A Q^3)+(3/5)(A Q^3+Q^4)+(A Q^3+Q^6)
      =(3/5)Q^2+(11/5)A Q^3+(3/5)Q^4+Q^6
      <432391892121/64000000000000 <7/1000 <1.

All three coefficient inequalities now retain the Q^3 contributions.
The denominator was bounded below by 1 after division by beta.
The seed nonvanishing and winding-zero conclusion survives this repair.

## Impact and reproducibility

The error is in the seed check, not the fluid-collar Green gain, full
reflected product, shifted symbol, actual multiplier countertest, or
conditional scalar factorization. Those statements still have precisely
their author-level evidence and old-chart scope. No H1 protection or
endpoint is obtained by correcting this bound.

The tiny integer/Laurent and BigInteger rational calculation is
`seed_bound_exact.ps1`; run it from this workspace with PowerShell.
The request and actual successful output are in
`seed_bound_exact_powershell_output.json` (exit 0).
`seed_bound_exact.py` was first attempted; its actual invocation returned
exit 1 with empty output, saved in `seed_bound_exact_output.json`.
No Python success is claimed. No installation or service change was tried.
Both attempts used no scattering, optimization or continuation. The
successful check used only integer arithmetic and exact rational reduction.

The final package includes the literal before/after text diff and hashes.
