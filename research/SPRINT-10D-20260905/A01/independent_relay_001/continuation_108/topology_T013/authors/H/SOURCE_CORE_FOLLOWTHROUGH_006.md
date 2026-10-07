# H006: bounded actual-source follow-through

## Statement, hypotheses and outcome

Fix the ACTUAL C105 c_sec=0 arc, including its positive state S0 at
s0=s*/4. The incidence is g=epsilon q_z+t p, epsilon=1-t, with
q_z=exp(-iz)q0(x+z e3) and p=exp(ix3). The entire q0, its real u/chi
parameters and its nonzero fixed v=1/10 are exactly those in C105
STATEMENT lines 3–14. The whole outgoing solver, both normals, all modes,
actual meridian factors, shifted high normalization, two low rows and
weighted constant are those of H_OPERATOR_DERIVATION. No Q_j rate is
introduced. No new state is asserted.

The bounded test has three parts: test whether the incident direction can
use the guaranteed null-source span; bound the actual normalized forcing
tail at retained widths; identify exactly what the full finite core gains
from the proved arc. The outcome is negative for NEW protection: the first
shortcut fails by the exact source expansion, the second supplies only an
upper tail estimate already covered by C102, and the third returns exactly
the old analytic zero arc. No finite-core lower bound beyond that chart is
obtained. This does not refute actual solvability outside it.

## 1. What the actual zero walls cancel, and what they do not

M f=f_B-E f_A is complex-linear for a FIXED actual geometry. Both full
walls vanish, so M g=0 and M(i g)=0. Therefore

    M q_z = -t/epsilon M p,
    M(p-q_z) = M p/epsilon = -M q_z/t.                (F1)

These identities are valid at S0, where 0<t<1. They do not set M p to zero
or uniformly bound M p/epsilon. The physical input remains auxiliary.
The projected source e_S is real-linear; only real combinations may be
taken through it. In particular it must not be treated as complex-linear
when using (F1).

One possible source-specific protection would have been to combine the
permitted u/chi rates with t_dot so the entire incident derivative lies in
the guaranteed complex span of g. Test this on the actual entire fields,
not on an abstract matrix. In uncentered coordinates put

    H0=e^(i chi)[-i H_0(a)] j0(r),
    H3=e^(i chi)[-i H_3(a)] j3(r)P3(mu),
    q0=H0+zeta H3, q0,u=H3, zeta=u+iv.

H0,H3,p are linearly independent entire Helmholtz fields: the first two
have exactly spherical degrees 0 and 3, with nonzero coefficients; p has
nonzero regular coefficients at every degree. This is a statement about
entire incident functions, with no evaluation of a full field in a solid.
Suppose for some complex xi and REAL rates

    t_dot(p-q0)+epsilon(H3 u_dot+i q0 chi_dot)=xi g.   (F2)

Coefficient comparison in this exact basis gives

    t_dot=xi t,
    -t_dot+i epsilon chi_dot=xi epsilon,
    -zeta t_dot+epsilon u_dot+i epsilon zeta chi_dot
                                                    =xi epsilon zeta.

Since t>0, xi is real. The second equation forces chi_dot=0 and
-t_dot=(epsilon/t)t_dot, hence t_dot=xi=0. The last then forces u_dot=0.
Thus no nonzero advancing source direction uses just this guaranteed null
span. This is a bounded actual-source test, not a classification of ker M.
Other entire null sources are NOT excluded by this calculation.

The centered version is equally restrictive for this particular shortcut.
In coordinates y=x+z e3, Dq_z=(partial3-i)q_z has degree at most 4. Its
degree-4 coefficient is nonzero: the exact regular-wave recurrence is

    partial3[j_l(r)P_l(mu)]
       = l/(2l+1) j_(l-1)P_(l-1)
          -(l+1)/(2l+1) j_(l+1)P_(l+1),

so the degree-3 term contributes -(4/7)zeta times its nonzero radial
coefficient. Adding epsilon z_dot Dq_z to (F2), comparison first in any
degree >=5 fixes xi=t_dot/t and comparison in degree 4 forces z_dot=0.
The same three equations then apply. The actual synchronized translation
identity supplies a SHAPE response instead: it does not make Dq_z a new
zero-core control. All center costs remain those of C105 Part VII.

## 2. A real forcing-tail estimate on the actual retained geometry

Choose eta>0 so H+eta+2delta is below the retained meridian width and
all genuine multipliers and b_R reciprocals have that spare width. Repeat
the SAME actual collar calculation at sigma+eta. This is legitimate at S0
by its old strict margins. For an entire physical variation f, write

    F_f = N_Q P_ge3 e_S(f).

The exact forward transfer bound, the actual multiplier bounds at the
outer width H+eta, and the full shifted D_n denominator give

    ||F_f||_(sigma+eta,p*) <= C(S0,eta) [
         ||exp(-i chi) f_A||_(sigma+eta,p*)
        +||exp(-i chi) f_B||_(H+eta,p*) ].             (F3)

All row shifts and the normalized-harmonic sqrt((2n+7)/(2n+1)) factor
are bounded factors in C, not omitted rows. For input-index tail n>=N,
the exact coefficient-weight comparison yields

    ||P_geN F_f||_(sigma,p*)
         <= exp(-eta N)||F_f||_(sigma+eta,p*).         (F4)

For f_true this upper bound is at most a fixed source/geometry constant
times

    |t_dot|+epsilon(|u_dot|+|chi_dot|+|z_dot|).

The traces of p,q_z,q_z,u,iq_z,Dq_z and their whole-exterior responses are
all retained. They are finite at these widths because the incident fields
are entire and the actual pullbacks and operator have the stated margins.
No factorial bound from the seed is assigned to a deformed trace.

This is an explicit source-specific upper tail bound. Its substitution
into C102 TAIL_AND_CORE's spare-width argument is complete: take the same
S0, same sigma+eta, same normalized source, and the same actual source
rates. That predecessor already covers this kind of moved-state tail.
It supplies no lower bound for any finite-core singular value and no bound
for the high inverse or allowed parameter rates outside the old chart.

In particular, even if the new principal symbol remained separated and
the transfer remainder remained compact on a hypothetical larger region,
(F3)–(F4) would not bound the inverse of its full compact-perturbed high
operator. A finite-dimensional obstruction sees the complete forcing;
small high coefficients alone do not remove its low projections. This is
a missing actual estimate, not an asserted numerical or physical failure.

## 3. Exact finite-core/source comparison on the actual arc

Use the actual complete high solve only where it is proved. Let C_S be
C105's REAL two-row compatibility, including the whole h(f) high response.
At c_sec=0 define

    r=C_S(p-q_z),
    A_lambda=[C_S(epsilon q_z,u), C_S(epsilon i q_z)],
    K_Q=[C_S(Q_1,z), C_S(Q_2,z)].

K_Q is diagnostic here, not a permissible source-rate choice. From the
actual differentiated augmented section, not an assumed degree inheritance,

    r = -t K_Q d_t,
    A_lambda = -t K_Q D_lambda d,
    det A_lambda = t^2 det K_Q det D_lambda d,
    d=c_sec/t.                                      (F5)

The coordinate-source center column has zero C_S value by the complete
translation response; its geometric/barycenter cost persists. The true
zero-control equation for t_dot=1 is therefore

    r+A_lambda lambda_t=0,
    D_lambda d lambda_t = -d_t,                      (F6)

where the equivalence uses the actual old nonzero t and K_Q inverse.
Formula (F5) exhibits precisely why that Q inverse gives no lower bound
for the allowed-parameter core: the missing factor is D_lambda d.

Now USE the actual arc rather than postulate solvability of (F6).
Differentiate d(theta(s))=0 at its actual positive state:

    d_t t_s+D_lambda d lambda_s=0,
    lambda_t=lambda_s/t_s.

Thus -d_t is in the range of D_lambda d along the entire old positive
arc, even if this 2-by-2 matrix is singular. This is source-relative range
compatibility, with the actual analytic tangent as witness. C105's bounds
t_s >= (m kappa/2)s^(m-1), |lambda_s|<=L give exactly

    |lambda_t(S0)| <= 2L/(m kappa) s0^(1-m).          (F7)

No transversality, nonzero det D_lambda d, or principal-symbol separation
has been deduced from this. (F7) is the old C105 ramified budget, with no
new constant, interval or attained region. Differentiating the actual
analytic geometry supplies its corresponding real normals and full field
response; using those derivatives as an existence proof outside the
section would be circular.

Equivalently, the exact C102 determinant-ratio test is recovered by putting
q_z=H0,z+zeta H3,z, r_i=C_S(i(p-q_z)), m0=C_S(H0,z/zeta), D=|zeta|^2:

    A_u=-epsilon[t(u r-v r_i)/D+m0],
    A_chi=-epsilon t r_i,
    Delta=det(r,r_i),
    kappa_core=(tu/D)Delta+det(m0,r_i),
    det A_lambda=epsilon^2 t kappa_core.              (F8)

When kappa_core !=0, Cramer's rule gives

    u_t=Delta/(epsilon kappa_core),
    chi_t=[(tv/D)Delta+det(m0,r)]/(epsilon t kappa_core).

These are the SAME old source-relative ratios, with the c_sec convention
kept distinct. When kappa_core=0, use the undivided equation (F6); no
division, impossibility or free complex control follows. H002's one-order
transfer gain supplies no sign or lower bound for this actual kappa_core.
Nor does the actual nonconstant-m argument in H003: it proves only a
noncompact multiplier commutator, not separation of this two-row map or
of the complex-circle symbol.

## 4. Exact failure and nearest dependencies

The bounded source test has not obtained a protection beyond old SECTION.
Its source/core-specific failed implication is:

    actual same-width compact transfer + upper forcing-tail bound
       + the known old tangent
      => controlled zero-control finite-core response at newly attained
         states beyond that section.

The right side has no evidence here. More concretely, (F5) leaves an
uncontrolled actual D_lambda d and (F8) leaves uncontrolled actual
kappa_core and source-relative ratios. They are not arbitrary matrices;
they already include every high shape response at the current state.
Even defining them this way outside the old chart first requires a
complete high solve, which compactness alone does not furnish.

For the OVERALL H extension the earlier, single first open arrow remains:
prove the actual critical-width collar bound (2), with positive annular
slack, on a non-small zero-control continuation beyond old SECTION.
This source test does not bypass that arrow. Conditional continuation
estimates have not been relabeled as an attained region.

Dependencies fully read: C105 STATEMENT and PROOF Parts I–X, especially
lines 984–1086 and 1224–1391; complete C095 analytic_foundations and
infinite_inverse; C102 TAIL_AND_CORE (blob 70394ae8c70ceb144ffa732ecb4b3a7616c71fbc)
including its source-relative core proof, and the actual multiplier/phase
proofs identified in PRIOR_COMPARISON. Source basis independence and the
finite regular-wave derivative recurrence are elementary exact algebra
within those definitions. No new external theorem, numerical solve,
review, verifier or model call was used.

Correctness: author derivation and explicit limitation; not independently
reviewed. Novelty: this follow-through is old coverage plus a bounded
source null-span diagnostic, with no firstness claim. Terminal role: the
overall compact-symbol candidate remains M, NOVELTY_UNRESOLVED; not H1.
