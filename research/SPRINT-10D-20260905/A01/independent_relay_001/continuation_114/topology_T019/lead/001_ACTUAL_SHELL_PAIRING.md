# Actual shell pairing and its strict limits

AUTHOR_RESEARCH / direct derivation, 2026-10-05. Shared object EXACT_PLANE_PENCIL.md. This uses the actual attained anchor walls; no seed substitution. Let Omega=B\A, with material normals nu_A,nu_B, so the shell normal is -nu_A on A and nu_B on B. Let V0=V* solve (Delta+1)V0=0 on the whole real shell, zero on both walls, and P=P* solve the same equation with P|A=0,P|B=f. Denote their normals a0,b0 and aP,bP. All traces are physical, on the shell side, and smooth by the old actual analytic state. The complete outgoing construction chooses P; no shell inverse is being assumed.

Green's second identity for P and conjugate(V0), retaining both walls, gives

    integral_B f conjugate(b0) dS=0.                         (1)

There is no missing A term because both fields vanish on A. Using V0 instead of conjugate(V0) also gives integral_B f b0 dS=0. These are exact all-mode orthogonalities for the actual plane residual. They also hold for Msrc J with any complete actual incident J for which the constructed field is homogeneous on the shell. They do NOT make f zero: a boundary trace can be orthogonal to the complete Dirichlet eigenspace normals without vanishing, and these identities supply no signed norm bound for the shape operator.

For W=P_A[a0 H_A], with real H_A, Green gives

    integral_B W conjugate(b0) dS=integral_A H_A |a0|^2 dS. (2)

The sign follows from the negative A shell normal. At a full zero the whole physical derivative D=-E(a0 H_A)+b0 H_B+Msrc delta I therefore satisfies

    integral_B D conjugate(b0) dS
       =integral_B H_B |b0|^2 dS-integral_A H_A |a0|^2 dS. (3)

The source column has zero pairing by (1); it is not a freely selected compensating shell load. The imaginary part is zero for EVERY real shape speed. The unbarred pairing yields the complex quadratic analogue with a0^2,b0^2. At D=0 these are the familiar full cluster Hadamard constraints; no new eigenvalue or shape control is obtained. This is nearest to C104's full matching/spectral feedback identity and is not counted as a new estimate.

At an off-zero state, let F be the current pulled B trace and b its current material normal. Write dot for the COMPLETE pulled derivative, including tangential parameter transport; let theta_dS be the actual logarithmic derivative of pulled area. Differentiating the actual shell flux gives

    Im integral_B [conjugate(dot F)b+conjugate(F)dot b
                         +conjugate(F)b theta_dS]dS=0.     (4)

There is no right to erase the second and third terms when F=beta ell f is nonzero. The dot b term contains the actual forward field derivative, change of normal, evaluation and tangential transport; it is not determined by dot F alone. Thus (3) is a full-zero identity and cannot supply an off-zero real-adjoint annihilator for the completed Jell. Nor does the positive-looking |b0|^2 in (3) define a positive quadratic form on (H_A,H_B): it is linear in their signed real speeds and subtracts the A term. Replacing it by a coercive norm would be an actual error.

## Downstream test, not a new theorem

The actual fixed-plane residual is beta ell f, so its pairing (1) vanishes exactly even when its norm is large. A finite dual trial made ONLY from b0 and conjugate(b0) cannot bound that residual from below or show it lies in a boundedly reachable real-shape range. It sees only the necessary spectral tangent constraints (3). This rejects that particular proposed certificate design; it does not reject finite trials containing additional physical adjoints and both infinite returns. It does not prove Jell singular, compact, selfadjoint or invertible. The first still-unpaid arrow is a quantitative estimate for the complete signed real operator, including its off-zero transport and core, acting on the actual plane forcing.

Reproduction: Green's identity on the actual bounded smooth shell with the indicated normals, followed by the ordinary pulled surface product rule. No numerical computation, external theorem beyond this identity, old verdict or shell spectral inverse is used. Topology lawfulness and existence of the anchor are inherited only at their full old section scope.
