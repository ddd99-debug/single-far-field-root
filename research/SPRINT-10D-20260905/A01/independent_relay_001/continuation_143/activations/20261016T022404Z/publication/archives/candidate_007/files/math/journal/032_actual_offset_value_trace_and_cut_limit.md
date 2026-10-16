# Actual normal-offset value trace: vanishing term and surviving cut limit

AUTHOR_RESEARCH. This entry answers the specific next test in031 and the
six-hour confluence. It is not a new packet, competitor exclusion or claimed
global branch law. The complete incoming germ uniquely determines every
analytic continuation that exists. A moved value trace is NOT independently
specifiable physical loading. The calculation below always uses that same
actual field, on real fluid offsets where its values are already paid.

## 1. Actual offset and complete source identity

Let E be a fixed task-admissible smooth obstacle, u=p+s its actual total
field, p=exp(i kappa delta.v), and gamma=partial_nu u on Gamma. The normal
points from material into fluid. For sufficiently small epsilon>0 use the
entire parallel surface

 v_epsilon=v+epsilon nu(v), Gamma_epsilon={v_epsilon:v in Gamma}.

It lies in the actual fluid collar. Its outward normal at v_epsilon is nu(v),
and its area Jacobian is J_epsilon=det(I+epsilon S), with S=d nu on the
tangent plane. Write H=tr S. Smooth boundary regularity and the actual PDE
give, uniformly with each fixed finite number of source derivatives,

 f_epsilon:=u(v_epsilon)=epsilon gamma+O(epsilon^2),
 g_epsilon:=partial_nu u(v_epsilon)=gamma-epsilon H gamma+O(epsilon^2),
 J_epsilon=1+epsilon H+O(epsilon^2).                    (O1)

Indeed the boundary-coordinate Laplacian is partial_nu^2+H partial_nu+
Delta_Gamma at the wall. The zero value trace makes its tangential Laplacian
zero and yields partial_nu^2 u=-H gamma. No analytic regularity of E and
no arbitrary Cauchy trace is assumed.

For physical targets outside Gamma_epsilon the COMPLETE representation is

 u=p+D_epsilon(f_epsilon-p)-S_epsilon(g_epsilon-partial_nu p)
   =p+D_epsilon f_epsilon-S_epsilon g_epsilon+C_epsilon,
 C_epsilon=-D_epsilon p+S_epsilon partial_nu p.           (O2)

Here D uses the source-normal derivative of the original outgoing kernel.
The known plane term C_epsilon is zero on this exterior entry germ. It is
not discarded in a later prescription. In particular (O2) and its epsilon=0
formula define the same full physical germ on their common exterior.
Whenever that germ has analytic continuation, its continuation is unique.

Away from source incidence, direct differentiation at epsilon=0 gives

 d_epsilon(D_epsilon f_epsilon)|_0 = D_0 gamma,
 d_epsilon(-S_epsilon g_epsilon)|_0 =-D_0 gamma.          (O3)

The H gamma contributions cancel against the area Jacobian. Thus dropping
the moved value term loses an ACTUAL first derivative even before contact;
whether D_0 gamma itself happens to cancel globally is not assumed. Formula
(O3) does not imply an order-one integrated error when a target is incident.

## 2. The canonical distribution bound for the full value term

Use real source coordinates v=(a,h), h=v.b, in the same Wick convention as
023-024, and target y=(X,iT), T>=0. For h!=0 the prescribed kernel has

 Khat_h(T,xi)=i exp(i omega|h|)exp(sign(h)omega T)/(2omega),
 omega=sqrt(kappa^2-|xi|^2), Im omega>=0.                 (O4)

At h=0 take the symmetric average of the two boundary distributions, for
the kernel AND its normal-source derivatives. All actual surface measure
on h=0 is kept. Differentiating before taking those one-sided limits gives

 partial_h Khat_h=-(sign(h)/2)exp(i omega|h|)
                                      exp(sign(h)omega T).

Horizontal source derivatives multiply (O4) by -i xi. For any fixed bounded
T interval these distributions and every fixed finite T derivative are
uniformly tempered as h tends to0: the evanescent factors have modulus at
most1 in h and are oscillatory in T; the propagating factors are bounded
by exp(kappa T); the threshold 1/omega is locally integrable. Spatial
translation by the compact source coordinate a preserves the corresponding
uniform bounds against each Schwartz test function.

Hence source-normal derivatives of the canonical kernel, paired with a
target test function, are uniformly bounded for every real source in the
actual compact offset collar and every unit source normal. Combining this
fact with ||f_epsilon||_infinity=O(epsilon) and bounded source area proves

          D_epsilon^W f_epsilon = O(epsilon)             (O5)

in target distributions, uniformly on compact T intervals with any fixed
finite number of T derivatives. The implied seminorms are actual smooth
trace bounds from (O1) and the explicit kernel multiplier bounds. This proof
retains the complete two-variable source measure and includes planar patches,
degenerate sections and variable incidence. It does not differentiate a
nonintegrable pointwise formula across a cut.

This is the precise correction to a tempting pointwise inference. At a
nonreal incidence y-v=r, r.r=0, and r.nu!=0, q(v_epsilon)=-2epsilon r.nu+
epsilon^2. The pointwise product f_epsilon partial_nu Phi can be of order
epsilon^(-1/2) if gamma(v)!=0. That fact does NOT imply an order-one integral.
Equation(O5) proves that it vanishes distributionally for this actual real
normal-offset prescription. No pointwise uniform limit at moving incidence
is inferred from (O5), and no arbitrary transported complex cycle is covered.

The real-source transversality explains the issue. A zero complex tangential
gradient of q would make r a complex multiple of the real nu; its null square
would then force r=0. At tangential real rank one, rotate the complex phase
so the nonzero tangential component is real. The null equation forces the
normal component to have a nonzero perpendicular complex phase. In a flat
local model q=s+i c epsilon, the absolute estimate
epsilon integral |s+i c epsilon|^(-3/2)ds=O(sqrt(epsilon))
already defeats the pointwise-blowup inference. General variable contacts
need the distribution argument above; a flat estimate is not a global bound.

## 3. Exact surviving contribution from positive-area planar source sets

Although (O5) tends to zero, taking a real normal offset and then a canonical
cut value need not converge to the original SYMMETRIC canonical value.
This failure can be computed with the SAME actual density, without adding
any loading. Let

 A={v in Gamma:h(v)=0}, with its actual surface measure,
 sigma(v)=nu(v).b.

At almost every surface-density point of A, the tangential derivative of h
vanishes, so sigma=+1 or -1. This follows from differentiability and the
Lebesgue density theorem; it does not require A to be a union of open planar
patches. The parallel offset has h(v_epsilon)=epsilon sigma there, selecting
the corresponding ONE-sided source boundary value. The set where h!=0
keeps its original side for small epsilon, almost everywhere.

Let R be the negative-mass retarded kernel with

 Rhat(T,xi)=sinh(omega T)/omega,
 R(0)=0, R_T(0)=delta,
 [K]=K_0+-K_0-=iR,
 [partial_h K]=-R_T.                                    (O6)

All convolutions below are in the two horizontal target variables. A surface
measure on A is pushed to its identical horizontal point a. Uniform tempered
bounds from(O4) justify dominated convergence against every target test.
Using (O1), (O5) and (O6) gives the exact distributional limit

 lim_(epsilon down0)(D_epsilon^W f_epsilon-S_epsilon^W g_epsilon)
   =-S_0^W gamma -(i/2)R*(sigma gamma dS|_A).             (O7)

The signs in(O7) come from K_sigma-K_average=(sigma/2)[K]. The value term
vanishes; the extra term comes from the one-sided KERNEL selection in the
single layer, not from a free nonzero value loading. If A has zero surface
measure, this extra term is zero. In particular the smooth quartic reference
wall has zero two-dimensional measure in a real plane, so this particular
offset-limit term is absent for K. Absence of this term is not a global
continuation theorem.

The plane term in(O2) must also be kept. On A, partial_nu p=sigma partial_h p
and partial_nu K=sigma partial_h K, almost everywhere. Therefore

 lim_(epsilon down0)(C_epsilon^W-C_0^W)
       =(1/2)R_T*(p dS|_A)+(i/2)R*((partial_h p)dS|_A).

Combining both actual source terms yields

 lim_(epsilon down0)(u_full,epsilon^W-u_full,0^W)
   =(1/2)R_T*(p dS|_A)
       +(i/2)R*((partial_h p-sigma gamma)dS|_A).          (O8)

The full original p, its normal derivative, gamma and the source orientations
are present. The sharp is defined in three complex variables as
u^sharp(y)=conjugate(u(conjugate y)); its prescription is obtained by that
conjugation and T reversal, not by introducing another illumination.

For an ACTUAL obstacle with an open planar wall patch on h=0, the distribution
in(O8) is nonzero: its T=0 value is (1/2)p dS|_A, which is nonzero because
the original plane never vanishes. The same conclusion holds for any
positive-area A. It is not contradicted by agreement of all original real
exterior germs: by finite propagation this contribution vanishes on a
source-free incoming target patch whose small past disk misses A. The two
canonical evaluations differ after the cut. They are not both analytic
continuations of that common incoming germ. At T=0 this is also the familiar
noncommutation of a one-sided offset limit with taking a symmetric wall
trace; it is not physical nonuniqueness.

For the single-layer-only form in(O7), the limit correction need not be
declared nonzero without checking the actual signed measure sigma gamma.
The nonvanishing statement just made uses the FULL plane term in(O8).

## 4. Scope at the actual quartic difficulty

This computes the real normal-offset test, including all planar components.
It does not identify the genuinely transported complex cycle after005.
The normal-offset moved value term is small as a target distribution; a
pointwise kernel blowup cannot be cited as a nonzero integrated obstruction.
For a FIXED nonzero offset, (O3) still requires its actual value trace in
the full form. Its value is fixed by u, not a free physical parameter.

For the specific later glancing geometry028, no actual same-data wall through
the displayed inside-K point, nonzero gamma at that point, or relevant
planar source patch has been proved. None is silently assumed here. Thus
(O5)-(O8) supply NO new necessary condition on every equal-data D and no
new excluded class. They reject the proposed shortcut from a small physical
offset to a representation-independent canonical branch. The principal
unpaid quantity is still the actual finite transported full-cycle integral,
including its value trace and matched branch boundaries; it is not an
independently adjustable loading.

The first open arrow remains the actual post005 full zero-wall germ -> a
paid later full-source cycle/branch law with its own original-plane bound.
Local AS1 and the offset limit do not calculate that integral. No fresh
review is requested for this standard-kernel/actual-trace diagnostic.

Dependencies: complete actual kernel Fourier and cut computations023-024,
actual smooth exterior boundary regularity from C048 Appendix F, elementary
parallel-surface geometry and distributional dominated convergence. No new
external theorem, source replacement, floating calculation, model role or
permission retry is used. This entry preserves the correction rather than
claiming pointwise blowup as a physical singularity.
