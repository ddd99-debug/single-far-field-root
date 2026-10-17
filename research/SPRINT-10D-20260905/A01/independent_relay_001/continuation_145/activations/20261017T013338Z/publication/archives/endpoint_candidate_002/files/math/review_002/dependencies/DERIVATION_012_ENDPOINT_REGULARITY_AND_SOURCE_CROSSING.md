# Actual endpoint regularity and the first source-crossing Q segment

AUTHOR_RESEARCH. This supplements, and sharpens the proof boundaries of,
DERIVATION_011. No independent acceptance is claimed. The target remains
T_QN with its unchanged hypotheses and original unit incident field.

## 1. Moving source zeros: the exact uniform-integrability argument

Use the endpoint and source chart of009/011. Write the two real source
coordinates as (xi,eta), with eta tangent to t at A. On a slightly larger
chart and target neighborhood, after possibly reversing eta,

    d_eta Im q_v(Y) <= -c < 0,  |d_eta Im q_v(Y)| <= C.

The surface density, Jacobian, cutoffs and all fixed finite derivatives
are bounded. For each fixed (xi,Y), eta -> w=Im q_v(Y) is therefore a
one-to-one real change of variables with uniformly bounded inverse
Jacobian. Its zero eta0(xi,Y), if present, MOVES with both variables.
On the chart |q|^(-1/2)<=|Im q|^(-1/2); the right side may be infinite
on the measure-zero level set. In particular, uniformly in the target,

    int_(|Im q|<epsilon) |Phi_sigma(q)| dxi deta <= C sqrt(epsilon).
                                                               (R1)

For arbitrary measurable source sets E, splitting at |Im q|=epsilon
gives

    int_E |Phi_sigma(q)| dS
        <= C sqrt(epsilon)+C epsilon^(-1/2) area(E).             (R2)

This is uniform integrability, not a fixed pointwise dominator. The
same estimates hold for any of the bounded amplitudes obtained by a
fixed finite number of the integration-by-parts operations (7) in011.

For targets in closure(T_A), q_v is never strictly negative real. To
check the equality case omitted from the strict-tube proof, suppose
d.I=0 and |d|<=|I| with d_n>=|I_t|. The orthogonal-projection inequality
d_n^2<=|d|^2 |I_t|^2/|I|^2 forces equality at every step unless I_t=0;
the latter case follows directly as well. Thus |d|=|I| and q_v=0.
On the small source patch the zero set has measure zero by the displayed
eta derivative. Outside the patch there is a compact uniform cut gap.

If Y_j tends to Y in the closed tube, the principal-root kernels converge
at every source except that measure-zero set. (R2), with bounded moving
amplitudes, gives L1 convergence by truncation/Vitali. This proves joint
continuity, including moving source zeros. Iterating011(7) proves the
same for every finite holomorphic target derivative. One-sided chain
rules on the real analytic slice give C-infinity up to its flat boundary.
In particular the starting regularity for the Dirichlet estimate is
H2 locally, and indeed smooth; no analytic regularity of q_D is assumed.

The exact use of the true D zero wall occurs BEFORE (R1): the full Green
formula reduces to U_sigma=p_sigma-S_sigma q_D^sigma. A general inner
representation surface has the additional double layer involving its
nonzero field trace. Its kernel has a q^(-3/2) contribution; (R1)-(R2)
cannot be asserted for that layer as written. This does not prove that
no other extension argument could handle it. It identifies precisely
the premise used by this proof, without excluding U_K by its inner
two-layer representation.

## 2. What analytic boundary theorem is actually proved in011

The theorem used is local, for a scalar complex operator

    L0=d_r^2+sum a_jk(r,u,v)d_j d_k+sum b_j d_j+c,

on a real half box r>0, with analytic complex coefficients on a full
complex neighborhood, symmetric tangential principal matrix, constant
normal coefficient1, no second-order mixed normal terms, and

    Re[eta_r^2+sum a_jk eta_j eta_k]>=c0 |eta|^2

for every REAL covector eta on a sufficiently small real closed half
box. A smooth solution of L0 u=0 with zero trace on r=0 has a real
analytic extension to a smaller full box, hence a holomorphic extension.
Only this special theorem is consumed. It is proved by011(12)-(14),
not cited to an unread theorem for a different domain or boundary data.

Some details of the estimates are made explicit here for reconstruction.
For fixed tangential order m choose nested boxes with spacing d/M,
M=m+2, including enough fixed extra outer boxes for the base estimates.
If E_j is the H2 norm of the order-j tangential derivatives, applying
the local H2 estimate on successive boxes gives, for j>=2,

    E_j <= C sum_(h=1)^j (C1 A M)^h E_(j-h) + C M^2 E_(j-2).

The norms on the right are on larger boxes: the h=1 term uses exactly
the preceding box. The combinatorial inequality is
binom(j,h)h!<=M^h after summing the multi-indices (a factor C1^h
absorbs the two tangential directions). The j=0 base costs M^2;
the j=1 base uses the energy H1 bound costing M before the H2 bound,
and costs M^3. Thus E_j<=C(KM)^(j+2) follows with K independent of M.
In particular no second power of j is paid at EACH derivative step.

For higher normal derivatives, let n be the desired total order and
use bounds C H^ell K1^(n-ell) n!. Solve the differentiated equation
for the term with ell>=2 normal derivatives. The undifferentiated
second-tangential terms have relative cost C K1^2/H^2; first-normal
terms have cost C/H. Terms with h normal and k tangential derivatives
on an analytic coefficient have additional weights (A/H)^h(A/K1)^k.
Grouping multi-indices of the same orders uses Vandermonde's identity;
the binomial coefficient times the split factorials divided by n! is
at most1. Increasing A by a dimension-dependent constant absorbs all
index counts. Choosing K1 first and H afterwards makes the resulting
geometric sum bounded by a fixed constant less than1. This induction
is in normal order for ALL tangential orders simultaneously; it is not
a circular induction in total order. These are the claimed011(14)
bounds. Local Sobolev embedding then gives the Taylor remainder bound
and the extension across r=0.

The local H2 estimate in011 follows from the real part of the complex
energy identity. For a real symmetric principal matrix its usual
coercivity proof applies separately to real and imaginary gradients;
here the real part of the complex symmetric matrix is positive definite,
so the same sesquilinear estimate holds. Tangential difference quotients
preserve the zero boundary trace. Finally the equation recovers the
second normal derivative because its coefficient is identically1.
No analyticity of an unproved solution extension enters the coefficients
or their Cauchy bounds: they come from the explicit analytic map Psi.

Thus011's explicit Sigma and Psi pay the ACTUAL analytic 2-surface,
maximally real 3-slice, and uniform ellipticity after multiplication by
mu. Section1 above pays the required starting regularity. The index -1
calculation of coordinator008 is not used as a removability premise.

## 3. The new Q segment has genuine original-source incidences

We now prove more than being outside the tube. Let

    Y_epsilon=(a_epsilon,-epsilon,0),
    a_epsilon=phi(-epsilon,0)=a0+O(epsilon),  epsilon>0.

This is the same local Q branch as the actual approach, via the full
germ in011. Both actual continued U_sigma vanish there. Use a real
surface chart of Gamma_D at its supporting point A in the frame
(nu,t,l):

    v(eta,xi)=A-f(eta,xi) nu+eta t+xi l,
    f>=0, f(0)=0, df(0)=0, f smooth.

The inequality f>=0 follows from GLOBAL support; no curvature lower
bound or analytic wall is assumed. In null coordinates the exact
original-source quadratic is

    q_v(Y_epsilon)
       =(a_epsilon+f+i eta)(-epsilon+f-i eta)+xi^2.       (S1)

At epsilon=eta=xi=0 its imaginary eta derivative is -a0. The real
implicit theorem therefore gives a unique smooth eta=h(epsilon,xi)
near0 on which Im q=0. It gives

    h(epsilon,xi)=O(epsilon^2+epsilon xi^2),
    Re q(Y_epsilon,v(h(epsilon,0),0))=-a0 epsilon+O(epsilon^2)<0.
                                                               (S2)

For completeness, write a_epsilon=a_R+i a_I, where a_R=a0+O(epsilon)
and a_I=O(epsilon). The EXACT imaginary equation from(S1) is

    a_I(f-epsilon)-(a_R+epsilon) eta=0.

Since f=O(eta^2+xi^2), it proves the asserted bound on h. Its real part
on that graph is

    (a_R+f)(f-epsilon)+a_I eta+eta^2+xi^2.

At xi=+C sqrt(epsilon) and xi=-C sqrt(epsilon), for any fixed C with
C^2>2a0 and sufficiently small epsilon, this real part is positive:
the nonnegative a_R f and xi^2 dominate -a_R epsilon; the term
-epsilon f is O(epsilon^2), and all remaining errors are smaller.
The intermediate value theorem on each side of xi=0 gives two distinct
nearby REAL sources v_epsilon^+ and v_epsilon^- on Gamma_D with

    q_(v_epsilon^+)(Y_epsilon)=q_(v_epsilon^-)(Y_epsilon)=0.       (S3)

There is also an interval of real sources on the Im q=0 graph for
which Re q<0. Thus the actual original-source root gap has truly failed,
not merely the sufficient tube inequality. These targets are outside
the old fixed-real-source incidence-free class A0. No assertion that
they lie outside EVERY earlier A1 chart is needed or made.

This is a concrete new zero-branch consequence of the endpoint proof:
the actual full U+ and U- cross to Q targets where their unchanged real
source wall has actual kernel incidences. A fixed-root formula cannot
be silently substituted for this continued germ. The values are fixed
by009 ->011, retaining the original plane, all densities and the sharp
field separately. No arbitrary choice of new square-root signs at(S3)
defines that continued field.

## 4. Complete local Green successor and its exact scope

Choose epsilon small enough that the segment and its endpoint lie in
the full holomorphic ball supplied by011. Around Y_epsilon choose a
smaller complex Euclidean ball, and inside it the real 3-ball
v=Y_epsilon+x, |x|<rho, x real, with its outward-oriented sphere S_rho.
Both complete traces of the continued U_sigma on this sphere are paid.
The root on the radial fundamental kernel is +|x|, continuously fixed
from the local full ball. For the convention

    I_S[f](Y)=int_S(f partial_nu Phi-Phi partial_nu f),

the full local Green formula gives I_(S_rho)[U_sigma](Y)=-U_sigma(Y)
for every Y in the smaller local ball. Hence the inward-oriented source
sphere is an actual successor representing U_sigma, and its value at
the specified new Q target is0. This includes both traces and the whole
sphere, not a single value or a punctured cap.

For every regular entire Helmholtz test jcal_lm (all l,m retained),

    int_(S_rho)(U_sigma partial_nu jcal_lm
                    -jcal_lm partial_nu U_sigma)=0.             (S4)

This follows on the complete real ball from the two PDEs. It is a
LOCAL closed-source period, with no incoming-radiation coefficient
assigned to an unconstructed far return. With the original plane kept,
the same formula for U_sigma-p_sigma is also zero. In particular(S4)
does NOT imply a new condition on the old two-wall moments mu_lm.

The branch path from the original full double disk/annulus is004's
complete physical return, then the physical real K collar, the actual
Q path009, and the compatible full endpoint germ011. Each source label
on the new sphere is the continuation on this path. Its radial positive
root is distinct from assigning roots to the original Gamma_D sources
at(S3). The latter representation has failed its gap and requires a
separate correction calculation; it is not declared unchanged.

## 5. First open arrow and reproducibility

The new local zero branch and its complete local Green successor are
author-derived actual objects. They do not supply a full K-wall return,
a new far radiation identity, or a nonautomatic incoming constraint.
The first open arrow is: connect this ACTUAL source-crossing Q branch
to a complete return or another target relation that yields a new
two-wall/incident-period constraint, with the newly encountered source
contributions retained. No R=0 or bounded-entire correction is assumed.

Reproduce by differentiating(S1), using global support f>=0 in(S2)-(S3),
checking011's explicit metric vectors and Gaussian map, and reconstructing
the estimates in sections1-2. Dependencies are009,011 and the previously
scoped004 physical return for identification with the original cycle.
The conditional leaf corollary additionally uses the full coordinator007
proof. No external theorem or floating computation is imported here.
