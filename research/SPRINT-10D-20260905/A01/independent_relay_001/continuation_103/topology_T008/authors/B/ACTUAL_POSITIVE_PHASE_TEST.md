# Actual positive-t nonlinear phase test, with the complete tail

AUTHOR_RESEARCH. This is the selected bounded test after the root checkpoint,
not an extension of the optional-v or incompatible-seed calculations.
Terminal verdict: CHECKPOINT. No positive-t fold or new full-zero state is
constructed. The test starts at ACTUAL selected positive-t zero-control
states, and distinguishes their exact source response from the remaining
two-row compatibility. All constants below have the old-local scope.

## 1. Attained state and exact nonlinear perturbation

Take ANY member S of the old centered selected set Z_t^sel for a sufficiently
small t>0, with all C095 premises, source center z, parameters u,chi,
v=1/10 and c1=c2=0. No simple or continuously selected parameter root is
assumed. Its true source and field are

    g=(1-t)H+t p, H=q_z(u,chi),
    U=g+P_A[-g|A], M g=0, center(A)=0.

Use this state's actual complete outgoing solver on the whole fluid
exterior of A. Both walls are entire zeros and B is strictly inside that
fluid. Fix A,B,t,u,z and change the PHYSICAL source parameter chi to
chi+theta. The new source is gtheta=(1-t)e^(i theta)H+t p.
Multiplying the entire NEW total field by e^(-i theta) is an exact
analysis normalization, not an added incident parameter. It gives

    e^(-i theta)gtheta=g+f_theta,
    f_theta=t(e^(-i theta)-1)p,
    e^(-i theta)Utheta=U+V_(f_theta),
    V_f=f+P_A[-f|A],
    e^(-i theta)Utheta|B=t(e^(-i theta)-1)Mp.          (1.1)

This is a COMPLETE finite nonlinear physical response at an attained
positive-t state. It keeps the coefficient-t physical plane in gtheta;
the complex coefficient in the normalized display is not a new control.
Every angular degree of the plane and its actual scattered field remains.
The source difference after normalization is O(t|theta|), rather than
O(|theta|). Treating the pure rotation of U as a geometric forcing would
give the wrong cost.

For all sufficiently small selected t, Mp is not identically zero.
Proof: at every seed its complete mismatch has the coefficients
(2l+1)i^l[j_l(b)-E_l j_l(a)]. The l=1 coefficient is nonzero by the exact
phi1(b)=(b-a)/(a²b²) identity. The seed mismatch does not depend on u,chi.
The actual outgoing solver and wall traces converge uniformly to the
seed on the selected set. A fixed continuous l=1 test thus remains nonzero
on every sufficiently small selected state. Therefore (1.1) is nonzero
for every nonzero sufficiently small theta. A phase motion on fixed walls
is not itself another zero-control state.

## 2. Complete high solve and exact centered response

Use the actual high-row inverse, phase projection, variable-Q normalization
and C_S from CORE_RANK_AND_CROSSING.md, equation (2.1). They are justified
on these attained states by the full old-local hypotheses. Let

    hp=h_S(p), hi=h_S(ip),
    P0_S h=h-tau_A ell_S(h),
    xp=P0_S hp, xi=P0_S hi.

These are ENTIRE solved high-row functions, not just a head. The exact
uncentered high solution and its centered version for (1.1) are

    htheta=t[(cos theta-1)hp-sin theta hi],
    htheta^c=t[(cos theta-1)xp-sin theta xi].          (2.1)

The real outer correction is recovered by the complete R/b_R formula.
Its source-center increment is ell_S(htheta); it has the full source-tail
and center-tail feedback. A direct physical recentering after the finite
update changes z by the actual barycenter, not just by its first-order
linear approximation. The quadratic correction is exactly that discussed
in CENTER_SIGN_CHECK.md and the lead's preserved erratum 003.

## 3. A NONZERO source-specific full-tail shape cost at actual positive t

There are uniform old-local constants c>0 and C<infinity such that

    ||xi||_sigma >= c,     ||xp||_sigma+||xi||_sigma <= C        (3.1)

on all sufficiently small selected Z_t^sel. This is a lower bound for
this particular source response after centering, not an arbitrary inverse
norm, a finite-core rank lower bound or a worst-direction test.

Proof of the lower bound at the seed. Suppose the centered solution for
ip were zero. In the spherical chart ell(h)=h1 and tau_A=P1, so its unique
high solution would have to be a multiple of P1. The scalar operator A has
bandwidth six because it contains at most two P3 multiplications. Thus
A(P1) has finite degree at most seven. However the true scalar forcing for
ip has INFINITELY many nonzero coefficients. To verify that last assertion
without truncation, write f_l=(2l+1)i^l[j_l(b)-E_lj_l(a)]. The complete
radial series give

    f_l=i^l b^l/(2l-1)!! (1+O(1/l)).

In gamma^-1 Im[(alpha+beta conjugate(zeta)P3)e^(-i chi)i f], the leading
coefficient at degree l comes from the P3 upward shift of f_(l-3):

    (beta/gamma) M_(l,l-3) b^(l-3)/(2l-7)!!
               Im[conjugate(zeta)e^(-i chi)i^(l-2)]
       +o(b^(l-3)/(2l-7)!!).                        (3.2)

M_(l,l-3) tends to 5/16. At least one of the four residue classes has a
nonzero leading phase, since |zeta|>=1/10. The direct alpha f_l term and
other P3 shifts are smaller by powers of l. Thus (3.2) is nonzero on an
infinite class, contradicting the finite degree of A(P1). This proves
strict positivity of the centered high-response norm at every seed.

The complete inverse and its source vector are continuous over the compact
seed cylinder. Their centered norm is therefore bounded below by a
positive minimum c_seed. No numerical value for that minimum is asserted.
The actual operator, hp,hi, tau_A and barycenter functional on selected
states differ from their matching seed values by O(t) in the fixed weighted
space, using the whole normalized high-row resolvent identity and the
old spare-width bounds. Thus the centered response is within O(t) of its
seed, and (3.1) follows with c=c_seed/2 after shrinking only the old-local
t neighborhood. The upper bounds follow from the same complete inverse.
All backward tail couplings and physical center densities are retained.

Consequently there is a theta0>0, independent of the selected small-t state,
such that for |theta|<=theta0,

    c1 t|theta| <= ||htheta^c||_sigma <= C1 t|theta|.           (3.3)

Indeed |sin theta|>=|theta|/2 and |1-cos theta|<=theta²/2 for small theta;
apply the reverse triangle inequality to (2.1), then choose theta0 so the
xp term is at most half the xi term. This supplies a concrete nonzero
normal-motion cost for a finite physical phase perturbation. It does not
assert divergent path length; the cost is of order t|theta|, and is small.

## 4. Genuine nonlinear update, with its unsolved low rows exposed

The same complete normal-to-Laurent construction realizes the two real
high-row corrections in one common meridian map. Fix a positive spatial
width loss delta inside the old available margin. Its geometry increment
has norm at most C delta^-15 t|theta|, its modulus change is bounded by
C t|theta|, and all topological margins survive for sufficiently small
t|theta|. There is no finite angular cutoff. The actual forward exterior
solver on this updated A supplies its outgoing field; recenter the actual
materials and transform their entire source and field as in section 2.
This produces an actual trial geometry and actual response, not an assumed
new full-zero pair.

The C095 holomorphic Taylor argument applies to this chosen correction
and the small normalized input f_theta. It bounds the physical nonlinear
remainder in a fixed smaller angular space by

                         C delta^-40 t² theta².              (4.1)

This uses only the Taylor remainder part of that argument. One must NOT
claim that the COMPLETE residual is quadratic: the two remaining low
compatibilities have not been canceled. Every derivative of the input,
the outgoing normal traces, Q, the conformal pullback and area enters
that remainder. Normalizing by e^(-i theta) before the estimate is
essential: the actual new normalized source is g+f_theta and differs by
O(t|theta|), while its source and scattering operator remain exact.

Write r=C_S(p-H), ri=C_S(i(p-H)). At the starting state C_S(p)=epsilon r
and C_S(ip)=epsilon ri. The complete remaining compatibility for the
finite source change, BEFORE the quadratic geometry remainder, is exactly

    C_S(f_theta)
        =epsilon t[(cos theta-1)r-sin theta ri].       (4.2)

In the sign convention of the actual scalar residual e-Ah, the low rows
of the updated residual are -C_S(f_theta) plus the remainder in (4.1).
The constant row is recovered from the actual weighted shell flux and is
not discarded. Changing to the new nearby projector changes this formula
only within the same quadratic bound, since both its change and the
unprojected residual are O(t|theta|). The physical full-wall equation,
rather than a finite residual matrix, is what is Taylor-expanded.

At an attained point with ri!=0, the leading low term is linear in theta
and nonzero. Its cancellation requires the other actual parameters or
a new nonlinear solve; high correction alone does not provide it. If ri=0,
one has to retain the r term and complete remainder; no rank conclusion
can be made from the nonzero high shape cost (3.3).

The known selected states have r=O(t), ri=O(1). The calculation gives
NO lower bound for ||ri|| or any of the two-row minors. Equation (3.3)
does not imply one: a response can have nonzero complete high shape while
its remaining low rows vanish. Treating that nonzero shape cost as rank
would be another unsupported implication.

## 5. Result of the attack and exact boundary

This actual-state test confirms that varying phase is not a free
two-dimensional core control with zero geometric cost. Its full source
response requires a nonzero centered high correction of order t|theta|,
and its finite nonlinear wall update has the genuine complete remainder
(4.1). It still leaves the specific vector (4.2), not a new crossing.

The attempt therefore stops at a concrete uncomputed value, rather than
continuing formal-minor expansion: neither the sign/nonvanishing of ri
nor a compensating u/v motion with full nonlinear remainder has been
obtained on an attained positive-t state. No positive-t rank-two fold
candidate, signed t_ss, new state tube, or source interval was produced.
The construction stays within old coverage throughout. Missing rank
evidence is not a physical impossibility theorem.

Exactly one first open arrow: bound the actual surviving vector (4.2)
together with the other source columns and nonlinear remainder at an
attained positive-t zero-control state so that a genuine crossing beyond
old local coverage, or a correctly scoped obstruction, can be decided.

Reproduce (1.1) by exact linearity of the complete outgoing solver;
(2.1) by its full real high inverse; (3.2) by the complete radial series
and P3 multiplication; (3.1)--(3.3) by compactness and the old uniform
resolvent estimates; (4.1) by the complete actual-source Taylor proof.
No numerical state, collocation, optimizer, scan or near-root is used.
