# Independent first-order carrying-dependency audit

RH_MODE = AUDIT_RH. Role: first_order_dependency.
Allowed history: this run's prompt.md and local tools/skills only. No previous verdict or frozen external source was consulted.

Terminal verdict: PROVED

This verdict is scoped to the supplied first-order carrying dependency and the related asymptotic/physical topology claims listed below. It is not a promotion of the six-point decomposition, actual second-order noncancellation, a nonlinear equal-data family, or the original inverse-obstacle conjecture.

## Theorem statement and hypotheses

For the exact first two positive roots a,b of j1 in the specified rational brackets, k=1, d=e_z, and complex base U0=j1(r)(theta_x+i theta_y), the complete boundary system has the actual bounded solution S=H^{-1}q. Its reconstructed X,Y satisfy every infinite row, yield real analytic real-valued radial velocities with valid polar traces, and give the same physical scattered-field derivative at both spheres. For beta=b²/a and xi=a/b,
Y_j=C(-i)^j beta^j/(2j-3)!! (1+O(1/j)),
C=xi/[2b²(1-xi²)]>0.
The physical far-field difference is o(|epsilon|) in each fixed C^m norm.

## Dependencies and evidence

The complete proof and supplied code were read in their written order. Detailed deduction records are in [SEQUENTIAL_AUDIT.md](SEQUENTIAL_AUDIT.md) and [statement_checks.json](statement_checks.json). The original Kirsch source is bound in [kirsch_access.json](kirsch_access.json) and [reference_checks.json](reference_checks.json); Theorem 2.1, its boundary formula and fixed-domain proof were independently checked. The root separately completed DLMF identity/recurrence checks.

The finite computation used only C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe and installed python-flint 0.7.1, with ctx.prec=768. The fresh run exited 0 with empty stderr. Both 64-by-64 inverses were enclosed by Acb and every one of the 128 inverse row sums passed the strict bound 1000. Every root, nonzero-denominator, exponential and rational-tail assertion passed. The fresh JSON equals the supplied JSON after parsing. No approximate probe or small floating residual is a premise.

## Exact source and prompt bindings

[replay_metadata.json](replay_metadata.json) records the command, interpreter, all byte hashes, prompt offsets and comparisons.

- Prompt SHA256: 2b03d67cf6985af9e7ba2685e3ca7abb679c588463202eee9a6144e05d47335c.
- The exact supplied Python block occupies prompt bytes [90434,95157), saved without modification as certify_complex_dipole.as-supplied-block.py; SHA256 12286057a442f0949742e4a825e3527f61bdc5c8ff7cb7485e34a9bae41fc99a.
- Executed extraction: certify_complex_dipole.py; SHA256 e367ad14ba2deb980c2b9ab9ba30584d6c69bcca470353423b322c50b790d9a1.
- These versions are identical after CRLF-to-LF and final-newline normalization; canonical source SHA256 43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00. No Python token or mathematical formula changed.
- The normalized first-order manuscript matches advertised SHA256 7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11.
- The normalized asymptotic note matches advertised SHA256 ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3.
- Fresh certificate SHA256: ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436.

## Analytic infinite bridge

With H_l*=8^(2l+1)/[(2l-1)!!(2l+1)!!], the checked all-index bounds are:

1. For j>=128, |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/(j+1)+25/(j-1)) <3/4, and exp(-25/127)>4/5. Consequently |e_j|>xi^(j-1)/5.
2. For l>=126, |delta_l|<=8 xi^(l+1)H_l*. Thus |delta_j/e_j|<15H_j* and |delta_(j-2)/e_j|<40H_(j-2)*.
3. A tail row of H-I is bounded by 15(1+j/2)H_j*+20(j-2)H_(j-2)* <=30jH_(j-2)*.
4. H_(l+1)*/H_l*=64/[(2l+1)(2l+3)], so jH_(j-2)* decreases at every integer j>=130.
5. Every tail row j>=130 is bounded by 30*130*H_128*<10^(-200). The omitted finite-to-tail entries at j=128,129 are bounded by 15(1+j/4)H_j*, also below this value; the tail-to-finite entries are already included in the tail row sums.
6. The block-plus-identity operator H0 has inverse norm <1000. Therefore ||H-H0||<10^(-200), ||H0^(-1)(H-H0)||<10^(-197)<1/2, and the Neumann series proves ||H^(-1)||<2000 on ell-infinity.
7. Forcing decay and |S_j-q_j|<=30jH_(j-2)*||S|| prove supergeometric convergence. The residual relation L_(j-2)-L_j=e_j(HS-q)_j and L_j->0 recovers both low rows.
8. Dividing the last tail bound by the explicit nonzero q_j asymptotic is supergeometrically small. Together with S_(j+2)/S_j=O(j^(-2)), this proves the stated asymptotic for the actual Y.

The certificate alone would not prove steps 1–8; the supplied analytic estimates and the independent reconstruction do.

## First unsupported line and limitations

No false statement or unsupported implication was found in this assigned carrying dependency. Critical errors: 0. Gaps: 0. First open arrow within this audit: none.

The original nonlinear problem remains outside the audited statement. No second-order nonrange conclusion or cancellation exclusion is inferred from coefficient asymptotics, radiation estimates, or this first-order result. No Lean formalization was performed. DLMF checking was delegated to the root and confirmed complete; it was not replaced by a previous verdict.

The installed interpreter lacked optional pypdfium2, but installed Poppler successfully rendered the primary theorem page and extracted pp. 82–88. This source-viewing limitation was resolved without installation and has no mathematical effect.

## Reproducibility

Use the replay command recorded in replay_metadata.json with a new --output destination to preserve all evidence. Inspect replay.stdout.log, replay.stderr.log, replay.exit_code.txt and complex_dipole_certificate.fresh.json. The supplied block and extraction are both retained. CHECKSUMS.sha256 binds all produced evidence. No package, runtime, branch, canonical state, Goal status or external publication was changed.

