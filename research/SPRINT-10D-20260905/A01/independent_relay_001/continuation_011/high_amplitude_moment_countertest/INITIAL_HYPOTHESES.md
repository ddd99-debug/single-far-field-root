# Initial stress/virial hypothesis record

Saved before reading older stress/optical/bridge proofs in this bounded task.

The original setup is fixed real k>0 and unit d, coefficient-one p=exp(ik d·x), bounded C-infinity one-sided sound-soft obstacles D_i, connected individual exteriors G_i, whole zero Dirichlet data, outgoing scattered parts, and equal full complex far fields. No convexity, star-shapedness, nesting, common-exterior connectivity, or replacement illumination is added to the original target.

For the physical total field U_i define on G_i

    T_i=Re(grad U_i tensor grad conjugate(U_i))
         -(1/2)(|grad U_i|^2-k^2|U_i|^2)I,

and extend the tensor by zero into D_i. The proposed distribution formula is

    div T_i=(1/2)|partial_nu_i U_i|^2 nu_i delta_boundary(D_i).

This sign and every convention remain to be checked. Equal far fields give equality of the total fields outside a containing ball, so T_1-T_2 should be compactly supported even though the individual tensors contain the nondecaying incident contribution.

Planned exact tests:

1. Derive the force, torque, and complete first-moment matrix identities from the compact tensor difference without subtracting divergent individual integrals.
2. Derive the necessary accompanying zero-extension energy identity, including its sign, to evaluate the trace of the first moment.
3. In a hypothetical nested physical pair, determine whether nonnegative mass difference actually conflicts with boundary pressure, or whether the pressure weights/geometry prevent a sign contradiction.
4. If a proposed sign step fails, give an exact Helmholtz Dirichlet countertest with its illumination/radiation limitations stated. Do not call an auxiliary eigenfunction an original physical pair.

New writes are confined to .runtime/c011_stress_attack/. No native verifier, Git/publication, B, extra worker, installation, or fee operation is authorized or performed here.
