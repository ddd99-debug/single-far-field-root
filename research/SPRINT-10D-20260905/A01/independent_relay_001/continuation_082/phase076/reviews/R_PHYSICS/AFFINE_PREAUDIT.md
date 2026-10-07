# Independent physical audit of the lead's affine-velocity extension

Terminal verdict: CHECKPOINT.

This is a reconstruction of the exact claim sent by the lead at 04:52 UTC, before reading a complete lead author proof. It is not acceptance of an unprovided full proof. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; gpt-6-astra/ultra requested, backend identity UNVERIFIED.

## Selected claim and hypotheses

Assume a hypothetical distinct admissible pair D1,D2 has equal full far fields at the original fixed k,d and coefficient-one plane. Move BOTH actual obstacles along a C1 real family with the same initial affine velocity X(x)=Mx+b, where M and b are real and the initial map is the identity. Keep k,d, and incident coefficient fixed during this shape variation.

Let w_j be the Eulerian derivative of U_j at fixed spatial points, interpreted up to the original wall by the usual material pullback. Assume its full far-field derivatives agree. Put S=(M+M^T)/2. The claimed necessary condition is

    integral_Omega grad f_a . S grad f_b = 0,
    f_1=Re U2, f_2=Im U2, a,b in {1,2},

on the fixed rough comparison defect Omega=G2 minus closure(E_infinity). In particular a nonzero positive-semidefinite or negative-semidefinite S is impossible.

## Independent derivation

For fixed incident wave, differentiating the actual direct problem yields

    L w_j=0 in G_j,
    w_j=-(X.nu_j) partial_nu_j U_j on the WHOLE old wall,
    w_j outgoing,

with L=Delta+k^2. These facts concern the Eulerian derivative. The material field

    v_j=w_j+X.grad U_j

has zero trace on the whole own wall because tangential derivatives of U_j vanish there. It is generally not outgoing. Direct commutation gives

    L v_j=2 sum_{a,i} M_ia partial_a partial_i U_j
         =2 S:Hess U_j.

Equal original far fields give U1=U2 and all their spatial derivatives on E_infinity. Equal shape-derivative far fields give w1=w2 there by ordinary homogeneous outgoing Rellich and continuation. The SAME X therefore gives v1=v2 on E_infinity.

Consequently v2 and U2 both vanish on every boundary piece of Omega, by exactly the own-wall/other-wall argument in A3. Smoothness up to the old walls gives Lipschitz zero extensions; the rough distance cutoff gives v2,U2 in H01(Omega). This makes no statement that v2 vanishes on extra internal zero boundaries of a selected V.

Set f1=Re U2 and f2=Im U2; both are real weak Dirichlet eigenfunctions. Write v_a for the corresponding real or imaginary part of v2. Testing the equation L v_a=2S:Hess f_a against f_b gives

    B(v_a,f_b)
       = -2 integral_Omega f_b (S:Hess f_a)
       =  2 integral_Omega grad f_b . S grad f_a.

The integration by parts is valid by H01 density for f_b; Hess f_a is bounded on this bounded region. But B(v_a,f_b)=B(f_b,v_a)=0 by the eigenfunction equation. This proves all three real symmetric Gram constraints. Testing only against complex U2 would prove only the sum of the diagonal constraints, so the separate real-phase tests must be stated.

For nonzero S positive semidefinite, take any nonzero f_a, or any nonzero real combination of the two phases. Then

    integral grad f_a . S grad f_a=0

forces a nonzero constant directional derivative to vanish. Extend f_a by zero to R3; membership in H01 ensures an H1 zero extension with no first-order boundary source. Its derivative in that constant direction is zero throughout R3, while its support is bounded. Fubini along parallel lines, or the Fourier transform, gives f_a=0, contradiction. The negative-semidefinite case follows by replacing S by -S. Arbitrary rough topology causes no exception.

## Physical foundation required in a complete author proof

A real affine family x -> x+tX(x), or its exact affine flow, is an invertible smooth diffeomorphism for small t; actual obstacle admissibility and distinctness are preserved. Analytic dependence is obtainable by pulling combined layer potentials back to the original physical surfaces. Kernel differentiation gives the Eulerian outgoing derivative, and differentiating U_j(t,F_t y)=0 gives its complete boundary trace.

If invoking a shape-derivative theorem formulated only for compactly supported velocities, choose a compactly supported extension agreeing with X near both complete old walls. It produces the same first boundary variation and hence the same Eulerian w by exterior uniqueness. Retain the ORIGINAL global affine X in v=w+X.grad U on Omega; cutting it off inside Omega would introduce extra commutator terms and lose the stated formula.

No anisotropic coordinate transform of the incident plane is being used. The fields for the moved physical obstacles are solved anew with fixed p_d. Pulling the old field through a general affine transformation would not preserve the isotropic Helmholtz equation or the incident direction and is not a substitute.

## Exact hostile checks and limits

- Common translations have S=0 and preserve equality exactly: their far fields acquire the same factor exp(ik tb.(d-omega)). The conclusion correctly allows them.
- Common rotations about the incident axis have S=0 and preserve equality by the exact rotational covariance. The conclusion correctly allows this symmetry.
- Common dilation X=x gives v=k partial_k U by exact scaling, and Lv=-2k^2U. It agrees with A3 and yields the same contradiction under derivative matching.
- Positive trace of M alone is insufficient. The argument requires semidefiniteness of S; an indefinite S can pair to zero with a positive energy matrix.
- The three Gram equations are necessary, not sufficient for equality of the complete far-field derivative. An algebraic strain satisfying them is not a physical construction.
- The result uses actual two-wall shape derivatives and the rough comparison domain. It does not assume finite-dimensional affine-germ closure, nor derive such closure from a cavity spectrum.
- First-order separation along this cone of common wall motions does not exclude an isolated original equal-data pair.

## Audit conclusion and first open arrow

The algebraic, geometric, and physical implication checks under the explicitly stated shape-differentiability foundation. A complete bound author proof remains to be reviewed. No actual pair is constructed or excluded merely because its common affine derivative cannot vanish.

The first open arrow toward the original target remains:
nonvanishing derivative under selected common real wall motions => absence of the original coincidence.
No such implication has been established.

