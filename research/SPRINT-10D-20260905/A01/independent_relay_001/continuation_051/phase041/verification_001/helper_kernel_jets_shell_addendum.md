# Addendum: exact local radial-coefficient sentence

Run: `20260917T214214Z_25017aebc1fc`  
Role: `audit_kernel_jets_shell`  
RH_MODE: `AUDIT_RH`

This addendum preserves the previous independent audit note and corrects its blanket no-error assessment for one exact local sentence. The recurrence and all substantive derivations in that note remain valid.

## Sentence under audit

Immediately after equation (2.2), the submitted proof says:

> This follows from the radial expression Delta=partial_r^2+2 partial_r/r+Delta_S/r^2: differentiating exp(ikr)r^(-n-1) gives the coefficient -2ik(n+1) at the next radial order and n(n+1) at the following one.

## Exact calculation

With `f_n(r)=exp(ikr)r^(-n-1)`,

```text
f_n' = exp(ikr)[ik r^(-n-1) -(n+1)r^(-n-2)],

f_n'' = exp(ikr)[-k^2 r^(-n-1)
                   -2ik(n+1)r^(-n-2)
                   +(n+1)(n+2)r^(-n-3)].
```

Consequently,

```text
(partial_r^2 + 2 partial_r/r + k^2) f_n
   = exp(ikr)[-2ik*n*r^(-n-2) + n(n+1)r^(-n-3)].
```

The coefficient at the next radial order for the stated summand is therefore `-2ik*n`, not `-2ik(n+1)`. The claimed latter coefficient is present in the second derivative alone, but that interpretation cannot validate both coefficients in the quoted sentence: the second derivative alone has `(n+1)(n+2)` at the following order. Once the radial `2 partial_r/r` term is included, the following coefficient becomes the stated `n(n+1)`, while the earlier one becomes `-2ik*n`.

The simplest exact countercheck is `n=0`. The radial Helmholtz operator annihilates `exp(ikr)/r`; its next-order coefficient is zero, not `-2ik`.

## Classification and effect

This is a false local mathematical calculation in the written proof, with an evident index typo. A recurrence-level intended reading is clear: the factor `-2ik(n+1)` comes from the *next* summand `f_(n+1)=exp(ikr)r^(-n-2)` when one collects order `r^(-n-3)`. However, importing that index shift silently does not make the exact quoted sentence correct for the expressly stated summand `f_n`.

Under the requested strict every-step verification rule, the sentence must be recorded as a localized error. It is not a counterexample to claims A–C, not an error in equation (2.2), and not evidence that the substantive source-jet argument fails. The original helper note's zero-error assessment is superseded only for this precise sentence. The explicit derivative formula already recorded in that original note is correct.

## Concrete repair

Replace the quoted explanation by:

> Applying the radial Helmholtz operator to `exp(ikr)r^(-n-1)` gives coefficients `-2ik*n` at order `r^(-n-2)` and `n(n+1)` at order `r^(-n-3)`. At order `r^(-n-3)`, the next summand contributes `-2ik(n+1)a_(n+1)`, yielding (2.2).

No alteration of (2.2) or later mathematics is needed for this repair. The error, exact countercheck, scope, and repair were persisted to the run's `statement_checks` and `failed_checks` channels before this addendum was finalized.
