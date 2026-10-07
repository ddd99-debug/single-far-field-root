# B002 — the actual two-wall corrugation cone reaches the old polar

AUTHOR_RESEARCH. This is the requested substantive test of A004 on the SAME
unknown actual pair. It is not a new geometry, arbitrary-trace test, assumed
root, or statement that A004's asymptotic has already been established.

## 1. Complete physical inputs and conditional generated directions

Let F=F_A-F_B be the full actual far-field residual, in the convention
exp(ikr)F/(4 pi r). Set sigma_A=+1 and sigma_B=-1. All fields and normal
maps below are on each material's OWN exterior. Let T_j map a whole outgoing
Dirichlet trace on Gamma_j to its complete far field. Its bilinear kernel is
the actual normal q_j^(-theta) for incidence exp(-ik theta.x):

    T_j z(theta)=integral_Gammaj z(x) q_j^(-theta)(x) dS_x.

The one auxiliary incident field

    H_F(x)=integral_S2 conjugate(F(theta)) exp(-ik theta.x) dtheta

is fixed by the ACTUAL residual, not selectable. Let V_j be its actual total
response at obstacle j and a_j=partial_nu_j V_j. Thus

    integral_S2 conjugate(F) T_j z = integral_Gammaj a_j z. (2.1)

Every angular mode remains in (2.1). A smooth far field gives smooth H_F and
smooth a_j. The coefficient-one original p still generates q_j; H_F is only
an auxiliary adjoint, not a replacement physical illumination.

On any patch compactly inside {q_j!=0}, put

    J_j=Im(conjugate(q_j) grad_Gamma q_j),
    b_j=Im(a_j/conjugate(q_j)).

A004's proposed scaled perpendicular boundary source is

    z_j(M)=i/(2 conjugate(q_j)) div_Gamma(M J_j),          (2.2)

where one corrugation has

    M=(a^2/|d phi|) P_(d phi)^perp,

with a real compactly supported amplitude, d phi nonzero and a^2>=0. Finite
sums can be tested using independent localized profiles or their conic hull.
No assertion of simultaneous exact realizability of an arbitrary matrix field
is needed for the polar calculation: one localized generator at a time suffices.
Outside its nonzero-q support (2.2) is extended by zero, leaving ALL other
normal zeros and whole-wall data intact.

The putative complete response direction is

    G(M_A,M_B)=T_A z_A(M_A)-T_B z_B(M_B).                 (2.3)

The opposite signs in (2.3) are essential. Replacing them by the same sign,
or replacing this positive cone by its linear span, changes the test.

## 2. Exact pairing with the actual residual

Equations (2.1)–(2.3) and real integration by parts give

    Re integral_S2 conjugate(F) G
      = (1/2) sum_j sigma_j integral_Gammaj
                    grad b_j . M_j J_j.                 (2.4)

Indeed Re(i a_j/conjugate(q_j))=-b_j. Each boundary support is compact,
so there is no edge term. The induced surface metric and true area measure
are retained. In particular this is the actual objective pairing; no generic
dual field or arbitrary trace has replaced the actual residual.

For the cone to contain no direction of strict first-order objective descent,
(2.4) must be nonnegative for every permitted amplitude and local direction,
on EACH wall separately. Setting the other wall's amplitude to zero is legal.
Localization therefore gives exactly

    sigma_j grad b_j . P_e^perp J_j >= 0
      for every unit tangent e, on every q_j!=0 patch.   (2.5)

The integrability requirement e=d phi/|d phi| creates no weaker pointwise
test: in a sufficiently small chart a linear phase can prescribe any chosen
nonzero covector at a point. Continuity preserves a strict sign nearby.

## 3. Full polar calculation, without taking a linear span

The wall has dimension two. Put m perpendicular to e. Then (2.5) is

    (m . sigma_j grad b_j)(m . J_j)>=0 for every m.

For real vectors beta,tau, the symmetric matrix sym(beta tensor tau) has
eigenvalues (beta.tau +- |beta||tau|)/2. Hence, wherever J_j!=0, (2.5)
is equivalent to

    sigma_j grad b_j=lambda_j J_j, lambda_j>=0.          (2.6)

On a local phase patch q_j=rho_j exp(i theta_j), J_j=rho_j^2 grad theta_j.
Thus the same condition is

    grad b_j=mu_j grad theta_j, sigma_j mu_j>=0.          (2.7)

There is no pointwise restriction from this principal cone when J_j=0;
no division or phase coordinate has been used at q_j=0. These omissions
cannot be filled by assuming genericity or moving to an arbitrary new pair.

This is EXACTLY the C067 monotone phase-lock polar, with opposite signs for
the two physical walls. The underlying positivity is concrete: M is positive
semidefinite and (M J).J>=0. Opposite currents cannot be obtained merely by
changing the sign of the REAL oscillation, since its amplitude is squared.

At an actual full real stationary pair, first variation additionally gives
Re(q_j a_j)=0, so a_j=i b_j conjugate(q_j). Then (2.7) is literally the
old stationary Hessian lock. Away from stationarity (2.4) still holds, but
the omitted real part of a_j/conjugate(q_j) belongs to ordinary first-order
shape descent. No new escape of the stationary locked case has been found.

## 4. What actual two-source correlation does and does not change

The two a_j are responses to ONE H_F and the two q_j are responses to ONE
original p, on two DIFFERENT own exteriors. This is a genuine nonlocal
constraint; it is retained in (2.1). It means b_A,b_B are not freely assignable.
But independence of the allowed two wall motions still makes the local polar
the INTERSECTION of the two opposite signed conditions (2.7).

The first failed actual-source arrow is the attempted implication

    same p, same residual-generated H_F, two opposite signs
       ==> at least one violation of (2.7).

Neither the Green identities, the exact source transport, nor the positive
cone algebra proves this implication. Arbitrary b functions satisfying (2.7)
would not refute it physically either: they must be generated by the actual
two exterior problems. No such free-function example is used here.

In particular a sign failure at an actual pair would supply a specific
candidate descent direction after A/C pay asymptotic and nonlinear costs.
No actual pair with that failure has been supplied. Conversely, failure to
prove an escape of (2.7) is MISSING EVIDENCE, not proof of impossibility or
of a physically realized locked stationary point.

## 5. A source-specific check on the degenerate constant lock

There is a small additional source check at a full real stationary pair.
If b_j is constant on a nonempty nonzero-q_j patch, then the whole zero
Dirichlet data and a_j=i b_j conjugate(q_j) identify V_j with
i b_j conjugate(U_j) in the connected own exterior, by boundary Cauchy
uniqueness and continuation. But V_j=H_F+outgoing is O(1/r), whereas
conjugate(U_j)=exp(-ik d.x)+O(1/r) has the nondecaying original plane.
Thus the constant must be zero. Cauchy uniqueness then gives V_j=0.
Its entire incident H_F would be outgoing; the only globally regular outgoing
Helmholtz field is zero. The incoming stationary-phase amplitude of H_F is
a nonzero constant times conjugate(F), so H_F=0 implies F=0.

Therefore a NONZERO actual stationary residual cannot have a constant b_j
on any such open patch. This is a source-type check, not a claim that an
arbitrary variable monotone lock is impossible. It gives no sign control on
the genuinely variable case (2.7). No firstness is claimed for this small
consequence of Cauchy uniqueness; it is not the main stage result.

## 6. Exact prior, dependencies and scope

FULL predecessor read: inputs/c107/corpus_text/
fa80badd3b2dffd5b9884e19b3e90e5e833b0c58.txt, C067 SIGN_CHECK,
SHA256 c5d81fe84ec2164c38f18cb81fd8daa1d6b6e05d49af417728f5e3c4b1dbb73e.
Sections 3–6 contain the complete order-minus-one sign, monotone lock,
localized real test and fixed-profile finite-descent argument. Its physical
objective involved an auxiliary separated obstacle and a fixed observation
projection; that geometry is NOT silently identified with the present pair.
Here the same polar is reconstructed from the actual two-wall source and
complete far-field pairing. Old acceptance or verdict is not a premise.

The exterior reciprocity kernel, own-exterior smoothness and Cauchy uniqueness
are the supplied PDE interfaces, with signs independently checked in C002.
A004's full outgoing limit and C's uniform costs are not proved by this note.
The exact cone pairing (2.4) is conditional on using the candidate direction
(2.2), and says what any successful implementation of that direction can do.

Correctness: complete author polar calculation, not independent acceptance.
Prior novelty: SAME old monotone polar; new bookkeeping is not new coverage.
Actual physical state/range: NONE. CB/SC terminal contribution: NONE.
NOT_SUBMITTED; NOT_FORMALIZED.
