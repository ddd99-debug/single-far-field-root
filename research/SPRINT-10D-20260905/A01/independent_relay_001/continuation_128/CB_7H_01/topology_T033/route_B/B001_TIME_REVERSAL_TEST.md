# B001 — complete source time reversal and first failed substitution

AUTHOR_RESEARCH; exact derivation under J033/v001, not an independent acceptance or terminal proof.

## Objects and hypotheses

Assume a hypothetical distinct lawful same-data CB pair. Set L=Delta+k^2, p=exp(ik d.x), Gamma_j=boundary(D_j), q_j=partial_nu_j U_j with normal from material into its OWN fluid. Define the mathematical zero extension W_j=U_j on G_j and0 in D_j. As in the fully read T030 proof, LW_j=q_j delta_Gamma_j. Write Phi_+(x)=exp(ik|x|)/(4pi|x|), Phi_-=conjugate(Phi_+), and S_j^+/- for the corresponding mathematical single layers on the WHOLE Gamma_j. L Phi_+=L Phi_-=-delta.

The full-source representation is W_j=p-S_j^+q_j. Its proof is subtraction: both sides have the same distributional source, and their difference is globally homogeneous outgoing, hence zero by the all-mode argument. S_j^+q_j=p inside D_j is a mathematical layer identity, not a physical U_j evaluated in solid. The full far field is

 F(theta)=-integral_Gamma_j exp(-ik theta.y)q_j(y)dS_y.

All angular modes are retained. No boundary-layer inverse or nonresonance is used.

## Exact original-p return

For a sphere density g define H_g(x)=integral_S2 exp(ik theta.x)g(theta)dtheta and JF(theta)=conjugate(F(-theta)). The full kernel identity is

 Phi_+(x-y)-Phi_-(x-y)=(ik/(8pi^2))integral_S2 exp(ik theta.(x-y))dtheta.

Consequently BOTH actual source densities satisfy

 (S_j^+-S_j^-)conjugate(q_j)=-(ik/(8pi^2))H_JF.

The same entire incident field

 a(x)=conjugate(p(x))-(ik/(8pi^2))H_JF(x)                  (B1)

therefore obeys, globally as a mathematical extension,

 conjugate(W_j)=a-S_j^+conjugate(q_j).                    (B2)

On the actual OWN G_j, (B2) is an auxiliary physical scattering problem with incident a, whole Dirichlet zero wall and outgoing scattered field -S_j^+conjugate(q_j). Its normal is conjugate(q_j) and its complete far field is JF. This auxiliary illumination is FORCED by the original actual response; it is not a free physical incidence allowed in the CB endpoint.

## Hidden cells and contacts

Let E be the unbounded common-fluid component and H any bounded component. V=W1-W2 is compact and V=0 in E. The auxiliary difference is exactly conjugate(V). In H it is conjugate(U1-U2), so it does NOT identify hidden Cauchy data. On opposite-oriented common patches the two mathematical source terms retain their actual material normals; conjugation does not change the normal convention. On same-side patches it conjugates the relative normal q1-q2. No patch or hidden source is dropped.

## First attempted implication and its failure

Candidate arrow: iterate the forced auxiliary illumination to generate indefinitely many independent common illuminations, then use them to exclude a hidden defect or shell resonance.

Direct substitution fails. For general entire incident b with outgoing response far field F_b, the same operation is T(b)=conjugate(b)-(ik/(8pi^2))H_JF_b. Here F_a=JF, J(JF)=F, and conjugate(H_JF)=H_F. Hence

 T(a)=p+(ik/(8pi^2))H_F-(ik/(8pi^2))H_F=p.             (B3)

The process is an exact involution. On the complex span of p,a it maps alpha p+beta a to conjugate(alpha)a+conjugate(beta)p. It supplies at most this two-dimensional span; no unbounded illumination family follows. This is an actual-source calculation, not a free-density counterexample.

Original-p closure therefore gives a genuine shared auxiliary incident wave but the naive proliferation argument closes after two steps. A further geometry-specific relation would be required to make it a new restriction. No such relation is claimed here.

## Dependencies, scope and reproduction

Carrying input: physical J033; the complete source and global outgoing uniqueness proofs in T030/candidate002/PROOF.md section1 and7. Kernel identity follows by rotating x-y to the polar axis and integrating exp(ikr cos t), including its removable value at r=0. All other displayed steps are substitution. C033/C084 are not needed for equations(B1)-(B3). No numerical computation or literature black box was used. Hash bindings are in READ_BINDING_001.json.

First unproved arrow: show that connected WHOLE material walls impose an additional constraint on this forced two-illumination system that cannot be satisfied by the same actual q1,q2 and all hidden-cell Cauchy traces.
