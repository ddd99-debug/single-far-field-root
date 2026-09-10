# Exact continuation packet

Verdict: CHECKPOINT. Original alternatives A and B remain unresolved.
RH_MODE=RETHLAS_ONLY. Allowed history: this input and matching references;
preserve original-target-first reading for any replacement worker. Model
policy remains gpt-6-astra/ultra; no new helpers or runtimes are required.

Read the full original input `data/relay001/continuation_016_quadratic_continue.md`
before this continuation's proofs. The original hypotheses and coefficient-one
plane endpoint are unchanged. The matching references are historical author
material undergoing separate audit. This lane reconstructs its needed
dependencies in PROOF.md and does not claim an accepted audit.

Use the derivative convention eps^n/n!. Keep the selected first derivative
W=F-U0, with F=u+v exp(2i phi) in the forced 0,2 sector; no extra homogeneous
first-order sectors are added. Use r1=-a² A_a g_(a,1), s1=0 for the scalar
second-order normalization. Fix the exact entire field

    J=i sum_{l>=2}s_l j_l(r)rho P_l'(t)exp(i phi),

with s_l defined by PROOF (RS) from the actual infinite quadratic source.
M13's outgoing solution is uniquely fixed by its factorial/rapid inner trace.
Define K by GEOMETRY (K). Define the unique even cubic field E by (EVEN3)
using the M02 and M24 inverses; take T=3Z+E and M by (M3).

The active incidence is now the explicitly changed polynomial path

    I3(eps)=(1-eps)U0+eps p+eps²J/2+eps³J/2-eps⁴J.

It retains the original endpoint I3(1)=p. This is not the original affine
path or the first J-repaired path I2. Preserve the theorem that I2's cubic
scalar equation is equivalent to the old QTAIL; do not erase it when
working on I3.

The one first open arrow is actual QTAIL4 on this fixed I3 and selected jet.
Build Q4 and f4 exactly as in FOURTH_ORDER (Q4),(F4). All noncentral paired
blocks M02,M13,M24,M35 are already solved for factorial sources, and the
degree-one scalar compatibility has an independent moving-shell flux proof.
For l>=2 the unresolved scalar coefficient is

    v_l=[y_l(a) f4_(b,l)-y_l(b) f4_(a,l)]/D_l,
    D_l=y_l(a)j_l(b)-y_l(b)j_l(a).

Determine whether (h_l(a)v_l) is rapid. Any negative conclusion must control
an unbounded sequence and rule out cancellations in the actual source;
arbitrary large finite coefficients or factorial upper bounds do not suffice.
Any further incident correction must be written explicitly, change the
appropriate path derivative honestly, and still vanish at eps=1. It cannot
be described as solving the unchanged I3 equation or the original endpoint.

The fourth trace-jet criterion supplies smooth exterior fields only. Mere
rapidity does not automatically extend an outgoing field to r<a, whereas
the constructed first through third fields have factorial traces and do
extend. Retain that distinction before asserting an approximate family
one order higher or attempting nonlinear integration.

Reproduce from the isolated generation working directory using the installed
interpreter only:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/certify_blocks.py 02
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/certify_blocks.py 13
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/certify_blocks.py 24
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/certify_blocks.py 35
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_quadratic_continue/quadratic_diagnostics.py 40,60
```

The first four are exact integer interval executions with analytic tail
proofs in PROOF.md. The last is a 220-digit rounded diagnostic, not a
certificate of the nonlinear source tail. Preserve current logs before
different-parameter reruns. The scripts write only this lane's logs.
CHECKSUMS.sha256 refers to the saved snapshot; verify it before rerunning.

No complete proof of the original problem has been assembled, so do not
submit this checkpoint to a full-proof-only verifier. The controller owns
separate native verification of the scoped claims. No verifier was called
by this lane, and no real verification JSON exists to report.
