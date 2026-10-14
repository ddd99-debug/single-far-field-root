# Order-zero atomic imbalance forces a phase period: exact scope and hostile test

Subsequent contribution correction: CONTRIBUTION_CORRECTION_001.md identifies the exact historical cutoff/period predecessor. This checkpoint is not a new phase theorem or new N coverage.

Author derivation after freezing packet 001. This file does not amend that packet and is not independently accepted. The target remains the same general T_N. This branch proves an actual necessary constraint, then tests the first attempted route from that constraint to the supplied Pharos consumer.

## 1. A complete bounded-chamber phase lemma

Let O be any bounded smooth open set, u in C-infinity(closure O;C) with u=0 on its WHOLE boundary and (Delta+k^2)u=0 in O. No simplicity, topology or regular-zero assumption is made. Put rho=|u|, Z={u=0}, J=Im(conjugate(u) grad u). Then div J=0, and |J|<=rho|grad u|.

Claim: if C is a connected component of O minus Z and u/rho admits a single-valued real phase theta on C, then theta is constant on C.

Here is a cutoff proof that does not silently integrate an unbounded phase through Z. Choose a smooth nondecreasing eta on [0,infinity), zero on [0,1], one on [2,infinity), with bounded derivative, and eta_delta=eta(rho/delta). On C, J=rho^2 grad theta. For each delta>0, eta_delta arctan(theta) has compact support in C: rho vanishes on both the physical boundary and the boundary of C. Extend it by zero. Integration of div J=0 gives

    integral_C eta_delta rho^2 |grad theta|^2/(1+theta^2)
      =-integral_C arctan(theta) eta'(rho/delta)
                         J dot grad rho /delta.                 (1)

The right hand side has absolute value at most

    pi ||eta'||_infinity
           integral_{C intersect {delta<rho<2delta}} |grad u|^2. (2)

Indeed |grad rho|<=|grad u| where rho>0 and rho/delta<=2 there. The set indicator tends pointwise to zero as delta decreases, and |grad u|^2 is integrable on bounded O. Thus (2) tends to zero by dominated convergence, with no dimension/regularity description of Z. The nonnegative left hand integrand tends to rho^2 |grad theta|^2/(1+theta^2). Fatou's lemma makes its integral zero. Since rho>0 on C, grad theta=0 everywhere on C. This proves the claim.

For rigor on compact support: closure of {rho>=delta} intersect C is compact in O and cannot leave C without meeting Z. On this compact set the smooth lifted theta is bounded. All integrations are therefore ordinary compactly supported integrations before delta tends to zero. No phase branch is imposed on another component.

The closed one-form beta=Im(du/u) on C has periods in 2pi Z. This follows by following a continuous argument along a parametrized closed curve; its endpoint argument differs from the initial one by an integer multiple of 2pi. If every period is zero, define theta by path integration from a fixed basepoint; path independence and the local logarithm give the required smooth phase. Consequently, unless u has constant phase on C, there exists a closed piecewise smooth curve gamma in C such that

    integral_gamma Im(du/u)=2pi m, m a nonzero integer.          (3)

This includes topology carried by handles and arbitrary singular zero sets. It asserts neither a regular zero arc nor unit winding.

## 2. Consequence for the actual order-zero compatible space

Fix the original admissible two-wall geometry and alpha=a delta_d+b delta_-d+h in K_d. Let U=H alpha-S_-q be its actual inner-obstacle total field. The exact bridge gives U|Omega=e and zero trace on BOTH full walls. Its exterior asymptotics are

    U(x)=a exp(ik d.x)+b exp(-ik d.x)+O(1/|x|),               (4)

uniformly in direction. Here is an elementary uniform decay proof for the smooth Herglotz part. For a unit vector v, let A_v(t) be the azimuthal integral of h on omega.v=t, with azimuth parameter of length 2pi. Then Hh(Rv)=integral_-1^1 exp(ikRt)A_v(t)dt. The endpoint values are bounded by 2pi||h||_infinity. Averaging the sphere Laplacian gives [(1-t^2)A_v'(t)]'=B_v(t), where |B_v|<=2pi||Delta_S2 h||_infinity. Smooth polar Taylor expansion gives (1-t^2)A_v' tending to zero at both endpoints. Integrate the last identity from the nearer endpoint to obtain |A_v'|<=2pi||Delta_S2 h||_infinity, uniformly in v and t. One integration by parts now gives |Hh(Rv)|<=4pi(||h||_infinity+||Delta_S2 h||_infinity)/(kR). The actual scattered layer is O(1/|x|) directly from its compact smooth source. No spatial epsilon or angular cutoff L occurs here.

If U has constant phase theta_0 on any nonempty open subset of Omega, the real analytic solution Im(exp(-i theta_0)U) vanishes there and hence on the connected actual exterior G_-. Comparing (4) with U=exp(2i theta_0) conjugate(U) gives

    a=exp(2i theta_0) conjugate(b),
    b=exp(2i theta_0) conjugate(a).                            (5)

To justify comparison without treating oscillations as limits, take x=t d at arbitrarily large t. The difference is A exp(ikt)+B exp(-ikt)=O(1/t). Its average squared modulus over [T,2T] tends to |A|^2+|B|^2 because the cross oscillatory average tends to zero; the right side tends to zero. Thus A=B=0. In particular (5) forces |a|=|b|.

Combining sections 1 and 2 gives the following exact necessary constraint:

    If alpha in K_d and |a| != |b|, then EVERY nonempty
    component C of Omega minus {e=0} has a closed loop with
    nonzero phase period (3).                                 (6)

Both entire walls are used to remove all boundary terms in (1), via the actual same-e bridge. A single physical wall with an arbitrary outer cut would leave its boundary contribution. An atomic rank-two pair produces a linear combination with (a,b)=(1,0), so (6) applies. It also applies directly to the hypothesized pure delta_d field. This is a consequence for the actual kernel, not for approximate near-kernel profiles.

For |a|>|b|, (4) also supplies a global phase on the region outside a sufficiently large ball: factor a exp(ik d.x) and take the principal logarithm of the remaining factor, which lies in a fixed disk centered at 1 of radius less than 1. The case |b|>|a| is analogous. Thus the nonzero periods required by (6) cannot be represented by loops wholly in that far region. This observation does not contract such loops through the interior zero set or through material.

## 3. Exact compatible hostile test of the regular-arc and coset steps

Set d=e_3, x=x_1, y=x_2, R=|x|. Let

    j_2(t)=(3/t^3-1/t)sin t-3cos t/t^2,
    V(R)=j_2(kR)/R^2,
    f=(x+i y)^2 V(R),
    alpha(omega)=-(omega_1+i omega_2)^2/(4pi).

The regular power series j_2(t)=t^2/15+O(t^4) extends V smoothly and analytically through R=0. With D=partial_x+i partial_y, direct radial differentiation gives D^2 j_0(kR)=k^2(x+i y)^2 j_2(kR)/R^2. Differentiating the elementary sphere integral therefore gives f=H alpha exactly. In particular alpha is smooth, f is entire tempered Helmholtz, and this is a zero-order permitted member of K_0, not a derivative-delta profile.

Take any two consecutive positive zeros t_1<t_2 of j_2 and the concentric balls with radii t_1/k,t_2/k. Such zeros exist: at large half-integer multiples of pi, the displayed expression has alternating signs. Each positive zero is simple, since j_2 solves t^2 j_2''+2t j_2'+(t^2-6)j_2=0; zero value and derivative at a positive point would force the solution identically zero by the elementary linear ODE uniqueness theorem. Isolated zeros can therefore be ordered and consecutive ones chosen. V is nonzero between them.

Both complete spherical walls are zero walls of f. Green's formula, exactly as in packet 001 section 5, gives S_+r=f inside D_+, S_-q=f inside D_-, and each own layer is zero in its own exterior. Thus f is the actual total field with zero scattering on both obstacles; e=f|Omega lies in E_ent for this one fixed geometry, with the correlated q/r and alpha in K_0 subset K_d.

Inside the full shell, the entire zero set is its intersection with the z-axis. Along that set grad(Re e)=grad(Im e)=0, so there is NO rank-two first-derivative regular zero arc. A circle about the axis within the shell has phase period 4pi. Hence nonzero phase period plus exact two-wall compatibility does NOT by itself imply the regular rank-two zero arc required by Pharos 84ae. This test has (a,b)=(0,0); it does not refute a future atom-specific strengthening of that implication.

On the SAME geometry, Re f is another nonzero smooth compatible field. Its nonzero-set components have constant phase, so all their phase periods vanish. Both f and Re f represent the zero element of K/K_0, yet the phase-period behavior differs. Therefore the phase-period property is not an invariant of that quotient; one cannot infer that a smooth correction has a nonzero class in C-infinity/K_0 merely by finding a winding loop for one chosen lift.

## 4. Correctness, novelty and remaining arrows

The cutoff inequality (1)--(2) and the actual-kernel implication (6) have complete proofs here. They were not found in the targeted supplied C134/Pharos statement/proof inputs; global literature novelty is NOT certified. This is a necessary-condition refinement and a mechanism test, not a newly excluded physical family or a solution of T_N.

The first failed step of this branch is: 'the nonzero period required by an unbalanced atomic profile supplies the rank-two regular arc and nonzero projected coefficient needed by 84ae, or else directly detects the nonzero smooth coset.' Neither conclusion follows. Section 3 supplies an exact compatible hostile test to the atom-independent versions, and the original pure-delta-specific exclusion remains unproved. No assumption of simply connected material/shell, simple eigenvalue, generic zeros, or vanished K_0 has been introduced.
