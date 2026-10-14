# Statement-first reconstruction — immutable pre-proof record

Reviewer: bounded helper sub53 / B_simple_C_01. Execution backend PHAROS.
Freeze timestamp: 2026-10-14T14:55:54Z (clock tool).
Original activation cutoff: 2026-10-14T17:54:49.309805Z; reserve begins
17:54:19.309805Z. Natural return requested by 16:10Z; no new clock.
Advice only. No submission, children, physical construction or computation.

## Actual exposure before this freeze

Read bounded task first, then current MAIN_INSTRUCTIONS, fixed PROBLEM,
OPERATOR preferences/history, current stage TASK/MATH_TARGETS/SOURCES,
and B09 STATEMENT in full. Statement SHA256:
29585de4ef8af81d87748e3b8507ad4e0cace74183712f80e3106ddbb02118ac.
Read native full statements/proofs of accepted 13151e527ea18cb0,
352e15c5acb74e86, e134fee5ad2d6fa8, 2c98210dc59fde04.
The first oversized combined tool outputs were truncated; the missing
material was recovered by dedicated reads, including 13151 §§5–7.
Native getters succeeded; no fallback or framework change was required.
An overlap fact_search exposed statements of accepted regular-C d7d67 and
c199, plus the unrelated planar-third-angle 9f920 statement. No B09 proof,
source comparison, failed tests, result, natural report, main26 or other
B review has been opened. Initial filename-only discovery traversed this
project; it did not read the listed historical files. This is explicitly
statement/task-exposed reconstruction, not blind discovery.

## 1. Own-fluid and fixed-interval entrance

Equal full far fields identify the original fields only in E. The exposed
positive quadrant is connected and meets E, so all boundary-limit jets
agree and both wall substitutions are lawful. The two real components are
independent because a nonzero phase projection has sine incident behavior
on Rd plus O(1/R). Accepted finite boundary order makes the finite jet map
injective on that actual real two-space. Nothing extends the physical PDE
into material or identifies hidden fluid.

Fix the negative interval with C nonzero before choosing its least complex
normal degree. This is essential: a phase independent on a larger interval
need not be independent after arbitrary shrinkage through singular points.
The smallest normal section on the fixed interval is even, n>=2, by its
harmonicity and its zero values on both tangent rays. Lower sections vanish
there as functions and consequently are flat at the endpoint. Tau and delta
are flat at the endpoint; delta follows from accepted 352e15 §6, not from
dividing by tau. With C=s c(s), c(0)=c1!=0, the leading section obeys the
accepted zero-arc second-order equation exactly on the negative side.

## 2. Independent scalar reconstruction and its remaining analytic work

Writing u=sum u_j s^j and extracting degree j-1 in
C u''+[C'+(r+2)D]u'+E_r u=H gives the diagonal
c1*j*(j-M_r), M_r=-(r+2)D(0)/c1. The lower C terms have coefficient
jl C_(j+1-l), because C u'' and C' u' combine to jl; the D term is
(r+2)l D_(j-l), and E contributes (E_r)_(j-1-l)u_l. Thus S2 is correct
as a necessary Taylor recurrence, including j=1 and l=0.

Only a positive integral M gives a missing positive Taylor pivot. Its
compatibility is the complete recursively substituted F_M, not only the
top source derivative. Inhomogeneous compatibility is rho*u0+sigma(H)=0.
The u_M pivot remains free when compatible. Nonintegral, negative integral,
and repeated-root M=0 cases have one free smooth parameter u0. In the
homogeneous positive-integral case rho!=0 forces u0=0 and leaves the order-M
solution; rho=0 allows both order-zero and order-M solutions. Logs and
fractional powers are outside the smooth domain.

Sufficiency is a real unpaid step before reading the proof: a formal series
is not yet a smooth solution. An elementary route should set t=-s and reduce
to t u_tt+(1-M+t a(t))u_t+b(t)u=f(t). After prescribing a finite polynomial
through degree N with N+1>max(M,0), put u=P_N+t^(N+1)v. The Euler factors for
v are (D+N+1)(D+N+1-M), D=t*d/dt. Their positive inverse kernels are
integrals against theta^(N) and eta^(N-M). Couplings are multiplied by t.
A contraction on a suitable two-component C0 space is plausible, but its
derivative bootstrap, same-interval smoothness, and reconstruction of every
free constant must actually be proved. Alternatively Borel plus a flat
inverse would need an explicitly audited additional theorem.

Flat homogeneous uniqueness can be proved without analyticity: the vector
(u,su') solves sY'=A(s)Y with bounded A. Gronwall in logarithmic distance
forces any nonzero solution to have a polynomial lower bound, inconsistent
with flatness. Flat-source existence still needs the inverse construction;
uniqueness then follows by subtraction. No smooth source realization for
the original PDE follows from this scalar argument.

## 3. Same-origin Wronskian and independent rank-transfer mechanism

Two independent smooth real leading amplitudes require M positive integral
and rho=0. Their basis has h0=1+O(s), hM=s^M(1+O(s)), so the Wronskian is
s^(M-1) times a smooth unit. The Abel law follows directly by taking the
imaginary part of the entire scalar equation. Smooth continuation through
zero preserves this finite leading power and makes w nonzero on both small
punctured sides. A constant phase gives A(0)>0.

On each nonzero-twist component the full lower finite rows should reduce
to a real triangular first-order system after all lower derivatives are
eliminated. Its real column rank is constant. If lower rank is zero, both
components of A solve the same first-order homogeneous equation and w=0.
If rank is one, choose one constant real phase v annihilating the lower
state on this component. Let f be the lowest surviving lower real
coordinate of even degree j<n. Both f and v solve their homogeneous
transport equations, and neither vanishes in the component. Eliminating
delta gives the invariant

    |v|^(j+1)=constant*|tau|^((n-j)/2)*|f|^(n+1).

This is the key endpoint mechanism. At an adjacent endpoint, bounded f and
flat tau force v flat, contradicting the nonflat Wronskian. At the two
endpoints of a complete nearby component it forces v=0 at both. Because
A(0)!=0 and w has one nonzero sign on the small positive side, the phase
angle of A is strictly monotone with arbitrarily small range; a constant
phase projection can have at most one zero there. This is a contradiction.
The argument needs both endpoints nearby; it does not cover an arbitrary
one-ended component. Existence of enough adjacent/complete components
follows from the genuine endpoint hypothesis. Thus n=2,4 are excluded for
same-origin rank two, since their lower matrices have at most zero/one row.

## 4. Separate two-origin and first-block checks

For actual distinct origins (2,4), z2 has finite nonzero endpoint order
and Im z4 has a finite nonzero leading coefficient after a constant phase
rotation. Thus Delta=Im(conj(z2)z4) has finite nonzero order. If the full
second row indeed reduces to z4'=b42*z2+alpha4*z4 with REAL b42, then
Delta'=-(tau'/tau+8delta/tau)Delta. The first row yields
(log |z2|)'=-tau'/(2tau)-3delta/tau. Consequently

    Delta^3/(tau*|z2|^8)=constant

on each component. It vanishes at either finite component endpoint and is
flat at an adjacent zero endpoint. Either conclusion contradicts finite
nonzero endpoint order. This is separate from same-origin rank transfer.

w2=Im(conj(z2)z2') vanishes on nonzero components and is therefore flat
at zero. The same invariant excludes any nonflat Delta. Flatness of w4
does NOT follow from multiplying flat Delta by a possibly singular b42.
It needs its own rank-one/component argument: if w4 were nonflat, factor
the first finite common power from z4 to get a nonzero endpoint value and
a strictly monotone short phase interval, then use the invariant above.
If that argument is present, formal vanishing of w2,w4,Delta forces all
their Taylor coefficients into one constant real complex line. Real
finite differential conormal maps would then transfer the same line to
the first four actual source coefficient jets. This asserts a Taylor-jet
phase, not phase locking off the endpoint.

## 5. Entire tower obligations still to inspect

Accepted 352e15 gives the exact conjugated operator and finite polynomial
right-inverse mechanism. It provides a smooth undivided triangular tower
at all degrees. For the present proof I still must check its chosen
harmonic-free inverse, both complete graph substitutions, the cosine
defect between first-wall and averaged representatives, every lower
derivative in the correction, and the explicit F4. In particular n=2
has C0=1 and H0=0; deleting C0 changes the raw row. Endpoint sources for
later r are not generally flat and cannot be discarded in scalar resonance.
The new n=6 block needs a concrete degree-eight prescription, not merely
the names b62,b64 or a principal coefficient.

## 6. Conormal, current, and full source reconstruction

For tau=0, zero trace gives exact normals
q1=sqrt(1+f1_r^2+f1_s^2/h^2)*h^(-1/2)*W_Y,
and the corresponding positive wall2 multiplier times h^(-1/2)*W_X.
These are real multipliers. The derivative coefficients of H_n on the
rays are n and -n*(-1)^(n/2); those of H_(n+2) are n+2 and
(n+2)*(-1)^(n/2). The retained radial term P produces nP and
-n*(-1)^(n/2)P. Hence S6–S8 follow by coefficient multiplication,
with Im(conj(A)P)=-w'/[4(n+1)]. They are normal-degree coefficients,
not the first total current degree; a later normal phase can dominate
a high tangential power. Distinct-origin current S9 follows by subtracting
the two scalar equations; its source term cannot be dropped.

For n=6, write u=z2,v=z4,A=z6. Product differentiation independently gives
Delta'=(alpha2+alpha4)Delta,
D26'=b64*Delta+(alpha2+alpha6)D26,
D46'=-b62*Delta+b42*D26+(alpha4+alpha6)D46.
Also wA=-b62*D26-b64*D46. In the real basis A=x0*u+y0*v,
x0=-D46/Delta, y0=D26/Delta, and wA=Delta*(x0*b64-y0*b62).
Flat nonzero Delta and nonflat wA force superpolynomial amplification
along component points. This is not an upper bound and not a contradiction.
The longitudinal first-source coefficient follows from
Im(conj(a1)a3')+Im(conj(a3)a1')=(alpha4-alpha2)Delta_i.
It is -2(delta/tau)Delta_i, an actual smooth coefficient; the quotient
delta/tau itself can be unbounded.

For the complete relative source, zero extensions give Lw=S and
L(chi_R w)=chi_R S+[L,chi_R]w. The outgoing localized radiation must be
cancelled by the entire complement/annular source. Hidden-fluid w values
remain. No regular-C radiation exponents can be imported when w(0)=0.
The finite-current argument gives no inverse estimate for divided flat
sources and no source realizability. All n>=6 and later distinct-origin
physical consumers remain open unless the actual proof supplies a further
independent restriction. General N/X/CB/SC are unaffected by this check.

## Pre-proof assessment

The statement has a plausible complete mechanism and a real increment over
the C(0)!=0 endpoint: singular smooth-domain resonance plus finite-power
Wronskian transfer, with an additional distinct-(2,4) exclusion. The highest
risks are scalar smooth sufficiency/derivative convergence; full off-shell
cosine correction and F4/F6; and confusing the endpoint formal phase with
off-zero phase or the normal order with total radiation order. These are
unpaid checks here, not inferred correctness. This record will not be edited
after the proof is opened; later findings belong in REPORT/GAPS.
