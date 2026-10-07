# C116 author B — immutable first source-specific countertest

Problem c018_topology/T021. RH_MODE=RETHLAS_ONLY. History-aware bounded AUTHOR, no descendants. Requested model gpt-6-astra / ultra; actual backend UNKNOWN. Same lead reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. This is author mathematics, not independent review or verification.

## Exact object and tested mechanism

Use the shared uncentered C105/C111 section, the unchanged t_b=tau_old/4, real lambda=(u,chi), zeta=u+i/10, and real controls c. The complete actual incidence is

    I=(1-t)q0+t p+c1 Q1+c2 Q2.

The tested mechanism is to divide the total field and incidence by 1-t, retain the same complete walls, and reuse the C105 seed-neighborhood iteration as t approaches 1. A second tested mechanism is repeated restarting of that iteration with ever smaller macro steps while implicitly resetting its analytic width. Neither mechanism imposes c=0 during continuation.

## Exact source norm obstruction to scalar normalization

C095 central.tex defines psi_l=(2l+1)!! j_l(r)P_l and ||sum a_l psi_l||_L=sum |a_l|L^l. Its plane expansion, proved in infinite_inverse.tex by Rodrigues/radial recursion, is

    p=sum_{l>=0} i^l/(2l-1)!! psi_l, with (-1)!!=1.

The exact q0 has support {0,3} and Q1,Q2 have support {1,2}. Hence for every real t,c,lambda, independently of how the actual geometry changes,

    [I-q0]_4=t/105,
    ||I-q0||_L >= |t| L^4/105.

More precisely the untouched complete tail contributes

    ||I-q0||_L >= |t| sum_{l>=4} L^l/(2l-1)!!.

No physical response has been truncated: this is a lower bound obtained from coefficient functionals of the full incident. It remains true with arbitrary complex controls, so relaxing physical reality cannot repair this particular source budget.

For 0<=t<1, set J=I/(1-t). Then

    J=q0+[t/(1-t)]p+sum [c_j/(1-t)]Q_j,
    ||J-q0||_L >= [t/(1-t)] L^4/105.

Therefore any fixed C105 source allowance rho>0 necessarily requires

    t < 105 rho/(L^4+105 rho).

This is a definite failure of the proposed scalar-normalized reuse of a fixed old source neighborhood. It is not failure of physical continuation or of the original CB/SC problem. Unnormalized I need not diverge. An inverse centered at a new physical field would require its own proof and is not supplied by this calculation.

The paired C105 complexification has p^+=exp(ix3), p^-=exp(-ix3) and conjugated fixed coefficients, with identical geometry and controls. Each slot has the same absolute degree-4 coefficient, so the sum of the two source distances used in its epsilon has lower bound 2|t|L^4/105, or 2t L^4/[105(1-t)] after division. This is not a real-slice-only source check.

## Fixed exact target for an all-tail-compatible physical forcing test

Before any machine algebra, the declared target is the identity for the unchanged seed radii a,b, Delta=b-a=2pi, T=ab:

    phi4(b) = -Delta(32 T^3+600 T^2+3150 T+4725)/T^5 <0,
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).

Derivation: the finite Hankel recurrence gives

    S4(r)=1+10i/r-45/r^2-105i/r^3+105/r^4,
    H4(r)=(-i)^5 exp(ir) S4(r)/r.

Since exp(i(b-a))=1,

    phi4(b)=-Im(S4(b)conj(S4(a)))/(ab).

Put A(r)=r^4-45r^2+105 and B(r)=10r^3-105r. Expansion of B(b)A(a)-A(b)B(a), followed by a^2+b^2=2T+Delta^2, yields

    phi4(b)=Delta[10T^3+135T^2+1575T+11025
                        -105(T+10)Delta^2]/T^5.

The degree-three resonance of the actual C095 seed is

    2T^2+15T+75-5Delta^2=0.

Substitution gives the declared identity, with strict sign because T,Delta>0. This uses exact old seed geometry, not a radius scan or decimal seed refinement.

The exact plane mismatch coefficient is

    f4=9[j4(b)-E4 j4(a)]=9 i phi4(b)/H4(a) !=0.

Here H4(a)!=0 by the real Wronskian. The identity j_l(b)-E_l j_l(a)=i phi_l(b)/H_l(a) follows by expanding its numerator; it fixes the sign explicitly. At the round seed M_seed q0=0, whereas M_seed p has this nonzero degree-4 coefficient. The two actual seed control responses have only degrees 1 and 2. Thus, for arbitrary real eta1,eta2,

    [M_seed(p-q0+eta1 Q1+eta2 Q2)]_4=f4 !=0.

This refutes cancellation of the actual full forcing by the two controls alone at the seed. It DOES NOT refute solvability with simultaneous shape motion: that shape motion is precisely what the old complete augmented inverse supplies.

## First open arrow and scope

The next calculation must pay actual c-dependent normals, the complete control-response matrix, current-modulus row normalization, full weighted flux, nonlinear transport, and cumulative width/margin costs for a genuine new interval. A frozen seed normal or an unweighted real C2 closeness statement cannot supply those estimates.

A0: the old iteration and old section are reused only in their exact scope. A1: no new actual-family drift/protection estimate established here. A2: no new family or zero-control state beyond whole old coverage. A3: no original-plane endpoint. D: the fixed scalar-normalized old-neighborhood mechanism fails its exact source budget; the controls-only cancellation fails at the actual round seed. No general physical impossibility is asserted. CB/SC remain unresolved.

## Sources actually used for these calculations

- data/c018_topology/T021/refs/USER_TASK.md and USER_AUTHORIZATION.md: complete.
- BOUNDARY_C116.json: complete, read at workspace root after a missing-path attempt under refs/.
- results/c018_topology/T021/ACTUAL_AUGMENTED_SEED_FAMILY.md: complete.
- inputs/c108/C095/manuscript/sections/central.tex: complete; definitions and local section scope.
- inputs/c108/C095/manuscript/sections/parameter_order.tex: complete; order of source/complex-domain/width choices.
- inputs/c108/C095/manuscript/appendices/infinite_inverse.tex: lines 1–147; exact seed, recurrence, full-plane formula, resonance.
- inputs/c108/C095/manuscript/appendices/analytic_foundations.tex: lines 586–1244; actual normals, real inverse, full nonlinear correction, complex-Q/width losses and selected iteration.
- inputs/c116/C115/topology_T020/review_packet002/originals/C105_PROOF.md: Parts III–V read without truncation; initial combined whole-file attempt was truncated and is not a complete-file read claim.
- inputs/c116/C115/topology_T020/review_packet002/DEFINITIONS.md: complete; old zero-control restrictions explicitly superseded by C116, only geometry/normal conventions reused.

No external theorem, public search, denied memory/search/verifier/Horizon call, numerical scattering, or independent acceptance is used. Reproduction consists of the displayed exact coefficient/recurrence algebra; subsequent exact script, if run, will retain its source and literal output beside this immutable draft.
