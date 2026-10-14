# A02 computation ledger

Only named exact algebra checks were run, through `pharos compute` in
the DEFAULT tier. No numerical probe, physical geometry search, roots,
radius, donor, helper or heavy tier was used. The two scripts answer
finite identities already derived by hand. They are evidence, not proof.

## Riccati coefficients: initial input and repair

Command: `pharos compute computation/stage11r2a_a02_riccati_check.py`.
First execution exit 0, elapsed 0.607 seconds. This initially checked
the polynomial simplification with Vg=kappa²/4-K/2. It printed:

    b0 = (-4*C*S + S**2 + 4*k2 + kap**2)/8
    difference = 0
    b1 = B*(2*C - 3*S)/2
    difference = 0
    b2 = -(-40*B**2 + 6*C**2 - 24*C*S + 13*S**2 + 4*k2 + kap**2)/16
    difference = 0
    E = -(-44*B**2 + 8*C**2 - 20*C*S + 13*S**2 + 4*k2 + 13*kap**2)/16
    ALL THREE FINITE SYMBOL IDENTITIES PASS

An independent hand audit of the original graph metric then found that
its covariant ss coefficient is kappa²-K, not kappa²+K. Hence
(log mu)_tt=-kappa²-K+C² and Vg=kappa²/4+K/2. The first computation
had checked arithmetic after a shared mistaken input; it did not verify
the geometric premise. Its manuscript is preserved as
WHOLE_HERMITIAN_TEST_v1.md (SUPERSEDED). The initial mathematical script
body is preserved in computation/stage11r2a_a02_riccati_check_v1.py with
an added explicit supersession header; it is not claimed to be a byte
copy of the initial header. No rerun of that superseded version occurred.

The correction justified one rerun of the current script. Exit 0,
elapsed 0.452 seconds. The corrected stdout was:

    b0 = (-4*B**2 + S**2 + 4*k2 + kap**2)/8
    difference = 0
    b1 = B*(2*C - 3*S)/2
    difference = 0
    b2 = -(-44*B**2 + 6*C**2 - 20*C*S + 13*S**2 + 4*k2 + kap**2)/16
    difference = 0
    E = -(-48*B**2 + 8*C**2 - 16*C*S + 13*S**2 + 4*k2 + 13*kap**2)/16
    Metric check: E_cov=1-2*kap*t+(kap**2-K)*t**2; F_cov=B*C*t**2/2; G_cov=1+C**2*t**2
    log(mu)_tt=-kap**2-K+C**2; Vg=kap**2/4+K/2
    ALL THREE FINITE SYMBOL IDENTITIES PASS

WHOLE_HERMITIAN_TEST.md (4.1)--(4.5) contains the corrected written
derivation, including the metric sign. Its current E_i coefficients,
not the superseded v1 coefficients, enter all final formulas.

## Traced residue contraction

Command: `pharos compute computation/stage11r2a_a02_trace_check.py`.
Exit 0, elapsed 0.296 seconds. Exact question: does contracting the
explicit matrix residue give the printed P1-P2 and Q1-P1'-Q2+P2'?

    P1-P2 = (-2*a**2*m*n - 2*a**2*m - 2*a**2*n + 14*a**2 - 2*a*m*y - 2*a*n*y - 12*a*y + 2*e**2*m*n + 2*e**2*m + 2*e**2*n - 14*e**2 - 2*e*m*x - 2*e*n*x - 12*e*x + 3*x**2 - 3*y**2)/4
    Q difference = -(m - n)*(16*a*e*tau + a*tau*x + ap*y - e*tau*y + ep*x)/2
    BOTH TRACE IDENTITIES PASS

The complete written contraction, including all frame derivatives,
appears in TRACE_TRANSLATION_TEST.md (T5)--(T8). No claim about an
infinite asymptotic remainder was tested by either script.

The stdout above is transcribed from the actual tool results. There
was no separate automatic stdout file, and no further computation was
run merely to manufacture a receipt. All three script bodies and their
hashes are included in the output index.
