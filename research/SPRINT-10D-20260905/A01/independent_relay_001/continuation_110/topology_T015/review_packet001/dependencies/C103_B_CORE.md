# C103 author B: actual core rank and crossing tests

Terminal verdict: CHECKPOINT. AUTHOR_RESEARCH / NO_NEW_TERMINAL_BRIDGE.
RH_MODE=RETHLAS_ONLY. This is a bounded history-aware AUTHOR calculation,
not a whole-target lead decision, nonauthor review or fresh verification.
Requested gpt-6-astra/ultra; backend UNKNOWN. No descendants were created.

## 1. State, spaces and source held fixed by the task

Normalize k=1,d=e3 by y=k O^T x and restore x=Oy/k. The incident plane is
always the original p=e^(iy3), with its specified coefficient t. Let
A be strictly contained in B, both actual centered/axisymmetric analytic
ball-like materials with connected exteriors, and let

    H=q_z=e^(-iz)q0(u,v,chi;y+ze3), epsilon=1-t,
    g=epsilon H+t p,
    U=g+P_A[-g|A], E=Tr_B P_A, M f=f|B-E(f|A).

Here P_A is the complete outgoing exterior Dirichlet solver. Only its
scattered output is outgoing. Every B evaluation is in A's actual fluid.
No field is evaluated in another material; both entire zero walls remain.
The main route has v=1/10, c1=c2=0 exactly, and actual center(A)=0.
The optional v estimates below have strictly local seed scope.

The guaranteed attained objects are:

* The exact spheres A=B_a,B=B_b at t=z=0 with all u,chi in the seed cylinder.
* The old selected zero-control set at sufficiently small positive t,
  under the complete C095 local-section and winding premises. These states
  exist as a set; no particular positive-t root, differentiable selection,
  or fold point is identified by that statement.

The full high-row space is the real weighted Legendre space
sum exp(2 sigma n)(n+1)^(-1/2)|h_n|²<infinity. Its physical output has
width sigma+log(1/Q). The exact row n+3 normalization is
D_n(Q)=(Q/Qbar)^(n+1)D_n(u); rows 1,2 are unchanged. All normalized
high rows n>=0 are solved. None of the calculations below is a finite
angular replacement. See BASELINE_DOMAIN.md for the retained old margins.

## 2. Actual compatibility and all source columns

At a full zero phase-normalize a=e^(-i chi)partial_nuA U and
b=e^(-i chi)partial_nuB U. Both normals point out of their material.
In a legal chart with b_R=Re b-(u/v)Im b having its complete complex
reciprocal, set

    J_b F=Im(conj(b)F)/(v b_R), c0=v alpha/gamma,
    A h=c0 J_b E(a h), e(f)=c0 J_b M(e^(-i chi)f).

Reflection, rather than conjugation of a moving complex argument, defines
these real-linear expressions off the real angular interval. Let B_high
be the ENTIRE normalized high-row operator. For each actual source f,

    h(f)=B_high^-1 (e(f)_(n+3)/D_n(Q)),
    C(f)=(A h(f)-e(f))_(1,2).                         (2.1)

Thus C is real-linear, not complex-linear. It includes the actual source
tail, tail-to-core feedback and all changed normal/pullback factors.
After all nonconstant equations hold, the physical weighted flux recovers
row zero using integral J_B b_R; it is not the frozen spherical zero row.

Use the EXACT source split H=H0+zeta K, zeta=u+iv, D0=u²+v², where
H0 is the translated degree-zero entire source and K=H_u is the translated
degree-three entire source. In this section c=0 identically. Define

    r=C(p-H), ri=C(i(p-H)), m=C(H0/zeta), mi=C(iH0/zeta).

The quadrature ri is diagnostic only; it is not an added incident control.
From M g=0, C(g)=C(ig)=0 and real linearity give
C(H)=-t r, C(iH)=-t ri, C(p)=epsilon r, C(ip)=epsilon ri.
The physical parameter columns are consequently

    a_t=r,
    a_u=-epsilon [t(u r-v ri)/D0+m],
    a_chi=-epsilon t ri,
    a_v=-epsilon [t(v r+u ri)/D0+mi].                  (2.2)

These are exact at any attained state where (2.1) is justified. No state
or rank is created by the formula. The v column uses H_v=iK only at c=0.
If Q controls are retained in an augmented construction, their v derivatives
are different; the explicit derivatives are in SEED_V_NEIGHBORHOOD.md.

The source-center column has C(epsilon H_z)=0 exactly. Indeed with
tau_i=e3 dot nu_i, the full-wall identity is

    -E(a tau_A)+b tau_B=epsilon M(e^(-i chi)H_z),
    A tau_A=-e(epsilon H_z), ell(tau_A)=1.             (2.3)

The unique full high-row solution for this source is -tau_A. If y is
the uncentered complete inner velocity for the other sources, the actual
centering recovery is h_A=y-tau_A ell(y), z_s=ell(y). The outer speed
is changed by -tau_B ell(y) as well. This is a coordinate cost, not a
third compatibility column. The exact sign is separately checked in
CENTER_SIGN_CHECK.md against both full-wall and projected conventions.

## 3. Every two-column minor, with no illegal divisions

Put Delta=det(r,ri) and kappa=t u Delta/D0+det(m,ri). In the fixed-v
three-column order (t,u,chi), the pair minors are

    det(a_t,a_u)=epsilon [t v Delta/D0+det(m,r)],
    det(a_t,a_chi)=-epsilon t Delta,
    det(a_u,a_chi)=epsilon² t kappa.                  (3.1)

With the additional v column the remaining three independent minors are

    det(a_t,a_v)=epsilon [det(mi,r)-t u Delta/D0],
    det(a_v,a_chi)=epsilon² t [t v Delta/D0+det(mi,ri)],
    det(a_u,a_v)=epsilon² {
       t² Delta/D0+det(m,mi)
       +(t/D0)[u det(r,mi)-v det(ri,mi)
                         +v det(m,r)+u det(m,ri)]}.   (3.2)

Proof: insert (2.2) and use real bilinearity and antisymmetry. In the last
line, det(u r-v ri,v r+u ri)=D0 Delta. These six minors are the complete
two-row test for the four source columns; no dimension count is used.
The source-center minors are zero after the complete centering exchange.

For 0<t<1, kappa=0 and Delta!=0 would imply rank two of the whole
three-column matrix and rank one of its lambda block. Its kernel has
t_s=0. This is a conditional stationary-projection test. A fold additionally
requires an attained point, a C2 actual reduction, and a nonzero signed
second derivative computed below. None has been supplied at a positive-t
point. If all minors vanish, these equations offer no rank repair.
No formula containing 1/t or 1/epsilon is used at either endpoint.

## 4. Actual seed evaluation: the physical matrices have rank zero or one

The exact radii satisfy phi0(a)=phi0(b)=phi3(a)=phi3(b)=0. Thus
M J0=M J3=0 for the two complete spherical walls. For all seed mixtures,

    U0=e^(i chi)(phi0+zeta phi3 P3),
    q0=e^(i chi)(-iH0(a)J0-i zeta H3(a)J3),
    w0=e^(i chi)(i j0(a)H0+i zeta j3(a)H3 P3).

w0 is the actual outgoing field on r>=a, not just a shell solution.
The full source parameter derivatives H_u,H_v,H_chi and H0/zeta,
iH0/zeta have zero physical mismatch. Their high forcing and unique high
solution vanish. Consequently at t=0,z=0,

    a_u=a_v=a_chi=m=mi=0,
    r=C_seed(u)e(chi), ri=-C_seed(u)e_perp(chi),
    e=(cos chi,sin chi), e_perp=(-sin chi,cos chi),
    Delta=-det C_seed(u).                            (4.1)

The last sign follows because the columns e,-e_perp have determinant -1.
Here C_seed is the old matrix with loads f and -i f, after ALL shifted
rows have been solved. In particular ri is not i times a real two-vector.

The preserved directed certificate, including its full-tail error proof,
gives det C_seed(.08) in (53365,53367) and det C_seed(.09) in
(-41184,-41181). Therefore r!=0 for every phase at these two seed circles;
[r,a_u,a_chi] and [r,a_u,a_v,a_chi] have rank exactly ONE. At each
compatible seed C_seed(u*)e(chi*)=0 their rank is ZERO. Every source
minor vanishes in both cases. In particular Delta!=0 at an endpoint seed
does not permit application of the positive-t full-rank argument.

Varying only u,v,chi on the fixed two spheres supplies attained t=0
states, but the wall velocities are zero and the entire quadratic wall
source mismatch is zero too. Those motions have no fold Hessian for t
and do not constitute a t-crossing. The extra v column fails to repair
this ACTUAL seed rank degeneracy.

## 5. Complete source-specific seed derivatives and the missing rank value

The outgoing diagonal er,ei and M are independent of u,v at these fixed
spheres. For phase-normalized plane mismatch G=e^(-i chi)Mp,

    A=alpha ei+v(alpha er M-beta M er)
       +u(alpha ei M+beta M ei)+(u²+v²)beta M ei M,
    e_G=gamma^-1[alpha Im G+u beta M Im G-v beta M Re G].

Writing S=beta M ei M gives

    A_u=alpha ei M+beta M ei+2u S,
    A_v=alpha er M-beta M er+2v S,
    A_uu=A_vv=2S, A_uv=0,
    (e_G)_u=gamma^-1 beta M Im G,
    (e_G)_v=-gamma^-1 beta M Re G,
    (e_G)_uu=(e_G)_uv=(e_G)_vv=0.                    (5.1)

For eta,theta in {u,v}, differentiating the COMPLETE high solve gives

    h_eta=B_high^-1 [(e_eta-A_eta h)_(n+3)/D_n],
    h_eta,theta=B_high^-1 [(e_eta,theta-A_eta,theta h
                         -A_eta h_theta-A_theta h_eta)_(n+3)/D_n],
    C_eta=(A_eta h+A h_eta-e_eta)_(1,2),
    C_eta,theta=(A_eta,theta h+A_eta h_theta
                         +A_theta h_eta+A h_eta,theta-e_eta,theta)_(1,2).
                                                               (5.2)

The apparent derivatives of the normalizing D_n cancel only because the
undifferentiated high equations hold exactly. They are not discarded from
an unsolved residual. Every inverse and every h on the right of (5.2) is
infinite. No changed-geometry derivative is replaced by (5.1).

The fixed-seed maps are real analytic in u,v in their inverse neighborhoods:
the matrix is polynomial before normalization, denominators stay nonzero,
and the uniform Neumann inverse differentiates in operator norm. The fresh
explicit v neighborhood and all-source bounds are proved separately; its
old seed inverse is never transplanted to a deformed state.

At a compatible fixed-v seed, a useful exact identity is

    det(C_seed'(u)e,C_seed(u)e_perp)=(det C_seed)'(u). (5.3)

To prove it differentiate det(C_seed e,C_seed e_perp)=det C_seed at fixed
chi. The term containing C_seed e vanishes at that root. Thus a NONZERO
derivative of the seed determinant would give rank two for the divided
plane-load map C_seed(u)e(chi). This is not rank two of the original
zero-control derivative, which remains zero at t=0. Even a successful
simple-root check would be an OLD_LOCAL_COROLLARY.

Neither the original certificate nor C102 gives a signed enclosure for
(5.3) at an attained zero. Its endpoint signs do not imply one: the analytic
matrix diag(-(u-u*)³,1), with u* in the interval, has opposite endpoint
determinant signs and a nonsimple root. This is a counterexample to that
inference only, not an invented scattering matrix. No simple physical root
or fold is assumed here. The optional v derivative is determined by (5.2),
but its transverse value at a compatible root is also uncomputed.

## 6. Actual finite-order departure test

The following is a scoped physical consequence, not a global exclusion.
Suppose an exact zero-control centered analytic path starts at a seed,
with geometry analytic as a parameter-valued map in a fixed sufficiently
strong analytic wall chart and with real analytic t,u,chi,z (and, if used,
v). Suppose t has a first nonzero Taylor term tau s^m. Then necessarily

                    C_seed(u0)e(chi0)=0.             (6.1)

All its wall coefficients may contain infinitely many harmonics.
In particular no such finite-order analytic departure starts at u0=.08
or .09, whatever the phase, including delayed departures t_s(0)=0.

Proof. Remove the moving source center by the EXACT coordinate transform

    Ahat_s=A_s+z(s)e3, Bhat_s=B_s+z(s)e3,
    Uhat_s(y)=e^(iz(s))U_s(y-z(s)e3).

Its incident is precisely (1-t(s))q0(u(s),v(s),chi(s))+t(s)p; the fixed
unit plane is unchanged. Its inner barycenter is z(s). The whole outgoing
field and both walls are transported, with no added source. Nearby these
boundaries have analytic radial charts around the original two spheres.

Compare Uhat_s with the exact spherical seed field U0(lambda(s)), which
vanishes on the two fixed spheres for every s. For each n<m, the source
difference has zero coefficient at order n. Inductively assume the prior
coefficients of both radial graph displacements vanish. At order n the
complete boundary equations are therefore the homogeneous REAL wall
equations at the original seed: source parameter jets alone have zero
mismatch because U0(lambda(s)) is an exact seed family. The full high-row
inverse forces the inner coefficient to vanish. The nonzero real-sphere
complex normal on B then forces the outer coefficient to vanish. This
proves the induction without a finite angular assumption.

At order m all earlier geometry coefficients still vanish, so the actual
complete equation is precisely the seed wall equation with source
tau(p-q0(lambda0)). Whole outgoing uniqueness supplies the same full
plane response as C095. Its unique high solution is tau h_seed and its
remaining two-row compatibility is tau C_seed(u0)e(chi0). Since tau!=0,
(6.1) follows. The source-center translation cannot evade this condition:
the transported inner barycenter equals z(s), so the vanished lower-order
geometry also forces the corresponding center coefficients to vanish.
At order m the real center is recovered in the ordinary way.

The one-sided fluid derivatives used here follow by pulling a collar back
to the base exterior and differentiating the actual forward solution; no
nonzero-s field is evaluated inside its moving solid. At each finite order
one can choose a fixed smaller angular width, so every coefficient lies
in the seed high-inverse space. The complete C095 forward inverse and
normal derivative construction supply this step for the assumed analytic
path. No analytic selection of the OLD continuous section is inferred.

Scope: this excludes a particular analytic departure from the incompatible
seed circles. It neither excludes the compatible seed set already used by
C095, nor rules out arbitrary nonsmooth or infinitely flat paths, nor
creates a new state region beyond the old section. It is classified as
an old-local route obstruction, not a C103 terminal bridge. It uses no
finite-harmonic restriction like the distinct C101 theorem.

## 7. Full physical Hessian and exact centering recovery

At an attained candidate use unnormalized normals a=partial_nuA U,
b=partial_nuB U and physical base normal coordinates
X_i(s)=X_i+s h_i nu_i+s² k_i nu_i/2+o(s²). Assume an actual C2 path or
the corresponding proven C2 local reduction; its existence is NOT asserted.
Let f=g_s and j=g_ss. The actual Eulerian first field is

    W=f+P_A[-f|A-a h_A].

It supplies BOTH normal derivatives in the next equation. On a full zero
wall partial_nunu U=-H_i partial_nu U, with H_i the sum of principal
curvatures for the material normal. Twice differentiating both traces gives

    -E(a k_A)+b k_B+M j+Theta=0,
    Theta=E[-2h_A partial_nuA W+H_A a h_A²]
                    +2h_B partial_nuB W-H_B b h_B².   (7.1)

The inner second trace is -a k_A-2h_A partial_nuA W+H_A a h_A²;
outgoing uniqueness transports this trace to B and yields (7.1).
No outer Cauchy datum is independently assigned. For conformal coordinates
one must transform their complete tangent/acceleration to these normal
coordinates, retaining the tangential pullback, Q and gauge variations.

Set xi=u_s+i v_s, with v_s=0 on the main fixed-v route, D=partial_3-i.
The actual source derivatives are

    f=(p-H)t_s+epsilon[xi K+i chi_s H+z_s DH],
    j=(p-H)t_ss-2t_s[xi K+i chi_s H+z_s DH]
       +epsilon[K u_ss+iK v_ss+iH chi_ss+DH z_ss+Qsrc],
    Qsrc=-chi_s² H+2i chi_s xi K+2 z_s xi DK
                       +2i chi_s z_s DH+z_s² D²H.     (7.2)

These formulas differentiate the full translated source. At a candidate
fold t_s=0 the Qsrc term remains. Parameter/source terms cannot be removed
by calling the path a geometry path.

The physical second-order center constraint is

    ell(k_A)=-B_h,
    B_h=|A|^-1 integral_Awall (nu_A,3+H_A y3)h_A² dS. (7.3)

Its proof integrates y3+r nu3 with volume Jacobian 1+H_A r+O(r²) up to
r=s h_A+s²k_A/2. Since the base moment and its first derivative vanish,
the volume denominator contributes no extra term. On the exact inner
sphere, ell(k_A) is its P1 coefficient. Writing the centered speed as
h_A=sum h_n P_n, h_1=0, the FULL quadratic center term is

    B_h=(18/a) sum_(n>=0) [(n+1)/((2n+1)(2n+3))] h_n h_(n+1).   (7.4)

This uses the complete Legendre recurrence and orthogonality; analytic
decay justifies the absolutely convergent sum. Removing h_1 does not
delete the remaining adjacent-mode pairs. A purely kinematic test
h=P2+P3 gives ell(k)=-54/(35a), not zero. That test is not claimed to be
an exact zero-control physical tangent. It checks only the volume formula.

The term (7.3) is NOT another compatibility obstruction. The full-wall
identity L tau=+epsilon M H_z and ell(tau_A)=1 give, for an uncentered
acceleration solution y with z_ss omitted,

    k=y-tau z_ss, z_ss=ell(y_A)+B_h.                 (7.5)

Equivalently k=k0-B_h tau leaves the combined source coefficient
z_ss-B_h in (7.1). See CENTER_SIGN_CHECK.md for the discrepancy in the
lead preparation's full-wall sign; it does not alter the gauge-only scope.

To express the complete two-row quadratic obstruction, extend (2.1) to
an actual outer trace V: set e[V]=c0 J_b(e^(-i chi)V), solve ALL its high
rows, and put Ctilde(V)=(A h[V]-e[V])_(1,2). Thus Ctilde(Mf)=C(f).
At a fold tangent the actual quadratic vector is

    N=C(epsilon Qsrc)+Ctilde(Theta),
    r t_ss+a_u u_ss+a_v v_ss+a_chi chi_ss+N=0.        (7.6)

The z_ss column vanishes AFTER the complete solve; its physical value
still obeys (7.5). At full zero and for a full tangent, derivatives of a
state-dependent residual projection multiply F=0 or F_s=0 and vanish.
This fact permits use of the current projection in (7.6); it does not
justify freezing W, the true high solve, or coordinate/normal derivatives.
The area derivative is retained in (7.3) and in any pulled representation
of the full operator. The weighted constant row remains subject to flux.

If an attained fixed-v point has rank[a_u,a_chi]=1 and rank[r,a_u,a_chi]=2,
let ell0 be a nonzero left null vector of the lambda block. Then

             t_ss=-ell0.N/(ell0.r).                (7.7)

The denominator is nonzero under those precise ranks. We have no attained
positive-t point with the needed ranks, nor a value/sign of N at one.
No sign of t_ss is claimed. In particular seed-only parameter directions
have h=0, Mj=0, Theta=0 and rank zero or one; (7.7) is not applicable there.

## 8. Findings, failed implications and boundary

The actual seed test determines every source column and minor there;
it rules out interpreting its degeneracy as an attained regular fold.
The finite-order departure argument prevents delayed analytic launch
from its incompatible endpoint circles. A fresh exact seed v radius
and true source/Q derivative bounds are supplied, while the v column
still vanishes at every seed. The complete second variation is reconciled
with the physical barycenter, including the full-wall sign correction.

The positive-t old selected zero set still supplies only the previously
known qualitative r=O(t), ri=O(1), m=O(t) and O(t) lambda columns. Their
products can cancel. Upper bounds do not identify rank, a fold numerator,
or an integrable true geometric cost. No nonlinear zero-control crossing
beyond old local coverage was established. No general obstruction to such
a crossing is inferred from missing values.

Exactly one first open arrow: obtain the complete source-specific rank and
nonlinear remainder bounds on an attained positive-t zero-control state
where a crossing beyond old local coverage can actually be tested.

CB: unresolved. SC: unresolved. Original-plane endpoint: not attained.
Verification: NOT_SUBMITTED. No independent acceptance is inherited.

## 9. Reproduction and exposure

Reconstruct the seed from C095 an:seed; use its entire matrix,
an:complete-tail, an:linfty-inverse, an:hilbert-inverse and exact certificate
payload to define C_seed. The formulas (2)--(7) follow by real linearity,
full high-row differentiation, the two physical zero traces and the normal
volume Jacobian. `exact_checks.ps1` checks only rational constants in the
fresh tail bound and the kinematic P2+P3 test. It runs no scattering solver.
Its source, stdout/stderr and exact output are retained; the unsuccessful
Python invocation and unexecuted Python equivalent are retained separately.

Complete reused proofs and current lead preparation exposures are listed
and hashed in READ_LOG.jsonl. No reviewer verdicts were read. The public
Maxwell second-derivative preprint was downloaded and its hypotheses checked;
it is not a scalar Dirichlet/all-tail theorem and no result is imported from
it. Search returns, limitations and request status are in the evidence files.
