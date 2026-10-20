# B_001: angular distributions, full resonant restrictions, and a precise failure of input regularity

Author: fresh-context B. RH_MODE=RETHLAS_ONLY.
History visibility: fixed task packet and the local R001/R012 references listed in
READ_LEDGER_001.md. No R013 A/main methods were read before this draft.
Requested/current native label: Astra/ultra; backend weights UNKNOWN.
Activation: CB2D-R013-20261020T074014Z-06ec3192.
Task commit: 0189b8a05b4befee0815f15774adde3c7fa23826.
Baseline: 6712d3bcddee230a72b7e1b225fa08d716cb8745.
The original hard end is 2026-10-20T13:40:14Z.

This is an author-level first draft, not a whole-target proof, independent
verification, or a final round decision. Its terminal verdict is CHECKPOINT.
New exclusions of configurations for the original incident plane wave: **0**.

## 1. Exact scope and the proposed mechanism

Fix k>0 and d in S^1 **before** choosing either obstacle. Each original D_j is
a nonempty bounded connected open subset of R^2, with compact embedded one-sided
C-infinity connected boundary Gamma_j and connected exterior
G_j=R^2\cl(D_j). Thus it is the bounded interior of a smooth Jordan curve. No
convexity, analyticity, size, nonresonance, simple-spectrum, nesting, or
intersection-finiteness assumption is added to the original problem.

The sole original incident field is p(x)=exp(ik d.x), with coefficient exactly
one. Its actual fields and sources are U_j=p+s_j and q_j=partial_nu_j U_j, with
U_j=0 on the **entire** Gamma_j. Only s_j is outgoing. We use

    Phi_k(x,y)=(i/4)H_0^(1)(k|x-y|),     (Delta+k^2)Phi_k=-delta_y,
    s_j(r theta)=c_k exp(ikr)F_j(theta)/sqrt(r)+O(r^(-3/2)),
    c_k=exp(i pi/4)/sqrt(8 pi k).

The target is equality D_1=D_2 from F_1(theta)=F_2(theta) for every theta.
The complete original input is reproduced as the last section of this file.

The mechanism tested here is:

    the angular delta input lies in the same-data kernel
      -> restriction to complete comparison cells
      -> a finite-dimensional distribution kernel
      -> angular regularity
      -> exclusion of the delta input.

The first two arrows are developed below with actual forward solutions.
The regularity arrow is **false in its stated generality**, not merely
unsupported. Sections 5 and 6 give exact tests, one in the actual mathematical
obstacle operators for a nonoriginal test input, and one wholly abstract.
Neither test is a counterexample to CB2D.

Section 7 makes a different exact calculation using time reversal of the
original field. It records the full smooth correction and explains why no
second physical incident-direction equality follows. This is an additional
diagnostic calculation, not a claim that a second original-target attack has
been completed. The coordinator's cross-input/second-attack stage remains
separate.

## 2. Foundation and dependencies actually used

The following local proofs were read in full:

- R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md: finite boundary order, including
  the weighted harmonic-frequency proof and the two-dimensional Helmholtz lift.
- R001/math/C/EXPOSED_GEOMETRY_DRAFT.md, Sections 3–8: accessible tangencies,
  common-arc propagation, the finite accessible graph, and exclusion of
  disjoint closed materials. Its historical “BO missing” notes are superseded
  by the preceding self-contained file.
- R001/math/C/ACTIVE_FILLED_CELLS.md: the complete cells, their weak Dirichlet
  problems, strict nesting, and inclusion of all hidden common fluid.
- R001/math/ROOT_FULL_SOURCE_RADIATION_001.md and ROOT_ERRATA_001.md: the source
  normalization, optical constant, and limits of single-obstacle strictness.

The references above mean paths under
data/cb2d/CB2D-R001-20261016.refs/.
Their precise source bytes are listed in READ_LEDGER_001.md. The historical
three-dimensional ancestors mentioned inside those files are **not present
and not claimed read**. We use the explicit planar proofs in this packet,
not their old acceptance labels.

Foundation boundary: smooth layer-potential jump formulas, elementary
Fredholm theory, smooth elliptic regularity, interior unique continuation,
two-dimensional exterior Rellich uniqueness, Jordan separation, the
H^1_0 trace theorem on Lipschitz domains, and compactness of the Dirichlet
resolvent. No imported inverse-uniqueness theorem is used. The relevant
forward dependence, resonance handling, infinity constants, and Bessel
zero construction are supplied below.

NIST DLMF Sections 10.17 and 10.21(i) were read as special-function
cross-checks:
https://dlmf.nist.gov/10.17 and https://dlmf.nist.gov/10.21#i.
The exact facts used are the usual positive-real Hankel asymptotics and the
existence of simple positive zeros of J_0. The latter is also proved below.
Identifiers: paper_id=NIST-DLMF, theorem_id=10.17.3/10.17.5/10.17.6 and
10.21(i), arXiv_id=not applicable. These are reference formulas, not a new
external theorem closing the inverse problem. No paper theorem was imported
from a search snippet.

## 3. Distributional angular inputs and the actual forward map

### 3.1 Spaces, convergence, and injectivity

Write omega(t)=(cos t,sin t), with t modulo 2 pi. Pairings with distributions
are complex bilinear; they are not Hilbert-space inner products. Set

    H_g(x)=<g(t),exp(ik x.omega(t))>,       g in D'(S^1).

On the compact circle every distribution has finite order, and belongs to
H^(-s)(S^1) for some finite s. In particular delta_d belongs to H^(-s) for
s>1/2, and to neither H^(-1/2) nor L^2. Its Fourier coefficients have constant
nonzero modulus. H_delta_d=p exactly; there is no L^2 replacement.

For a compact spatial set K and every multi-index alpha,

    sup_K |partial_x^alpha H_g|
       <= ||g||_{H^(-s)}
          sup_{x in K} ||partial_x^alpha exp(ik x.omega)||_{H^s}.

The quantity on the right is finite. The same bound for all derivatives
permits differentiation under the pairing. Thus H_g is an entire smooth
Helmholtz solution, analytic in x; for example its Taylor series follows
directly by pairing the locally normally convergent exponential series.
Finite-order distribution bounds give polynomial growth in real x, with
the polynomial degree depending on g. No radiation condition is imposed
on H_g.

More explicitly, if x=r(cos phi,sin phi), the Fourier expansion is

    H_g(r,phi)
      = sum_{n in Z} i^n J_n(kr) exp(in phi) <g,exp(-int)> .       (3.1)

The distribution coefficients grow at most polynomially while J_n(kr)
decays factorially in |n| on bounded r-intervals; this follows from the
power series for J_n. Hence the series and its spatial derivatives converge
on compact sets. If H_g is zero, the nth angular coefficient and the first
nonzero Taylor coefficient of J_n imply <g,exp(-int)>=0 for every n.
Therefore **g -> H_g is injective**.

An entire H_g that is outgoing must be zero. Indeed, outside a circle every
outgoing angular mode is a multiple of H_n^(1)(kr), whereas (3.1) has a
multiple of J_n(kr)=(H_n^(1)+H_n^(2))/2. Their nonzero Wronskian forces each
coefficient to vanish. This also proves the precise entire-outgoing
uniqueness used below, without a growth assumption on the original g.

### 3.2 Forward dependence without deleting a resonant kernel

Here is a realization of the needed continuous exterior solution map.
Fix a legal smooth D and any real eta != 0. Use material-outward normals.
Let V and K be the boundary single-layer and double-layer operators for
Phi_k. The combined potential

    v=(D_k-i eta S_k)psi

has exterior trace

    B_eta psi=(1/2 I+K-i eta V)psi.

On a smooth closed curve V and K are compact on each fixed Sobolev H^t
space used here. One way to see the compactness is to parametrize by
arclength: the leading singularity of V is a smooth coefficient times
log|2 sin(pi(s-t)/L)|, whose Fourier coefficients are O(1/|n|).
The normal numerator in K cancels the leading diagonal denominator;
the remaining logarithmic terms also improve regularity. Smooth
off-diagonal kernels are compact, so localization and the compact
Sobolev embedding give the assertion. Thus B_eta is Fredholm of index zero.

For clarity, the injectivity calculation is included, since replacing
B_eta by the resonant single-layer inverse would be wrong. If B_eta psi=0,
exterior Dirichlet uniqueness gives v^+=0. The jumps are

    v^+-v^-=psi,
    partial_nu v^+-partial_nu v^-=i eta psi.

Consequently v^-=-psi and partial_nu v^-=i eta v^- in D. The imaginary
part of Green's identity yields

    0=Im integral_Gamma conjugate(v^-) partial_nu v^-
     =eta integral_Gamma |v^-|^2.

Thus both its Dirichlet and Neumann traces vanish. Zero extension and
unique continuation give v^-=0, and psi=0. The argument holds for every
k>0, including every interior Dirichlet eigenvalue. Fredholm theory
therefore supplies a bounded inverse B_eta^(-1). Applying it on a
Sobolev scale to smooth data yields smooth densities.

Apply this to boundary data -H_g|Gamma. Define s_{D,g} by the combined
potential and set

    U_{D,g}=H_g+s_{D,g},       q_{D,g}=partial_nu U_{D,g}.

This is the unique actual forward solution for this *mathematical test
input*. For g=delta_d it is exactly the original U_D and q_D. For fixed
s and each compact exterior set, g -> U_{D,g} is continuous from H^(-s)
to every applicable smooth norm; similarly for q_{D,g} on the wall.
These assertions follow from the displayed H_g bounds, B_eta^(-1),
and differentiation of fixed-boundary potentials.

The eta-dependent density is only an existence device. The conormal
q_{D,g} is the derivative of the solved total field, not a freely
specified source. In particular no Fredholm eigenspace was selected
away and no nonresonance assumption was imposed.
For injectivity on a low Sobolev space, the equation B_eta psi=0
first bootstraps psi to smoothness using the regularity improvement
of K and V; the preceding classical jump/Green calculation then
applies. Thus the argument does not assume smoothness of an
arbitrary element of a weak-space kernel.

### 3.3 Exact source and far-field formulas

Extend U_{D,g} by zero through D, calling the extension W_{D,g}.
Zero value trace gives W_{D,g} in H^1_loc, with

    (Delta+k^2)W_{D,g}=q_{D,g} delta_Gamma.

Since (Delta+k^2)S_k q=-q delta_Gamma, the distribution
W_{D,g}-H_g+S_k q_{D,g} is entire homogeneous Helmholtz and is outgoing
outside a large circle. Section 3.1 makes it zero. Therefore

    W_{D,g}=H_g-S_k q_{D,g},
    F_D g(theta)=-integral_Gamma exp(-ik theta.y)q_{D,g}(y) ds_y. (3.2)

The Hankel asymptotic for a source in a fixed compact set is

    Phi_k(r theta,y)
      =c_k exp(ikr)/sqrt(r) exp(-ik theta.y)+O(r^(-3/2)).

It and its required boundary/angle derivatives have uniform remainders.
This proves the exact two-dimensional normalization in (3.2), and
sqrt(r)(partial_r-ik)s_{D,g}->0. All infinity statements concern s_{D,g},
not U_{D,g}.

The map omega -> q_{D,delta_omega} is smooth and real analytic as a
map into every fixed boundary Sobolev space. Indeed its boundary
exponential is analytic in the incident-angle parameter, and the
fixed bounded inverse above preserves that dependence. Its extension
to complex angles is holomorphic on every bounded strip. The same
reasoning applies to the observation exponential in (3.2).
Consequently the actual kernel F_D(theta;omega) is jointly real
analytic, in particular C-infinity.

Continuity and differentiation under the distribution pairing give

    q_{D,g}=<g(omega),q_{D,delta_omega}>,
    F_D g(theta)=<g(omega),F_D(theta;omega)>.                    (3.3)

Thus A=F_{D_1}-F_{D_2} is well defined from D'(S^1) to C-infinity(S^1);
it is smoothing in this precise sense. Its unknown columns are never
declared measured or equal. The actual datum is only A delta_d=0.

## 4. A genuine full-kernel restriction supplied by the actual cells

### Statement

Assume, for this section only, a putative distinct original same-data
pair, with the exact original k,d,p. Let E be its common unbounded fluid
component. Use the complete R001 cells

    Omega=R^2\cl(E),       Q_j=G_j\cl(E).

For a strict nested pair the nonempty Q_j is the complete annulus.
For a nonnested pair the R001 proof gives finitely many complete
Lipschitz Jordan cells. In both cases all hidden common fluid is
included in the Q_j, and the two original fields in a hidden component
are **not** identified.

Let

    K_12={g in D'(S^1): A g=0}.

For every nonempty connected component V of any Q_j, restriction

    R_{j,V}:K_12 -> E_V(k^2;C),      g -> U_{D_j,g}|V              (4.1)

is a linear injection into the **entire** complexified Dirichlet
eigenspace. In particular

    dim_C K_12 <= dim_C E_V(k^2;C) < infinity.                   (4.2)

No regularity of elements of K_12 follows from (4.2).

### Proof

For any g in K_12, the outgoing difference s_{D_1,g}-s_{D_2,g}
has zero far field. Rellich and continuation give equality of the
total fields on E, since the same H_g was used for both.

The geometry V was fixed from the putative original pair. On each
own-wall part of partial V, U_{D_j,g}=0 by its full boundary condition.
On each other-wall exposed part, equality from E and the other
forward solution's zero trace give the same zero value. Smoothness
up to an own wall and interior smoothness at other exposed walls
give H^1(V) and zero full trace. Hence U_{D_j,g}|V belongs to H^1_0(V)
and solves the Dirichlet eigenproblem at k^2.

This proof adds no zero condition to a hidden arc of the other
obstacle: such an arc lies inside Q_j and is an ordinary interior
curve for U_{D_j,g}. Normal zeros, vertices, both original phases,
and all other eigenfunctions remain intact.

If the restriction vanishes, continuation within the connected
G_j gives U_{D_j,g}=0 throughout G_j. Therefore H_g=-s_{D_j,g}
there, so H_g is entire and outgoing. Section 3.1 gives H_g=0 and
then g=0. This proves injectivity.

Finally the weak Dirichlet operator on a bounded Lipschitz V has
compact resolvent: bounded sets in H^1_0(V) have compact L^2 image.
An infinite L^2-orthonormal family at the single eigenvalue k^2
would have uniformly bounded H^1 norms and violate that compactness.
Thus its whole eigenspace is finite dimensional, proving (4.2).

### First failed inference

The tempting next line would be

    finite-dimensional K_12 + analytic output kernel
       -> K_12 is contained in C-infinity(S^1).                 (FALSE-R)

Finite dimensionality is in D', not in an elliptic equation on the
input circle. A smoothing operator has no elliptic principal
symbol from which to obtain this input regularity. Sections 5–6
give exact, stronger failures. They do not decide A delta_d for
the original pair.

## 5. Exact geometric diagnostic against unrestricted input regularity

This section tests FALSE-R by a nonoriginal generalized input.
It is **not** a physical counterexample for p=exp(ik d.x), and its
q_{D,g} must not be substituted for either original q_j. It uses
the mathematical all-input operator from Section 3, with no new
physical illumination, measurement, matching optimization, or
medium parameter.

### 5.1 Two regular nodal ovals

The radial entire solution

    J_0(|z|)=(1/(2 pi)) integral_0^(2 pi) exp(i z.omega(t)) dt

is real for real z. Its scalar radial version solves
J_0''+r^(-1)J_0'+J_0=0 and J_0(0)=1.
It has infinitely many simple positive zeros. Here is an elementary
check sufficient for the construction. For r>0 put y=sqrt(r)J_0(r).
Then

    y''+(1+1/(4r^2))y=0.

The vector (y,y') never vanishes, by ODE uniqueness. If
y=rho sin alpha and y'=rho cos alpha, a continuous lifted angle has

    alpha'=(y'^2+(1+1/(4r^2))y^2)/(y'^2+y^2) >= 1.

It crosses infinitely many multiples of pi. At each zero y' != 0,
so the positive zeros of J_0 are simple.

Choose two consecutive positive zeros a_1<a_2. Take disjoint compact
intervals I_i=[a_i-rho,a_i+rho] in (0,infinity), small enough that
J_0' has constant nonzero sign on each I_i. Set

    c=min_{I_1 union I_2}|J_0'|>0,
    b=min_{i,sign}|J_0(a_i+sign rho)|>0.

For any real nonzero epsilon with

    |epsilon| < min(c/2,b/2),

consider the entire real Helmholtz function

    h_epsilon(x)=J_0(k|x|)+epsilon cos(k d.x).                   (5.1)

In polar coordinates z=k|x|, with t measured from d, its zero equation
is J_0(z)+epsilon cos(z cos t)=0. At each endpoint of I_i the signs
of J_0 are preserved. The z derivative differs from J_0' by at most
|epsilon|, so it has the same sign and modulus at least c/2.
The intermediate-value theorem and monotonicity therefore give a
unique root z_i(t) in I_i for every t. The analytic implicit-function
theorem gives a real-analytic periodic z_i(t)>0.

Let

    D_i^epsilon={r omega(t): 0<=r<z_i(t)/k}.

These are distinct strictly nested bounded connected open Jordan
interiors, with analytic embedded one-sided walls and connected
exteriors. The inclusion of r=0 is understood in the usual polar
description of an open star domain. Since the intervals are disjoint,
the inner closure is compactly contained in the outer domain.
The gradient of h_epsilon is nonzero on either wall because its
radial derivative is nonzero there.

### 5.2 Actual operator kernel for this nonoriginal input

Define the measure/distribution

    g_epsilon=(1/(2 pi))dt+(epsilon/2)(delta_d+delta_{-d}).       (5.2)

It is not L^2 and not smooth, and H_{g_epsilon}=h_epsilon.
On either obstacle in Section 5.1 the forward total field is
h_epsilon and the scattered part is exactly zero. This follows
from its entire Helmholtz equation, its entire zero wall, and
exterior uniqueness with zero outgoing scattered part. Therefore

    F_{D_1^epsilon} g_epsilon
      =F_{D_2^epsilon} g_epsilon=0,
    A_epsilon g_epsilon=0.                                    (5.3)

Its wall sources are the **determined** derivatives
partial_nu_i h_epsilon; they are nowhere zero on these walls.
They satisfy the full source formula (3.2) and have identically
zero radiation. This is a resonant eigenfunction-source situation,
not permission to choose a free q.

For this fixed nested pair, the annular restriction proof in
Section 4 applies to all of ker_{D'} A_epsilon directly; it does
not require original same-data geometry because the smooth
annulus already exists. Thus this actual mathematical operator
has a finite-dimensional distribution kernel containing (5.2).
It has an analytic output kernel by Section 3.

This disproves the broad all-input regularity lemma for genuine
obstacle forward operators. Merely adding smooth legal walls,
actual normal sources, finite kernel dimension, or exterior
radiation to FALSE-R does not repair it.
It does **not** disprove a statement that adds, as a separate
essential hypothesis, equality for the original pure delta_d:
that hypothesis has not been established for these nodal ovals.
A regularity theorem restricted to such original-input pairs would
need an additional input-specific proof; none is supplied here.

### 5.3 Why this does not decide the original pure atom

The input (5.2) contains two antipodal atoms **and a smooth component**.
It has one real phase; it is not the original coefficient-one plane
wave and does not satisfy the original two-phase independence.
No equality F_{D_1^epsilon}(.;d)=F_{D_2^epsilon}(.;d) was obtained.

The phase distinction has a simple exact check. If a real-valued
entire Helmholtz solution h_0 were replaced by
h_0+epsilon exp(ik d.x), with real epsilon != 0, its imaginary part
would be epsilon sin(k d.x). A connected zero wall would have to
lie in one member of the disjoint family of parallel lines
k d.x in pi Z. Such a line cannot contain a Jordan boundary of
a nonempty bounded open set. Thus the displayed construction
does not survive replacement of its cosine by the original
complex plane wave. This checks its scope; it is not a proof for
an unknown complex outgoing scattered field.

## 6. Independent abstract stress test with unitary and reciprocal structure

The preceding example is limited by its one phase. Here is a different,
purely operator-theoretic diagnostic: even analytic smoothing,
finite-dimensional distribution kernel, L^2 injectivity, unitarity,
normality, and reciprocal symmetry do not by themselves exclude
the **pure** delta. No obstacle realization is asserted.

On the circle let T have Fourier multiplier exp(-n^2), and put

    m(t)=sin(t-t_d),       B=M_m T M_m.

T has the analytic kernel
(1/(2 pi))sum_n exp(-n^2)exp(in(t-s)).
It is positive, self-adjoint, injective on D', and has L^2 norm one.
B is positive self-adjoint, analytic smoothing, and ||B||<=1.

If Bg=0 in D', the analytic function h=T(mg) satisfies mh=0.
It is zero off the two zeros of m and hence everywhere by continuity.
Fourier injectivity of T gives mg=0. A distribution annihilated by
a smooth function with two simple zeros is a linear combination
of the point deltas at those zeros. Locally this follows by writing
any test function as its value at the zero plus m times a smooth
test function; derivative deltas are not annihilated by a simple zero.
Therefore

    ker_{D'} B=span_C{delta_d,delta_{-d}},       ker_{L^2} B={0}. (6.1)

Set V=exp(iB). It is unitary on L^2. Moreover V-I is analytic
smoothing: for powers at least two, leave the first and last B
as analytic integral kernels, bound the middle power by
||B||^(r-2), and sum the exponential series on compact complex
strips. The first B is already analytic.

The distribution kernel of V-I is exactly that in (6.1).
To verify the nontrivial direction, let

    f(z)=(exp(iz)-1)/z,       f(0)=i.

Then (V-I)g=f(B)Bg. The smooth function Bg lies in L^2, and f(B)
is boundedly invertible there because the spectrum of B is in [0,1]
and f has no zero on that interval. Thus (V-I)g=0 implies Bg=0.

B has symmetric kernel and commutes with the antipodal shift J,
since m(t+pi)=-m(t). The same statements hold for V-I. In
particular its kernel obeys the reciprocity-form identity

    K(t,s)=K(s+pi,t+pi).

If one defines a *formal*, nonphysical far-field operator
F^a=(4 pi/i)(V-I), it obeys exactly

    I+(i/(4 pi))F^a=V,
    F^a-(F^a)^*=(i/(4 pi))(F^a)^*F^a.

These are the unitary/optical constants for our normalization.
Nevertheless F^a delta_d=0 and its distribution kernel is precisely
two dimensional, while its L^2 kernel is zero.

To connect the constants to actual scattering, take smooth g and use
the two terms of (7.1). The actual outgoing amplitude is
-4 pi i g+F_D g=-4 pi i S_D g, where S_D=I+i F_D/(4 pi);
the incoming amplitude is 4 pi i Jg. Green's identity on the
complete physical annulus has zero imaginary wall term and gives

    0=lim Im integral_{C_R} conjugate(U_{D,g})partial_r U_{D,g}
     =2 pi (||S_D g||_2^2-||g||_2^2).

The oscillatory cross terms have real sum and contribute zero
imaginary part. The remainder terms tend to zero. By density S_D
is an isometry on L^2; being identity plus compact, it is Fredholm
of index zero and hence onto. This proves its unitarity. It does
not provide a coercive inverse for a difference of two such
operators on distributions.

This test includes no walls, p+s realization, actual q_j, or hidden
fluid. It is not a physical obstacle counterexample. Its force is
limited and precise: a proof using only the displayed operator
properties cannot supply the missing pure-atom exclusion.

## 7. A separate exact calculation: the original field's time-reversal correction

This section analyzes the given original field and its conjugate.
It neither adds a physical incident wave nor infers equality of
unmeasured columns. The formula is useful specifically because it
shows the nonzero correction that such an inference would omit.

### 7.1 All infinity terms

For a smooth angular density h, stationary phase at omega=theta
and omega=-theta gives

    H_h(r theta)
      =sqrt(2 pi/(kr))[
          exp(ikr-i pi/4)h(theta)
          +exp(-ikr+i pi/4)h(-theta)]
        +O(r^(-3/2)).                                         (7.1)

The signs follow from the Hessians -1 and +1 of cos t at 0 and pi.
A partition into these neighborhoods and their complement proves
the formula: on the complement integrate by parts using sin t;
on either neighborhood the quadratic normal form gives the two
Gaussian factors. The expansion can be differentiated radially,
so cancellation of the incoming term below gives the Sommerfeld
condition, not only cancellation of a leading value term.

Relative to c_k and its conjugate, the outgoing amplitude of H_h
is -4 pi i h(theta), and its incoming amplitude is 4 pi i h(-theta).
For the actual s with far field f, conjugate(s) has incoming
amplitude conjugate(f) and no outgoing amplitude.

Define J h(omega)=h(-omega), and

    h_f=(1/(4 pi i))J conjugate(f).

Then conjugate(s)-H_{h_f} is outgoing and has far field
J conjugate(f). Hence

    conjugate(U)
       =H_{delta_{-d}+h_f}+[conjugate(s)-H_{h_f}].              (7.2)

The bracket is outgoing, and the whole expression has zero trace
on the same complete original wall. By uniqueness and Section 3,

    F_D(delta_{-d}+h_f)=J conjugate(f).                        (7.3)

For a putative original same-data pair f is the same, so the same
distribution

    g^sharp=delta_{-d}-(i/(4 pi))J conjugate(f)

belongs to K_12, together with delta_d.
This is a theorem about the mathematical operator and the given
field, not a second measured plane wave.

### 7.2 The kernel real structure and its precise limit

For any g, the same calculation with conjugate(H_g)=H_{J conjugate(g)}
defines an antilinear transformation

    C_D g=J conjugate(g)-(i/(4 pi))J conjugate(F_D g).

Its total field is conjugate(U_{D,g}), and applying it twice returns
the original field. Injectivity from Section 3.1 then gives C_D^2=I.
On K_12, F_{D_1}g=F_{D_2}g, so both transformations agree and
preserve K_12. They also preserve its smooth subspace. On the quotient

    K_12/(K_12 intersect C-infinity)

the transformation is just the antipodal conjugation
[g] -> [J conjugate(g)].

In particular delta_d and g^sharp are linearly independent even
modulo smooth distributions: their singularities lie at the
distinct points d and -d. This recovers the need for two phases,
or at least two dimensions in every cell eigenspace. It does not
exceed the old two-phase lower bound and is not claimed as a new
configuration exclusion.

The complete correction in (7.3) cannot be discarded. Subtraction
between the two obstacles gives only

    A delta_{-d}=(i/(4 pi)) A[J conjugate(f)],                  (7.4)

not A delta_{-d}=0. The right side contains unknown mathematical
columns acting on a known smooth density. The actual nonempty
obstacle has f != 0, since otherwise Rellich would give s=0 and
the original wall would require |p|=0. Thus h_f itself is nonzero.
There is no proved reason for its A-image to vanish.

This supplies an exact obstruction to treating time reversal as
a free additional plane-wave measurement. It also explains why
the singular-kernel diagnostics must be checked against two phases.
It is standard scattering algebra derived here with the required
2D constants; it is not advertised as a new return/control route.

## 8. Dangerous-step challenge, novelty boundary, and the single open arrow

### Challenge and outcome

1. **Does the finite-dimensional spectral injection prove input
   regularity?** No. Section 5 falsifies that unrestricted claim for
   actual mathematical obstacle operators, including their full
   resonant kernels. Section 6 falsifies a stronger operator-only
   version even for a pure atom. Neither falsifies a theorem whose
   additional hypothesis is an actual original pure-plane-wave
   same-data obstacle pair.
2. **Does the nodal-oval example use the original p and both phases?**
   No. Equations (5.1)–(5.2) explicitly expose the changed test
   input, its paired atoms, and its one phase. Section 5.3 proves
   that replacing its cosine by the original complex wave breaks
   the construction. It cannot be counted as an original counterexample.
3. **Does a kernel identity allow differentiation at the one known
   incident direction or equality at -d?** No differentiation of
   A delta_d=0 has been made. Equation (7.4) keeps the exact
   correction and supplies no such extra equality.
4. **Were hidden fluid or eigenfunctions discarded?** No.
   Restriction uses every nonempty full Q_j cell, retaining the
   entire eigenspace. Only E identifies the two fields.
5. **Is this an independent nonauthor audit?** No. These are
   author-side exact challenges. Required coordinator-organized
   nonauthor reconstructions have not occurred.

### Difference from the executed R009–R012 routes

The principal calculation is an injection of a distribution-input
kernel into full cell eigenfunctions, followed by exact failures
of an input-regularity inference. It constructs neither R012's
core point poles nor a two-color full-kernel correction, and
uses no correction-cost lower bound as a contradiction. It does
not reopen R009's reflection correction.

The R012 REPORT, PROOF_INVENTORY, CONTROL_AND_DELIVERY, and REVIEW_SCOPE,
and the fixed TASK/ASSESSMENT failure formulas were read.
The complete R009–R012 author manuscripts were not included in
this isolated packet. Accordingly the defensible novelty claim
is only: **a fully expanded diagnostic not contained in the
supplied failure summaries**. First occurrence in the complete
project or literature is UNKNOWN. Section 7 is specifically
not claimed novel. SOURCE_REQUESTS_001.md records the targeted
history check for coordinator/C.

### Decision for this first draft

Drop FALSE-R as a proposed general lemma. Keep Sections 3–4 as
scoped forward/kernel infrastructure and Sections 5–6 as exact
tests that any replacement argument must pass. Keep (7.4) only
as a correction identity. No original-target branch is promoted.

There is exactly one first open arrow for this draft:

> The full original two-phase, coefficient-one plane-wave source
> constraints on both actual walls must supply a restriction beyond
> the finite-dimensional cell-kernel injection and corrected
> time-reversal relation that excludes the pure input delta_d.

This is identified as open, not offered as a renamed result.
The paid new work is the injection and the explicit falsification
of the proposed regularity step; the missing source restriction
has not been produced. The coordinator must decide the next
attack after the first-draft freeze and cross-input.

## 9. Reproducibility and proof status

Reproduce the arguments in the following order:

1. Check the distribution Fourier convention and the factorial
   convergence in (3.1); verify entire-outgoing injectivity.
2. Check the combined-potential jumps and the imaginary interior
   impedance identity. In particular do not invert V at resonance.
3. Derive (3.2) by zero extension and L Phi=-delta, with the given
   Hankel constant; check continuous pairing in (3.3).
4. Read the complete local R001 comparison proofs and verify every
   boundary component in (4.1), especially hidden fluid.
5. Check the ODE angle derivative, the two interval estimates,
   and the distribution (5.2); these prove the diagnostic exactly
   without a numerical root computation.
6. Check mg=0 and the spectrum [0,1] in Section 6; no truncated
   matrix or floating-point test establishes that example.
7. Check both stationary-phase constants in (7.1), the incoming
   cancellation, and the retained correction in (7.4).

All computations here are symbolic mathematical derivations.
There are no numerical certificates, optimization runs, or
computational theorem claims requiring executable mathematical
code. The accompanying hashes certify file bytes only.
No whole-problem verifier, formalization, new model, Git operation,
Goal operation, memory/search API retry, or direct store edit was
performed. This is the first author draft; it is not the completion
of R013 or the original main/Goal.

# theorem original_target — open

## statement

<!-- ORIGINAL_INPUT_START -->
# 固定二维问题 — CB2D / UNIQUENESS_ONLY

## 1. 几何与量词

对每个在选择障碍之前已经固定的 k>0、d∈S¹，仅使用系数严格为一的入射

    p(x)=exp(i k d·x), x∈R²。

允许的材料 D⊂R² 是非空有界连通开集，其完整边界 Γ_D 为紧致、嵌入、单侧的 C∞ 一维流形，并且 Γ_D 连通；其自身外域 G_D=R²\cl(D) 连通。不新增凸性、星形、实解析性、对称性、嵌套、距离、小尺寸、非共振、简单谱或有限维参数假设。

在此约定中，Γ_D 是一条光滑 Jordan 曲线，D 是其有界内部，因而材料单连通。CB2D 与同类 SC2D 的相同性须以准确的平面拓扑论证落实。G_D 在 R² 中通常不是单连通；加入无穷远点后的 Riemann 球面外域与普通平面外域须区分。两件材料各自单连通，不自动消除共同流体的有界隐藏分支或比较域的孔。

主要目标：对全部这样的 D_1,D_2，

    F_D1(θ;d,k)=F_D2(θ;d,k) 对所有 θ∈S¹
        => D_1=D_2。

这是任意预先固定的一个 k,d 的单列完整复数据，不是针对每一障碍对重新选择输入，也不是所有频率、所有入射的多测量定理。刚体旋转或全局尺度归一化可用，但须精确恢复入射、位置与 k，不能从 k=1 归一化得到任意物体都“小”的结论。

## 2. 方程、出射与本项目二维归一化

每件材料的实际总场 U_D=p+s_D 满足

    (Δ+k²)U_D=0 in G_D,
    U_D=0 on ALL Γ_D,
    sqrt(r)(∂_r-ik)s_D(rθ) -> 0 as r->∞。

只要求散射部分出射。采用如下独立二维归一化：

    s_D(rθ)=exp(iπ/4) exp(ikr) F_D(θ;d,k)/sqrt(8πkr)
                +O(r^(-3/2))。

其他正确归一化允许通过明确常数转换使用；不能复制三维 FF4 的 r^-1、4π 或 S² 因子。完整数据空间为 L²(S¹,dθ)，没有配点或有限 Fourier 输出替代。

基本解

    Φ_k(x,y)=(i/4) H_0^(1)(k|x-y|),
    (Δ+k²)Φ_k=-δ_y。

材料法向 ν_D 从材料指向流体，q_D=∂_ν U_D 是同一 D,p 的实际法向，而非自由加载。数学零延拓 W_D=U_D on G_D, W_D=0 on D 属 H¹_loc，分布上

    (Δ+k²)W_D=q_D δ_Γ,
    W_D=p-S_D q_D,
    F_D(θ)=-∫_Γ exp(-ik θ·y)q_D(y)ds_y。

这些是待在二维基础中核对的标准源接口，不是新唯一性定理；不把 W_D 当作材料内的物理无源场，不自动称其 H²。完整迹使用 H^(1/2)，法向用 H^(-1/2)；粗糙比较域须使用实际可成立的弱空间。

在围住两件材料的同一物理圆 C_R(o) 上保留完整源条件

    (∂_r-Λ_out)U_j=(∂_r-Λ_out)p。

零远场差只先给共同无界流体 E 上 U_1=U_2。其他真实流体单元上的场相等、零延拓、反射或解析延拓必须另有证明；内部共振核不能删去。

## 3. 允许与禁止的研究方向

本项目 UNIQUENESS_ONLY。可以寻找拟议引理的精确反配置、检查不定性及提出替代证明；不开展原题反例优化、几何匹配根搜索、增加物理入射或介质参数的研究项目。若发现明确否定原命题的证据必须如实记录，不因预期证明方向而隐瞒，但不得据此擅自开启另一目标。

允许共形映射、复化、Schwarz/Riemann 函数、Carleman/CGO 数学测试、源与流函数方法、谱与平面拓扑，以及有确切适用性的三维方法迁移。每一工具必须使用同一份原数据；不能从一次输入推出完整 DtN 图像、全 Green 核或输入方向导数。

完整定理必须覆盖任意两件原障碍。圆盘/椭圆/解析壁/有限交点等子类结果有准确独立价值，但不改写主要目标。一般光滑壁不能用保持同数据的“无失一般性解析近似/横截微扰”替代；这一步若需要，须证明它确实保存所需性质。

<!-- ORIGINAL_INPUT_END -->

## proof

No proof of the original target is supplied. Sections 3-7 establish the scoped author derivations and exact method obstructions described above. The single first open arrow is stated in Section 8. Verdict: CHECKPOINT.
