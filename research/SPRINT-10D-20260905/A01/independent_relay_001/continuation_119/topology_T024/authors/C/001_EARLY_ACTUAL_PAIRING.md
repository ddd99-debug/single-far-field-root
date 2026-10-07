# C119 author C — first actual calculation

AUTHOR_RESEARCH; local append-only draft001. RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra, effort ultra, fork_context=false, no descendants; actual backend UNKNOWN. Scope is the SAME actual S_b,t_b,c_b,V,Dcal,F of the shared file. No memory/search/fresh retry, Goal or repository operation. This is not an independent audit or accepted theorem.

## Statement and hypotheses

Let Omega=B\overline A be the actual connected fluid shell, with material-outward normals nu_A,nu_B. U solves (Delta+1)U=0 in Omega, U|A=U|B=0. Put a=partial_nuA U,b=partial_nuB U, t=t_b>0. Let Z_i=(rho_i/t)omega=H_i nu_i+Tbar_i be the actual normalized endpoint radial displacement, NOT an arbitrary seed direction or an asserted matched tangent. On a sufficiently short legal radial test segment use these velocities and the complete fixed-coordinate source derivative V=p-q0+d_b.Q. Let W=U'_0 be its Euler field derivative. Every derivative below is evaluated in the actual fluid or at a fluid-side boundary trace.

Write Rhat_i=Z_i.grad Dcal+J_i/t^2 and F=-Rhat_B+E Rhat_A, already including the -W cancellation of earlier decompositions (the Euler field W here is not that earlier geometric profile). To avoid collision below call the Euler field W_e.

Then the actual identities are

    W_e=Dcal-t P_A[Rhat_A],
    R'_0=-t F,
    t integral_B conj(b) F dS
       = integral_A |a|^2 H_A dS - integral_B |b|^2 H_B dS.   (C1)

In particular the pairing in (C1) is real. No positivity or full-norm bound is asserted.

## Proof from actual fields

Put u_i=U0|i. The endpoint Taylor identity is u_i=t a_i H_i-t^2 Rhat_i, with the complete tangential component of Z_i and the explicit U0 Hessian retained. The actual Euler derivative is W_e=U_A[V]-P_A[a H_A]; Dcal=U_A[V]-P_A[u_A/t]. Subtract to obtain the first identity. On B, Dcal=-u_B/t, so W_e|B=-b H_B-tF. On A, W_e|A=-a H_A. The material residual derivative includes Tbar_B.grad_B U=0 only AT this zero anchor, giving R'_0=-tF.

Green's second identity between conj(U) and W_e in Omega gives

    integral_B conj(b) W_e dS - integral_A conj(a) W_e dS=0,

because U vanishes on both complete walls, both fields solve the same real Helmholtz equation, and the shell-outward inner normal is -nu_A. Substitution proves (C1). The true dS factors are essential. The full plane and both actual d_b.Q terms occur in W_e and Dcal; their absence from the final scalar is a consequence of this Green pairing, not deletion from F.

An equivalent useful check is

    integral_B conj(b) E phi dS=integral_A conj(a) phi dS,
    integral_B conj(b) M f dS=0

for smooth phi and any genuine entire Helmholtz source f. The first follows using P_A phi on the real shell; the second follows using f and that first relation. Thus both actual Gamma columns have zero value under this particular scalar functional. It is not the two-control extractor or a substitute for its high returns.

## Scope and first open implication

The formulas are direct author derivations from the fixed actual object, C117 A009's endpoint identity and shell Green identity. They preserve all angular degrees. A matched family is unnecessary. Real source/control tests are not promoted to arbitrary physical residuals. The identity is a standard Green/Hadamard interface, not claimed novel.

First unproved implication: this single signed projection, or a further actual-field energy pairing derived from it, controls the correlated all-tail F and BOTH strong real normal responses strongly enough to pay a new legal step. That implication has not been proved. No actual-F counterexample is supplied. No global obstruction follows.

## Reproduction

Subtract the two actual outgoing representations; use u_i=t a_i H_i-t^2 Rhat_i; then integrate Green's identity with shell normal -nu_A at the inner boundary. No numerical scattering or source truncation is needed. This record is an early calculation, not terminal stage output.
