# Exact test of the self-energy-to-finite-span shortcut

Status: AUDIT_FINDING_ONLY. This is a controller-derived auxiliary calculation,
not a fresh native verifier result and not a physical obstacle counterexample.

## Proposed shortcut being tested

Uniform localization in a ball, the common coefficient-one incident plane,
equal outgoing far fields and a fixed individual Dirichlet energy identity
do not by themselves force finite-dimensional extension span. In particular,
a finite negative index of q and q(v_j,v_j)=0 for every j do not imply
q<=0 on the joint span. This differs from the correctly proved M2 joint
zero-trace argument, which removes ALL cross-interface pairings.

## Exact construction

Fix the original k>0,d. Set R=2π/k and let B=B_R. For j>=1 define

    e_j(x) = (2πR)^(-1/2) sin(jπ|x|/R)/|x|,

with its smooth radial value at 0. These radial Dirichlet eigenfunctions have
L2(B) norm one, are pairwise orthogonal, and eigenvalues
λ_j=j²π²/R²=j²k²/4. Their zero extensions are continuous H1 functions
compactly supported in closure(B), but have derivative jumps on ∂B.

Let α=k²−λ_1=3k²/4, and for j>=3 put

    c_j=sqrt(3/(j²−4)),
    v_j=e_1+c_j e_j,

extending by zero outside B. Use

    q(f,g)=∫_B (∇f·conj(∇g)−k² f conj(g)).

Then q(e_i,e_j)=(λ_i−k²)δ_ij, so

    q(v_j,v_j)=0,
    q(v_i,v_j)=−α  for i≠j,
    q(v_i−v_j,v_i−v_j)=2α>0.

For any m distinct indices the Gram matrix is α(I_m−J_m). It has m−1
positive eigenvalues α and one negative eigenvalue −α(m−1), despite each
diagonal being zero. The vectors v_j are linearly independent: comparing
their distinct e_j coefficients in any finite relation proves this directly.
Thus their span is infinite dimensional, while the ambient q has only
finitely many negative directions (the bounded-ball Dirichlet spectrum).

Let Z_j=p+v_j with p=exp(ikx·d). The compactly supported term v_j is
identically zero outside B, so it satisfies the outgoing condition there
and has zero far field. All Z_j therefore have the same coefficient-one
incident plane and the same full exterior field near infinity. Since p
solves Helmholtz and v_j has zero boundary trace,

    q(p,v_j)=q(v_j,p)=0,   q(p,p)=0,

hence q(Z_j,Z_j)=0 for every j as well.

## Exact failed physical condition

Inside B,

    (Δ+k²)v_j = α e_1 + c_j(k²−λ_j)e_j,

which is not identically zero by L2 orthogonality. There is additionally a
boundary source from zero extension. These Z_j are not the physical
zero-extended sound-soft total fields of admissible obstacles; no
homogeneous whole-boundary trace or full exterior PDE is asserted for them.

The example isolates why individual energy conservation plus outgoing data
cannot replace the missing PHYSICAL cross-interface sign. It does not
disprove that sign for genuine equal-data obstacles, does not establish an
infinite physical fiber, and does not justify stopping the original search.
The calculation is exact and reproducible from the displayed normalized
eigenfunctions; no numerical computation or software-dependent result enters.

