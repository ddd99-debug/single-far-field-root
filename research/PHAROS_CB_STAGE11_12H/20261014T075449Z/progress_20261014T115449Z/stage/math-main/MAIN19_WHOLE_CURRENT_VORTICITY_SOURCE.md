# MAIN19 — a full spatial vorticity test with its actual source defect

2026-10-14. Main AUTHOR_UNVERIFIED. This is a new concrete global spatial
test to scrutinize, not a new accepted N producer. It keeps the original
unit plane, original shell field, both walls and all unclassified zeros.
No numerical computation, additional measurement, physical deformation
or theorem submission is involved.

## 1. What is already paid, and the different question

Accepted e1a550f65eb9c368 already proves that EVERY nonzero component of
the actual nested shell field has a nonzero phase period. Its proof also
shows that fixed-loop linearization supplies no new control moment.
Those statements are not rediscovered here. Its statement and complete
Part II sections1--4 were freshly read before this test, and its identity
was included in the current 38-fact binding.

The question here is quantitative and spatial: can the complete current
be paired with its actual vortex distribution and with the SAME canonical
forced response, rather than differentiated around a fixed phase loop?
The calculation below produces explicit regularized identities and
computes the complete regular-wall contribution. It deliberately leaves
the unclassified critical contribution, rather than assuming that phase
vorticity has the same stratification as the amplitude measure.

## 2. Exact compact-current identity without any nodal excision

Write U=u+i v on the closed original shell Omega, S=u^2+v^2 and
J=u grad v-v grad u. The letter v in this section is Im U only; the
forced response will be denoted w in section5. Direct differentiation
gives div J=0. U vanishes on both complete walls. In a wall collar,
U=n Q(y,n) for a smooth complex Q, whether or not Q(y,0) vanishes.
Consequently J=n^2 Im(conjugate(Q) grad Q). It and its first derivatives
vanish at the wall. The zero extension J0 is compactly supported C1,
has distributional divergence zero, and has no interface source.

For epsilon>0 set, on Omega and then zero outside,

 beta_e=J/(S+epsilon^2),
 omega_e=curl beta_e.

For fixed positive epsilon the same wall factor makes beta_e a compact
C1 vector field. All identities below thus hold across both walls.
Inside Omega the elementary cross-product calculation is

 curl J=2 grad u cross grad v,
 grad S cross J=2S grad u cross grad v,

and hence

 omega_e=1_Omega [2epsilon^2/(S+epsilon^2)^2]
                              grad u cross grad v.       (19.1)

There is no extra surface delta at positive epsilon. Nothing has been
removed near any zero of U or q or r.

Let N=(-Delta)^(-1) be convolution with 1/(4pi|x|), and put
A=curl N J0. Distributionally

 curl A=curl curl N J0=grad N div J0-Delta N J0=J0.        (19.2)

The convolutions and integrations by parts are legitimate for this
compact C1 current: the Newton singularity is locally integrable, its
first derivative is locally integrable, and the resulting fields decay
at infinity. Equivalently mollify J0, establish (19.2) for the smooth
compact current, and pass in local Sobolev norms. Pairing with the
compact beta_e yields the exact FULL-shell identity

 integral_Omega |J|^2/(S+epsilon^2)
                = integral_R3 A dot omega_e.             (19.3)

The left side increases to integral_Omega mu, where
mu=|J|^2/S off the zero set and zero there. It is bounded by
integral |grad U|^2. Moreover integral mu>0: if J vanished everywhere,
one nonzero interior patch would have constant phase, which by accepted
actual-fluid continuation contradicts the unit plane at infinity.
Thus

 lim_(epsilon->0) integral A dot omega_e
                         = integral_Omega mu >0.         (19.4)

Equation (19.4) proves existence of THIS scalar pairing limit. It does
not by itself prove weak convergence or bounded total variation of the
entire vector distributions omega_e. In particular it is not permission
to discard their critical-stratum part.

## 3. The wall term survives the regulator

Fix a compact noncritical patch of either original wall and use n>=0
inward into the shell. In that patch Q is nonzero and has a smooth local
argument theta. Even when U changes its real sign across a regular sheet,
the ordinary gradient of its phase off the sheet is grad theta. Here

 beta_e=F_e grad theta,
 F_e=n^2|Q|^2/(n^2|Q|^2+epsilon^2),
 omega_e=grad F_e cross grad theta.                     (19.5)

For a one-sided wall collar, F_e tends to 1 in its interior and to 0
outside the shell. Its distributional derivative therefore converges
to n_in delta_wall. Tangential derivatives have zero distributional
limit. This follows directly by integrating F_e against a derivative
of a compact test and applying bounded convergence; alternatively the
normal integral of partial_n F_e tends to one. Formula (19.5), tested
with the full smooth coefficient grad theta, gives the local limit

 omega_e -> (n_in cross grad_Gamma theta) dS.             (19.6)

At the inner wall n_in=nu_-, theta|wall=arg q. At the outer wall
n_in=-nu_+, theta|wall=arg(-r), whose gradient equals grad arg r.
Thus the two actual wall contributions, with their correct opposite
normals, are

  nu_- cross grad_Gamma- arg q,
 -nu_+ cross grad_Gamma+ arg r.                          (19.7)

These are defined only where the indicated conormal is nonzero. No
division is made at a critical wall point. The amplitudes cancel in
this vorticity limit; there is no factor |q| or |r| in (19.7).
Mistaking it for the already accepted amplitude measure would give
the wrong object and omit this complete wall term.

On a compact regular INTERIOR nodal sheet U=n Q with signed n,
F_e tends to one on both sides. Its full distributional derivative
there tends to zero. Therefore such a sheet contributes no delta to
omega_e. The two one-sided layers cancel, unlike the positive amplitude
measure whose two sheet contributions add. This is a signed vorticity
statement, not a positive-density estimate.

## 4. Transverse interior zeros and the remainder that stays

At an interior zero where grad u,grad v are independent, use (u,v,s)
as coordinates along a smaller tube about the zero curve. In two-form
notation (19.1) is

 d beta_e=2epsilon^2/(u^2+v^2+epsilon^2)^2 du wedge dv.

Its integral in the normal (u,v) plane is exactly 2pi, since
2epsilon^2 int_0^infty 2pi r/(r^2+epsilon^2)^2 dr=2pi.
Scaling (u,v)=epsilon(x,y), the tail outside any fixed disk tends to
zero and the integral is uniformly bounded. Testing smooth compact
forms therefore proves on this tube

 omega_e -> 2pi t_Z H1|Z,
 t_Z=(grad u cross grad v)/|grad u cross grad v|.         (19.8)

The orientation in t_Z carries the sign. Higher-order zeros, tangencies,
wall-critical divisors and accumulations do not satisfy this argument's
coordinate hypothesis. No global vortex classification has been proved.

Choose any FINITE family of such regular curve patches, regular interior
sheets and noncritical wall patches, with smooth nonnegative weights
chi_j summing to chi<=1. Equations (19.6)--(19.8) evaluate every term
lim integral chi_j A dot omega_e exactly. The identity (19.3) retains
the remaining term

  R_chi=lim_(epsilon->0) integral (1-chi) A dot omega_e
       =integral mu-sum_j lim integral chi_j A dot omega_e. (19.9)

This scalar limit exists for each such fixed finite family, by (19.4).
It has NO established sign and no asserted smallness as the patches
expand. The support of the remaining regulator also includes uncovered
ordinary points; their contribution tends locally to zero, but passage
through every critical stratum still needs a genuine estimate. The
positive number in (19.4) may not be assigned solely to (19.8).

## 5. Insert the actual canonical forced response, with full source

Now let w be the SAME actual response to f_a, Lw=-f_a, with complete
zero inner trace, outer trace t, and outgoing continuation in G_-.
Use the literal all-H1 source scope of the N04 candidate; its full
proof, not a new fact, establishes this entrance. Define

 C=w grad conjugate(U)-conjugate(U) grad w in Omega,
 C0=1_Omega C.

This is L2 and compactly supported after extension. In the interior,
div C=f_a conjugate(U). Its normal flux is zero at the inner wall and
t conjugate(r) at the outer wall. Its tangential trace is zero on both
walls, because U=0 and grad U is purely normal there. The full weak
distributional identities are therefore

 D:=div C0=1_Omega f_a conjugate(U)-t conjugate(r) delta_Gamma+,
 curl C0=2 1_Omega grad w cross grad conjugate(U).         (19.10)

They can be proved by testing the actual H1 equation and approximating
w in H1; no unproved strong normal derivative of w is required. The
outer trace in the divergence is essential. The curl has no wall delta
because the tangential component just identified is zero. D has total
mass zero, consistently with F_a(U)=0 and the full outer conormal
compatibility. Zero total mass is not D=0.

Put A_w=N curl C0 and V_w=-N D. The elementary full-space decomposition
is, in distributions and local Sobolev spaces,

 C0=curl A_w+grad V_w,
 V_w=N(t conjugate(r)delta_Gamma+)-N(f_a conjugate(U)).   (19.11)

Indeed applying -Delta to the first expression and using
curl curl C0=grad div C0-Delta C0 proves equality; the Newton
construction has the indicated decay and contains no additional
harmonic field. Fourier multipliers give the same exact identity.
The compact L2 current makes both its longitudinal and solenoidal
projections well defined; no finite shell mode is deleted.

For every positive epsilon, integration by parts against beta_e gives

 integral C0 dot beta_e
     = integral A_w dot omega_e - integral V_w div beta_e. (19.12)

All pairings in (19.10)--(19.12) are complex bilinear. beta_e is real
and compact; no conjugation or real-part sign is implicit. Also

 div beta_e=-J dot grad S/(S+epsilon^2)^2               (19.13)

inside Omega, with no positive-epsilon surface delta. Equations
(19.10)--(19.13) specify the complete actual source and longitudinal
load of this test. In particular replacing C0 by a divergence-free
current would remove BOTH a volume source and the unknown outer trace.

## 6. Concrete next proof issue

The potential attraction of this test is that (19.4) sees actual spatial
vorticity rather than a fixed-loop derivative, and (19.10) isolates a
full source coupling in the same physical response. What is not paid is
a control of the signed critical/wall vorticity pairing and of the
longitudinal term in (19.12) by an independent source quantity with the
needed sign. The positive amplitude classification does not give a
vector-vorticity classification; regular-sheet and wall behavior already
show the difference explicitly.

A useful continuation must either bound these complete terms from the
original q/r and plane, or show by an exact same-source calculation why
this particular test is dependent. Merely proving a nonzero period or
deleting R_chi would repeat or overstate the accepted result. No such
bound, dependency verdict for the complete test, or N exclusion is
asserted here. Native overlap searches and the precise accepted period
scope are recorded in control/MAIN19_VORTICITY_*SEARCH.json.
