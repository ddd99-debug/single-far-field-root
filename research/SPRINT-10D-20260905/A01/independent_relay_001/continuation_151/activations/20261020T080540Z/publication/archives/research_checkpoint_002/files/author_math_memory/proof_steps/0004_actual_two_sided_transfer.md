# Substantive alternative: complete physical two-sided Cauchy transfer

AUTHOR_RESEARCH. This is an exact test and one corrected evaluation of a
specified transfer on the SAME fixed inner disk. It proves no new physical
field domain. It uses no interior spectral inverse.

## 1. Data, signs and the actual interior identity

Use the original positive real distance root at real evaluations. Set

    Pi_sigma = D_sigma p_sigma-S_sigma(partial_nu p_sigma),
    R_sigma  = -Pi_sigma-S_sigma gamma_sigma,
    Z_sigma  = p_sigma-S_sigma gamma_sigma,
    T_sigma  = p_sigma+R_sigma.

These are evaluation formulas, not automatically a common continued germ.
The original fundamental solution satisfies
(Delta+kappa^2)Phi_sigma=-delta. The bounded-domain plane Green identity is

    Pi_sigma=0 outside Dbar,       Pi_sigma=-p_sigma inside D.       (1)

For the actual scattered field w_sigma=U_sigma-p_sigma, its exterior
traces are (-p_sigma, gamma_sigma-partial_nu p_sigma). Apply Green to the
real exterior truncated by a large sphere. The matched outgoing, or sharp
incoming, sphere term tends to zero. With a target in D there is no
evaluation pole in the exterior region, and hence its complete boundary
Cauchy integral is zero:

    0=-D_sigma p_sigma-S_sigma gamma_sigma
        +S_sigma(partial_nu p_sigma).

Using (1) gives the ACTUAL identity

    S_sigma gamma_sigma=p_sigma inside D.                         (2)

It holds for each original phase separately, without solving any interior
Dirichlet problem. At compact real interior subsets the original kernels
have positive clearance. The complex identity theorem extends (2) to
their actual kernel neighborhoods, and its germ has the entire extension p.
This is the INTERIOR evaluation branch. It is not the exterior branch.

The exact table is:

| evaluation | exterior | interior |
|---|---|---|
| Pi_sigma | 0 | -p_sigma |
| S_sigma gamma_sigma | p_sigma-U_sigma | p_sigma |
| R_sigma (full scattered Cauchy evaluation) | U_sigma-p_sigma | 0 |
| Z_sigma (simplified total evaluation) | U_sigma | 0 |
| T_sigma (plane plus full scattered evaluation) | U_sigma | p_sigma |

Thus even the two candidate interior total evaluations differ by the
nonzero plane term: T_sigma-Z_sigma=-Pi_sigma. Dropping that difference
would lose precisely the original plane compensation.

The simplified zero extension has value trace zero on both sides of the
real D wall. Its exterior minus interior normal derivative is gamma_sigma:
the interior branch of S gamma has derivative partial_nu p, whereas the
actual exterior derivative is partial_nu p-gamma. These are one-sided
real traces; smooth D does NOT supply a holomorphic common wall chart.

## 2. Physical kernel root domains cannot connect these real evaluations

This auxiliary test uses q_D, not the carried q_Y. On the root cover
R_D^2=(S-Z)^2, define the source two-form

    Omega_D(Z,S) = i_(S-Z) dS_1 wedge dS_2 wedge dS_3 /(4 pi R_D^3).

It is closed in S, by the direct divergence calculation
3/R_D^3-3(S-Z)^2/R_D^5=0. Along a target displacement, its derivative is
minus the Lie derivative in the same constant source direction, hence
an exact source differential. Therefore its integral over the closed
real Gamma_D is locally constant along any root-free path carrying one
continuous global source-root lift.

At a real exterior target with positive roots this integral is 0.
At a real interior target with positive roots it is 1, by the ordinary
flux formula; a global root reversal makes the latter -1, not 0.
Consequently no such root-preserving path connects the exterior
evaluation component to either real interior sheet.

This is independent of genus and does not assert that a field cannot
continue across a kernel incidence. It shows exactly why the interior
formula cannot be substituted by an unspecified path in a root-free
layer domain.

## 3. The COMPLETE artificial Cauchy data give a shell projector

Let Omega_mu={P<-mu}, Gamma_mu=partial Omega_mu, and keep both traces of
the original U_sigma on every wall. Define its raw positive-root Cauchy
evaluation

    C_sigma,mu(Z)
      = integral_Gamma_mu [Phi_sigma partial_nu U_sigma
                           -U_sigma partial_nu Phi_sigma].

For real Z outside Omega_mu, the shell between D and Gamma_mu has no
evaluation pole. Its Green identity gives

    C_sigma,mu=S_sigma gamma_sigma=p_sigma-U_sigma.                (3)

For real Z in Omega_mu outside D, the same identity has one pole:

    C_sigma,mu-S_sigma gamma_sigma=U_sigma,
    C_sigma,mu=p_sigma.                                           (4)

Both C_sigma,mu and p_sigma are real analytic throughout Omega_mu:
their source wall is separated from every interior target. Since
Omega_mu is connected, equality extends from the nonempty fluid shell
to all its real interior. It then extends to the actual complex
interior evaluation germ. No D-interior regularity of U was used.

For mu_1<mu_2, subtraction gives the exact REAL evaluation law

    C_sigma,mu_1-C_sigma,mu_2
       = U_sigma in Omega_mu_1 \ closure(Omega_mu_2),
       = 0 outside closure(Omega_mu_1),
       = 0 inside Omega_mu_2.                                    (5)

Thus the complete two-wall data produce the shell Cauchy projector.
They do not produce a globally holomorphic field equal to U.
Every wall is in the physical fluid, so U has a genuine ambient
analytic collar there. In that collar the difference between the
continued interior and exterior Cauchy germs is exactly

    [C_sigma,mu]_int - [C_sigma,mu]_ext = U_sigma,                  (6)

as an equality on FULL complex open sets. Differentiating gives the
full normal and tangential Cauchy difference too. At mu=0 the value
trace vanishes on Q, but the full ambient germ in (6) does not vanish.
For mu>0 the value term is generally nonzero and is retained.

## 4. Instantiate the proposed transfer on the fixed disk

The object is the complete D_mu,in of N/B/O, not a substitute cap. Its
prescribed boundary is the translated circle rho=L/2, including the
strip transitions. At B=b choose the unchanged positive-xi point

    p_plus: xi=L/2, eta=0,
    v_mu^N(p_plus)=A+h_c nu+(L/2)t.                                (7)

The two N strips have small xi-width near their positive/negative eta
meridians, so (7) is unchanged. By the definition of B/O's planar
annulus, it is outside every inner rim and hence outside Omega_0.
This is the SAME real point for every mu, with its prescribed carried
root R_mu^N; none of these carried roots are replaced by q_D roots.
It has an actual exterior open field neighborhood, supplied by B/O/A0.

Consider the explicit candidate transfer

    V_sigma = C_sigma,0-C_sigma,lambda

with both raw physical exterior evaluation roots at (7), then continue
that germ toward the inner disk. Equation (5) says V_sigma is identically
ZERO on a full neighborhood of (7). It therefore cannot match the
prescribed U_sigma field on the common open boundary neighborhood.

Why this is an actual contradiction to the candidate, rather than a
pointwise test: U_sigma is not identically zero in ANY physical exterior
open ball. Otherwise analytic identity through the connected exterior
would contradict its coefficient-one plane plus decaying scattered
part. In particular the full ambient germ at (7) is nonzero, even if
some pointwise field value happens to vanish.

The simpler proposed interior branch Z_sigma=0 fails the same required
open overlap. The full-Cauchy interior branch T_sigma=p_sigma also fails:
if U_sigma=p_sigma on that open overlap, the scattered field would vanish
in the connected exterior; its boundary trace -p_sigma on the nonempty
D wall is nonzero. This argument holds for BOTH original phases.

This is a concrete failure on the prescribed boundary at the INITIAL
time, for EVERY mu. It does not rely on estimating an unknown maximal
continuation domain or on a numerical example.

## 5. One corrected transfer: mixed branches plus the actual jump

Repair the zero shell-projector germ by selecting the interior branch
of the outer-wall evaluation, which has the entire continuation p,
while retaining the actual exterior branch of the inner-wall evaluation:

    V_sigma^corr
       = [C_sigma,0]_int - [C_sigma,lambda]_ext
       = p_sigma-[C_sigma,lambda]_ext.                            (8)

At (7), (3) proves V_sigma^corr=U_sigma on a full physical open ball.
Thus the corrected candidate DOES fix the initial boundary mismatch.
Its first unproved implication is now precise:

    the actual exterior germ [C_sigma,lambda]_ext admits compatible
    full-dimensional continuation on the ENTIRE fixed translated
    inner-disk history, with all actual jumps and positive compact margin.

Equation (8) does not prove this implication. By (6), changing that
exterior branch to the entire interior branch adds exactly U_sigma.
Subtracting the two wall identities only cancels correlated copies of
the same jump. It does not determine its continuation on a new domain.

A direct cut-free use of (5) is also explicitly limited. If the complete
real characteristic disk of Z lies in the real shell, both wall kernels
have their contraction roots and (5) continues U there. But the whole
disk then avoids Dbar, so this supplies only the already paid A0 branch.
If the disk does not lie in that shell, (5) alone does not select a
correct root branch or pay a cut correction.

At the original cap's unmodified axis, the height path
A+h_mu nu+i y t reaches the actual D contact at y=h_mu before reaching
theta_e>h_mu. That crossing is already paid by the old leaf chart.
For small y-h_mu>0 it enters the physical incidence cloud: in the
real section normal to t write the D wall near A as n=g(eta)<=0.
The contact equation is

    (h_mu-g(eta))^2+eta^2=y^2.

At eta=0 its left side is h_mu^2, and at fixed small nonzero eta it is
strictly larger. Continuity supplies two real wall incidences for y
just above h_mu, uniformly for h_mu in its compact positive interval.
Every fixed theta_e>h_mu requires crossing some of this interval,
whether or not the final cap point itself remains in the cloud.
Thus a root-free straight height continuation of the raw D layer cannot
justify even this already-paid source crossing. A new corrected branch
must keep its actual field continuation, not re-evaluate an uncut kernel.

The corrected formula (8) has not yielded a new contour with actual
analytic data, a new matching open domain, or an all-order bound for
the next missing slice. It retains precisely the unknown exterior
Cauchy germ rather than eliminating it.

## 6. Exact period and boundary bookkeeping on the WHOLE disk

Let C_mu denote B/O's paid complement, with

    Xi_mu^N=D_mu,in+C_mu.

On the known common ambient target window define P_in=integral_Din eta[U]
and P_C=integral_C eta[U]. The accepted complete identity is

    P_in + P_C = -U_sigma^G.                                     (9)

The corrected interior replacement must therefore carry

    P_jump = -U_sigma^G-P_C                                      (10)

on this INITIAL open window. Formula (10) does not define its continued
field on the missing source history. We do not claim P_in itself is
nonzero; the complete nonzero charge is (9), and the candidate already
fails by the open-boundary test independently of that issue.

For a plane replacement the correction is U_sigma-p_sigma. The entire
plane calibration on the original full class gives

    integral_Xi_mu eta[p_sigma] = -p_sigma.

Indeed the complete graph has plane period 0 by its original root
homotopy from a real wall with exterior target, while Z_out has plane
period p_sigma; use Gamma_g=Z_out+Xi+partial J^-.
This persists through N and the geometric translation because p is
entire and all original carried roots and complete sides remain.
It cannot replace the actual period -U_sigma^G.

For an interval [B_0,B_1], the exact product boundary of the fixed inner
disk translation is

    partial H_in = D_in(B_1)-D_in(B_0)-S_boundary.

The B/O complement has

    partial H_C = C(B_1)-C(B_0)+S_boundary.

Their root-lifted GEOMETRIC boundaries cancel. Stokes for the actual
Green form on H_in remains unlicensed until its source fields are paid.
The existence of H_C does not license that missing use.

At the initial target all mu comparisons retain the original N
correction:

    B_N = B_old+J_0-J_lambda,
    Xi_0^N-Xi_lambda^N = partial B_N.

Consequently (P_in,0-P_in,lambda)+(P_C,0-P_C,lambda)=0 on the paid
initial window. This relates the two corrections; it does not set
either absolute (9) to zero. The same argument applies to every
intermediate pair of mu levels with their induced shell orientations.

If the translation and mu products are written together with
orientation dB wedge dmu wedge orientation(D_in), their full boundary is

    (mu x D_in)|B_1 - (mu x D_in)|B_0
      -(B x D_in)|mu_1 + (B x D_in)|mu_0
      +(B x mu x partial D_in).

The last face cancels only with the identical complementary product;
all endpoint, mu and corner terms remain. This is an identity of the
actual fixed parameter maps, not a deletion of unpaid integrals.

## 7. Decision, scope and reproducibility

The direct two-wall evaluation candidate is false as a transfer of the
prescribed boundary field. Its single corrected version (8) matches
there but leaves the original exterior jump continuation as input.
Neither result asserts physical noncontinuation or refutes the D/K
hypothesis. No unknown analytic norm was used.

All displayed identities follow from the original real Green formula,
the complete frozen graph/root homotopies, the exact fixed B/O boundary
and holomorphic identity on already paid open sets. The physical
foundations are SRC_003 lines331-459; complete compensation is SRC_004
lines2488-2552; N is lines3604-3740; the unchanged annulus point and full
boundary labels are lines3748-3782 and3817-3835.

The known entire-class interval remains [b,b+s_tr]. This alternative
has supplied no new actual exterior field domain and no useful same-Q
middle. It has identified the exact nonzero jump/period that a future
transfer must genuinely continue.
