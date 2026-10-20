# Analytic-wall cycles on the complete fixed initial disk

AUTHOR_RESEARCH. This is the requested further test of the corrected
physical Cauchy transfer, within the same activation and alternative.
It preserves 0002--0005 and does not promote a coordinator proposal.
It gives actual initial cycle representatives, and distinguishes the
remaining integrated source-domain obligation from that initial problem.
It does not prove a new exterior field domain.

## 1. Fixed data and permitted source domain

Write O_old for the complete labelled old actual-field atlas, including
A0, T, G, A1, the old and new leaf charts, and the Goursat/Hartogs charts
and their proved open matches. This notation means the specified charts
with their actual labels; it does not assume their projections are a
globally univalent domain if an unproved overlap is encountered.

Every construction below uses compatible chart restrictions already paid
in the original complete graph and N proofs. A small collar of the real
artificial walls is a subset of this atlas, not a replacement for it.
The arbitrary smooth D is not complexified. Only P and the already
holomorphic actual fields are used at complex source points.

For the kernel in this note write

    q(Z,S)=(S-Z).(S-Z),  R^2=q,
    eta_sigma=Phi_sigma i_grad U_sigma vol
              -U_sigma i_grad_S Phi_sigma vol,
    Phi_sigma=exp(sigma i kappa R)/(4 pi R).

The bilinear square and the Hermitian norm are different. The source
cycles introduced below represent U as a function of Z. They are not
the original Xi cycle, whose complete period at Y* remains -U^G.
They do not replace its prescribed boundary or its carried root R_mu^N.

## 2. A complete initial wall representative at every real rim

The compact real shell W={-lambda<=P<=0} is separated from Dbar,
has nonzero real gradient, and has actual physical analytic collars.
Consequently choose one strictly positive epsilon so that

    W_epsilon={-lambda-epsilon<=P<=epsilon}

is still in the real fluid, all its levels are regular and surround D,
and a complex neighborhood of it has the actual physical fields.
These auxiliary integration surfaces do not alter any fixed mu,
inner disk, target interval or original wall. Their existence follows
from the already paid compact real collar.

Fix a real point Z on any original Gamma_mu. The two complete closed
surfaces Gamma_{mu-epsilon} and Gamma_{mu+epsilon}, with their outward
orientations and positive distance roots, give

    C_sigma,mu-epsilon(Z)=p_sigma(Z),
    C_sigma,mu+epsilon(Z)=p_sigma(Z)-U_sigma(Z).

Thus the complete oriented shell boundary

    Gamma_{mu-epsilon}-Gamma_{mu+epsilon}

has Green period U_sigma. Both terms of eta occur on both surfaces.
This is a full, root-lifted, closed representative; no open wall patch
or omitted vanishing cycle is used. The strict separation from Z gives
a complex target ball on which its period equals the actual U_sigma.
Uniform compactness gives finitely many such balls for all mu and all
real rim points. The identity holds on open sets, including all traces.

Equivalently the exterior Cauchy germ at the rim is represented by
p_sigma minus this shell period. This keeps the incident plane and
the full Cauchy jump. The uncorrected raw difference on the far planar
boundary is still zero, as established in 0004; it cannot be used there.

## 3. Actual complete soft-shell representatives beyond the real collar

Here the available source domain is substantially larger than that small
collar. Use exactly the original positive cap parameter e, including its
paid finite refinement, and the original function

    theta(X)=(b-|X*-X|+sqrt((b-|X*-X|)^2+e^2))/2,
    F_tau(X)=X+i tau theta(X)t,  0<=tau<=1.

SRC_004 lines2815--2908 pay F_tau(W) in compatible old actual charts,
with a strictly positive source buffer. There is no unknown new-domain
analytic norm in this assertion.

After decreasing only the auxiliary epsilon, the complete compact
F_tau(W_epsilon) remains in those same charts, for every tau. Indeed
F_tau is continuous on a fixed neighborhood of W, X* is separated
from that neighborhood, and the old compact image has positive margin.
This is a thickening of an integration shell within the old atlas,
not an enlargement of a claimed continuation domain.

There is a useful strict estimate that keeps every source, not merely
an axial center. The scalar function h_e(a)=(a+sqrt(a^2+e^2))/2 obeys

    0<h_e'(a)<=L_e:=(1+b/sqrt(b^2+e^2))/2<1   for a<=b.

Since X -> |X*-X| is globally 1-Lipschitz,

    |theta(S)-theta(X)|<=L_e |S-X|.

For real S,X, therefore,

    Re[(F_tau(S)-F_tau(X))^2]
       =|S-X|^2-tau^2|theta(S)-theta(X)|^2
       >=(1-L_e^2)|S-X|^2.                              (A)

For every X in the ORIGINAL W, let

    C_tau=F_tau(Gamma_{-epsilon})
             -F_tau(Gamma_{lambda+epsilon}).

At the target Z=F_tau(X), (A) gives a strictly positive kernel margin
on this complete closed cycle, uniformly in X and tau. The root is
the continuation of the positive real root under F_tau, equivalently
the root with positive real part. No seam crosses q=0.

The exact Green identity on the real three-chain F_tau(W_epsilon) is

    integral_C_tau eta_sigma(Z,S)=U_sigma(Z).             (B)

For clarity, (B) is justified at its evaluation pole rather than assumed
from a formal deformation with a moving target. Delete a small real ball
about X from W_epsilon. On its F_tau image the form is closed, and (A)
keeps the original root off zero. Stokes equates the outer cycle period
to the small sphere period. Near X,

    F_tau(X+rho omega)-F_tau(X)
      =rho J_tau omega+O(rho^2),
    J_tau=I+i tau t (grad theta(X))^T.

The first Green term on that small sphere is O(rho). The singular part
of the second has limit U_sigma(Z) times the integral of

    i_w vol /(4 pi (w.w)^(3/2))

over the linear image J_tau(S^2). Its real quadratic part stays positive
through J_s, 0<=s<=tau, by (A). This closed-form flux is therefore the
same as on the real unit sphere, namely 1. This proves (B), with the
displayed positive sign, for both phases. It also keeps the outgoing
or sharp incoming label: root reversal is never used.

Here is an explicit positive target-radius certificate for (B).
Let a>0 be the real distance from W to the two auxiliary wall boundaries,
and let

    m_q=(1-L_e^2)a^2,
    M=max {|F_tau(S)-F_tau(X)|:
            S on either auxiliary wall, X in W, 0<=tau<=1}.

Choose r>0 with 2 M r+r^2<m_q/2. The fixed cycle C_tau then defines a
holomorphic Helmholtz period on B_C3(F_tau(X),r), with the original root
given by the near-one ratio. At a fixed tau, the real image F_tau(W)
is maximally totally real: det J_tau=1+i tau t.grad theta is nonzero.
Equality (B) on its interior gives equality on the actual open overlap
by the holomorphic identity theorem. Boundary X follow by the auxiliary
thickening. This is a paid initial representation, not just pointwise
interpolation or an unproved exterior-germ formula.

The whole original soft cap is included (tau=1), for every mu.
Every unchanged rim is included by its actual decreasing tau at its
real base point in Gamma_mu. This construction uses the complete old
soft-shell atlas, including its non-T leaf charts; it is not confined
to a deliberately thin real-wall collar.

All mu are covered by these same two auxiliary bounding surfaces.
For intermediate level differences, the three-chain between their
F_tau images gives the exact common-side cancellation. If a patch
decomposition is used, the sides of
[tau_0,tau_1] x patch have their ordinary opposite orientations.
Both U labels and roots are identical on each shared side.

## 4. Complete initial N-modified disk, including its planar part

The preceding two-wall representative does not by itself cover every
point of the N strips or the exterior planar face. Claiming that it did
would discard part of the fixed disk. Those remaining compact source
sets and all the N connecting tracks are already paid by the full
SRC_004 lines3604--3740 construction in T, A0 or its actual E_t/leaf
collars. No new source chart is needed for this INITIAL-time fact.

One can concretely complete a finite initial period atlas as follows.
For each of a finite family of compatible old balls B(c_j,4r_j) covering
these sets, take the fixed real affine sphere

    S_j={c_j+r_j omega: omega in R^3, |omega|=1}

with its outward real orientation. Its entire closed real ball lies in
the known complex old chart. At Z=c_j the root is the positive scalar
r_j. For |Z-c_j|<r_j/8,

    |q(Z,S)-r_j^2|<=2r_j|Z-c_j|+|Z-c_j|^2<r_j^2/2.

Thus S_j has a single fixed root lift on that whole target ball and its
complete Green period is U_sigma(Z). The same small-sphere flux proof
as above applies, or ordinary real Green on the affine real ball
followed by holomorphic identity. The center c_j may be complex;
the field and its derivatives are known on the entire ball.

Choose the finite balls so their r_j/8 target balls cover every remaining
initial point, jointly in mu and the N parameters. This is possible by
first taking a ball about each point and then compactness. On each used
overlap the represented fields equal the already matched actual U;
therefore the two periods agree on a full-dimensional open overlap.
On overlaps with (B), the same equality gives the same field label.
No field is glued merely from equal values at a center.

This gives initial complete closed period representatives on a finite
open cover of the ENTIRE fixed inner disk, for BOTH phases and all mu.
They represent the corrected exterior germ as p_sigma minus those
periods. They retain the real-rim jump and have explicitly positive
initial kernel margins.

Crucial exclusion: these small spheres are FIXED in already paid old
charts. Translating one with a future target would require U on its
entire translated source sphere; that has not been asserted. Their
construction does not prove any new interval. Nor is an atlas of local
field-representing cycles the original entire Xi carrying history.

## 5. The proposed level-preserving horizontal vector and its limits

For a source constrained to Sigma_a={P(S)=-a}, put n=grad P(S), w=S-Z.
At a regular source define the Hermitian projection

    Pi_n=I-conj(n)n^T/|n|^2,
    d^2=w^T Pi_n conj(w)
       =|w|^2-|w.conj(n)|^2/|n|^2.

When d>0 the exact tangent horizontal vector is

    V=(w.Z') Pi_n conj(w)/d^2.                            (C)

It satisfies n.V=0 and w.V=w.Z', so dP(S)/dB=0 and dq/dB=0.
Its norm satisfies

    |V|<=|w| |Z'|/d.                                    (D)

At a REAL source and a NONREAL q-zero target, write w=x+i y.
Then x perpendicular y and |x|=|y|=J>0. For the real unit normal,
|w.n_hat|^2<=J^2, so d^2>=J^2 and (D) yields exactly

    |V|<=sqrt(2)|Z'|.

This verifies the coordinator's real-source calculation, without
extending that constant to complex sources.

For a quantitative complex-source test let

    chi=n.n,  tau_n=|chi|/|n|^2.

At q=0 decompose w=c n+u, with u Hermitian-orthogonal to n and
|u|=d. If t_0=d/|w|, the null identity implies

    tau_n(1-t_0^2)<=2t_0+t_0^2,
    tau_n<=4t_0.

Thus d>=tau_n |w|/4. More generally, if
|q|/|w|^2<=tau_n/2, the same calculation gives
d>=tau_n |w|/8. In a region where tau_n>=tau_*>0 and w!=0,
(C) near this small-q region has bound 8|Z'|/tau_*.
A smooth cutoff equal to one nearer q=0 and zero away from this
region allows other safe parts of the cycle to stay fixed.

These inequalities are genuine source-motion estimates. They also show
what has to be bounded: at complex sources the denominator can vanish
when w is proportional to n. At a nonzero null w this requires chi=0.
At w=0 there is a diagonal incidence regardless of chi.
Neither the complete old atlas nor real regularity of P rules out
these configurations on an arbitrary deformed complex level cycle.
The fields may nevertheless continue there; failure of this inverse
does not establish a singularity of U.

## 6. Apply the motion test to the actual fixed cap

At the unchanged axial cap point for each mu,

    Z_mu(y)=A+h_mu nu+i y t,  0<=y<=theta_e(A+h_mu nu),
    0<h_lambda<=h_mu<=h_0<b,
    theta_e(A+h_mu nu)=(h_mu+sqrt(h_mu^2+e^2))/2>h_mu.

Start, for example, with the actual complete inner wall
Gamma_{mu+epsilon}, at the real endpoint y=0. Its Cauchy period is
p_sigma-U_sigma, so its initial exterior root and density are paid.
There is no diagonal S=Z_mu(y) on Sigma_{mu+epsilon} along this height
path. At y=0 the levels differ. For 0<y<b the original terminal
direction identity gives

    Im P(Z_mu(y))=4 C0 y(b^2-y^2)!=0.

The cap height is less than b by the original e bound. Hence the
compact path stays off that complex level. This is an actual favorable
test, not a generic-position assumption.

If one restricts to a small noncharacteristic complex collar of the
real level, (C) can consequently be used with a cutoff near q=0.
For a trajectory staying in a compact subcollar with tau_n>=tau_*,
its accumulated displacement is bounded by

    length(S)<= (8/tau_*) theta_e(A+h_mu nu).              (E)

For the prescribed postinitial translation of ANY disk point the
corresponding target-length budget is

    L_I=integral_b^(b+2R_g) sqrt(1+|x'(B)|^2) dB,
    length(S)<= (8/tau_*) L_I,                            (F)

provided the same nondegeneracy bounds actually hold along that
trajectory. Here x' is the derivative of the fixed nested root;
no target or interval is changed.

The actual input gives a positive collar but gives no inequality
making (E) or (F) smaller than its available source clearance. In
particular the initial cap height is greater than h_mu; it is not a
quantity tending to zero with the cap refinement e. A sufficient
small-collar estimate cannot be closed by saying merely that e is
small. This is an unpaid estimate, not a proved escape of the cycle.

## 7. Preserve and test the COMPLETE old atlas

The failure to close a small-collar estimate is not the mechanism
decision for the full atlas. Sections3--4 already exploit the larger
paid soft graphs and every actual N chart to pay the entire INITIAL
field-period atlas. What they do not provide is a level-preserving
source cycle on Sigma_a throughout the requested future history:

* A soft-graph source S=F_tau(X), X in Gamma_a, generally has
  P(S)!=-a. On its axial part with 0<tau theta<b, the displayed
  imaginary-part formula is nonzero. Consequently that already
  constructed cycle cannot be inserted into (C) as a cycle on Sigma_a.
* N's null shear and parameter relocation preserve their carried q_Y,
  not P(S). Their paid field charts remain available, but the theorem
  does not supply a homology of an entire Sigma_a cycle into their
  intersection with Sigma_a.
* Goursat and Hartogs construct actual ambient germs. They do not,
  merely by that construction, supply a lifted integral-cycle
  representation on Sigma_a through a prescribed kernel incidence.
  The initial local spheres above are one explicit representation;
  they do not convert to level cycles without another chain argument.

There is also a direct whole-soft-cycle clearance test, without imposing
P preservation. For a fixed C_tau in section3, a future target
Z=F_tau(X)+Delta has

    q(Z,S)=q(F_tau(X),S)-2(S-F_tau(X)).Delta+Delta^2.

Its paid strict margin is therefore retained when

    2 M |Delta|+|Delta|^2<m_q.                            (G)

This is an actual finite-radius continuation of the represented germ,
using fixed sources throughout the complete old atlas. It contains
the initial neighborhood already paid above. No comparison of (G)
with the whole fixed I, or with the complete old atlas complement,
has been established. Taking epsilon small makes its certified margin
smaller; it does not pay a finite missing target displacement.

For arbitrary motion through O_old the precise stronger certificate
would be a finite sequence of source-cycle stages, with actual chart
labels and closed transition chains. At every stage the sources and
the transition chain must lie in the union of the complete old paid
charts, q must have a consistent positive margin on its lifted chain,
and the integrated motion must fit the available chart clearances.
If (C) is used, its complex-source denominator must also be controlled.
These are checks on the WHOLE cycles, their sides and all mu, not on
one selected source point or on the target alone.

The present test has constructed the initial representatives, including
the real-rim jump and the entire modified disk. It has not constructed
that finite future sequence. No source-atlas inclusion for such a
sequence follows from the listed old charts, (C), or their positive
individual radii. There is no universal no-go claim: other full-atlas
cycles, motions, or analytic-domain continuations remain possible.

## 8. First unpaid line and exact scope

For the corrected transfer, the first unpaid line after these explicit
initial constructions is:

    Continue the initial actual exterior-period atlas over the ENTIRE
    prescribed K_in^tr by compatible complete lifted cycles supported
    in paid actual-field charts (or prove an actual new analytic domain),
    retaining every jump, both phases, all mu and positive margins.

Neither the local horizontal formula nor the real sqrt(2) bound pays
this line. On the level-preserving version, even an all-cap initial
Sigma_a cycle family must be supplied; the soft-shell and local-sphere
representatives do not silently supply it.

The physical compatibility is used in the real wall identity and the
actual open matches in (B). It has not supplied a NEW-domain or
factorial-radius improvement here. On Q, U=PH still leaves H|Q as
input. The gradient density carried by (C) is known only wherever the
actual old field is already defined; Q-zero does not provide a closed
transport equation for it.

No new complete-class interval, useful same-Q middle, T_QN or general
CB result follows. The known original complete interval remains
[b,b+s_tr]. The exact original nonzero -U^G compensation and all
product boundaries in 0004 are unchanged.

## 9. Dependencies and reproduction

Use SRC_004 lines2743--2976 for the original full Green form, real wall
calibration, whole soft-shell source atlas and root labels; lines
3604--3740 for the complete paid N homotopies, and3742--3867 for B/O.
Their full inline dependencies were read and reconstructed in0001.
The real interior/exterior signs and jump are derived in0004.

Reproduce (A) by the scalar derivative bound, (B) by deleting the
evaluation ball and computing its flux, (C)--(F) by the Hermitian
projection calculation, and (G) by expanding the bilinear square.
These are symbolic author derivations, not numerical certificates or
an independent verifier return. No external analytic-domain theorem
has been imported.
