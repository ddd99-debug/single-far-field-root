# Actual-source core test: what flux and reciprocity do and do not cancel

AUTHOR_RESEARCH. Main finding of this bounded B lane: physical shell reciprocity does not remove the two actual source-compatibility coordinates. The explicit test below uses a genuine known state, the full infinite inverse, and the complete shell eigenspace; it is not a test of an arbitrary right-hand side or an unimplemented adjoint.

## 1. Exact state, source, and dependencies

Work in the normalized y coordinates of the task, keeping the inverse similarity x=Oy/k. Take t=0,z=c1=c2=0,u=2/25,chi=0. The actual two materials are A=B_a and B=B_b with the exact C095 radii, and

    U0=phi0+zeta phi3 P3, zeta=2/25+i/10,
    q0=-i H0(a)j0-i zeta H3(a)j3P3,
    w0=i j0(a)H0+i zeta j3(a)H3P3.

Both entire walls are zero, and w0 is the actual outgoing remainder on the entire fluid exterior. There is no assumed positive-t sphere. The source derivative being tested is EXACTLY the task's affine derivative f_t=p-q0. Its true response is V_t=f_t+P_A[-f_t|A], with outer trace M f_t=M p. All plane harmonics are retained.

Carrying historical inputs for the explicit calculation are C095 an:seed, an:controls (including its all-degree resonance proof), an:linfty-inverse/an:hilbert-inverse, an:C-definition, and the directed finite source/payload read in this role. The finite certificate is used only with its analytic infinite-tail error bound. Its original Decimal/Fraction source and exact payload are read, hash-bound, and NOT replayed here. This explicit seed test does not depend on extending the disputed or untested deformed normalization beyond its local domain.

## 2. Every shell reciprocal source moment is zero

Let E_shell be the COMPLETE complex Dirichlet eigenspace of Delta+1 on Omega=B_b\closure(B_a). For every phi in E_shell and every actual regular incident derivative f, W_f=f+P_A[-f|A] solves Helmholtz on Omega and is zero on the whole inner wall. Green's second identity gives

    integral_boundaryB conjugate(partial_nuB phi) M f dS=0.    (R1)

The shell normal is -nu_A at the inner wall, but that term vanishes because both values there are zero. This is a complex identity, not merely a real flux. It applies to the whole source f_t=p-q0, to partial_z g, both lambda derivatives, and the two true Q controls. No field is evaluated inside A, no eigenvalue is assumed simple, and U itself is not called outgoing.

For phi equal to U or its conjugate, the identities are not new independent source knobs. In terms of the phase-normalized a,b at any full zero they include

    integral_B conjugate(b) M(e^{-i chi} f)dS=0,
    integral_B b M(e^{-i chi} f)dS=0.                         (R2)

They hold for every genuine f before one asks whether real wall velocities can realize its response.

## 3. The complete nonradiating real adjoint at the ACTUAL seed

Here the full shell spectrum at frequency one has only radial degrees 0 and 3. For l=1,2,4,5,6 the original directed radial source gives nonzero phi_l(b); for all l>=7 the exact radial energy identity has l(l+1)>b^2 and excludes a two-Dirichlet mode. The radial solution for each permitted l is one-dimensional. Thus EVERY complex shell eigenfunction is

    phi=c0 phi0+phi3 Z(theta),

where Z is an arbitrary complex spherical harmonic of degree3, including all seven azimuthal orders. This is the COMPLETE eigenspace, not an axisymmetric truncation.

A nonradiating real adjoint density is the outer normal derivative of such a phi, subject to BOTH pointwise real conditions

    Re(conjugate(a) partial_nuA phi)=0,
    Re(conjugate(b) partial_nuB phi)=0.                       (R3)

For completeness, these are realized physical adjoints: the incoming Dirichlet single-layer field of the outer density has zero inner value and jump -psi across B. If its incoming far field is zero, exterior uniqueness makes it zero outside B, so its shell restriction is phi and psi=partial_nuB phi. Conversely extending phi by zero across B gives the same distributional source -psi delta_B, and incoming uniqueness identifies the representation. Differentiation at A gives the actual transfer adjoint. Substitution into the real dual of -E(a h)+b k yields exactly (R3). This is the complete C099 Green argument, with no selected artificial dual sequence.

Remove the source phase (chi=0 here, but the calculation works for all chi), and write c0=x+i y and Z=P+i Q with P,Q REAL degree3 spherical harmonics. Put s=P3(theta3). Since phi0'(a)=phi3'(a)=gamma, the INNER condition in (R3), after a nonzero real factor is removed, is

    0=Re[(1+conjugate(zeta)s)(x+i y+P+i Q)]
     =x+P+(u x+v y)s+s(uP+vQ).                              (R4)

Degree3 harmonics and s are odd under theta -> -theta. The odd and even parts of (R4) therefore give

    P=-(u x+v y)s,
    x+s(uP+vQ)=0.

At any point with s=0 the second equation gives x=0. Hence P=-v y s, and the remaining identity gives s v(Q-u y s)=0. Since v=1/10 is nonzero, Q=u y s on the open set s!=0, and continuity gives it everywhere. Therefore

    c0=i y, Z=i y zeta P3, phi=i y U0.                      (R5)

This automatically satisfies the OUTER condition too. Conversely every i y U0 satisfies both. Restoring chi proves, on every actual seed in the full cylinder, that the nonradiating real adjoint space is EXACTLY the one-real-dimensional span of i partial_nuB U0. The calculation retains every m and every shell mode. In particular neither the other independent real shell field nor an l3 mode automatically yields another real adjoint: it must satisfy the actual normal-phase products, and (R4) excludes it.

Its scalar compatibility is precisely the physical weighted constant-row flux proved in FLUX_AND_CENTER_RECONSTRUCTION.md. It supplies no new dangerous-mode source condition at this state.

## 4. A true affine source with zero reciprocal moments and NONZERO full core

The C095 actual scalar operator is

    A=alpha e_i+v(alpha e_r M3-beta M3 e_r)
       +u(alpha e_i M3+beta M3 e_i)+(u^2+v^2)beta M3 e_i M3,

where e_r,e_i are the real and imaginary outgoing propagation diagonals and M3 is multiplication by P3. Its source is r=gamma^{-1}Im(conjugate(B) M f_t), B=alpha+beta zeta P3. Solve ALL normalized rows n+3, n>=0, for the unique bounded/analytic h. Then the surviving physical rows are

    C(f_t)=(A h-r)_{1,2}=C(2/25)(1,0)^T.                   (R6)

The exact historical interval payload encloses this column in

    C(f_t)_1 in (240,241),
    C(f_t)_2 in (-873,-871).                               (R7)

These are deliberately widened rational intervals of the payload; the column uses the complete infinite solve with global solution error below 3e-63, not the degree200 rational candidate as if it were exact. The complete tail proof covers every uncomputed row and every backward contribution. The exact determinant is also positive at u=.08, but only this column is needed here.

Thus (R1) and (R2) are all zero for the TRUE affine incident derivative at an ACTUAL exact state, while BOTH dangerous core coordinates are nonzero. This refutes the attempted inference 'physical reciprocity of the source cancels the remaining low compatibility.' It does not refute the physical conjecture: the seed source is auxiliary and its known compatible interior parameters have different affine columns. The test uses no guessed adjoint and no worst-direction singular value.

## 5. Why the other Green identities are velocity constraints, not new source annihilators

For a full real tangent equation E(a h)-M(e^{-i chi}f)=b k, Green identity yields

    integral_B |b|^2 k dS=integral_A |a|^2 h dS,
    integral_B b^2 k dS=integral_A a^2 h dS.                (R8)

The first equality is real; the second has two real components. For arbitrary shell eigenfunctions the corresponding complete identities retain their own inner and outer normal traces. Equation (R8) constrains the TWO actual wall velocities; it cannot be made into an extra zero scalar by deleting k, freezing its source-dependent reconstruction, or replacing a,b by seed values. On substituting k=-R[M(e^{-i chi}f)-E(a h)]/b_R, these are consequences of the complete projected wall equation plus the physical source moments. Test (R7) proves that those source moments alone do not imply solvability.

If a shell-derived density satisfies both real adjoint conditions then it is covered by (R3)-(R5) at the seed, and its source pairing vanishes identically. If it does not satisfy them, the remaining velocity term is nonzero in general and must stay in the equation. Labeling it a 'new compatibility' while discarding that term changes the problem.

## 6. Extension of the TEST to ACTUAL positive-t augmented local states

This paragraph is conditional only on the exact original C095 SECTION, including its complete deformed inverse hypotheses; it supplies no new state beyond that theorem. Keep lambda=(.08,0) fixed and take the ACTUAL selected SECTION for the input epsilon q0+t p. Its added physical controls are d_sec(t)=t C(.08)(1,0)^T+O(t^2). In the task coordinates c=d_sec/epsilon, since its family is epsilon(q0+c Q)+tp. Recenter the ACTUAL pair and entire field as in SOURCE_SPECIFIC_LOCAL_ESTIMATE.md. This gives a set of true positive-t, generally nonspherical, full-zero states with z=O(t), c=O(t), and those actual controls. They are not zero-control states.

At these states, let C_s be the complete high-row solved compatibility functional (L3). The source slope with task coordinates held fixed is f_t=p-H, including H=q_z+sum c_j Qj,z. The old normalized perturbation bounds give

    C_s(f_t)=C(.08)(1,0)^T+O(t),
    C_s(epsilon partial_u H)=O(t),
    C_s(epsilon iH)=O(t),
    C_s(epsilon partial_z H)=0 EXACTLY,
    [C_s(epsilon Q1,z),C_s(epsilon Q2,z)]=-epsilon I+O(t). (R9)

Every c_j partial_u Qj,z and c_j partial_z Qj,z is retained; their sizes are O(t) here because the actual state has c=O(t). All rows in (R9) include the full tail solution and the actual centering feedback. For t small enough the first coordinate of the first vector is >=120. Hence a real tangent with t_dot=1 and c_dot=0, if it exists, must satisfy

    |u_dot|+|chi_dot| >=120/(C t).                         (R10)

This follows by applying the first remaining core row to the FULL tangent equation, using exact cancellation of the center column and the O(t) bound of the two actual lambda columns. No inverse singular value is used. If the lambda columns cannot cancel the vector, no such restricted tangent exists at that state; the inequality is only a necessary bound for one that does.

Allowing the permitted c_dot removes this restricted cost: at bounded lambda speed a nonzero O(1) control-rate response pays the O(1) source core, as the same old SECTION permits. Thus (R10) is a source/parameter diagnostic on an actual augmented family, NOT a global obstruction or a claim that a single trajectory with frozen c has been integrated through these states. The first coordinate estimate is qualitative in sufficiently small t; no value of the old t0 is supplied.

For contrast, on the actual SELECTED ZERO-CONTROL set, the old coefficient-zero relation forces C(u)(cos chi,sin chi)=O(t). Its source compatibility is therefore O(t), as separately derived in (L4). Applying (R10) to that set would be invalid. This explicit state distinction prevents a false source-specific impossibility claim.

## 7. What is settled and what remains open

The specific proposed flux/reciprocity mechanism has been tested on actual states. At the seed, all nonradiating real adjoints are the known flux direction, yet the actual affine source has a nonzero complete two-row compatibility. On selected positive-t augmented states that source core remains O(1) while center contributes zero and lambda columns are O(t). On selected zero-control states the source core is only O(t), and no new lower bound or cancellation theorem has been established.

No assertion is made that all real adjoints are nonradiating. No radiating adjoint has been invented to force a conclusion. The old source response controls already show that the dangerous core cannot be removed by a universal source identity. The exact beyond-section core rank, source-feedback values, tail solvability and cumulative real geometry/source budget remain UNPROVED.

First open arrow: a source-specific complete tail/core estimate on an actually attained state set beyond the C095 local section, retaining the true source family and endpoint source disappearance.

## Reproducibility

Reproduce (R4)-(R5) by separating parity and testing P3=0; no arithmetic program is needed. Reproduce (R7) from the read original seed source/payload together with an:complete-tail and an:linfty-inverse; do not read a truncated Galerkin determinant as the exact result. Reproduce (R9)-(R10) by the old section O(t) estimates, the resolvent identity for the true high-row operator, and the exact center cancellation. READ_LOG.jsonl binds every carrying source and records the lead preparation note exposure. No new numerical solve, symbolic executable, verifier or reviewer request was made for this file.
