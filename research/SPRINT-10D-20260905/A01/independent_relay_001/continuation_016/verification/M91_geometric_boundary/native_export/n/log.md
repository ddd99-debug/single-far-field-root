started_at_utc: 2026-09-10T10:14:54.441932+00:00
command: 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification' -m gpt-6-astra --config model_reasoning_effort=ultra --dangerously-bypass-approvals-and-sandbox - < G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification\results\20260910T101454Z_0a1dce9c3f6f\prompt.md

2026-09-10T10:14:56.234940Z  WARN codex_skills::interface: ignoring interface.icon_small: icon path with '..' must resolve under plugin assets/
2026-09-10T10:14:56.234989Z  WARN codex_skills::interface: ignoring interface.icon_large: icon path with '..' must resolve under plugin assets/
2026-09-10T10:14:56.286903Z  WARN codex_core::shell_snapshot: Failed to create shell snapshot for powershell: Shell snapshot not supported yet for PowerShell
OpenAI Codex v0.153.2
--------
workdir: G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: ultra
reasoning summaries: none
session id: 01a08ad0-35cd-7b30-9421-09371afbc989
--------
user
Run_id: 20260910T101454Z_0a1dce9c3f6f. Statement: # Complete C016 scoped geometric and physical normal-trace candidate

The original problem remains UNRESOLVED. All the following numbered local/scoped claims are asserted as candidates for fresh independent verification. None claims unrestricted uniqueness or a distinct exact same-far-field pair.

# Part 1: boundary_finite_order

# Boundary finite order for a one-sided smooth Helmholtz solution

Let k be real and let p belong to a relatively open C-infinity hypersurface
patch Gamma in R^3. In a neighborhood of p, let D lie on exactly one side
of Gamma, with Gamma as its boundary there. Let u be complex valued,
C-infinity up to Gamma from that side, and satisfy

    (Delta + k^2) u = 0 in D,       u = 0 on Gamma.

Assume the germ of u on the D side at p is nonzero: u is not identically
zero on D intersected with any sufficiently small neighborhood of p.
Then some finite-order one-sided Cartesian derivative of u at p is nonzero.
Equivalently, u cannot have all its boundary jets equal to zero at p.

The nonzero-germ assumption follows if u is nontrivial on the connected
component of D incident to this boundary patch. It does not follow from
nontriviality on an unrelated component of a disconnected set. No
connectedness of an obstacle is added or required; the condition concerns
the solution component adjoining the chosen boundary point.

A quantitative intermediate statement is proved. Choose a nonzero real
component a of u, lift it to the harmonic function exp(k t) a(x) in four
dimensions, use boundary normal coordinates, and reflect the transformed
function oddly across the coordinate boundary. Denote the real reflected
function by V and its reflected divergence-form coefficient matrix by A,
normalized so A(0)=I. With m=4, define

    mu(z) = z dot A(z) z / |z|^2,
    H(r) = integral over |z|=r of mu V^2,
    D(r) = integral over |z|<r of grad V dot A grad V,
    N(r) = r D(r) / H(r).

For a sufficiently small fixed R, these quantities are finite, H(r)>0,
and N(r)>0 for 0<r<=R. There is a finite coefficient-dependent constant C
such that, putting M=exp(C R)N(R),

    H(r) >= exp(-C R) H(R) (r/R)^(m-1+2M),   0<r<=R.

The constant C can be enlarged between its appearances. The finite M
depends on this particular solution and patch. No uniform vanishing-order
bound over a varying family of solutions or boundaries is asserted.

PROOF.md gives the coordinate map, coefficient regularity, weak reflection,
complete Euclidean Rellich/frequency argument, and the contradiction with
flat jets. It also identifies the exact standard source interface:
Kenig--Zhao, arXiv:2102.07281v1, Section 3, Proposition 3.10 and Corollary
3.28. The needed special-case frequency argument is proved here, rather
than imported through an unexamined interior-SUCP theorem.

This statement does not assert that the first normal derivative is
nonzero at every boundary point. It provides neither two-domain jet
matching, a crossing-angle restriction, obstacle uniqueness, nor a new
native verifier or Lean result. The original fixed-plane-wave inverse
problem is unchanged.


# Part 2: transverse_intersection

# Candidate: angle rigidity at exposed smooth transverse intersections

Status: CANDIDATE, not yet independently verified. Original goal UNRESOLVED.
Device A, C016, configured GPT-6 Astra / ultra; backend UNVERIFIED.

Fix the original real k>0, d in S² and the same coefficient-one incident
plane wave p(x)=exp(ik d·x). Let D1,D2 be any two original admissible obstacles:
bounded open sets in R³ with C∞ one-sided boundaries and connected individual
exteriors Gj=R³\closure(Dj). No connectivity of Dj or its boundary is added.
Let Uj=p+sj be their outgoing sound-soft total fields. Suppose their complete
complex far fields agree. Let E be the unbounded component of G1 intersection G2.

At any point a in boundary(E) intersection boundary(D1) intersection boundary(D2)
where the two outward unit normals are linearly independent, put
theta(a)=arccos(nu1(a)·nu2(a)) in (0,pi). Then:

1. The full one-sided Cartesian Taylor jets of U1 and U2 at a agree.
2. Their common first nonzero homogeneous Taylor term P_m is a nonzero complex
   harmonic polynomial of some finite degree m>=2, vanishing on both tangent
   planes through the origin.
3. theta(a)/pi is rational. If it is p/q in lowest terms, then 2<=q<=m.
4. theta is constant on every connected subset of the exposed transverse
   intersection set. This includes each connected exposed transverse arc.
5. For the fixed hypothetical pair, there is a finite integer M such that
   every such angle is p*pi/q with 2<=q<=M. In particular all these angles
   are uniformly separated from0 and pi. The entire exposed transverse
   intersection set is a compact smooth one-dimensional manifold without
   boundary, and hence a finite disjoint union of embedded circles (possibly
   empty). Each circle has constant rational angle. These circles cannot
   accumulate at a tangent contact or end by entering a bounded common-exterior
   cavity. M is solution-dependent; no estimate uniform over a full data fiber
   or recoverable from finite data is claimed.

Consequently, an exposed transverse intersection containing an irrational
angle or a connected arc with a nonconstant angle rules out equal far fields.
The hypotheses in this consequence describe a necessary condition for a
hypothetical pair; they do not restrict or replace the original target class.

No claim is made about nonexposed intersection points bordering only bounded
common-exterior cavities, tangent contacts, disjoint or nested boundaries,
or rational constant-angle configurations. No analytic continuation through
the missing common-interior sector is asserted. This candidate alone proves
neither the unrestricted uniqueness conjecture nor a physical counterexample.


# Part 3: genuine physical sound-soft ball normal trace

For every fixed k>0,d in S², the coefficient-one exp(ik x·d) scattering by the ball of radius a>0 satisfies |partial_nu U|>1/(1000a) at every boundary point when 0<ka<=9/14. The exact all-mode normal trace and infinite-tail estimates in the accompanying proof hold as stated. Numerical searches are diagnostic only, no absence statement at arbitrary ka is asserted.

# Unchanged original problem for quantifier context

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.
. Proof:
# Complete proofs, to be read independently and attacked as a whole


# Complete proof: boundary_finite_order

# Complete proof of the boundary finite-order interface

The proof uses real coordinates, real coefficient matrices, and real
quadratic energies. Its final application permits complex-valued u.
All coordinate neighborhoods below are shrunk finitely many times.

## 1. Nonzero component, locality, and harmonic lifting

Write u=a+ib. Because k is real, both a and b solve
(Delta+k^2)f=0 and have zero Dirichlet trace on the whole patch. At least
one has a nonzero germ at p. Indeed, if each vanished identically in some
one-sided neighborhood, their intersection would be a neighborhood where
u vanished identically. Fix a component a with nonzero germ.

This germ assumption is automatic from nontriviality on the incident
connected solution component. To see this without boundary unique
continuation, form w(x,t)=exp(k t)a(x) in the product with a small open
interval. Direct differentiation gives

    (Delta_x + partial_t^2)w
       = exp(k t)(Delta_x a+k^2 a)=0.                  (1.1)

Harmonic functions are real analytic in the interior: on any strictly
interior ball, the Poisson formula on a larger concentric ball has a
kernel real analytic in the inner variable, whose power series and
derivatives converge uniformly on smaller compact balls. Integration
therefore gives the convergent local Taylor series. Analytic identity
propagates along a finite chain of overlapping interior balls in a
connected open set. Consequently a component that vanishes on a
nonempty interior open subset vanishes on the whole connected component.
Apply this to both a and b if necessary. This is an interior argument,
and does not assume the boundary conclusion being proved.

The product boundary Gamma times the t interval is smooth and one-sided
in R^4. The real harmonic w is smooth up to it and zero there. The sign
in (1.1) matters: exp(k t), rather than exp(i k t), removes the positive
k^2 in the stated Helmholtz convention. No spectral condition on a
bounded domain is involved.

## 2. Actual boundary normal coordinates

Translate p to the origin and choose a smooth local parametrization
gamma(y), y in R^2, of Gamma. Choose its tangent vectors at y=0 to be
orthonormal. Let nu(y) be the unit normal pointing into D. Set

    F(y,s)=gamma(y)+s nu(y),
    mathcal F(y,t,s)=(F(y,s),t),                 s>=0.  (2.1)

The differential at (0,0) is invertible, so the inverse function theorem
and the one-sided boundary description give, on a small full coordinate
box, a smooth diffeomorphism whose s>0 part lies in D times the t
interval. The map itself is defined for signed s, although the solution
is used only for s>=0. Write z=(y,t,s) and

    v(z)=w(mathcal F(z)),       s>=0.

Differentiate F. Since nu is unit and orthogonal to the surface tangents,

    partial_alpha F dot partial_s F
       = (partial_alpha gamma+s partial_alpha nu) dot nu=0,
    partial_s F dot partial_s F=1.                     (2.2)

The added t coordinate is orthogonal to all the spatial coordinates.
Thus the pullback Euclidean metric G is exactly block diagonal with
respect to the tangential coordinates (y,t) and the normal coordinate s:

    G(z)=diag(G_T(y,s),1),
    G_T(y,s)=diag(gamma_s(y),1),
    (gamma_s)_{alpha beta}=partial_alpha F dot partial_beta F.

Let J=sqrt(det G)>0. The weak change-of-variables formula for the
Euclidean Laplacian is

    div_z(A_+(z) grad_z v)=0,
    A_+(z)=J(z)G(z)^(-1).                              (2.3)

For completeness, if phi is a test function in the coordinate domain,
then grad_x w=Dmathcal F^(-T) grad_z v, the volume element is J dz,
and their Dirichlet form is

    integral grad_x w dot grad_x(phi o mathcal F^(-1)) dx dt
      = integral J grad_z v dot
          [Dmathcal F^(-1)Dmathcal F^(-T)] grad_z phi dz.

The bracket is G^(-1), proving (2.3). There is no lower-order term.
A_+ is smooth on the closed half-box, real symmetric and uniformly
positive definite after shrinking; A_+(0)=I. Most importantly,

    (A_+)_{alpha s}=(A_+)_{s alpha}=0,
    (A_+)_{ss}=J,                                    (2.4)

where alpha now ranges over all three tangential coordinates. A generic
vertical graph-flattening map does not have property (2.4). The normal
coordinate choice is what makes the simple even coefficient reflection
valid.

## 3. Odd solution reflection and Lipschitz coefficients

In a small full coordinate ball define

    A(y,t,s)=A_+(y,t,|s|),
    V(y,t,s)=v(y,t,s) for s>=0,
    V(y,t,s)=-v(y,t,-s) for s<0.                       (3.1)

Set V=0 at s=0. Each entry of A is a smooth function composed with the
Lipschitz map (y,t,s) -> (y,t,|s|). Hence A is Lipschitz, still real
symmetric and uniformly elliptic, with A(0)=I. In particular there are
finite constants lambda>0 and L such that

    lambda |xi|^2 <= xi dot A(z)xi <= lambda^(-1)|xi|^2,
    |A(z)-I|<=L|z|,        |grad A(z)|<=L a.e.          (3.2)

Even reflection normally introduces a jump in the normal derivative
of A. We require Lipschitz regularity, not C^1 regularity. The reflected
metric and coefficient need not equal the natural metric of (2.1) at
negative signed s. In particular V is not asserted to be a Euclidean
harmonic extension through the original curved boundary.

Because v(y,t,0)=0 identically, all its tangential first derivatives
on s=0 are zero. Its odd extension has continuous tangential first
derivatives (both traces zero) and continuous normal first derivative
(both traces v_s(y,t,0)). Thus V is C^1 across s=0. The one-sided second
derivatives are bounded on smaller closed boxes; continuity of the
first derivatives shows that V is locally W^{2,infinity}, in particular
H^1, across the interface. No all-jets assumption was used for this
regularity assertion.

Here is also a weak verification that the reflection creates no source
supported on s=0. Let S(y,t,s)=(y,t,-s). Property (2.4) implies
A(Sz)=S A(z) S, identifying S with its diagonal orthogonal matrix.
For a compactly supported smooth test function phi in the full ball,
change variables by S in the lower half-ball to get

    integral_full A grad V dot grad phi
      = integral_{s>0} A_+ grad v dot grad[phi-phi o S]=0.  (3.3)

The bracket has zero trace on s=0 and vanishes at the remaining boundary
of its support, so it is an admissible Dirichlet test for (2.3). Equivalently,
the upper and lower normal fluxes, expressed with the same coordinate
orientation, both equal J v_s on the interface. This proves

    div(A grad V)=0                                   (3.4)

in distributions throughout a full ball, with no interface delta term.
V has nonzero germ because its upper restriction does.

## 4. Complete frequency estimate for this reflected solution

The following argument is in R^m, with m=4 in our application. It uses
only (3.2), (3.4), and the C^1, piecewise smooth, W^{2,infinity}
regularity just proved. Thus integrations below can either be carried
out on the two half-balls and added, or interpreted in weak form.
Interface fluxes cancel by continuity. This avoids importing a regularity
or approximation theorem for arbitrary rough weak solutions.

For z!=0 put r=|z|, eta=z/r, and define

    mu=eta dot A eta,           Z=A z/mu,
    Q=grad V dot A grad V,
    q=A grad V dot eta,
    H(r)=integral_{partial B_r} mu V^2,
    D(r)=integral_{B_r} Q.                           (4.1)

The ellipticity bounds give lambda<=mu<=lambda^(-1). From (3.2),
using |grad eta|<=C/r, we get, almost everywhere off the origin,

    mu=1+O(r),       |grad mu|<=C,
    Z=z+O(r^2),      DZ=I+O(r),      div Z=m+O(r).    (4.2)

For example, differentiate mu=1+eta dot(A-I)eta. Derivatives of eta
are multiplied by A-I=O(r), so no 1/r singularity remains. The same
calculation gives (4.2) for Z. All constants in this section depend only
on the finite local coefficient bounds, dimension and ellipticity.

First, H(r)>0 for all sufficiently small r. Otherwise continuity and
mu>0 imply V=0 on partial B_r. Testing (3.4) by V in B_r then gives
D(r)=0 and hence V=0 in B_r, contrary to its nonzero germ. This uses
the elementary zero-Dirichlet energy identity, not unique continuation.
Similarly D(r)>0: if its gradient vanished in B_r, V would be constant,
and its oddness and zero interface trace force that constant to be zero.
The same Dirichlet identity, without a zero sphere trace, gives

    D(r)=integral_{partial B_r} V q.                 (4.3)

### 4.1. Differentiating the height

On the sphere let T=A eta-mu eta. This is tangential. From (3.2),

    |T|<=Cr,       |div_{partial B_r} T|<=C.         (4.4)

To check the second bound, differentiate
T=(A-I)eta-[eta dot(A-I)eta]eta along the sphere. Derivatives of A
are bounded; derivatives of eta cost 1/r and are multiplied by A-I=O(r).
The tangential vector field is continuous and piecewise Lipschitz,
so its weak surface divergence has no additional interface measure.

Differentiate the sphere integral for H and use
mu V_r=q-T dot grad_{partial B_r}V. Surface integration by parts on
the full sphere, which has no boundary, yields

    H'(r)=(m-1)H(r)/r + 2 integral_{partial B_r} Vq
          + integral_{partial B_r}
              [partial_r mu+div_{partial B_r}T] V^2
         =(m-1)H(r)/r+2D(r)+E_H(r),
    |E_H(r)|<=C H(r).                               (4.5)

The derivative and identities hold for almost every r and H is locally
absolutely continuous for r>0. The lower ellipticity bound on mu was
used to absorb the unweighted integral of V^2 into H.

### 4.2. The Rellich identity in Euclidean coordinates

Use indices i,j,l and summation convention, write A=(a_ij), and let
V_i=partial_i V. Applying the product rule and (3.4) gives

    div[Q Z-2(Z dot grad V)A grad V]
      =(div Z)Q + Z_l (partial_l a_ij)V_i V_j
        -2(partial_i Z_l)V_l a_ij V_j.              (4.6)

The Hessian terms cancel by the symmetry of A: the term
2 Z_l a_ij V_i V_jl from Z dot grad Q cancels the differentiated
Hessian part of the second vector field. The remaining would-be term
-2(Z dot grad V) div(A grad V) is zero. Thus (4.6) is an identity,
not a quoted Rellich estimate.

By (4.2), its right side is

    (m-2)Q+E(z),          |E(z)|<=C|z| Q.            (4.7)

Indeed div Z contributes m Q+O(r)Q, DZ=I+O(r) contributes
-2Q+O(r)Q, and |Z||grad A||grad V|^2<=Cr Q by ellipticity.
On partial B_r, the definitions give exactly

    Z dot eta=r,        Z dot grad V=r q/mu.

Integrate (4.6) over B_r and use D'(r)=integral_{partial B_r}Q:

    r D'(r)-2r integral_{partial B_r} q^2/mu
       =(m-2)D(r)+integral_{B_r}E,

so

    D'(r)=(m-2)D(r)/r
           +2 integral_{partial B_r}q^2/mu+E_D(r),
    |E_D(r)|<=C D(r).                               (4.8)

There is no point mass at the origin: the vector fields in (4.6) are
locally Lipschitz, or one can remove B_epsilon and let epsilon decrease
to zero, using Z=O(|z|) and bounded first derivatives of V. At the
reflection interface, the vector field in (4.6) is continuous because
A, Z and grad V are continuous, so its interface contributions cancel.

### 4.3. Finite frequency and the polynomial lower bound

Set N(r)=rD(r)/H(r). It is positive, finite and locally absolutely
continuous on (0,R]. Combining (4.5) and (4.8) gives

    N'(r)= (2r/H(r))
             [integral_{partial B_r} q^2/mu-D(r)^2/H(r)]
            + E_N(r),
    |E_N(r)|<=C N(r).                               (4.9)

Weighted Cauchy--Schwarz and (4.3) imply

    D(r)^2 <= [integral mu V^2][integral q^2/mu].

Thus N'(r)>=-C N(r), and exp(Cr)N(r) is nondecreasing. In particular,
for any fixed sufficiently small R and every 0<r<=R,

    N(r)<=exp(CR)N(R)=:M<infinity.                  (4.10)

Divide (4.5) by H(r) and integrate its upper bound from r to R:

    log H(R)-log H(r)
       <=(m-1+2M)log(R/r)+C(R-r).

Exponentiation proves

    H(r)>=exp(-CR)H(R)(r/R)^(m-1+2M).              (4.11)

All steps are valid with almost-everywhere derivatives because the
functions involved are absolutely continuous on every [r,R], r>0.
The resulting inequalities extend to every such radius by continuity.
This proves the precise strong-unique-continuation estimate needed here
for the reflected class. It is not an assertion that every function with
a merely bounded measurable elliptic coefficient has this property.

## 5. Contradiction with all boundary jets zero

Suppose every one-sided Cartesian derivative of u at p is zero. The same
holds for a. Derivatives of exp(kt)a and the chain rule in the smooth
coordinate map show that every one-sided derivative of v at z=0 is zero.
For each integer j, Taylor's theorem along the segment tau z, 0<=tau<=1,
inside the closed positive half-box gives

    |v(z)|<=C_j |z|^j  for s>=0 near zero.          (5.1)

This Taylor argument uses only smoothness up to the boundary and bounded
derivatives on a smaller closed half-box; it does not require an analytic
boundary or a smooth extension of the solution to its other side. Odd
reflection preserves the value bound, so |V(z)|<=C_j|z|^j on the full
ball. Boundedness of mu therefore yields

    H(r)<=C'_j r^(m-1+2j).                          (5.2)

Choose an integer j>M. Inequalities (4.11) and (5.2), divided by
r^(m-1+2M), give a fixed positive number bounded by a constant times
r^(2(j-M)), which tends to zero. This contradiction proves that some
finite jet of u is nonzero at p.

## 6. Exact standard-source interface, and what is not imported

The primary standard source checked is Carlos Kenig and Zihui Zhao,
*Boundary unique continuation on C^1-Dini domains and the size of the
singular set*, arXiv:2102.07281v1 (15 February 2021), printed pp. 10--18,
Section 3, Proposition 3.10 and Corollary 3.28.

The source works with a real symmetric elliptic A, A(0)=I,
|A(X)-I|<=theta(|X|), |grad A(X)|<=theta(|X|)/|X|, and a Dini
integral of theta(r)/r. At a boundary it also assumes
<A(X)X,n_Omega(X)> >= 0, along with zero boundary trace.
Here theta(r)=Cr suffices. If one applies that proposition directly to
v in the upper coordinate half-space, its boundary sign condition is
exactly zero because s=0 and A has no tangential-normal cross entries.
All coefficient and boundary hypotheses are therefore checked explicitly.

Their Euclidean height in (3.14) uses the same radial coefficient called
mu here (called tilde-eta there). Their (3.31) is the logarithmic height
identity; (3.30) bounds the ratio of normalized heights from above and
therefore bounds the smaller-radius height from below. This is the
direction needed to exclude infinite-order vanishing. An upper bound
on small-radius height alone would not do so. The finite reference
frequency is supplied here by H(R)>0 and smoothness, not posited as an
extra quantitative hypothesis.

The complete proof of Proposition 3.10, including the source's Rellich
identity derivation, and the complete proof of Corollary 3.28 were read.
Sections 2 and 4 were consulted for precise domain and reduction context.
The source's special metric construction cites Aronszajn--Krzywicki--Szarski;
its proof was not separately read here and is not an unexamined dependency
of Sections 2--5 above, which instead derive the needed Euclidean identity
directly. The source's rigidity Corollary 3.26 and its equality-case
claims are unnecessary and not used. No assertion about a nonzero normal
derivative at every boundary point is borrowed from them.

The more general Dini-boundary reduction of their Section 4 is likewise
unneeded for this C-infinity normal-coordinate argument. No theorem
about intersecting analytic planes or an inverse scattering uniqueness
result from Cao--Diao--Liu--Zou is used.

## 7. Exact limitations and simple checks on overstatements

First, a disconnected solution set can carry u=0 on one component and
a nonzero Helmholtz solution on another. Every jet at a boundary point
of the zero component is then zero. Thus nontriviality must refer to
the incident component or local germ, as in the statement.

Second, for k!=0 the explicit real solution

    u(x_1,x_2,x_3)=x_1 sin(k x_3),       x_3>0,

is smooth, nonzero, solves (Delta+k^2)u=0, and vanishes on the whole
plane x_3=0. At the origin its normal first derivative is zero but
partial_1 partial_3 u=k!=0. For k=0, x_1 x_3 has the same role.
Thus finite order is not order one, even on a flat boundary.

Finally, the reflected PDE has Lipschitz variable coefficients. It is
not a Euclidean continuation across an arbitrary smooth physical wall.
Nothing in this proof matches jets belonging to different solutions or
different domains, constrains an intersection angle, or upgrades a
restricted geometry argument to the original complete obstacle class.


# Complete proof: transverse_intersection

# Complete local and compactness argument, pending fresh verification

The exact quantified assertion is in STATEMENT.md. All references below concern
standard PDE foundations or comparison literature, not a presumed original
uniqueness result. In particular a plane-nodal theorem is not directly applied
to smooth curved obstacle boundaries.

## 1. Local equality and one-sided jets

Rellich uniqueness and interior unique continuation give U1=U2 on E, the
unbounded common exterior component. Fix an exposed transverse intersection a.
Smooth boundary elliptic regularity gives C∞ one-sided extensions of Uj at a,
since the Dirichlet trace is zero on the whole smooth boundary patch. Their
Taylor coefficients are intrinsic: any two smooth extensions agreeing on one
side have the same derivatives at the boundary by continuity of derivatives.

Since a belongs to boundary(E), choose points a_l in E approaching a. Equality
of U1 and U2 on the open set E gives equality of every Cartesian derivative at
each a_l. Smooth boundary regularity makes these derivatives continuous up to
a from their respective exteriors. Taking the limit shows that every Taylor
coefficient at a agrees. This observation in fact does not need transversality.
No global connectedness of G1 intersection G2 is asserted, and its bounded
components need not be entered. The arbitrary smooth extensions are only used
to speak conveniently about Taylor polynomials; they are not claimed to solve
the PDE in the missing common-interior sector.

## 2. A finite nonzero leading term

We use the following precisely scoped standard boundary strong unique
continuation consequence: a C∞ solution of (Delta+k²)u=0 on one side of a
C∞ hypersurface, with zero Dirichlet values on a whole hypersurface patch,
cannot have all boundary Taylor derivatives zero at one point unless it is
zero on a neighborhood on that side. This applies separately to real and
imaginary components. A detailed normal-coordinate reflection/lifting proof
and the exact standard elliptic-UCP interface are supplied independently
in ../boundary_finite_order/PROOF.md, fully read by root in tool1bd790. That
proof derives the required frequency estimate explicitly. Its entire statement
and proof accompany the fresh verification input. This is an established
foundational consequence being proved in the packet, not a new assumption
on physical obstacles; no verifier acceptance is yet claimed.

Uj cannot vanish on any open part of Gj: interior unique continuation in the
connected Gj would force Uj=0 throughout Gj, whereas Uj=p+O(1/|x|) at infinity
and |p|=1. Hence the boundary consequence gives a finite first nonzero Taylor
degree m at a. By Section1 it is common to the two fields. Write this term as
P_m. It is a nonzero complex homogeneous polynomial, and m>=1 since Uj(a)=0.

If m>=2, the lowest-degree term of (Delta+k²)Uj=0 in its exterior cone is
Delta P_m at degree m-2. Taking one-sided Taylor coefficients therefore gives
Delta P_m=0 on an open cone and thus everywhere. For m=1 the same conclusion
is automatic. For every tangent vector v to boundary(Dj) at a, choose a smooth
boundary curve gamma(t)=a+t v+O(t²). The zero boundary condition and the absence
of lower Taylor terms give 0=Uj(gamma(t))=t^m P_m(v)+O(t^(m+1)). Thus P_m
vanishes identically on each of the two tangent planes. A nonzero linear
polynomial cannot vanish on two distinct planes, so m>=2.

## 3. Polynomial reflection and the denominator bound

First prove an elementary algebraic fact. If a harmonic polynomial P vanishes
on a plane Pi, then P is odd under reflection R_Pi in that plane. In coordinates
where Pi={x1=0}, write P=sum_j x1^j A_j(x2,x3). The zero trace says A_0=0.
The harmonic equation says

  (j+2)(j+1) A_(j+2) = -Delta_(x2,x3) A_j.

It follows inductively that every even A_j is zero, which is exactly oddness.
The argument applies to complex coefficients without modification.

Apply this to P_m and both tangent planes. The composition of their reflections
is a rotation by twice their angle about their intersection axis, and P_m is
invariant under that rotation. Choose cylindrical coordinates (r,phi,z) about
the axis, taking one tangent plane to phi=0 modulo pi. Restrict to r>0. Since
P_m has total degree m, its angular Fourier modes have integer frequencies
n with |n|<=m. Write

  P_m(r,phi,z)=sum_(n=-m)^m c_n(r,z) exp(i n phi).

Oddness under phi->-phi removes the n=0 mode. Nonzero P_m has a nonzero mode
with 1<=|n|<=m. Rotation invariance gives exp(2 i n theta)=1 for every such
mode. Thus n theta is an integer multiple of pi. In particular theta/pi=p/q
is rational in lowest terms and q divides n, so q<=m. Transversality excludes
theta=0,pi, and hence q>=2. If the composition uses the supplementary or
negative angle, the identical condition follows, since n is an integer.

## 4. Constancy and compactness of the transverse intersection set

The outward normals are continuous on each smooth boundary. Hence theta/pi
is a continuous map from the exposed transverse intersection set to Q. The
continuous image of a connected set is connected; a connected subset of Q
contains at most one point (an irrational number separates any two distinct
rational numbers). Thus theta is constant on any connected subset in question.

Finite order is uniformly bounded on the boundary of each *fixed* obstacle
for its fixed physical field. Indeed at each a in boundary(D1) there is a
Cartesian derivative of some finite order with nonzero value. Continuity of
that derivative up to the boundary makes it nonzero throughout a relative
neighborhood of a. Compactness of boundary(D1) gives a finite such cover;
the maximum order M of its selected derivatives bounds the first nonzero
Taylor degree everywhere. This uses no uniform geometry over different
obstacles. Increase M to2 if necessary; if the boundary is empty take M=2,
in which case T is empty and every assertion about it is vacuous. The angle values on the exposed
transverse set T therefore belong to the finite set

  {p*pi/q: 2<=q<=M, 1<=p<q, gcd(p,q)=1}.

For any sequence a_n in T converging in the compact boundary intersection,
the limit a also lies in boundary(E), which is closed. Continuity of the
normals and finiteness of this angle set put theta(a) strictly between0 and pi.
Thus the limit is still transverse and lies in T. Hence T is compact.

The transverse intersection I_reg of the two smooth hypersurfaces is a smooth
one-dimensional embedded manifold without boundary (it need not itself be
closed). T is relatively open in I_reg. To check the exposure issue carefully,
near any a in T choose smooth defining functions rhoj positive in Gj and
coordinates (rho1,rho2,z) as in the submersion theorem. In a coordinate box,
the common exterior is the connected positive quadrant rho1>0,rho2>0. Since
a is in boundary(E), this quadrant meets E and hence is wholly in E. Every
nearby point of I_reg in the coordinate box, represented by (0,0,z), is in
the boundary of that same quadrant and hence in boundary(E). It belongs to T.

Thus T is a compact embedded one-manifold without boundary. A compact
manifold has only finitely many components: it has a finite cover by connected
coordinate neighborhoods, each contained in one component. Each connected
compact one-manifold without boundary is diffeomorphic to a circle. This
proves the last assertion, including the exclusion of transverse curves
ending at tangent contact or losing exposure along an endpoint. No bound on
the number of circles across all possible obstacles is asserted.

## 5. Exact limitations and continued original-target attack

Only necessary conditions on hypothetical pairs have been derived. Rational
constant-angle local nodal configurations exist for Helmholtz solutions, so
this proof supplies no contradiction there. In particular, the entire real
Helmholtz field sin(a x1) sin(b x2) with a²+b²=k² vanishes on two orthogonal
planes. It is not the coefficient-one plane plus an outgoing scattered field
outside a bounded obstacle. This local example prevents mistaking the angle
constraint alone for a physical uniqueness argument.

The missing global step would have to exclude every remaining equal-data
configuration, including disjoint/nested walls and tangent contacts. Neither
finite order, the rational-angle conclusion, nor local analyticity in an
exterior domain supplies that step. No original endpoint is claimed.


# Complete proof: sphere_normal_zero

# 球障碍边界法向导数：独立反攻结果

状态：AUDIT_FINDING_ONLY（完整手写中间引理与精确标量运算）；球的任意半径零点问题 UNRESOLVED；原始障碍单入射远场问题 UNRESOLVED。本文件不宣称 RETHLAS_VERIFIED 或 HORIZON_LEAN_VERIFIED。

## 1. 结论与边界

本次未找到球边界法向导数的内纬度零点。两次独立参数化的浮点 Newton 搜索合计 8,760 个初值均未产生根候选；这不能证明无根。

**严格的限定引理。** 固定任意 k>0、d∈S²，取以原点为心、半径 a>0 的声软球，入射场严格为 exp(ik X·d)，振幅系数为一。若 0<ka≤9/14，则它的物理总场 U 满足

    |∂ν U(a xhat)| > 1/(1000 a),     对每个 xhat∈S²。

这里 ν 是从球指向外部的法向。特别地，这一频率—半径范围中没有边界临界点，也不可能出现由轴对称产生的 q=0 纬度圆。本引理没有证明原始问题 A 或构造 B，也没有证明任意光滑障碍的边界临界点孤立。

## 2. 真实物理解与精确归一化

记 x=ka，μ=xhat·d，h_l=h_l^(1)=j_l+i y_l。物理解唯一性与绕 d 的旋转对称性保证 U 仅依赖 r、μ。精确平面波展开为

    exp(ikrμ)=Σ_{l≥0}(2l+1)i^l j_l(kr)P_l(μ).

逐个球谐模态解径向方程，并在 r=a 处施加 U=0、对散射项施加出射条件，得到

    U(r,μ)=Σ_{l≥0}(2l+1)i^l [j_l(kr)-j_l(x)h_l(kr)/h_l(x)]P_l(μ).

实 x>0 时 j_l 与 y_l 不可能同时为零，因为 W(j_l,y_l)=x^(-2)。因此分母无零点。

采用 W(f,g)=fg'−f'g 的约定，

    j_l h_l'−j_l' h_l=i/x².

这个符号也可独立核对：球 Bessel 方程给 W'=−2W/x；小 x 的首项 j_l~x^l/(2l+1)!!、y_l~−(2l−1)!!x^(−l−1) 给 W(j_l,y_l)=x^(−2)。于是

    q_a(μ):=∂νU(a xhat)
           =−i/(ka²) Σ_{l≥0}(2l+1)i^l P_l(μ)/h_l(x).             (1)

对散射解逐模态取边界导数即可得到 (1) 的球谐系数；下面的绝对一致收敛估计使这个级数重构真实的光滑边界迹，而不是有限模态替代。

引入仅用于推导与数值条件改善的非零因子

    g_l(x)=x exp(−ix)h_l(x),
    S(x,μ)=Σ_{l≥0}(2l+1)i^l P_l(μ)/g_l(x).

那么

    q_a(μ)=−i exp(−ix) S(x,μ)/a,       |q_a(μ)|=|S(x,μ)|/a.     (2)

此操作没有改变入射场，也没有制造另一个散射问题。

## 3. 严格的无限尾项控制

对每个整数 l≥0 与实 x>0，精确恒等式为

    |h_l(x)|² = Σ_{n=0}^l [(2n)!(l+n)!/(2^(2n)(n!)²(l−n)!)] x^(−2n−2).

各项非负，n=l 项给出

    |h_l(x)|≥(2l−1)!!/x^(l+1),
    1/|g_l(x)|≤x^l/(2l−1)!!,                                  (3)

约定 (−1)!!=1。再用 |P_l(μ)|≤1（μ∈[−1,1]），令

    b_l(x)=(2l+1)x^l/(2l−1)!!.

便有

    b_(l+1)/b_l=x(2l+3)/(2l+1)².

这个比值随 l 严格下降并趋于零。因此对每个有限 x，S 在 μ∈[−1,1] 绝对一致收敛。一般截断在 N 项后，若

    ρ=x(2N+5)/(2N+3)²<1,

则

    |Σ_{l>N}(2l+1)i^lP_l(μ)/g_l(x)|≤b_(N+1)(x)/(1−ρ).          (4)

这是对完整无限级数的解析估计；它不是浮点残差。

## 4. 保留前两个模态的非零下界

由 g_0=−i、g_1=−(1+i/x)，前两个模态的和恰为

    S_01=i−[3x/(1+x²)]μ−i[3x²/(1+x²)]μ.

直接配方得

    |S_01|²=1/(1+x²)+[9x²/(1+x²)](μ−1/3)²
            ≥1/(1+x²).                                       (5)

对 l≥2，尾项比值至多 7x/25；当 x<25/7 时，(3)–(4) 给

    |S−S_01|≤T(x):=(5/3)x²/(1−7x/25).                         (6)

1/sqrt(1+x²) 单调下降，而 T(x) 在 (0,25/7) 单调上升。因此对 0<x≤9/14，

    |S|≥1/sqrt(1+x²)−T(x)
        ≥14/sqrt(277)−3375/4018.

最后这一常数严格大于 1/1000，完全精确的验证是

    196/277 − (3375/4018+1/1000)²
      =391812880563/1117994437000000 >0.

所有参与开方比较的量为正，故可以安全取平方根。结合 (2)，得到声明的 |q_a|>1/(1000a)。证毕。

## 5. 数值反攻与实际输出

运行时仅使用现有 Python 和 NumPy；未安装或升级软件。初次检查发现 scipy、mpmath、sympy 均不可导入，因此没有声称使用这些库、任意精度求根或区间包。

search.py 采用从精确 h_0、h_1 起的三项递推计算 Hankel 函数，采用 Legendre 三项递推及其微分递推，计算 F=Σ(2l+1)i^lP_l/h_l 及 F_x,F_μ。截断阶数 L=max(32,floor(x+7x^(1/3)+35))。Newton 初值为 160 个均匀 x∈[0.5,100] ×31 个均匀 μ∈[−0.98,0.98]，共 4,960 次；返回零个候选。

normalized_search.py 对 F/x²·exp(−ixμ) 使用相应精确形式的导数改写来改善 Newton 参数化。初值为 100 个均匀 x∈[1,250] ×38 个 μ（31 个均匀值在 [−0.99,0.99]，另有 1−10^(−j)，j=2,…,8），共 3,800 次；迭代允许 0.1<x<800，−1<μ<1；返回零个候选。完整脚本及真实终端输出均同目录保留。

这些有限初值不能覆盖连续参数域；迭代退出也不等于证明不存在根。搜索未给出任何严格的高频全域结论。求和的舍入误差未做区间封闭，搜索所用截断阶数也没有统一附带严格的数值尾项误差证书。解析公式 (4) 单独成立，但不能自动把这次浮点搜索升级为认证。因此两份搜索结果等级均为 DIAGNOSTIC_ONLY。

exact_scalar_check.py 使用 Python fractions.Fraction 的整数有理运算实际核对了第 4 节末尾的正数恒等式，输出 EXACT_RATIONAL_CHECK_PASS。它只核对证明中的标量算术，不是独立数学证明器。

## 6. 固定目标、几何含义与第一未解步骤

固定原题 k 与 d，无须改变它们：任一 x>0 对应球半径 a=x/k，场的系数仍严格为一。球是有界开集、边界解析从而 C∞、外部连通，符合原题几何许可条件。

若未来在某个 x>9/14、μ∈(−1,1) 找到并严格认证 S(x,μ)=0，轴对称性便给真实球边界上的整个圆形 q=0 集。由于 U 在边界恒为零，其切向导数全为零，q=0 也意味着全梯度为零。这将反驳一个无附加条件的“边界临界点只能孤立”命题；它仍然不构成两个同远场障碍。

本机制的第一未解步骤正是：是否存在 x>9/14、实 μ∈(−1,1) 满足复方程 S(x,μ)=0。两次搜索没有解决它。球的无零点（即使未来证明所有 x 均成立）也不能推出所有光滑障碍的无临界曲线或单入射远场唯一性。

## 7. 独立性与认证边界

先阅读且仅阅读任务允许的 ORIGINAL_PROBLEM.md 与 rh-workflow SKILL.md，随后保存 PRELIMINARY.md。未读取任何其他研究历史、旧证明、其他 lane 输出或记忆；全部研究写入限定的 sphere_normal_zero 目录。未启动额外子代理，未操作 Git、Goal 或 B，未改动运行栈。

本代理配置继承 Astra/ultra；有效远端 backend 身份未独立核验。原生 Rethlas/Horizon 健康与版本状态由父任务已完成，本支线没有重复检查，也没有冒称一次本支线 verifier 或 Lean 执行。本文及脚本可直接供父任务提交独立审查。


# Complete exact scalar arithmetic script

```python
from fractions import Fraction as F
from pathlib import Path
import platform, sys
import numpy
x=F(9,14)
r=F(7,25)*x
T=F(5,3)*x*x/(1-r)
L2=1/(1+x*x)
delta=F(1,1000)
margin=L2-(T+delta)**2
assert 0<r<1
assert T==F(3375,4018)
assert L2==F(196,277)
assert margin==F(391812880563,1117994437000000)
assert margin>0
print('EXACT_RATIONAL_CHECK_PASS')
print('x endpoint =',x)
print('tail ratio bound =',r)
print('infinite tail bound T =',T)
print('squared leading lower bound =',L2)
print('delta =',delta)
print('L^2-(T+delta)^2 =',margin,'> 0')
print('Conclusion, with analytic inequalities in PROOF.md: |q_a(mu)| > 1/(1000 a) for all 0<ka<=9/14, -1<=mu<=1.')
print('This is exact scalar arithmetic supporting the proof, not an independent mathematical verifier or Lean certification.')
print('Python:',sys.version)
print('NumPy:',numpy.__version__)

```


# Fresh complete verification boundary

Verify all actual mathematical assertions of Parts1–3 from their COMPLETE supplied proofs, not by importing a historical PASS. Explicitly check: harmonic lifting sign, normal coordinates/block diagonal A, weak odd reflection and absence of interface delta, frequency identities with Lipschitz coefficients, lower rather than upper growth, nonzero-germ and complex components; one-sided derivative matching along E-sequences, finite degree harmonic tangent polynomial, reflection angle denominator, compact-boundary uniform degree for a fixed field, closed AND relatively open exposed transverse locus, finite-circle conclusion without global common-exterior connectivity; physical ball normalization, Wronskian sign, full positive Hankel modulus identity, all-mode tail and exact scalar strict inequality. The original uniqueness alternatives printed for context are OPEN, not candidate claims. Do not equate local/scoped correctness with original-goal completion. No special obstacle assumptions may silently substitute. Source scope descriptions are provenance, not theorem assumptions. The numerical search has no certified absence claim. Fresh role must be gpt-6-astra / ultra; effective backend remains unverified. Preserve critical errors/gaps and precise scope; do not weaken the statement to obtain PASS.


Use AGENTS.md to verify the above proof for the statement.
2026-09-10T10:14:56.894697Z  WARN codex_skills::interface: ignoring interface.icon_small: icon path with '..' must resolve under plugin assets/
2026-09-10T10:14:56.894720Z  WARN codex_skills::interface: ignoring interface.icon_large: icon path with '..' must resolve under plugin assets/
codex
我会依次使用 `verify-sequential-statements`、`check-referenced-statements` 和 `synthesize-verification-report`，逐步检查三部分证明并保存核验记录。审查范围限于所给候选、公开原始文献和本次新推导；原始唯一性问题仍按未解决处理。
exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command "Get-Content -LiteralPath '.agents/skills/verify-sequential-statements/SKILL.md' -Raw" in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command "Get-Content -LiteralPath '.agents/skills/synthesize-verification-report/SKILL.md' -Raw" in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
   - Do similar-looking definitions actually match exactly?
   - Do similar-looking formulas in those definitions differ in a way that matters for the argument?
   - If the proof deduces one property from another, do the exact definitions and defining formulas of those two properties really support that deduction?
   - For each small deduction step, do all assumptions needed for that step actually hold?
5. Pay special attention to assumptions that an object exists or satisfies a property. Sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, unjustified existence or property assumptions about objects, suspiciously unused assumptions whose role is not justified, failure to distinguish between similar-looking definitions or formulas, or a hand-wavy deduction from one property to another.
9. Persist each checked item to `statement_checks` using `memory_append`.

## Output Contract

Append records to `statement_checks` with structure like:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## MCP Tools

- `memory_append`
- `memory_query`


 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Read all findings from:

- `statement_checks`
- `reference_checks`

Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Validate the output via `validate_verification_output`.
6. Persist output via `write_verification_output`.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## MCP Tools

- `memory_query`
- `memory_append`
- `validate_verification_output`
- `write_verification_output`


exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command "Get-Content -LiteralPath '.agents/skills/check-referenced-statements/SKILL.md' -Raw" in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
 succeeded in 161ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts.
5. Distinguish similar-looking definitions and compare their exact formulas, notation, and quantifiers. Do not collapse two definitions just because the names or formulas look close.
6. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
7. If the proof uses the referenced statement to obtain further conclusions, verify the transition from the referenced statement to those conclusions.
8. Treat a hand-wavy specialization, instantiation, or downstream deduction as a gap even when the cited theorem itself is valid.
9. Treat a logically invalid transition from the cited theorem to the claimed conclusion as a critical error.
10. If that downstream step deduces one property from another, compare the exact definitions and defining formulas of both properties before accepting the deduction.
11. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
12. If no match is found, use Codex's built-in web search with the same statement text.
13. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
14. Persist each reference check in `reference_checks`.

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Append records to `reference_checks` like:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- `memory_append`
- Codex's built-in web search


mcp: verification_agent/memory_init started
mcp: verification_agent/memory_init (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/search_arxiv_theorems started
mcp: verification_agent/search_arxiv_theorems (completed)
web search: 
web search: Kenig Zhao arXiv 2102.07281v1 Proposition 3.10 Corollary 3.28 A(0)=I theta Dini frequency H(r) doubling boundary <A(X)X,n(X)> nonnegative
codex
目前已检查到反射后的频率估计：`exp(kt)` 的符号正确，法向坐标确实使交叉系数为零，奇反射也未产生界面源项。正在核对增长下界的方向；两个独立审查任务同时检查交角集合的紧致性和球的全模态尾项。
web search: 
web search: 'Proposition 3.10'
web search: 
web search: 
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
codex
第一部分的逐步检查未发现错误或缺口，所需的确实是小半径处的增长下界。Kenig–Zhao 原文中的系数条件和高度定义也已对上；球证明的 Hankel 模平方公式已有 NIST DLMF 的精确对应，正在完成尾项和有理数运算复核。
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command "Get-ChildItem -LiteralPath 'results/20260910T101454Z_0a1dce9c3f6f' -Force | Select-Object Name,Mode" in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
 succeeded in 210ms:

Name       Mode
----       ----
ball_audit d----
log.md     -a---
prompt.md  -a---


2026-09-10T10:19:51.540235Z  WARN codex_core::hook_runtime: after_agent hook failed; continuing turn_id=01a08ad1-1610-75a3-a694-86e7ef7219ff hook_name=legacy_notify error=文件名或扩展名太长。 (os error 206)
2026-09-10T10:20:00.757641Z  WARN codex_core::hook_runtime: after_agent hook failed; continuing turn_id=01a08ad0-eb53-7192-bbd6-074e9a02db5d hook_name=legacy_notify error=文件名或扩展名太长。 (os error 206)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command "Get-Content -LiteralPath 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/BALL_AUDIT.md' -Raw" in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
web search: 
 succeeded in 0ms:
# Independent sequential audit of Part 3

Run: 20260910T101454Z_0a1dce9c3f6f. RH_MODE=AUDIT_RH.
Allowed history: supplied packet, public primary mathematical sources, fresh work only.
Requested mathematical role: gpt-6-astra / ultra. Effective backend unverified.
This helper reports findings to the root verifier; it does not issue the combined verification.json or promote the original problem.

## Assumptions and scope

The field is the outgoing sound-soft physical total field for the open ball centered at the origin with radius a>0, for the fixed real k>0, fixed d in S^2, and exactly incident amplitude one. The target lower bound is for 0<ka<=9/14 and every direction on the sphere, including the poles. The all-mode formula and general geometric tail estimate assert validity for every fixed finite x=ka>0. Numerical searches supply no mathematical absence theorem.

## Sequential findings

1. Section 1 states only the limited lower bound and explicitly distinguishes it from an arbitrary-radius or inverse-uniqueness conclusion. No scope mismatch.

2. Section 2: rotation invariance about d follows by applying a rotation to the unique exterior Dirichlet radiating solution. The incident field is unchanged by those rotations. The plane-wave expansion has precisely the coefficient (2l+1)i^l. At r=a, the scattered radial coefficient is -j_l(x)/h_l(x); h_l^(1) is the outgoing radial mode. There is no change of incident amplitude.

3. The Wronskian convention W(f,g)=fg'-f'g gives W(j_l,y_l)=x^-2 and W(j_l,h_l)=i x^-2. Thus k[j_l'(x)-j_l(x)h_l'(x)/h_l(x)]=-i k/(x^2 h_l(x))=-i/(ka^2 h_l(x)). The supplied sign is correct. Real j_l,y_l cannot both vanish because their Wronskian is nonzero; therefore h_l(x) cannot vanish for real x>0.

4. Boundary differentiation can be made coefficientwise by projecting the already smooth physical solution onto each Legendre mode, and then differentiating that single smooth radial coefficient. No unjustified differentiation of an infinite series is necessary. Once the proposed normal trace series is proved uniformly convergent, its Legendre coefficients agree with those of the physical normal trace; completeness and continuity identify them pointwise. This is the coefficient-reconstruction reasoning explicitly indicated in the supplied proof.

5. Since h_l(x)=e^(ix)g_l(x)/x, substitution gives q_a=-i e^(-ix)S/a, so |q_a|=|S|/a. The phase has modulus one; the coefficient-one physical incidence is preserved.

6. Section 3's full positive modulus identity is exactly the standard spherical-Bessel sum-of-squares identity with all coefficients and powers matching. For real x>0, j_l and y_l are real, so j_l^2+y_l^2=|h_l^(1)|^2. The top coefficient equals ((2l-1)!!)^2. The stated reciprocal estimate and convention at l=0 follow.

7. For real mu in [-1,1], |P_l(mu)|<=1. Hence the mode is bounded by b_l=(2l+1)x^l/(2l-1)!!. The exact ratio is x(2l+3)/(2l+1)^2. It decreases strictly in l>=0: for the continuous extension t>=0, the derivative of (2t+3)/(2t+1)^2 equals -2(2t+5)/(2t+1)^3<0. It tends to zero. The Weierstrass test gives uniform absolute convergence for each fixed finite x. For the tail beginning at l=N+1, the largest subsequent ratio is x(2N+5)/(2N+3)^2, exactly the supplied rho. Summing a geometric majorant proves (4).

8. Section 4: g_0=-i and g_1=-(1+i/x). Thus S_01=i-3x mu/(1+x^2)-3i x^2 mu/(1+x^2). Its squared modulus is 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), which equals the stated completed square centered at mu=1/3. The first-two-mode bound is uniform on the full physical interval, including the endpoints.

9. The tail begins with b_2=5x^2/3 and its largest ratio is 7x/25, so (6) is correct for 0<x<25/7. The leading lower bound decreases in x. The tail increases there, because the derivative of x^2/(1-cx) is x(2-cx)/(1-cx)^2>0 for c=7/25 and 0<x<1/c. The reverse triangle inequality has the required lower-bound direction.

10. At x=9/14, the tail is 3375/4018 and the squared leading bound is 196/277. The supplied exact rational difference is correct and positive. The compared quantities are positive; therefore the squared comparison implies 14/sqrt(277)-3375/4018>1/1000. The final inequality is strictly greater than 1/(1000a), including the endpoint ka=9/14.

11. Section 5's historical Newton counts, availability descriptions, and historical run identity are not independently certified by this helper. They are explicitly labeled diagnostic/provenance and are not dependencies of any mathematical conclusion. The supplied arithmetic identity was independently rerun using the prescribed installed interpreter; raw output is retained separately. No historical search is promoted to a root-absence claim.

12. Section 6: the ball has bounded open interior, analytic boundary, and connected exterior. For each fixed k, choosing a=x/k changes no fixed incidence parameter. If the assertion is read for a ball centered at c, its coefficient-one solution is e^(ik d.c) times the origin-ball solution in X-c; that unit-modulus phase preserves the normal-derivative modulus. A hypothetical interior-latitude zero produces a circle by axial symmetry, and zero Dirichlet trace makes all tangent derivatives zero, so q=0 also makes the full boundary gradient zero. This still would not produce two same-far-field obstacles. The text does not assert such a zero exists.

13. Section 7 and the exact script: computational arithmetic does not become an independent proof assistant, and the text correctly disclaims native verifier/Lean certification. The imports not needed for arithmetic do not affect its mathematical validity. Fresh verification here used standard-library exact rational arithmetic and records the actual installed Python version.

## Independent all-degree check of the modulus coefficients

This is a fresh analytic check of the identity, in addition to the exact standard-source match. It does not rely on finite computations.

Put L=l(l+1), f=x h_l^(1)(x), and B=f conjugate(f). The reduced spherical-Bessel equation is f''+(1-L/x^2)f=0. With Q=1-L/x^2 and Q real, direct product differentiation gives B'''+4QB'+2Q'B=0. The exact finite Hankel expression shows B is an even polynomial in x^-1 of degree at most 2l with constant term one. Write B=sum_(n=0)^l c_n x^(-2n), c_0=1. Comparing the coefficient of x^(-2n-3) gives

    c_(n+1) = (2n+1)(l-n)(l+n+1)c_n/[2(n+1)].

Multiplying this recurrence yields

    c_n = (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!].

All c_n are nonnegative, and positive for n<=l. This also checks termination at n=l and the top coefficient used by the proof. No all-order conclusion relies on the finite recurrence test in the Python script.

## Public-source checks

The required arXiv-theorem search was called first with the full all-degree modulus identity. Its three returns concerned P-splines, Heun functions, and Hermite expansions; none matched. DLMF was then read directly through the built-in web tool.

- NIST DLMF 10.49.17 and 10.49.18: the exact coefficient and sum-of-squares identity match the supplied formula after replacing the source degree n by l and summation index k by n. Source functions are the spherical Bessel j_n,y_n; x>0 makes the square sum equal the squared modulus. https://dlmf.nist.gov/10.49#E17 ; https://dlmf.nist.gov/10.49#E18
- NIST DLMF 10.49.1 and 10.49.6: the finite outgoing Hankel representation checks g_0,g_1 and supports the independent recurrence derivation. https://dlmf.nist.gov/10.49#E1 ; https://dlmf.nist.gov/10.49#E6
- NIST DLMF 10.50.1: W(j_n,y_n)=z^-2, matching the sign convention and the explicit proof in the packet. https://dlmf.nist.gov/10.50#E1
- NIST DLMF 10.60.7: the exact coefficient-one plane-wave expansion used by the packet. https://dlmf.nist.gov/10.60#E7
- NIST DLMF 10.47.1 and the surrounding scope: spherical-Bessel equation and nonnegative integer degrees. https://dlmf.nist.gov/10.47#E1

Because the identity is an exact checked standard identity, its concise invocation in the supplied proof is not classified as a gap. No new hypothesis or changed statement is needed to instantiate it.

## Error and gap lists

Critical errors: empty.
Mathematical gaps in Part 3: empty.
Repair hints needed for Part 3: none.
Provenance limitation: the historical search scripts/logs and effective backend are not verified; neither is used as proof evidence.

First remaining mathematical question in this mechanism: whether S(x,mu)=0 occurs for any real x>9/14 and -1<mu<1. No claim about its truth follows from this audit. Neither unrestricted obstacle uniqueness nor a physical equal-far-field counterexample is established.

## Reproduction

Run the existing interpreter, without installing packages:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'

The exact endpoint arithmetic and finite coefficient consistency checks must print PASS. Read the independent arbitrary-degree derivation and the listed primary formulas for the analytic parts. The actual computation printed Python 3.12.14 and the prescribed executable path.


exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command "Get-ChildItem -LiteralPath 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit' | Select-Object Name,Length" in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
 succeeded in 182ms:

Name                 Length
----                 ------
BALL_AUDIT.md          9131
CHECKSUMS.sha256        256
exact_ball_check.log    461
exact_ball_check.py    1292


web search: https://dlmf.nist.gov/10.49#E17
web search: 
web search: https://dlmf.nist.gov/10.49
exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command "Get-Content -LiteralPath 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py','results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.log' -Raw" in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
 succeeded in 174ms:
from fractions import Fraction as F
from math import factorial
import sys

x = F(9, 14)
r = F(7, 25) * x
tail = F(5, 3) * x*x / (1-r)
leading_squared = 1 / (1+x*x)
delta = F(1, 1000)
margin = leading_squared - (tail+delta)**2
assert 0 < r < 1
assert tail == F(3375, 4018)
assert leading_squared == F(196, 277)
assert margin == F(391812880563, 1117994437000000)
assert margin > 0
print('EXACT_RATIONAL_CHECK_PASS')
print('x endpoint =', x)
print('tail ratio =', r)
print('infinite tail bound =', tail)
print('squared leading lower bound =', leading_squared)
print('margin =', margin)

# Finite exact consistency tests of the all-order coefficient recurrence.
# The arbitrary-degree proof is the analytic argument in BALL_AUDIT.md;
# finite tests alone do not certify an all-degree identity.
for ell in range(101):
    current = F(1)
    for n in range(ell+1):
        formula = F(factorial(2*n)*factorial(ell+n),
                    4**n*factorial(n)**2*factorial(ell-n))
        assert current == formula
        if n < ell:
            current *= F((2*n+1)*(ell-n)*(ell+n+1), 2*(n+1))
print('EXACT_COEFFICIENT_RECURRENCE_CHECK_PASS: ell=0..100')
print('Python:', sys.version)
print('Executable:', sys.executable)
print('These are exact scalar/finite checks, not a formal theorem verifier.')

EXACT_RATIONAL_CHECK_PASS
x endpoint = 9/14
tail ratio = 9/50
infinite tail bound = 3375/4018
squared leading lower bound = 196/277
margin = 391812880563/1117994437000000
EXACT_COEFFICIENT_RECURRENCE_CHECK_PASS: ell=0..100
Python: 3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]
Executable: C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe
These are exact scalar/finite checks, not a formal theorem verifier.


web search: 
web search: https://dlmf.nist.gov/10.49
codex
三部分的数学检查均未发现错误或缺口。交角集合的“闭合”和“相对开”两步都成立，有限圆周结论也随之成立；球的严格有理数余量已用指定解释器复算通过。现在汇总逐项记录并写入最终 `verification.json`，结论仅覆盖这三个局部／限定结果。
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
web search: 
web search: site.math.ucdavis.edu/~hunter "Theorem 4.31" "Corollary 4.32" ...
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_query started
mcp: verification_agent/memory_query (completed)
mcp: verification_agent/memory_query started
mcp: verification_agent/memory_query (completed)
mcp: verification_agent/memory_query started
mcp: verification_agent/memory_query (completed)
exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command "Get-FileHash -LiteralPath 'results/20260910T101454Z_0a1dce9c3f6f/prompt.md' -Algorithm SHA256 | Select-Object Hash" in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
 succeeded in 191ms:

Hash
----
9D11DCC5B979BED89CAA79ADF8F407646A02575B0B2247E2512FE6662E64588C


mcp: verification_agent/validate_verification_output started
mcp: verification_agent/validate_verification_output (completed)
apply patch
patch: completed
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification\results\20260910T101454Z_0a1dce9c3f6f\DEPENDENCY_GRAPH.mmd
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification\results\20260910T101454Z_0a1dce9c3f6f\RESULT.md
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification\results\20260910T101454Z_0a1dce9c3f6f\STATE_DELTA.json
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification\results\20260910T101454Z_0a1dce9c3f6f\reference_checks.json
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification\results\20260910T101454Z_0a1dce9c3f6f\statement_checks.json
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
new file mode 100644
index 0000000000000000000000000000000000000000..744a59286598334fa9e53d632012b98ed1519b92
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
@@ -0,0 +1,38 @@
+flowchart TD
+  H1["Part 1 hypotheses: smooth one side, zero trace, nonzero germ"] --> L["Real component and exp(kt) harmonic lift"]
+  L --> C["Normal coordinates: A = J G inverse, block diagonal"]
+  C --> R["Odd V, even Lipschitz A; weak PDE without interface source"]
+  R --> F["Height and Euclidean Rellich identities"]
+  F --> N["N prime >= -C N; finite solution-dependent frequency bound"]
+  N --> B["Polynomial lower bound for H"]
+  B --> J["Flat-jet contradiction: finite boundary order"]
+  KZ["Kenig-Zhao source interface checked"] -. "comparison only; direct proof retained" .-> F
+  EQ["Physical equal full complex far fields"] --> E["Rellich plus interior UCP: equality on E"]
+  REG["Smooth boundary Dirichlet regularity"] --> JM["All jets match along E sequences"]
+  E --> JM
+  PH["Connected individual exteriors and coefficient-one incidence"] --> NZ["Nonzero local germ at each boundary point"]
+  NZ --> J
+  J --> P["Common nonzero harmonic leading polynomial"]
+  JM --> P
+  TRANS["Two transverse tangent planes"] --> P
+  P --> ANG["Odd reflections and angular Fourier modes: rational angle, q <= m"]
+  ANG --> CONST["Continuous angle is constant on connected subsets"]
+  J --> COVER["Finite cover of fixed compact boundary: uniform order M"]
+  COVER --> FIN["Finite allowed angle set"]
+  ANG --> FIN
+  FIN --> CLOSED["Exposed transverse locus T is closed and compact"]
+  E --> OPEN["Connected positive quadrant proves T relatively open"]
+  TRANS --> OPEN
+  CLOSED --> CIRC["Compact embedded 1-manifold: finitely many circles"]
+  OPEN --> CIRC
+  CONST --> CIRC
+  BALL["Physical coefficient-one sound-soft ball"] --> MODES["Outgoing modal coefficients and correct Wronskian sign"]
+  MODES --> TRACE["q = -i exp(-ix) S / a"]
+  DLMF["Exact positive all-degree Hankel modulus identity"] --> TAIL["Absolute uniform convergence and analytic infinite tail"]
+  TRACE --> BOUND["Two-mode lower bound minus infinite tail"]
+  TAIL --> BOUND
+  EXACT["Exact positive rational endpoint margin"] --> BALLTHM["For 0 < ka <= 9/14: absolute normal trace > 1/(1000a)"]
+  BOUND --> BALLTHM
+  CIRC -. "necessary conditions only" .-> OPENARROW["OPEN: exclude every remaining distinct equal-data pair"]
+  BALLTHM -. "scoped result only" .-> OPENARROW
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
new file mode 100644
index 0000000000000000000000000000000000000000..1e9a54a7154a8c8d431701847283dadaec7c6faf
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
@@ -0,0 +1,291 @@
+# C016 scoped proof verification
+
+Terminal verdict: **PROVED**, scoped only to Parts 1–3 of this packet.
+
+Run: `20260910T101454Z_0a1dce9c3f6f`. `RH_MODE=AUDIT_RH`.
+
+The original fixed-incidence inverse-obstacle alternatives remain **UNRESOLVED**. This artifact records fresh proof checking; it does not edit or promote canonical project claims.
+
+## Theorem statements and hypotheses
+
+1. Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.
+2. Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.
+3. Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14.
+
+Part 1 retains real k, a smooth one-sided hypersurface patch, a complex smooth-up-to-boundary Helmholtz solution with zero trace, and a nonzero germ on the adjoining solution side. Part 2 retains fixed k>0 and d, coefficient-one incidence, bounded open obstacles with smooth one-sided boundaries, connected individual exteriors, physical outgoing sound-soft fields, and equality of their complete complex far fields. Exposure to E and transverse normals are required only for the corresponding local conclusions. Part 3 retains the physical ball, fixed k and d, positive radius, and the stated range of ka.
+
+## Proof checks in supplied textual order
+
+### 1. boundary_finite_order §1: Nonzero component, locality, and harmonic lifting
+
+- Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.
+- For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.
+- The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.
+- Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step.
+
+No critical error or gap detected.
+
+### 2. boundary_finite_order §2: Actual boundary normal coordinates
+
+- At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.
+- partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.
+- The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.
+- Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly.
+
+No critical error or gap detected.
+
+### 3. boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients
+
+- Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.
+- Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.
+- With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.
+- The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.
+- The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall.
+
+No critical error or gap detected.
+
+### 4. boundary_finite_order §4: Frequency quantities and positivity
+
+- For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.
+- Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.
+- If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.
+- If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.
+- Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta.
+
+No critical error or gap detected.
+
+### 5. boundary_finite_order §4.1: Differentiating the height
+
+- T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.
+- The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).
+- On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.
+- These derivative identities hold a.e.; H is locally absolutely continuous on (0,R].
+
+No critical error or gap detected.
+
+### 6. boundary_finite_order §4.2: Euclidean Rellich identity
+
+- Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.
+- The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.
+- Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.
+- On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.
+- Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero.
+
+No critical error or gap detected.
+
+### 7. boundary_finite_order §4.3: Finite frequency and polynomial lower bound
+
+- Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.
+- Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.
+- N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.
+- Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).
+- Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii.
+
+No critical error or gap detected.
+
+### 8. boundary_finite_order §5: Contradiction with all boundary jets zero
+
+- Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.
+- A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.
+- Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).
+- Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.
+- This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate.
+
+No critical error or gap detected.
+
+### 9. boundary_finite_order §6: Source interface
+
+- The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.
+- Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.
+- Historical statements that another role read sources are provenance only; this audit checks the public source directly.
+
+No critical error or gap detected.
+
+### 10. boundary_finite_order §7: Limitations and examples
+
+- Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.
+- For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.
+- No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1.
+
+No critical error or gap detected.
+
+### 11. transverse_intersection §1: Local equality and one-sided jets
+
+- The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.
+- Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.
+- At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.
+- Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle.
+
+No critical error or gap detected.
+
+### 12. transverse_intersection §2: Finite nonzero leading term
+
+- Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.
+- The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.
+- Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.
+- For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.
+- A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2.
+
+No critical error or gap detected.
+
+### 13. transverse_intersection §3: Polynomial reflection and denominator bound
+
+- Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.
+- Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.
+- At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.
+- Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.
+- Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2.
+
+No critical error or gap detected.
+
+### 14. transverse_intersection §4, first paragraph: Connected-set angle constancy
+
+- Continuous outward normals make theta/pi continuous on the exposed transverse locus T.
+- The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.
+- Thus every connected subset of T, including every connected exposed transverse arc, has constant angle.
+
+No critical error or gap detected.
+
+### 15. transverse_intersection §4: Fixed-field uniform degree and closedness
+
+- At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.
+- The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.
+- Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.
+- For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.
+- Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact.
+
+No critical error or gap detected.
+
+### 16. transverse_intersection §4: Relative openness, manifold structure, and finite circles
+
+- Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.
+- Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.
+- Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.
+- Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.
+- Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.
+- This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected.
+
+No critical error or gap detected.
+
+### 17. transverse_intersection §5: Scope and continued original-target limitation
+
+- The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.
+- The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.
+- The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.
+- Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus.
+
+No critical error or gap detected.
+
+### 18. sphere_normal_zero §1: Scoped physical lower bound
+
+- The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.
+- The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem.
+
+No critical error or gap detected.
+
+### 19. sphere_normal_zero §2: Physical solution and exact normalization
+
+- Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.
+- Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.
+- For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.
+- Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.
+- Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.
+- Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem.
+
+No critical error or gap detected.
+
+### 20. sphere_normal_zero §3: Full positive Hankel modulus identity
+
+- The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.
+- An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.
+- Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.
+- The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!.
+
+No critical error or gap detected.
+
+### 21. sphere_normal_zero §3: All-mode convergence and tail bound
+
+- The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.
+- The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.
+- For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.
+- The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.
+- No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate.
+
+No critical error or gap detected.
+
+### 22. sphere_normal_zero §4: Two modes and strict lower bound
+
+- The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.
+- Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.
+- The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.
+- The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.
+- Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.
+- Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14.
+
+No critical error or gap detected.
+
+### 23. sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics
+
+- The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.
+- The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.
+- A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.
+- The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests.
+
+No critical error or gap detected.
+
+### 24. sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations
+
+- For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.
+- A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.
+- The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.
+- Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.
+- Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks.
+
+No critical error or gap detected.
+
+## Dependencies and public-source instantiations
+
+- **boundary_finite_order §6 / Kenig–Zhao §3.** For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio. Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports. Sources: [source 1](https://arxiv.org/pdf/2102.07281v1)
+
+  Retrieval: Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.
+
+- **transverse_intersection §1 / Rellich and outgoing asymptotics.** For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2). Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E. Sources: [source 1](https://arxiv.org/pdf/1209.0982)
+
+  Retrieval: Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.
+
+- **transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity.** A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary. Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption. Sources: [source 1](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)
+
+  Retrieval: Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.
+
+- **sphere_normal_zero §3 / positive all-degree modulus identity.** For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2). The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound. Sources: [source 1](https://dlmf.nist.gov/10.49#E17)
+
+  Retrieval: Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.
+
+- **sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization.** The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x). These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention. Sources: [source 1](https://dlmf.nist.gov/10.60#E7), [source 2](https://dlmf.nist.gov/10.50#E1), [source 3](https://dlmf.nist.gov/10.49#E1), [source 4](https://dlmf.nist.gov/10.49#E6)
+
+  Retrieval: Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.
+
+## Scope limitations and first open arrow
+
+No unsupported implication was found inside the three scoped proofs. Their constants and degree bounds are solution-dependent, and they give no uniform bound across varying obstacles or a full data fiber. The reflected PDE is not Euclidean continuation through an arbitrary physical wall. Rational constant-angle configurations, tangencies, disjoint or nested walls, and nonexposed contacts are not ruled out. The ball theorem does not assert absence of zeros at arbitrary ka. No historical Newton result, model consensus, or formalization status was used as theorem evidence.
+
+Exactly one first open arrow for the original target is recorded:
+
+> The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.
+
+This arrow is unproved. No exact distinct equal-far-field pair is constructed.
+
+## Reproduction and execution provenance
+
+Read `statement_checks.json` in array order and `reference_checks.json` for exact hypotheses and source matching. They snapshot the corresponding persistent memory channels. Read `ball_audit/BALL_AUDIT.md` for the independent all-degree coefficient derivation. Reproduce the exact arithmetic with the installed interpreter:
+
+```powershell
+& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'
+```
+
+The retained raw log prints `EXACT_RATIONAL_CHECK_PASS` and the exact positive fraction `391812880563/1117994437000000`. Its finite l<=100 recurrence checks are supplementary; the arbitrary-degree result follows from the checked analytic identity. No installation, runtime replacement, branch/control edit, B operation, publication, merger, or Goal-status change was performed.
+
+The mathematical helper roles were explicitly requested as `gpt-6-astra / ultra`. Effective backend identity remains unverified. Historical search scripts, historical source-reading activity, and previous verifier results were not read or relied upon. No Lean build or axiom audit was run or claimed here.
+
+The frozen run input is `prompt.md`, SHA-256 `9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c`. `verification.json` is the machine-readable output; `CHECKSUMS.sha256` covers the final local evidence artifacts and input. Runtime `log.md` is intentionally excluded because it may continue changing as the run finishes.
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
new file mode 100644
index 0000000000000000000000000000000000000000..09b74f2b87af463ce0004a5b8ed43e3f9c33bb82
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
@@ -0,0 +1,42 @@
+{
+  "run_id": "20260910T101454Z_0a1dce9c3f6f",
+  "RH_MODE": "AUDIT_RH",
+  "terminal_verdict": "PROVED",
+  "terminal_verdict_scope": "Only the three supplied local/scoped mathematical candidates; fresh proof audit, not original-problem resolution.",
+  "verification_verdict": "correct",
+  "accepted_scopes": [
+    "Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.",
+    "Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.",
+    "Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14."
+  ],
+  "critical_errors": [],
+  "gaps": [],
+  "canonical_changes": [],
+  "original_problem_status": "UNRESOLVED",
+  "first_open_arrow": "The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.",
+  "hypotheses_changed": false,
+  "source_input": "prompt.md",
+  "source_input_sha256": "9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c",
+  "allowed_history_visibility": "Supplied packet, required verifier skills, public primary sources, and fresh work only.",
+  "model_policy": {
+    "requested_model": "gpt-6-astra",
+    "requested_reasoning_effort": "ultra",
+    "helper_configuration": "gpt-6-astra / ultra explicitly requested",
+    "effective_backend": "UNVERIFIED"
+  },
+  "formal_proof_run": false,
+  "math_execution": {
+    "interpreter": "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe",
+    "script": "ball_audit/exact_ball_check.py",
+    "raw_log": "ball_audit/exact_ball_check.log",
+    "scope": "Exact rational endpoint arithmetic and supplementary finite coefficient consistency checks; all-order identity has independent analytic justification."
+  },
+  "done_when": {
+    "all_proofs_checked_in_textual_order": true,
+    "references_checked": true,
+    "all_findings_persisted": true,
+    "verification_output_required": "verification.json"
+  },
+  "authority_note": "This local delta proposes no canonical ledger or workflow edits. Only the project root adjudicator may promote claims in control state."
+}
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..3776e56fe1aacd388875b78244cd575d903a1d86
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
@@ -0,0 +1,80 @@
+[
+  {
+    "location": "boundary_finite_order §6 / Kenig–Zhao §3",
+    "referenced_statement": "For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/2102.07281v1",
+    "source_locations": [
+      "§3 equations (3.1)–(3.3)",
+      "Proposition 3.10",
+      "Remark 3.13, equation (3.14)",
+      "Corollary 3.28, equations (3.30)–(3.31)"
+    ],
+    "context_expansion": "Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports.",
+    "retrieval": "Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 / Rellich and outgoing asymptotics",
+    "referenced_statement": "For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2).",
+    "arxiv_match_found": true,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/1209.0982",
+    "source_locations": [
+      "Valter Pohjola, Proposition 2.8",
+      "Proposition 4.8"
+    ],
+    "context_expansion": "Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E.",
+    "retrieval": "Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity",
+    "referenced_statement": "A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf",
+    "source_locations": [
+      "John K. Hunter, Notes on Partial Differential Equations, §4.12",
+      "Theorem 4.31 and Corollary 4.32, printed p.116"
+    ],
+    "context_expansion": "Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption.",
+    "retrieval": "Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3 / positive all-degree modulus identity",
+    "referenced_statement": "For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2).",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://dlmf.nist.gov/10.49#E17",
+    "source_locations": [
+      "NIST DLMF 10.49.17–18"
+    ],
+    "context_expansion": "The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound.",
+    "retrieval": "Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization",
+    "referenced_statement": "The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x).",
+    "arxiv_match_found": null,
+    "web_match_found": true,
+    "sources": [
+      "https://dlmf.nist.gov/10.60#E7",
+      "https://dlmf.nist.gov/10.50#E1",
+      "https://dlmf.nist.gov/10.49#E1",
+      "https://dlmf.nist.gov/10.49#E6"
+    ],
+    "context_expansion": "These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention.",
+    "retrieval": "Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..f07e4fa08808a39bb57fbad82c485fa3dea6a561
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
@@ -0,0 +1,302 @@
+[
+  {
+    "location": "boundary_finite_order §1: Nonzero component, locality, and harmonic lifting",
+    "deductions": [
+      "Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.",
+      "For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.",
+      "The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.",
+      "Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §2: Actual boundary normal coordinates",
+    "deductions": [
+      "At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.",
+      "partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.",
+      "The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.",
+      "Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients",
+    "deductions": [
+      "Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.",
+      "Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.",
+      "With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.",
+      "The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.",
+      "The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4: Frequency quantities and positivity",
+    "deductions": [
+      "For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.",
+      "Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.",
+      "If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.",
+      "If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.",
+      "Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.1: Differentiating the height",
+    "deductions": [
+      "T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.",
+      "The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).",
+      "On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.",
+      "These derivative identities hold a.e.; H is locally absolutely continuous on (0,R]."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.2: Euclidean Rellich identity",
+    "deductions": [
+      "Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.",
+      "The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.",
+      "Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.",
+      "On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.",
+      "Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.3: Finite frequency and polynomial lower bound",
+    "deductions": [
+      "Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.",
+      "Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.",
+      "N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.",
+      "Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).",
+      "Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §5: Contradiction with all boundary jets zero",
+    "deductions": [
+      "Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.",
+      "A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.",
+      "Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).",
+      "Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.",
+      "This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §6: Source interface",
+    "deductions": [
+      "The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.",
+      "Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.",
+      "Historical statements that another role read sources are provenance only; this audit checks the public source directly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §7: Limitations and examples",
+    "deductions": [
+      "Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.",
+      "For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.",
+      "No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1: Local equality and one-sided jets",
+    "deductions": [
+      "The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.",
+      "Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.",
+      "At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.",
+      "Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §2: Finite nonzero leading term",
+    "deductions": [
+      "Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.",
+      "The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.",
+      "Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.",
+      "For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.",
+      "A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §3: Polynomial reflection and denominator bound",
+    "deductions": [
+      "Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.",
+      "Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.",
+      "At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.",
+      "Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.",
+      "Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4, first paragraph: Connected-set angle constancy",
+    "deductions": [
+      "Continuous outward normals make theta/pi continuous on the exposed transverse locus T.",
+      "The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.",
+      "Thus every connected subset of T, including every connected exposed transverse arc, has constant angle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Fixed-field uniform degree and closedness",
+    "deductions": [
+      "At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.",
+      "The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.",
+      "Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.",
+      "For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.",
+      "Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Relative openness, manifold structure, and finite circles",
+    "deductions": [
+      "Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.",
+      "Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.",
+      "Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.",
+      "Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.",
+      "Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.",
+      "This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §5: Scope and continued original-target limitation",
+    "deductions": [
+      "The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.",
+      "The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.",
+      "The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.",
+      "Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §1: Scoped physical lower bound",
+    "deductions": [
+      "The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.",
+      "The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2: Physical solution and exact normalization",
+    "deductions": [
+      "Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.",
+      "Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.",
+      "For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.",
+      "Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.",
+      "Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.",
+      "Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: Full positive Hankel modulus identity",
+    "deductions": [
+      "The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.",
+      "An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.",
+      "Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.",
+      "The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: All-mode convergence and tail bound",
+    "deductions": [
+      "The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.",
+      "The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.",
+      "For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.",
+      "The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.",
+      "No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §4: Two modes and strict lower bound",
+    "deductions": [
+      "The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.",
+      "Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.",
+      "The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.",
+      "The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.",
+      "Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.",
+      "Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics",
+    "deductions": [
+      "The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.",
+      "The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.",
+      "A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.",
+      "The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations",
+    "deductions": [
+      "For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.",
+      "A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.",
+      "The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.",
+      "Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.",
+      "Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+

diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
new file mode 100644
index 0000000000000000000000000000000000000000..744a59286598334fa9e53d632012b98ed1519b92
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
@@ -0,0 +1,38 @@
+flowchart TD
+  H1["Part 1 hypotheses: smooth one side, zero trace, nonzero germ"] --> L["Real component and exp(kt) harmonic lift"]
+  L --> C["Normal coordinates: A = J G inverse, block diagonal"]
+  C --> R["Odd V, even Lipschitz A; weak PDE without interface source"]
+  R --> F["Height and Euclidean Rellich identities"]
+  F --> N["N prime >= -C N; finite solution-dependent frequency bound"]
+  N --> B["Polynomial lower bound for H"]
+  B --> J["Flat-jet contradiction: finite boundary order"]
+  KZ["Kenig-Zhao source interface checked"] -. "comparison only; direct proof retained" .-> F
+  EQ["Physical equal full complex far fields"] --> E["Rellich plus interior UCP: equality on E"]
+  REG["Smooth boundary Dirichlet regularity"] --> JM["All jets match along E sequences"]
+  E --> JM
+  PH["Connected individual exteriors and coefficient-one incidence"] --> NZ["Nonzero local germ at each boundary point"]
+  NZ --> J
+  J --> P["Common nonzero harmonic leading polynomial"]
+  JM --> P
+  TRANS["Two transverse tangent planes"] --> P
+  P --> ANG["Odd reflections and angular Fourier modes: rational angle, q <= m"]
+  ANG --> CONST["Continuous angle is constant on connected subsets"]
+  J --> COVER["Finite cover of fixed compact boundary: uniform order M"]
+  COVER --> FIN["Finite allowed angle set"]
+  ANG --> FIN
+  FIN --> CLOSED["Exposed transverse locus T is closed and compact"]
+  E --> OPEN["Connected positive quadrant proves T relatively open"]
+  TRANS --> OPEN
+  CLOSED --> CIRC["Compact embedded 1-manifold: finitely many circles"]
+  OPEN --> CIRC
+  CONST --> CIRC
+  BALL["Physical coefficient-one sound-soft ball"] --> MODES["Outgoing modal coefficients and correct Wronskian sign"]
+  MODES --> TRACE["q = -i exp(-ix) S / a"]
+  DLMF["Exact positive all-degree Hankel modulus identity"] --> TAIL["Absolute uniform convergence and analytic infinite tail"]
+  TRACE --> BOUND["Two-mode lower bound minus infinite tail"]
+  TAIL --> BOUND
+  EXACT["Exact positive rational endpoint margin"] --> BALLTHM["For 0 < ka <= 9/14: absolute normal trace > 1/(1000a)"]
+  BOUND --> BALLTHM
+  CIRC -. "necessary conditions only" .-> OPENARROW["OPEN: exclude every remaining distinct equal-data pair"]
+  BALLTHM -. "scoped result only" .-> OPENARROW
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
new file mode 100644
index 0000000000000000000000000000000000000000..1e9a54a7154a8c8d431701847283dadaec7c6faf
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
@@ -0,0 +1,291 @@
+# C016 scoped proof verification
+
+Terminal verdict: **PROVED**, scoped only to Parts 1–3 of this packet.
+
+Run: `20260910T101454Z_0a1dce9c3f6f`. `RH_MODE=AUDIT_RH`.
+
+The original fixed-incidence inverse-obstacle alternatives remain **UNRESOLVED**. This artifact records fresh proof checking; it does not edit or promote canonical project claims.
+
+## Theorem statements and hypotheses
+
+1. Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.
+2. Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.
+3. Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14.
+
+Part 1 retains real k, a smooth one-sided hypersurface patch, a complex smooth-up-to-boundary Helmholtz solution with zero trace, and a nonzero germ on the adjoining solution side. Part 2 retains fixed k>0 and d, coefficient-one incidence, bounded open obstacles with smooth one-sided boundaries, connected individual exteriors, physical outgoing sound-soft fields, and equality of their complete complex far fields. Exposure to E and transverse normals are required only for the corresponding local conclusions. Part 3 retains the physical ball, fixed k and d, positive radius, and the stated range of ka.
+
+## Proof checks in supplied textual order
+
+### 1. boundary_finite_order §1: Nonzero component, locality, and harmonic lifting
+
+- Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.
+- For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.
+- The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.
+- Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step.
+
+No critical error or gap detected.
+
+### 2. boundary_finite_order §2: Actual boundary normal coordinates
+
+- At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.
+- partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.
+- The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.
+- Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly.
+
+No critical error or gap detected.
+
+### 3. boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients
+
+- Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.
+- Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.
+- With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.
+- The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.
+- The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall.
+
+No critical error or gap detected.
+
+### 4. boundary_finite_order §4: Frequency quantities and positivity
+
+- For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.
+- Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.
+- If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.
+- If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.
+- Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta.
+
+No critical error or gap detected.
+
+### 5. boundary_finite_order §4.1: Differentiating the height
+
+- T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.
+- The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).
+- On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.
+- These derivative identities hold a.e.; H is locally absolutely continuous on (0,R].
+
+No critical error or gap detected.
+
+### 6. boundary_finite_order §4.2: Euclidean Rellich identity
+
+- Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.
+- The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.
+- Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.
+- On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.
+- Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero.
+
+No critical error or gap detected.
+
+### 7. boundary_finite_order §4.3: Finite frequency and polynomial lower bound
+
+- Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.
+- Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.
+- N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.
+- Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).
+- Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii.
+
+No critical error or gap detected.
+
+### 8. boundary_finite_order §5: Contradiction with all boundary jets zero
+
+- Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.
+- A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.
+- Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).
+- Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.
+- This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate.
+
+No critical error or gap detected.
+
+### 9. boundary_finite_order §6: Source interface
+
+- The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.
+- Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.
+- Historical statements that another role read sources are provenance only; this audit checks the public source directly.
+
+No critical error or gap detected.
+
+### 10. boundary_finite_order §7: Limitations and examples
+
+- Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.
+- For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.
+- No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1.
+
+No critical error or gap detected.
+
+### 11. transverse_intersection §1: Local equality and one-sided jets
+
+- The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.
+- Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.
+- At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.
+- Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle.
+
+No critical error or gap detected.
+
+### 12. transverse_intersection §2: Finite nonzero leading term
+
+- Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.
+- The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.
+- Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.
+- For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.
+- A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2.
+
+No critical error or gap detected.
+
+### 13. transverse_intersection §3: Polynomial reflection and denominator bound
+
+- Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.
+- Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.
+- At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.
+- Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.
+- Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2.
+
+No critical error or gap detected.
+
+### 14. transverse_intersection §4, first paragraph: Connected-set angle constancy
+
+- Continuous outward normals make theta/pi continuous on the exposed transverse locus T.
+- The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.
+- Thus every connected subset of T, including every connected exposed transverse arc, has constant angle.
+
+No critical error or gap detected.
+
+### 15. transverse_intersection §4: Fixed-field uniform degree and closedness
+
+- At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.
+- The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.
+- Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.
+- For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.
+- Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact.
+
+No critical error or gap detected.
+
+### 16. transverse_intersection §4: Relative openness, manifold structure, and finite circles
+
+- Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.
+- Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.
+- Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.
+- Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.
+- Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.
+- This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected.
+
+No critical error or gap detected.
+
+### 17. transverse_intersection §5: Scope and continued original-target limitation
+
+- The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.
+- The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.
+- The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.
+- Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus.
+
+No critical error or gap detected.
+
+### 18. sphere_normal_zero §1: Scoped physical lower bound
+
+- The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.
+- The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem.
+
+No critical error or gap detected.
+
+### 19. sphere_normal_zero §2: Physical solution and exact normalization
+
+- Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.
+- Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.
+- For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.
+- Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.
+- Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.
+- Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem.
+
+No critical error or gap detected.
+
+### 20. sphere_normal_zero §3: Full positive Hankel modulus identity
+
+- The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.
+- An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.
+- Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.
+- The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!.
+
+No critical error or gap detected.
+
+### 21. sphere_normal_zero §3: All-mode convergence and tail bound
+
+- The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.
+- The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.
+- For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.
+- The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.
+- No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate.
+
+No critical error or gap detected.
+
+### 22. sphere_normal_zero §4: Two modes and strict lower bound
+
+- The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.
+- Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.
+- The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.
+- The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.
+- Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.
+- Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14.
+
+No critical error or gap detected.
+
+### 23. sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics
+
+- The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.
+- The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.
+- A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.
+- The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests.
+
+No critical error or gap detected.
+
+### 24. sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations
+
+- For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.
+- A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.
+- The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.
+- Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.
+- Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks.
+
+No critical error or gap detected.
+
+## Dependencies and public-source instantiations
+
+- **boundary_finite_order §6 / Kenig–Zhao §3.** For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio. Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports. Sources: [source 1](https://arxiv.org/pdf/2102.07281v1)
+
+  Retrieval: Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.
+
+- **transverse_intersection §1 / Rellich and outgoing asymptotics.** For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2). Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E. Sources: [source 1](https://arxiv.org/pdf/1209.0982)
+
+  Retrieval: Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.
+
+- **transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity.** A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary. Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption. Sources: [source 1](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)
+
+  Retrieval: Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.
+
+- **sphere_normal_zero §3 / positive all-degree modulus identity.** For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2). The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound. Sources: [source 1](https://dlmf.nist.gov/10.49#E17)
+
+  Retrieval: Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.
+
+- **sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization.** The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x). These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention. Sources: [source 1](https://dlmf.nist.gov/10.60#E7), [source 2](https://dlmf.nist.gov/10.50#E1), [source 3](https://dlmf.nist.gov/10.49#E1), [source 4](https://dlmf.nist.gov/10.49#E6)
+
+  Retrieval: Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.
+
+## Scope limitations and first open arrow
+
+No unsupported implication was found inside the three scoped proofs. Their constants and degree bounds are solution-dependent, and they give no uniform bound across varying obstacles or a full data fiber. The reflected PDE is not Euclidean continuation through an arbitrary physical wall. Rational constant-angle configurations, tangencies, disjoint or nested walls, and nonexposed contacts are not ruled out. The ball theorem does not assert absence of zeros at arbitrary ka. No historical Newton result, model consensus, or formalization status was used as theorem evidence.
+
+Exactly one first open arrow for the original target is recorded:
+
+> The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.
+
+This arrow is unproved. No exact distinct equal-far-field pair is constructed.
+
+## Reproduction and execution provenance
+
+Read `statement_checks.json` in array order and `reference_checks.json` for exact hypotheses and source matching. They snapshot the corresponding persistent memory channels. Read `ball_audit/BALL_AUDIT.md` for the independent all-degree coefficient derivation. Reproduce the exact arithmetic with the installed interpreter:
+
+```powershell
+& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'
+```
+
+The retained raw log prints `EXACT_RATIONAL_CHECK_PASS` and the exact positive fraction `391812880563/1117994437000000`. Its finite l<=100 recurrence checks are supplementary; the arbitrary-degree result follows from the checked analytic identity. No installation, runtime replacement, branch/control edit, B operation, publication, merger, or Goal-status change was performed.
+
+The mathematical helper roles were explicitly requested as `gpt-6-astra / ultra`. Effective backend identity remains unverified. Historical search scripts, historical source-reading activity, and previous verifier results were not read or relied upon. No Lean build or axiom audit was run or claimed here.
+
+The frozen run input is `prompt.md`, SHA-256 `9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c`. `verification.json` is the machine-readable output; `CHECKSUMS.sha256` covers the final local evidence artifacts and input. Runtime `log.md` is intentionally excluded because it may continue changing as the run finishes.
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
new file mode 100644
index 0000000000000000000000000000000000000000..09b74f2b87af463ce0004a5b8ed43e3f9c33bb82
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
@@ -0,0 +1,42 @@
+{
+  "run_id": "20260910T101454Z_0a1dce9c3f6f",
+  "RH_MODE": "AUDIT_RH",
+  "terminal_verdict": "PROVED",
+  "terminal_verdict_scope": "Only the three supplied local/scoped mathematical candidates; fresh proof audit, not original-problem resolution.",
+  "verification_verdict": "correct",
+  "accepted_scopes": [
+    "Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.",
+    "Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.",
+    "Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14."
+  ],
+  "critical_errors": [],
+  "gaps": [],
+  "canonical_changes": [],
+  "original_problem_status": "UNRESOLVED",
+  "first_open_arrow": "The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.",
+  "hypotheses_changed": false,
+  "source_input": "prompt.md",
+  "source_input_sha256": "9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c",
+  "allowed_history_visibility": "Supplied packet, required verifier skills, public primary sources, and fresh work only.",
+  "model_policy": {
+    "requested_model": "gpt-6-astra",
+    "requested_reasoning_effort": "ultra",
+    "helper_configuration": "gpt-6-astra / ultra explicitly requested",
+    "effective_backend": "UNVERIFIED"
+  },
+  "formal_proof_run": false,
+  "math_execution": {
+    "interpreter": "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe",
+    "script": "ball_audit/exact_ball_check.py",
+    "raw_log": "ball_audit/exact_ball_check.log",
+    "scope": "Exact rational endpoint arithmetic and supplementary finite coefficient consistency checks; all-order identity has independent analytic justification."
+  },
+  "done_when": {
+    "all_proofs_checked_in_textual_order": true,
+    "references_checked": true,
+    "all_findings_persisted": true,
+    "verification_output_required": "verification.json"
+  },
+  "authority_note": "This local delta proposes no canonical ledger or workflow edits. Only the project root adjudicator may promote claims in control state."
+}
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..3776e56fe1aacd388875b78244cd575d903a1d86
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
@@ -0,0 +1,80 @@
+[
+  {
+    "location": "boundary_finite_order §6 / Kenig–Zhao §3",
+    "referenced_statement": "For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/2102.07281v1",
+    "source_locations": [
+      "§3 equations (3.1)–(3.3)",
+      "Proposition 3.10",
+      "Remark 3.13, equation (3.14)",
+      "Corollary 3.28, equations (3.30)–(3.31)"
+    ],
+    "context_expansion": "Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports.",
+    "retrieval": "Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 / Rellich and outgoing asymptotics",
+    "referenced_statement": "For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2).",
+    "arxiv_match_found": true,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/1209.0982",
+    "source_locations": [
+      "Valter Pohjola, Proposition 2.8",
+      "Proposition 4.8"
+    ],
+    "context_expansion": "Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E.",
+    "retrieval": "Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity",
+    "referenced_statement": "A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf",
+    "source_locations": [
+      "John K. Hunter, Notes on Partial Differential Equations, §4.12",
+      "Theorem 4.31 and Corollary 4.32, printed p.116"
+    ],
+    "context_expansion": "Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption.",
+    "retrieval": "Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3 / positive all-degree modulus identity",
+    "referenced_statement": "For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2).",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://dlmf.nist.gov/10.49#E17",
+    "source_locations": [
+      "NIST DLMF 10.49.17–18"
+    ],
+    "context_expansion": "The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound.",
+    "retrieval": "Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization",
+    "referenced_statement": "The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x).",
+    "arxiv_match_found": null,
+    "web_match_found": true,
+    "sources": [
+      "https://dlmf.nist.gov/10.60#E7",
+      "https://dlmf.nist.gov/10.50#E1",
+      "https://dlmf.nist.gov/10.49#E1",
+      "https://dlmf.nist.gov/10.49#E6"
+    ],
+    "context_expansion": "These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention.",
+    "retrieval": "Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..f07e4fa08808a39bb57fbad82c485fa3dea6a561
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
@@ -0,0 +1,302 @@
+[
+  {
+    "location": "boundary_finite_order §1: Nonzero component, locality, and harmonic lifting",
+    "deductions": [
+      "Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.",
+      "For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.",
+      "The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.",
+      "Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §2: Actual boundary normal coordinates",
+    "deductions": [
+      "At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.",
+      "partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.",
+      "The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.",
+      "Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients",
+    "deductions": [
+      "Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.",
+      "Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.",
+      "With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.",
+      "The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.",
+      "The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4: Frequency quantities and positivity",
+    "deductions": [
+      "For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.",
+      "Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.",
+      "If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.",
+      "If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.",
+      "Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.1: Differentiating the height",
+    "deductions": [
+      "T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.",
+      "The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).",
+      "On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.",
+      "These derivative identities hold a.e.; H is locally absolutely continuous on (0,R]."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.2: Euclidean Rellich identity",
+    "deductions": [
+      "Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.",
+      "The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.",
+      "Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.",
+      "On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.",
+      "Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.3: Finite frequency and polynomial lower bound",
+    "deductions": [
+      "Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.",
+      "Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.",
+      "N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.",
+      "Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).",
+      "Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §5: Contradiction with all boundary jets zero",
+    "deductions": [
+      "Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.",
+      "A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.",
+      "Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).",
+      "Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.",
+      "This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §6: Source interface",
+    "deductions": [
+      "The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.",
+      "Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.",
+      "Historical statements that another role read sources are provenance only; this audit checks the public source directly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §7: Limitations and examples",
+    "deductions": [
+      "Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.",
+      "For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.",
+      "No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1: Local equality and one-sided jets",
+    "deductions": [
+      "The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.",
+      "Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.",
+      "At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.",
+      "Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §2: Finite nonzero leading term",
+    "deductions": [
+      "Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.",
+      "The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.",
+      "Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.",
+      "For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.",
+      "A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §3: Polynomial reflection and denominator bound",
+    "deductions": [
+      "Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.",
+      "Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.",
+      "At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.",
+      "Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.",
+      "Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4, first paragraph: Connected-set angle constancy",
+    "deductions": [
+      "Continuous outward normals make theta/pi continuous on the exposed transverse locus T.",
+      "The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.",
+      "Thus every connected subset of T, including every connected exposed transverse arc, has constant angle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Fixed-field uniform degree and closedness",
+    "deductions": [
+      "At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.",
+      "The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.",
+      "Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.",
+      "For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.",
+      "Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Relative openness, manifold structure, and finite circles",
+    "deductions": [
+      "Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.",
+      "Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.",
+      "Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.",
+      "Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.",
+      "Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.",
+      "This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §5: Scope and continued original-target limitation",
+    "deductions": [
+      "The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.",
+      "The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.",
+      "The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.",
+      "Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §1: Scoped physical lower bound",
+    "deductions": [
+      "The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.",
+      "The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2: Physical solution and exact normalization",
+    "deductions": [
+      "Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.",
+      "Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.",
+      "For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.",
+      "Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.",
+      "Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.",
+      "Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: Full positive Hankel modulus identity",
+    "deductions": [
+      "The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.",
+      "An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.",
+      "Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.",
+      "The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: All-mode convergence and tail bound",
+    "deductions": [
+      "The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.",
+      "The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.",
+      "For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.",
+      "The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.",
+      "No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §4: Two modes and strict lower bound",
+    "deductions": [
+      "The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.",
+      "Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.",
+      "The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.",
+      "The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.",
+      "Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.",
+      "Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics",
+    "deductions": [
+      "The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.",
+      "The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.",
+      "A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.",
+      "The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations",
+    "deductions": [
+      "For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.",
+      "A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.",
+      "The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.",
+      "Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.",
+      "Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+

mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/memory_append started
mcp: verification_agent/memory_append (completed)
mcp: verification_agent/write_verification_output started
mcp: verification_agent/write_verification_output (completed)
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
new file mode 100644
index 0000000000000000000000000000000000000000..744a59286598334fa9e53d632012b98ed1519b92
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
@@ -0,0 +1,38 @@
+flowchart TD
+  H1["Part 1 hypotheses: smooth one side, zero trace, nonzero germ"] --> L["Real component and exp(kt) harmonic lift"]
+  L --> C["Normal coordinates: A = J G inverse, block diagonal"]
+  C --> R["Odd V, even Lipschitz A; weak PDE without interface source"]
+  R --> F["Height and Euclidean Rellich identities"]
+  F --> N["N prime >= -C N; finite solution-dependent frequency bound"]
+  N --> B["Polynomial lower bound for H"]
+  B --> J["Flat-jet contradiction: finite boundary order"]
+  KZ["Kenig-Zhao source interface checked"] -. "comparison only; direct proof retained" .-> F
+  EQ["Physical equal full complex far fields"] --> E["Rellich plus interior UCP: equality on E"]
+  REG["Smooth boundary Dirichlet regularity"] --> JM["All jets match along E sequences"]
+  E --> JM
+  PH["Connected individual exteriors and coefficient-one incidence"] --> NZ["Nonzero local germ at each boundary point"]
+  NZ --> J
+  J --> P["Common nonzero harmonic leading polynomial"]
+  JM --> P
+  TRANS["Two transverse tangent planes"] --> P
+  P --> ANG["Odd reflections and angular Fourier modes: rational angle, q <= m"]
+  ANG --> CONST["Continuous angle is constant on connected subsets"]
+  J --> COVER["Finite cover of fixed compact boundary: uniform order M"]
+  COVER --> FIN["Finite allowed angle set"]
+  ANG --> FIN
+  FIN --> CLOSED["Exposed transverse locus T is closed and compact"]
+  E --> OPEN["Connected positive quadrant proves T relatively open"]
+  TRANS --> OPEN
+  CLOSED --> CIRC["Compact embedded 1-manifold: finitely many circles"]
+  OPEN --> CIRC
+  CONST --> CIRC
+  BALL["Physical coefficient-one sound-soft ball"] --> MODES["Outgoing modal coefficients and correct Wronskian sign"]
+  MODES --> TRACE["q = -i exp(-ix) S / a"]
+  DLMF["Exact positive all-degree Hankel modulus identity"] --> TAIL["Absolute uniform convergence and analytic infinite tail"]
+  TRACE --> BOUND["Two-mode lower bound minus infinite tail"]
+  TAIL --> BOUND
+  EXACT["Exact positive rational endpoint margin"] --> BALLTHM["For 0 < ka <= 9/14: absolute normal trace > 1/(1000a)"]
+  BOUND --> BALLTHM
+  CIRC -. "necessary conditions only" .-> OPENARROW["OPEN: exclude every remaining distinct equal-data pair"]
+  BALLTHM -. "scoped result only" .-> OPENARROW
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
new file mode 100644
index 0000000000000000000000000000000000000000..1e9a54a7154a8c8d431701847283dadaec7c6faf
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
@@ -0,0 +1,291 @@
+# C016 scoped proof verification
+
+Terminal verdict: **PROVED**, scoped only to Parts 1–3 of this packet.
+
+Run: `20260910T101454Z_0a1dce9c3f6f`. `RH_MODE=AUDIT_RH`.
+
+The original fixed-incidence inverse-obstacle alternatives remain **UNRESOLVED**. This artifact records fresh proof checking; it does not edit or promote canonical project claims.
+
+## Theorem statements and hypotheses
+
+1. Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.
+2. Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.
+3. Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14.
+
+Part 1 retains real k, a smooth one-sided hypersurface patch, a complex smooth-up-to-boundary Helmholtz solution with zero trace, and a nonzero germ on the adjoining solution side. Part 2 retains fixed k>0 and d, coefficient-one incidence, bounded open obstacles with smooth one-sided boundaries, connected individual exteriors, physical outgoing sound-soft fields, and equality of their complete complex far fields. Exposure to E and transverse normals are required only for the corresponding local conclusions. Part 3 retains the physical ball, fixed k and d, positive radius, and the stated range of ka.
+
+## Proof checks in supplied textual order
+
+### 1. boundary_finite_order §1: Nonzero component, locality, and harmonic lifting
+
+- Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.
+- For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.
+- The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.
+- Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step.
+
+No critical error or gap detected.
+
+### 2. boundary_finite_order §2: Actual boundary normal coordinates
+
+- At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.
+- partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.
+- The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.
+- Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly.
+
+No critical error or gap detected.
+
+### 3. boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients
+
+- Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.
+- Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.
+- With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.
+- The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.
+- The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall.
+
+No critical error or gap detected.
+
+### 4. boundary_finite_order §4: Frequency quantities and positivity
+
+- For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.
+- Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.
+- If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.
+- If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.
+- Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta.
+
+No critical error or gap detected.
+
+### 5. boundary_finite_order §4.1: Differentiating the height
+
+- T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.
+- The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).
+- On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.
+- These derivative identities hold a.e.; H is locally absolutely continuous on (0,R].
+
+No critical error or gap detected.
+
+### 6. boundary_finite_order §4.2: Euclidean Rellich identity
+
+- Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.
+- The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.
+- Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.
+- On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.
+- Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero.
+
+No critical error or gap detected.
+
+### 7. boundary_finite_order §4.3: Finite frequency and polynomial lower bound
+
+- Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.
+- Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.
+- N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.
+- Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).
+- Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii.
+
+No critical error or gap detected.
+
+### 8. boundary_finite_order §5: Contradiction with all boundary jets zero
+
+- Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.
+- A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.
+- Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).
+- Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.
+- This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate.
+
+No critical error or gap detected.
+
+### 9. boundary_finite_order §6: Source interface
+
+- The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.
+- Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.
+- Historical statements that another role read sources are provenance only; this audit checks the public source directly.
+
+No critical error or gap detected.
+
+### 10. boundary_finite_order §7: Limitations and examples
+
+- Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.
+- For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.
+- No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1.
+
+No critical error or gap detected.
+
+### 11. transverse_intersection §1: Local equality and one-sided jets
+
+- The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.
+- Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.
+- At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.
+- Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle.
+
+No critical error or gap detected.
+
+### 12. transverse_intersection §2: Finite nonzero leading term
+
+- Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.
+- The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.
+- Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.
+- For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.
+- A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2.
+
+No critical error or gap detected.
+
+### 13. transverse_intersection §3: Polynomial reflection and denominator bound
+
+- Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.
+- Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.
+- At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.
+- Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.
+- Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2.
+
+No critical error or gap detected.
+
+### 14. transverse_intersection §4, first paragraph: Connected-set angle constancy
+
+- Continuous outward normals make theta/pi continuous on the exposed transverse locus T.
+- The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.
+- Thus every connected subset of T, including every connected exposed transverse arc, has constant angle.
+
+No critical error or gap detected.
+
+### 15. transverse_intersection §4: Fixed-field uniform degree and closedness
+
+- At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.
+- The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.
+- Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.
+- For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.
+- Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact.
+
+No critical error or gap detected.
+
+### 16. transverse_intersection §4: Relative openness, manifold structure, and finite circles
+
+- Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.
+- Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.
+- Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.
+- Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.
+- Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.
+- This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected.
+
+No critical error or gap detected.
+
+### 17. transverse_intersection §5: Scope and continued original-target limitation
+
+- The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.
+- The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.
+- The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.
+- Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus.
+
+No critical error or gap detected.
+
+### 18. sphere_normal_zero §1: Scoped physical lower bound
+
+- The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.
+- The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem.
+
+No critical error or gap detected.
+
+### 19. sphere_normal_zero §2: Physical solution and exact normalization
+
+- Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.
+- Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.
+- For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.
+- Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.
+- Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.
+- Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem.
+
+No critical error or gap detected.
+
+### 20. sphere_normal_zero §3: Full positive Hankel modulus identity
+
+- The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.
+- An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.
+- Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.
+- The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!.
+
+No critical error or gap detected.
+
+### 21. sphere_normal_zero §3: All-mode convergence and tail bound
+
+- The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.
+- The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.
+- For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.
+- The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.
+- No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate.
+
+No critical error or gap detected.
+
+### 22. sphere_normal_zero §4: Two modes and strict lower bound
+
+- The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.
+- Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.
+- The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.
+- The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.
+- Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.
+- Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14.
+
+No critical error or gap detected.
+
+### 23. sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics
+
+- The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.
+- The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.
+- A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.
+- The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests.
+
+No critical error or gap detected.
+
+### 24. sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations
+
+- For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.
+- A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.
+- The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.
+- Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.
+- Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks.
+
+No critical error or gap detected.
+
+## Dependencies and public-source instantiations
+
+- **boundary_finite_order §6 / Kenig–Zhao §3.** For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio. Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports. Sources: [source 1](https://arxiv.org/pdf/2102.07281v1)
+
+  Retrieval: Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.
+
+- **transverse_intersection §1 / Rellich and outgoing asymptotics.** For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2). Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E. Sources: [source 1](https://arxiv.org/pdf/1209.0982)
+
+  Retrieval: Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.
+
+- **transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity.** A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary. Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption. Sources: [source 1](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)
+
+  Retrieval: Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.
+
+- **sphere_normal_zero §3 / positive all-degree modulus identity.** For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2). The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound. Sources: [source 1](https://dlmf.nist.gov/10.49#E17)
+
+  Retrieval: Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.
+
+- **sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization.** The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x). These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention. Sources: [source 1](https://dlmf.nist.gov/10.60#E7), [source 2](https://dlmf.nist.gov/10.50#E1), [source 3](https://dlmf.nist.gov/10.49#E1), [source 4](https://dlmf.nist.gov/10.49#E6)
+
+  Retrieval: Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.
+
+## Scope limitations and first open arrow
+
+No unsupported implication was found inside the three scoped proofs. Their constants and degree bounds are solution-dependent, and they give no uniform bound across varying obstacles or a full data fiber. The reflected PDE is not Euclidean continuation through an arbitrary physical wall. Rational constant-angle configurations, tangencies, disjoint or nested walls, and nonexposed contacts are not ruled out. The ball theorem does not assert absence of zeros at arbitrary ka. No historical Newton result, model consensus, or formalization status was used as theorem evidence.
+
+Exactly one first open arrow for the original target is recorded:
+
+> The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.
+
+This arrow is unproved. No exact distinct equal-far-field pair is constructed.
+
+## Reproduction and execution provenance
+
+Read `statement_checks.json` in array order and `reference_checks.json` for exact hypotheses and source matching. They snapshot the corresponding persistent memory channels. Read `ball_audit/BALL_AUDIT.md` for the independent all-degree coefficient derivation. Reproduce the exact arithmetic with the installed interpreter:
+
+```powershell
+& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'
+```
+
+The retained raw log prints `EXACT_RATIONAL_CHECK_PASS` and the exact positive fraction `391812880563/1117994437000000`. Its finite l<=100 recurrence checks are supplementary; the arbitrary-degree result follows from the checked analytic identity. No installation, runtime replacement, branch/control edit, B operation, publication, merger, or Goal-status change was performed.
+
+The mathematical helper roles were explicitly requested as `gpt-6-astra / ultra`. Effective backend identity remains unverified. Historical search scripts, historical source-reading activity, and previous verifier results were not read or relied upon. No Lean build or axiom audit was run or claimed here.
+
+The frozen run input is `prompt.md`, SHA-256 `9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c`. `verification.json` is the machine-readable output; `CHECKSUMS.sha256` covers the final local evidence artifacts and input. Runtime `log.md` is intentionally excluded because it may continue changing as the run finishes.
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
new file mode 100644
index 0000000000000000000000000000000000000000..09b74f2b87af463ce0004a5b8ed43e3f9c33bb82
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
@@ -0,0 +1,42 @@
+{
+  "run_id": "20260910T101454Z_0a1dce9c3f6f",
+  "RH_MODE": "AUDIT_RH",
+  "terminal_verdict": "PROVED",
+  "terminal_verdict_scope": "Only the three supplied local/scoped mathematical candidates; fresh proof audit, not original-problem resolution.",
+  "verification_verdict": "correct",
+  "accepted_scopes": [
+    "Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.",
+    "Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.",
+    "Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14."
+  ],
+  "critical_errors": [],
+  "gaps": [],
+  "canonical_changes": [],
+  "original_problem_status": "UNRESOLVED",
+  "first_open_arrow": "The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.",
+  "hypotheses_changed": false,
+  "source_input": "prompt.md",
+  "source_input_sha256": "9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c",
+  "allowed_history_visibility": "Supplied packet, required verifier skills, public primary sources, and fresh work only.",
+  "model_policy": {
+    "requested_model": "gpt-6-astra",
+    "requested_reasoning_effort": "ultra",
+    "helper_configuration": "gpt-6-astra / ultra explicitly requested",
+    "effective_backend": "UNVERIFIED"
+  },
+  "formal_proof_run": false,
+  "math_execution": {
+    "interpreter": "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe",
+    "script": "ball_audit/exact_ball_check.py",
+    "raw_log": "ball_audit/exact_ball_check.log",
+    "scope": "Exact rational endpoint arithmetic and supplementary finite coefficient consistency checks; all-order identity has independent analytic justification."
+  },
+  "done_when": {
+    "all_proofs_checked_in_textual_order": true,
+    "references_checked": true,
+    "all_findings_persisted": true,
+    "verification_output_required": "verification.json"
+  },
+  "authority_note": "This local delta proposes no canonical ledger or workflow edits. Only the project root adjudicator may promote claims in control state."
+}
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..3776e56fe1aacd388875b78244cd575d903a1d86
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
@@ -0,0 +1,80 @@
+[
+  {
+    "location": "boundary_finite_order §6 / Kenig–Zhao §3",
+    "referenced_statement": "For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/2102.07281v1",
+    "source_locations": [
+      "§3 equations (3.1)–(3.3)",
+      "Proposition 3.10",
+      "Remark 3.13, equation (3.14)",
+      "Corollary 3.28, equations (3.30)–(3.31)"
+    ],
+    "context_expansion": "Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports.",
+    "retrieval": "Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 / Rellich and outgoing asymptotics",
+    "referenced_statement": "For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2).",
+    "arxiv_match_found": true,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/1209.0982",
+    "source_locations": [
+      "Valter Pohjola, Proposition 2.8",
+      "Proposition 4.8"
+    ],
+    "context_expansion": "Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E.",
+    "retrieval": "Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity",
+    "referenced_statement": "A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf",
+    "source_locations": [
+      "John K. Hunter, Notes on Partial Differential Equations, §4.12",
+      "Theorem 4.31 and Corollary 4.32, printed p.116"
+    ],
+    "context_expansion": "Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption.",
+    "retrieval": "Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3 / positive all-degree modulus identity",
+    "referenced_statement": "For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2).",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://dlmf.nist.gov/10.49#E17",
+    "source_locations": [
+      "NIST DLMF 10.49.17–18"
+    ],
+    "context_expansion": "The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound.",
+    "retrieval": "Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization",
+    "referenced_statement": "The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x).",
+    "arxiv_match_found": null,
+    "web_match_found": true,
+    "sources": [
+      "https://dlmf.nist.gov/10.60#E7",
+      "https://dlmf.nist.gov/10.50#E1",
+      "https://dlmf.nist.gov/10.49#E1",
+      "https://dlmf.nist.gov/10.49#E6"
+    ],
+    "context_expansion": "These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention.",
+    "retrieval": "Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..f07e4fa08808a39bb57fbad82c485fa3dea6a561
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
@@ -0,0 +1,302 @@
+[
+  {
+    "location": "boundary_finite_order §1: Nonzero component, locality, and harmonic lifting",
+    "deductions": [
+      "Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.",
+      "For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.",
+      "The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.",
+      "Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §2: Actual boundary normal coordinates",
+    "deductions": [
+      "At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.",
+      "partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.",
+      "The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.",
+      "Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients",
+    "deductions": [
+      "Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.",
+      "Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.",
+      "With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.",
+      "The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.",
+      "The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4: Frequency quantities and positivity",
+    "deductions": [
+      "For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.",
+      "Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.",
+      "If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.",
+      "If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.",
+      "Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.1: Differentiating the height",
+    "deductions": [
+      "T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.",
+      "The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).",
+      "On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.",
+      "These derivative identities hold a.e.; H is locally absolutely continuous on (0,R]."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.2: Euclidean Rellich identity",
+    "deductions": [
+      "Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.",
+      "The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.",
+      "Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.",
+      "On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.",
+      "Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.3: Finite frequency and polynomial lower bound",
+    "deductions": [
+      "Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.",
+      "Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.",
+      "N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.",
+      "Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).",
+      "Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §5: Contradiction with all boundary jets zero",
+    "deductions": [
+      "Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.",
+      "A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.",
+      "Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).",
+      "Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.",
+      "This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §6: Source interface",
+    "deductions": [
+      "The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.",
+      "Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.",
+      "Historical statements that another role read sources are provenance only; this audit checks the public source directly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §7: Limitations and examples",
+    "deductions": [
+      "Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.",
+      "For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.",
+      "No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1: Local equality and one-sided jets",
+    "deductions": [
+      "The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.",
+      "Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.",
+      "At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.",
+      "Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §2: Finite nonzero leading term",
+    "deductions": [
+      "Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.",
+      "The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.",
+      "Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.",
+      "For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.",
+      "A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §3: Polynomial reflection and denominator bound",
+    "deductions": [
+      "Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.",
+      "Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.",
+      "At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.",
+      "Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.",
+      "Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4, first paragraph: Connected-set angle constancy",
+    "deductions": [
+      "Continuous outward normals make theta/pi continuous on the exposed transverse locus T.",
+      "The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.",
+      "Thus every connected subset of T, including every connected exposed transverse arc, has constant angle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Fixed-field uniform degree and closedness",
+    "deductions": [
+      "At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.",
+      "The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.",
+      "Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.",
+      "For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.",
+      "Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Relative openness, manifold structure, and finite circles",
+    "deductions": [
+      "Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.",
+      "Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.",
+      "Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.",
+      "Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.",
+      "Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.",
+      "This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §5: Scope and continued original-target limitation",
+    "deductions": [
+      "The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.",
+      "The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.",
+      "The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.",
+      "Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §1: Scoped physical lower bound",
+    "deductions": [
+      "The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.",
+      "The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2: Physical solution and exact normalization",
+    "deductions": [
+      "Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.",
+      "Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.",
+      "For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.",
+      "Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.",
+      "Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.",
+      "Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: Full positive Hankel modulus identity",
+    "deductions": [
+      "The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.",
+      "An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.",
+      "Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.",
+      "The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: All-mode convergence and tail bound",
+    "deductions": [
+      "The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.",
+      "The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.",
+      "For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.",
+      "The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.",
+      "No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §4: Two modes and strict lower bound",
+    "deductions": [
+      "The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.",
+      "Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.",
+      "The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.",
+      "The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.",
+      "Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.",
+      "Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics",
+    "deductions": [
+      "The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.",
+      "The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.",
+      "A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.",
+      "The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations",
+    "deductions": [
+      "For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.",
+      "A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.",
+      "The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.",
+      "Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.",
+      "Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+

apply patch
patch: completed
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification\results\20260910T101454Z_0a1dce9c3f6f\STATE_DELTA.json
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
new file mode 100644
index 0000000000000000000000000000000000000000..744a59286598334fa9e53d632012b98ed1519b92
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
@@ -0,0 +1,38 @@
+flowchart TD
+  H1["Part 1 hypotheses: smooth one side, zero trace, nonzero germ"] --> L["Real component and exp(kt) harmonic lift"]
+  L --> C["Normal coordinates: A = J G inverse, block diagonal"]
+  C --> R["Odd V, even Lipschitz A; weak PDE without interface source"]
+  R --> F["Height and Euclidean Rellich identities"]
+  F --> N["N prime >= -C N; finite solution-dependent frequency bound"]
+  N --> B["Polynomial lower bound for H"]
+  B --> J["Flat-jet contradiction: finite boundary order"]
+  KZ["Kenig-Zhao source interface checked"] -. "comparison only; direct proof retained" .-> F
+  EQ["Physical equal full complex far fields"] --> E["Rellich plus interior UCP: equality on E"]
+  REG["Smooth boundary Dirichlet regularity"] --> JM["All jets match along E sequences"]
+  E --> JM
+  PH["Connected individual exteriors and coefficient-one incidence"] --> NZ["Nonzero local germ at each boundary point"]
+  NZ --> J
+  J --> P["Common nonzero harmonic leading polynomial"]
+  JM --> P
+  TRANS["Two transverse tangent planes"] --> P
+  P --> ANG["Odd reflections and angular Fourier modes: rational angle, q <= m"]
+  ANG --> CONST["Continuous angle is constant on connected subsets"]
+  J --> COVER["Finite cover of fixed compact boundary: uniform order M"]
+  COVER --> FIN["Finite allowed angle set"]
+  ANG --> FIN
+  FIN --> CLOSED["Exposed transverse locus T is closed and compact"]
+  E --> OPEN["Connected positive quadrant proves T relatively open"]
+  TRANS --> OPEN
+  CLOSED --> CIRC["Compact embedded 1-manifold: finitely many circles"]
+  OPEN --> CIRC
+  CONST --> CIRC
+  BALL["Physical coefficient-one sound-soft ball"] --> MODES["Outgoing modal coefficients and correct Wronskian sign"]
+  MODES --> TRACE["q = -i exp(-ix) S / a"]
+  DLMF["Exact positive all-degree Hankel modulus identity"] --> TAIL["Absolute uniform convergence and analytic infinite tail"]
+  TRACE --> BOUND["Two-mode lower bound minus infinite tail"]
+  TAIL --> BOUND
+  EXACT["Exact positive rational endpoint margin"] --> BALLTHM["For 0 < ka <= 9/14: absolute normal trace > 1/(1000a)"]
+  BOUND --> BALLTHM
+  CIRC -. "necessary conditions only" .-> OPENARROW["OPEN: exclude every remaining distinct equal-data pair"]
+  BALLTHM -. "scoped result only" .-> OPENARROW
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
new file mode 100644
index 0000000000000000000000000000000000000000..1e9a54a7154a8c8d431701847283dadaec7c6faf
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
@@ -0,0 +1,291 @@
+# C016 scoped proof verification
+
+Terminal verdict: **PROVED**, scoped only to Parts 1–3 of this packet.
+
+Run: `20260910T101454Z_0a1dce9c3f6f`. `RH_MODE=AUDIT_RH`.
+
+The original fixed-incidence inverse-obstacle alternatives remain **UNRESOLVED**. This artifact records fresh proof checking; it does not edit or promote canonical project claims.
+
+## Theorem statements and hypotheses
+
+1. Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.
+2. Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.
+3. Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14.
+
+Part 1 retains real k, a smooth one-sided hypersurface patch, a complex smooth-up-to-boundary Helmholtz solution with zero trace, and a nonzero germ on the adjoining solution side. Part 2 retains fixed k>0 and d, coefficient-one incidence, bounded open obstacles with smooth one-sided boundaries, connected individual exteriors, physical outgoing sound-soft fields, and equality of their complete complex far fields. Exposure to E and transverse normals are required only for the corresponding local conclusions. Part 3 retains the physical ball, fixed k and d, positive radius, and the stated range of ka.
+
+## Proof checks in supplied textual order
+
+### 1. boundary_finite_order §1: Nonzero component, locality, and harmonic lifting
+
+- Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.
+- For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.
+- The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.
+- Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step.
+
+No critical error or gap detected.
+
+### 2. boundary_finite_order §2: Actual boundary normal coordinates
+
+- At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.
+- partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.
+- The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.
+- Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly.
+
+No critical error or gap detected.
+
+### 3. boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients
+
+- Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.
+- Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.
+- With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.
+- The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.
+- The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall.
+
+No critical error or gap detected.
+
+### 4. boundary_finite_order §4: Frequency quantities and positivity
+
+- For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.
+- Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.
+- If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.
+- If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.
+- Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta.
+
+No critical error or gap detected.
+
+### 5. boundary_finite_order §4.1: Differentiating the height
+
+- T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.
+- The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).
+- On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.
+- These derivative identities hold a.e.; H is locally absolutely continuous on (0,R].
+
+No critical error or gap detected.
+
+### 6. boundary_finite_order §4.2: Euclidean Rellich identity
+
+- Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.
+- The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.
+- Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.
+- On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.
+- Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero.
+
+No critical error or gap detected.
+
+### 7. boundary_finite_order §4.3: Finite frequency and polynomial lower bound
+
+- Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.
+- Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.
+- N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.
+- Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).
+- Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii.
+
+No critical error or gap detected.
+
+### 8. boundary_finite_order §5: Contradiction with all boundary jets zero
+
+- Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.
+- A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.
+- Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).
+- Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.
+- This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate.
+
+No critical error or gap detected.
+
+### 9. boundary_finite_order §6: Source interface
+
+- The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.
+- Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.
+- Historical statements that another role read sources are provenance only; this audit checks the public source directly.
+
+No critical error or gap detected.
+
+### 10. boundary_finite_order §7: Limitations and examples
+
+- Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.
+- For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.
+- No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1.
+
+No critical error or gap detected.
+
+### 11. transverse_intersection §1: Local equality and one-sided jets
+
+- The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.
+- Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.
+- At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.
+- Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle.
+
+No critical error or gap detected.
+
+### 12. transverse_intersection §2: Finite nonzero leading term
+
+- Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.
+- The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.
+- Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.
+- For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.
+- A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2.
+
+No critical error or gap detected.
+
+### 13. transverse_intersection §3: Polynomial reflection and denominator bound
+
+- Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.
+- Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.
+- At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.
+- Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.
+- Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2.
+
+No critical error or gap detected.
+
+### 14. transverse_intersection §4, first paragraph: Connected-set angle constancy
+
+- Continuous outward normals make theta/pi continuous on the exposed transverse locus T.
+- The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.
+- Thus every connected subset of T, including every connected exposed transverse arc, has constant angle.
+
+No critical error or gap detected.
+
+### 15. transverse_intersection §4: Fixed-field uniform degree and closedness
+
+- At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.
+- The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.
+- Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.
+- For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.
+- Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact.
+
+No critical error or gap detected.
+
+### 16. transverse_intersection §4: Relative openness, manifold structure, and finite circles
+
+- Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.
+- Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.
+- Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.
+- Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.
+- Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.
+- This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected.
+
+No critical error or gap detected.
+
+### 17. transverse_intersection §5: Scope and continued original-target limitation
+
+- The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.
+- The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.
+- The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.
+- Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus.
+
+No critical error or gap detected.
+
+### 18. sphere_normal_zero §1: Scoped physical lower bound
+
+- The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.
+- The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem.
+
+No critical error or gap detected.
+
+### 19. sphere_normal_zero §2: Physical solution and exact normalization
+
+- Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.
+- Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.
+- For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.
+- Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.
+- Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.
+- Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem.
+
+No critical error or gap detected.
+
+### 20. sphere_normal_zero §3: Full positive Hankel modulus identity
+
+- The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.
+- An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.
+- Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.
+- The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!.
+
+No critical error or gap detected.
+
+### 21. sphere_normal_zero §3: All-mode convergence and tail bound
+
+- The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.
+- The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.
+- For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.
+- The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.
+- No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate.
+
+No critical error or gap detected.
+
+### 22. sphere_normal_zero §4: Two modes and strict lower bound
+
+- The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.
+- Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.
+- The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.
+- The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.
+- Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.
+- Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14.
+
+No critical error or gap detected.
+
+### 23. sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics
+
+- The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.
+- The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.
+- A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.
+- The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests.
+
+No critical error or gap detected.
+
+### 24. sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations
+
+- For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.
+- A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.
+- The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.
+- Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.
+- Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks.
+
+No critical error or gap detected.
+
+## Dependencies and public-source instantiations
+
+- **boundary_finite_order §6 / Kenig–Zhao §3.** For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio. Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports. Sources: [source 1](https://arxiv.org/pdf/2102.07281v1)
+
+  Retrieval: Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.
+
+- **transverse_intersection §1 / Rellich and outgoing asymptotics.** For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2). Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E. Sources: [source 1](https://arxiv.org/pdf/1209.0982)
+
+  Retrieval: Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.
+
+- **transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity.** A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary. Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption. Sources: [source 1](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)
+
+  Retrieval: Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.
+
+- **sphere_normal_zero §3 / positive all-degree modulus identity.** For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2). The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound. Sources: [source 1](https://dlmf.nist.gov/10.49#E17)
+
+  Retrieval: Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.
+
+- **sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization.** The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x). These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention. Sources: [source 1](https://dlmf.nist.gov/10.60#E7), [source 2](https://dlmf.nist.gov/10.50#E1), [source 3](https://dlmf.nist.gov/10.49#E1), [source 4](https://dlmf.nist.gov/10.49#E6)
+
+  Retrieval: Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.
+
+## Scope limitations and first open arrow
+
+No unsupported implication was found inside the three scoped proofs. Their constants and degree bounds are solution-dependent, and they give no uniform bound across varying obstacles or a full data fiber. The reflected PDE is not Euclidean continuation through an arbitrary physical wall. Rational constant-angle configurations, tangencies, disjoint or nested walls, and nonexposed contacts are not ruled out. The ball theorem does not assert absence of zeros at arbitrary ka. No historical Newton result, model consensus, or formalization status was used as theorem evidence.
+
+Exactly one first open arrow for the original target is recorded:
+
+> The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.
+
+This arrow is unproved. No exact distinct equal-far-field pair is constructed.
+
+## Reproduction and execution provenance
+
+Read `statement_checks.json` in array order and `reference_checks.json` for exact hypotheses and source matching. They snapshot the corresponding persistent memory channels. Read `ball_audit/BALL_AUDIT.md` for the independent all-degree coefficient derivation. Reproduce the exact arithmetic with the installed interpreter:
+
+```powershell
+& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'
+```
+
+The retained raw log prints `EXACT_RATIONAL_CHECK_PASS` and the exact positive fraction `391812880563/1117994437000000`. Its finite l<=100 recurrence checks are supplementary; the arbitrary-degree result follows from the checked analytic identity. No installation, runtime replacement, branch/control edit, B operation, publication, merger, or Goal-status change was performed.
+
+The mathematical helper roles were explicitly requested as `gpt-6-astra / ultra`. Effective backend identity remains unverified. Historical search scripts, historical source-reading activity, and previous verifier results were not read or relied upon. No Lean build or axiom audit was run or claimed here.
+
+The frozen run input is `prompt.md`, SHA-256 `9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c`. `verification.json` is the machine-readable output; `CHECKSUMS.sha256` covers the final local evidence artifacts and input. Runtime `log.md` is intentionally excluded because it may continue changing as the run finishes.
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
new file mode 100644
index 0000000000000000000000000000000000000000..bf09b33889232b58792596db6b93f0c6cda8a9e0
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
@@ -0,0 +1,43 @@
+{
+  "run_id": "20260910T101454Z_0a1dce9c3f6f",
+  "RH_MODE": "AUDIT_RH",
+  "terminal_verdict": "PROVED",
+  "terminal_verdict_scope": "Only the three supplied local/scoped mathematical candidates; fresh proof audit, not original-problem resolution.",
+  "verification_verdict": "correct",
+  "accepted_scopes": [
+    "Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.",
+    "Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.",
+    "Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14."
+  ],
+  "critical_errors": [],
+  "gaps": [],
+  "canonical_changes": [],
+  "original_problem_status": "UNRESOLVED",
+  "first_open_arrow": "The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.",
+  "hypotheses_changed": false,
+  "source_input": "prompt.md",
+  "source_input_sha256": "9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c",
+  "allowed_history_visibility": "Supplied packet, required verifier skills, public primary sources, and fresh work only.",
+  "model_policy": {
+    "requested_model": "gpt-6-astra",
+    "requested_reasoning_effort": "ultra",
+    "helper_configuration": "gpt-6-astra / ultra explicitly requested",
+    "effective_backend": "UNVERIFIED"
+  },
+  "formal_proof_run": false,
+  "math_execution": {
+    "interpreter": "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe",
+    "script": "ball_audit/exact_ball_check.py",
+    "raw_log": "ball_audit/exact_ball_check.log",
+    "scope": "Exact rational endpoint arithmetic and supplementary finite coefficient consistency checks; all-order identity has independent analytic justification."
+  },
+  "done_when": {
+    "all_proofs_checked_in_textual_order": true,
+    "references_checked": true,
+    "all_findings_persisted": true,
+    "verification_output_required": "verification.json",
+    "verification_output_written_successfully": true,
+    "output_schema_validated": true
+  },
+  "authority_note": "This local delta proposes no canonical ledger or workflow edits. Only the project root adjudicator may promote claims in control state."
+}
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..3776e56fe1aacd388875b78244cd575d903a1d86
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
@@ -0,0 +1,80 @@
+[
+  {
+    "location": "boundary_finite_order §6 / Kenig–Zhao §3",
+    "referenced_statement": "For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/2102.07281v1",
+    "source_locations": [
+      "§3 equations (3.1)–(3.3)",
+      "Proposition 3.10",
+      "Remark 3.13, equation (3.14)",
+      "Corollary 3.28, equations (3.30)–(3.31)"
+    ],
+    "context_expansion": "Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports.",
+    "retrieval": "Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 / Rellich and outgoing asymptotics",
+    "referenced_statement": "For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2).",
+    "arxiv_match_found": true,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/1209.0982",
+    "source_locations": [
+      "Valter Pohjola, Proposition 2.8",
+      "Proposition 4.8"
+    ],
+    "context_expansion": "Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E.",
+    "retrieval": "Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity",
+    "referenced_statement": "A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf",
+    "source_locations": [
+      "John K. Hunter, Notes on Partial Differential Equations, §4.12",
+      "Theorem 4.31 and Corollary 4.32, printed p.116"
+    ],
+    "context_expansion": "Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption.",
+    "retrieval": "Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3 / positive all-degree modulus identity",
+    "referenced_statement": "For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2).",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://dlmf.nist.gov/10.49#E17",
+    "source_locations": [
+      "NIST DLMF 10.49.17–18"
+    ],
+    "context_expansion": "The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound.",
+    "retrieval": "Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization",
+    "referenced_statement": "The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x).",
+    "arxiv_match_found": null,
+    "web_match_found": true,
+    "sources": [
+      "https://dlmf.nist.gov/10.60#E7",
+      "https://dlmf.nist.gov/10.50#E1",
+      "https://dlmf.nist.gov/10.49#E1",
+      "https://dlmf.nist.gov/10.49#E6"
+    ],
+    "context_expansion": "These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention.",
+    "retrieval": "Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..f07e4fa08808a39bb57fbad82c485fa3dea6a561
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
@@ -0,0 +1,302 @@
+[
+  {
+    "location": "boundary_finite_order §1: Nonzero component, locality, and harmonic lifting",
+    "deductions": [
+      "Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.",
+      "For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.",
+      "The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.",
+      "Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §2: Actual boundary normal coordinates",
+    "deductions": [
+      "At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.",
+      "partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.",
+      "The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.",
+      "Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients",
+    "deductions": [
+      "Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.",
+      "Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.",
+      "With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.",
+      "The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.",
+      "The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4: Frequency quantities and positivity",
+    "deductions": [
+      "For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.",
+      "Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.",
+      "If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.",
+      "If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.",
+      "Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.1: Differentiating the height",
+    "deductions": [
+      "T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.",
+      "The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).",
+      "On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.",
+      "These derivative identities hold a.e.; H is locally absolutely continuous on (0,R]."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.2: Euclidean Rellich identity",
+    "deductions": [
+      "Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.",
+      "The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.",
+      "Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.",
+      "On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.",
+      "Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.3: Finite frequency and polynomial lower bound",
+    "deductions": [
+      "Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.",
+      "Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.",
+      "N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.",
+      "Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).",
+      "Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §5: Contradiction with all boundary jets zero",
+    "deductions": [
+      "Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.",
+      "A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.",
+      "Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).",
+      "Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.",
+      "This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §6: Source interface",
+    "deductions": [
+      "The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.",
+      "Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.",
+      "Historical statements that another role read sources are provenance only; this audit checks the public source directly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §7: Limitations and examples",
+    "deductions": [
+      "Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.",
+      "For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.",
+      "No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1: Local equality and one-sided jets",
+    "deductions": [
+      "The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.",
+      "Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.",
+      "At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.",
+      "Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §2: Finite nonzero leading term",
+    "deductions": [
+      "Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.",
+      "The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.",
+      "Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.",
+      "For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.",
+      "A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §3: Polynomial reflection and denominator bound",
+    "deductions": [
+      "Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.",
+      "Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.",
+      "At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.",
+      "Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.",
+      "Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4, first paragraph: Connected-set angle constancy",
+    "deductions": [
+      "Continuous outward normals make theta/pi continuous on the exposed transverse locus T.",
+      "The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.",
+      "Thus every connected subset of T, including every connected exposed transverse arc, has constant angle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Fixed-field uniform degree and closedness",
+    "deductions": [
+      "At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.",
+      "The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.",
+      "Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.",
+      "For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.",
+      "Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Relative openness, manifold structure, and finite circles",
+    "deductions": [
+      "Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.",
+      "Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.",
+      "Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.",
+      "Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.",
+      "Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.",
+      "This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §5: Scope and continued original-target limitation",
+    "deductions": [
+      "The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.",
+      "The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.",
+      "The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.",
+      "Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §1: Scoped physical lower bound",
+    "deductions": [
+      "The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.",
+      "The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2: Physical solution and exact normalization",
+    "deductions": [
+      "Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.",
+      "Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.",
+      "For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.",
+      "Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.",
+      "Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.",
+      "Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: Full positive Hankel modulus identity",
+    "deductions": [
+      "The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.",
+      "An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.",
+      "Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.",
+      "The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: All-mode convergence and tail bound",
+    "deductions": [
+      "The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.",
+      "The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.",
+      "For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.",
+      "The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.",
+      "No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §4: Two modes and strict lower bound",
+    "deductions": [
+      "The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.",
+      "Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.",
+      "The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.",
+      "The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.",
+      "Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.",
+      "Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics",
+    "deductions": [
+      "The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.",
+      "The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.",
+      "A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.",
+      "The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations",
+    "deductions": [
+      "For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.",
+      "A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.",
+      "The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.",
+      "Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.",
+      "Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+

exec
"C:\\Users\\dell\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\native\\powershell\\pwsh.exe" -Command '$auditDir = (Resolve-Path -LiteralPath '"'results/20260910T101454Z_0a1dce9c3f6f').Path
"'$auditFiles = @('"'prompt.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','statement_checks.json','reference_checks.json','verification.json','ball_audit/BALL_AUDIT.md','ball_audit/exact_ball_check.py','ball_audit/exact_ball_check.log','ball_audit/CHECKSUMS.sha256')
"'$auditHashLines = foreach ($auditRelative in $auditFiles) {
  $auditPath = Join-Path $auditDir $auditRelative
  $auditHash = (Get-FileHash -LiteralPath $auditPath -Algorithm SHA256).Hash.ToLowerInvariant()
  "$auditHash  $auditRelative"
}
[System.IO.File]::WriteAllLines((Join-Path $auditDir '"'CHECKSUMS.sha256'), "'$auditHashLines, [System.Text.UTF8Encoding]::new($false))
$auditOutput = Get-Content -LiteralPath (Join-Path $auditDir '"'verification.json') -Raw | ConvertFrom-Json
if ("'$auditOutput.verdict -ne '"'correct' -or @("'$auditOutput.verification_report.critical_errors).Count -ne 0 -or @($auditOutput.verification_report.gaps).Count -ne 0 -or $auditOutput.repair_hints -ne '"'') { throw 'Final JSON contract mismatch' }
foreach ("'$auditLine in (Get-Content -LiteralPath (Join-Path $auditDir '"'CHECKSUMS.sha256'))) {
  "'$auditSplit = $auditLine -split '"'  ',2
  if ((Get-FileHash -LiteralPath (Join-Path "'$auditDir $auditSplit[1]) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $auditSplit[0]) { throw '"'Checksum mismatch' }
}
[pscustomobject]@{ FinalJson='verified'; Verdict="'$auditOutput.verdict; CriticalErrors=@($auditOutput.verification_report.critical_errors).Count; Gaps=@($auditOutput.verification_report.gaps).Count; ChecksummedFiles=$auditFiles.Count; ResultDirectory=$auditDir } | ConvertTo-Json -Compress' in G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\verification
 succeeded in 242ms:
{"FinalJson":"verified","Verdict":"correct","CriticalErrors":0,"Gaps":0,"ChecksummedFiles":11,"ResultDirectory":"G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\verification\\results\\20260910T101454Z_0a1dce9c3f6f"}

diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
new file mode 100644
index 0000000000000000000000000000000000000000..744a59286598334fa9e53d632012b98ed1519b92
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
@@ -0,0 +1,38 @@
+flowchart TD
+  H1["Part 1 hypotheses: smooth one side, zero trace, nonzero germ"] --> L["Real component and exp(kt) harmonic lift"]
+  L --> C["Normal coordinates: A = J G inverse, block diagonal"]
+  C --> R["Odd V, even Lipschitz A; weak PDE without interface source"]
+  R --> F["Height and Euclidean Rellich identities"]
+  F --> N["N prime >= -C N; finite solution-dependent frequency bound"]
+  N --> B["Polynomial lower bound for H"]
+  B --> J["Flat-jet contradiction: finite boundary order"]
+  KZ["Kenig-Zhao source interface checked"] -. "comparison only; direct proof retained" .-> F
+  EQ["Physical equal full complex far fields"] --> E["Rellich plus interior UCP: equality on E"]
+  REG["Smooth boundary Dirichlet regularity"] --> JM["All jets match along E sequences"]
+  E --> JM
+  PH["Connected individual exteriors and coefficient-one incidence"] --> NZ["Nonzero local germ at each boundary point"]
+  NZ --> J
+  J --> P["Common nonzero harmonic leading polynomial"]
+  JM --> P
+  TRANS["Two transverse tangent planes"] --> P
+  P --> ANG["Odd reflections and angular Fourier modes: rational angle, q <= m"]
+  ANG --> CONST["Continuous angle is constant on connected subsets"]
+  J --> COVER["Finite cover of fixed compact boundary: uniform order M"]
+  COVER --> FIN["Finite allowed angle set"]
+  ANG --> FIN
+  FIN --> CLOSED["Exposed transverse locus T is closed and compact"]
+  E --> OPEN["Connected positive quadrant proves T relatively open"]
+  TRANS --> OPEN
+  CLOSED --> CIRC["Compact embedded 1-manifold: finitely many circles"]
+  OPEN --> CIRC
+  CONST --> CIRC
+  BALL["Physical coefficient-one sound-soft ball"] --> MODES["Outgoing modal coefficients and correct Wronskian sign"]
+  MODES --> TRACE["q = -i exp(-ix) S / a"]
+  DLMF["Exact positive all-degree Hankel modulus identity"] --> TAIL["Absolute uniform convergence and analytic infinite tail"]
+  TRACE --> BOUND["Two-mode lower bound minus infinite tail"]
+  TAIL --> BOUND
+  EXACT["Exact positive rational endpoint margin"] --> BALLTHM["For 0 < ka <= 9/14: absolute normal trace > 1/(1000a)"]
+  BOUND --> BALLTHM
+  CIRC -. "necessary conditions only" .-> OPENARROW["OPEN: exclude every remaining distinct equal-data pair"]
+  BALLTHM -. "scoped result only" .-> OPENARROW
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
new file mode 100644
index 0000000000000000000000000000000000000000..1e9a54a7154a8c8d431701847283dadaec7c6faf
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
@@ -0,0 +1,291 @@
+# C016 scoped proof verification
+
+Terminal verdict: **PROVED**, scoped only to Parts 1–3 of this packet.
+
+Run: `20260910T101454Z_0a1dce9c3f6f`. `RH_MODE=AUDIT_RH`.
+
+The original fixed-incidence inverse-obstacle alternatives remain **UNRESOLVED**. This artifact records fresh proof checking; it does not edit or promote canonical project claims.
+
+## Theorem statements and hypotheses
+
+1. Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.
+2. Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.
+3. Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14.
+
+Part 1 retains real k, a smooth one-sided hypersurface patch, a complex smooth-up-to-boundary Helmholtz solution with zero trace, and a nonzero germ on the adjoining solution side. Part 2 retains fixed k>0 and d, coefficient-one incidence, bounded open obstacles with smooth one-sided boundaries, connected individual exteriors, physical outgoing sound-soft fields, and equality of their complete complex far fields. Exposure to E and transverse normals are required only for the corresponding local conclusions. Part 3 retains the physical ball, fixed k and d, positive radius, and the stated range of ka.
+
+## Proof checks in supplied textual order
+
+### 1. boundary_finite_order §1: Nonzero component, locality, and harmonic lifting
+
+- Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.
+- For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.
+- The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.
+- Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step.
+
+No critical error or gap detected.
+
+### 2. boundary_finite_order §2: Actual boundary normal coordinates
+
+- At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.
+- partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.
+- The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.
+- Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly.
+
+No critical error or gap detected.
+
+### 3. boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients
+
+- Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.
+- Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.
+- With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.
+- The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.
+- The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall.
+
+No critical error or gap detected.
+
+### 4. boundary_finite_order §4: Frequency quantities and positivity
+
+- For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.
+- Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.
+- If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.
+- If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.
+- Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta.
+
+No critical error or gap detected.
+
+### 5. boundary_finite_order §4.1: Differentiating the height
+
+- T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.
+- The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).
+- On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.
+- These derivative identities hold a.e.; H is locally absolutely continuous on (0,R].
+
+No critical error or gap detected.
+
+### 6. boundary_finite_order §4.2: Euclidean Rellich identity
+
+- Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.
+- The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.
+- Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.
+- On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.
+- Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero.
+
+No critical error or gap detected.
+
+### 7. boundary_finite_order §4.3: Finite frequency and polynomial lower bound
+
+- Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.
+- Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.
+- N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.
+- Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).
+- Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii.
+
+No critical error or gap detected.
+
+### 8. boundary_finite_order §5: Contradiction with all boundary jets zero
+
+- Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.
+- A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.
+- Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).
+- Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.
+- This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate.
+
+No critical error or gap detected.
+
+### 9. boundary_finite_order §6: Source interface
+
+- The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.
+- Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.
+- Historical statements that another role read sources are provenance only; this audit checks the public source directly.
+
+No critical error or gap detected.
+
+### 10. boundary_finite_order §7: Limitations and examples
+
+- Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.
+- For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.
+- No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1.
+
+No critical error or gap detected.
+
+### 11. transverse_intersection §1: Local equality and one-sided jets
+
+- The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.
+- Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.
+- At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.
+- Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle.
+
+No critical error or gap detected.
+
+### 12. transverse_intersection §2: Finite nonzero leading term
+
+- Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.
+- The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.
+- Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.
+- For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.
+- A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2.
+
+No critical error or gap detected.
+
+### 13. transverse_intersection §3: Polynomial reflection and denominator bound
+
+- Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.
+- Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.
+- At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.
+- Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.
+- Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2.
+
+No critical error or gap detected.
+
+### 14. transverse_intersection §4, first paragraph: Connected-set angle constancy
+
+- Continuous outward normals make theta/pi continuous on the exposed transverse locus T.
+- The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.
+- Thus every connected subset of T, including every connected exposed transverse arc, has constant angle.
+
+No critical error or gap detected.
+
+### 15. transverse_intersection §4: Fixed-field uniform degree and closedness
+
+- At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.
+- The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.
+- Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.
+- For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.
+- Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact.
+
+No critical error or gap detected.
+
+### 16. transverse_intersection §4: Relative openness, manifold structure, and finite circles
+
+- Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.
+- Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.
+- Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.
+- Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.
+- Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.
+- This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected.
+
+No critical error or gap detected.
+
+### 17. transverse_intersection §5: Scope and continued original-target limitation
+
+- The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.
+- The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.
+- The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.
+- Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus.
+
+No critical error or gap detected.
+
+### 18. sphere_normal_zero §1: Scoped physical lower bound
+
+- The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.
+- The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem.
+
+No critical error or gap detected.
+
+### 19. sphere_normal_zero §2: Physical solution and exact normalization
+
+- Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.
+- Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.
+- For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.
+- Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.
+- Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.
+- Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem.
+
+No critical error or gap detected.
+
+### 20. sphere_normal_zero §3: Full positive Hankel modulus identity
+
+- The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.
+- An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.
+- Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.
+- The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!.
+
+No critical error or gap detected.
+
+### 21. sphere_normal_zero §3: All-mode convergence and tail bound
+
+- The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.
+- The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.
+- For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.
+- The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.
+- No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate.
+
+No critical error or gap detected.
+
+### 22. sphere_normal_zero §4: Two modes and strict lower bound
+
+- The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.
+- Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.
+- The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.
+- The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.
+- Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.
+- Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14.
+
+No critical error or gap detected.
+
+### 23. sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics
+
+- The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.
+- The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.
+- A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.
+- The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests.
+
+No critical error or gap detected.
+
+### 24. sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations
+
+- For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.
+- A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.
+- The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.
+- Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.
+- Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks.
+
+No critical error or gap detected.
+
+## Dependencies and public-source instantiations
+
+- **boundary_finite_order §6 / Kenig–Zhao §3.** For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio. Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports. Sources: [source 1](https://arxiv.org/pdf/2102.07281v1)
+
+  Retrieval: Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.
+
+- **transverse_intersection §1 / Rellich and outgoing asymptotics.** For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2). Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E. Sources: [source 1](https://arxiv.org/pdf/1209.0982)
+
+  Retrieval: Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.
+
+- **transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity.** A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary. Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption. Sources: [source 1](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)
+
+  Retrieval: Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.
+
+- **sphere_normal_zero §3 / positive all-degree modulus identity.** For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2). The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound. Sources: [source 1](https://dlmf.nist.gov/10.49#E17)
+
+  Retrieval: Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.
+
+- **sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization.** The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x). These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention. Sources: [source 1](https://dlmf.nist.gov/10.60#E7), [source 2](https://dlmf.nist.gov/10.50#E1), [source 3](https://dlmf.nist.gov/10.49#E1), [source 4](https://dlmf.nist.gov/10.49#E6)
+
+  Retrieval: Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.
+
+## Scope limitations and first open arrow
+
+No unsupported implication was found inside the three scoped proofs. Their constants and degree bounds are solution-dependent, and they give no uniform bound across varying obstacles or a full data fiber. The reflected PDE is not Euclidean continuation through an arbitrary physical wall. Rational constant-angle configurations, tangencies, disjoint or nested walls, and nonexposed contacts are not ruled out. The ball theorem does not assert absence of zeros at arbitrary ka. No historical Newton result, model consensus, or formalization status was used as theorem evidence.
+
+Exactly one first open arrow for the original target is recorded:
+
+> The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.
+
+This arrow is unproved. No exact distinct equal-far-field pair is constructed.
+
+## Reproduction and execution provenance
+
+Read `statement_checks.json` in array order and `reference_checks.json` for exact hypotheses and source matching. They snapshot the corresponding persistent memory channels. Read `ball_audit/BALL_AUDIT.md` for the independent all-degree coefficient derivation. Reproduce the exact arithmetic with the installed interpreter:
+
+```powershell
+& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'
+```
+
+The retained raw log prints `EXACT_RATIONAL_CHECK_PASS` and the exact positive fraction `391812880563/1117994437000000`. Its finite l<=100 recurrence checks are supplementary; the arbitrary-degree result follows from the checked analytic identity. No installation, runtime replacement, branch/control edit, B operation, publication, merger, or Goal-status change was performed.
+
+The mathematical helper roles were explicitly requested as `gpt-6-astra / ultra`. Effective backend identity remains unverified. Historical search scripts, historical source-reading activity, and previous verifier results were not read or relied upon. No Lean build or axiom audit was run or claimed here.
+
+The frozen run input is `prompt.md`, SHA-256 `9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c`. `verification.json` is the machine-readable output; `CHECKSUMS.sha256` covers the final local evidence artifacts and input. Runtime `log.md` is intentionally excluded because it may continue changing as the run finishes.
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
new file mode 100644
index 0000000000000000000000000000000000000000..bf09b33889232b58792596db6b93f0c6cda8a9e0
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
@@ -0,0 +1,43 @@
+{
+  "run_id": "20260910T101454Z_0a1dce9c3f6f",
+  "RH_MODE": "AUDIT_RH",
+  "terminal_verdict": "PROVED",
+  "terminal_verdict_scope": "Only the three supplied local/scoped mathematical candidates; fresh proof audit, not original-problem resolution.",
+  "verification_verdict": "correct",
+  "accepted_scopes": [
+    "Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.",
+    "Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.",
+    "Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14."
+  ],
+  "critical_errors": [],
+  "gaps": [],
+  "canonical_changes": [],
+  "original_problem_status": "UNRESOLVED",
+  "first_open_arrow": "The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.",
+  "hypotheses_changed": false,
+  "source_input": "prompt.md",
+  "source_input_sha256": "9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c",
+  "allowed_history_visibility": "Supplied packet, required verifier skills, public primary sources, and fresh work only.",
+  "model_policy": {
+    "requested_model": "gpt-6-astra",
+    "requested_reasoning_effort": "ultra",
+    "helper_configuration": "gpt-6-astra / ultra explicitly requested",
+    "effective_backend": "UNVERIFIED"
+  },
+  "formal_proof_run": false,
+  "math_execution": {
+    "interpreter": "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe",
+    "script": "ball_audit/exact_ball_check.py",
+    "raw_log": "ball_audit/exact_ball_check.log",
+    "scope": "Exact rational endpoint arithmetic and supplementary finite coefficient consistency checks; all-order identity has independent analytic justification."
+  },
+  "done_when": {
+    "all_proofs_checked_in_textual_order": true,
+    "references_checked": true,
+    "all_findings_persisted": true,
+    "verification_output_required": "verification.json",
+    "verification_output_written_successfully": true,
+    "output_schema_validated": true
+  },
+  "authority_note": "This local delta proposes no canonical ledger or workflow edits. Only the project root adjudicator may promote claims in control state."
+}
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..3776e56fe1aacd388875b78244cd575d903a1d86
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
@@ -0,0 +1,80 @@
+[
+  {
+    "location": "boundary_finite_order §6 / Kenig–Zhao §3",
+    "referenced_statement": "For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/2102.07281v1",
+    "source_locations": [
+      "§3 equations (3.1)–(3.3)",
+      "Proposition 3.10",
+      "Remark 3.13, equation (3.14)",
+      "Corollary 3.28, equations (3.30)–(3.31)"
+    ],
+    "context_expansion": "Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports.",
+    "retrieval": "Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 / Rellich and outgoing asymptotics",
+    "referenced_statement": "For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2).",
+    "arxiv_match_found": true,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/1209.0982",
+    "source_locations": [
+      "Valter Pohjola, Proposition 2.8",
+      "Proposition 4.8"
+    ],
+    "context_expansion": "Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E.",
+    "retrieval": "Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity",
+    "referenced_statement": "A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf",
+    "source_locations": [
+      "John K. Hunter, Notes on Partial Differential Equations, §4.12",
+      "Theorem 4.31 and Corollary 4.32, printed p.116"
+    ],
+    "context_expansion": "Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption.",
+    "retrieval": "Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3 / positive all-degree modulus identity",
+    "referenced_statement": "For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2).",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://dlmf.nist.gov/10.49#E17",
+    "source_locations": [
+      "NIST DLMF 10.49.17–18"
+    ],
+    "context_expansion": "The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound.",
+    "retrieval": "Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization",
+    "referenced_statement": "The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x).",
+    "arxiv_match_found": null,
+    "web_match_found": true,
+    "sources": [
+      "https://dlmf.nist.gov/10.60#E7",
+      "https://dlmf.nist.gov/10.50#E1",
+      "https://dlmf.nist.gov/10.49#E1",
+      "https://dlmf.nist.gov/10.49#E6"
+    ],
+    "context_expansion": "These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention.",
+    "retrieval": "Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..f07e4fa08808a39bb57fbad82c485fa3dea6a561
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
@@ -0,0 +1,302 @@
+[
+  {
+    "location": "boundary_finite_order §1: Nonzero component, locality, and harmonic lifting",
+    "deductions": [
+      "Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.",
+      "For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.",
+      "The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.",
+      "Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §2: Actual boundary normal coordinates",
+    "deductions": [
+      "At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.",
+      "partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.",
+      "The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.",
+      "Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients",
+    "deductions": [
+      "Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.",
+      "Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.",
+      "With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.",
+      "The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.",
+      "The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4: Frequency quantities and positivity",
+    "deductions": [
+      "For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.",
+      "Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.",
+      "If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.",
+      "If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.",
+      "Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.1: Differentiating the height",
+    "deductions": [
+      "T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.",
+      "The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).",
+      "On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.",
+      "These derivative identities hold a.e.; H is locally absolutely continuous on (0,R]."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.2: Euclidean Rellich identity",
+    "deductions": [
+      "Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.",
+      "The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.",
+      "Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.",
+      "On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.",
+      "Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.3: Finite frequency and polynomial lower bound",
+    "deductions": [
+      "Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.",
+      "Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.",
+      "N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.",
+      "Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).",
+      "Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §5: Contradiction with all boundary jets zero",
+    "deductions": [
+      "Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.",
+      "A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.",
+      "Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).",
+      "Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.",
+      "This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §6: Source interface",
+    "deductions": [
+      "The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.",
+      "Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.",
+      "Historical statements that another role read sources are provenance only; this audit checks the public source directly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §7: Limitations and examples",
+    "deductions": [
+      "Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.",
+      "For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.",
+      "No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1: Local equality and one-sided jets",
+    "deductions": [
+      "The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.",
+      "Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.",
+      "At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.",
+      "Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §2: Finite nonzero leading term",
+    "deductions": [
+      "Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.",
+      "The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.",
+      "Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.",
+      "For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.",
+      "A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §3: Polynomial reflection and denominator bound",
+    "deductions": [
+      "Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.",
+      "Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.",
+      "At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.",
+      "Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.",
+      "Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4, first paragraph: Connected-set angle constancy",
+    "deductions": [
+      "Continuous outward normals make theta/pi continuous on the exposed transverse locus T.",
+      "The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.",
+      "Thus every connected subset of T, including every connected exposed transverse arc, has constant angle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Fixed-field uniform degree and closedness",
+    "deductions": [
+      "At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.",
+      "The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.",
+      "Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.",
+      "For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.",
+      "Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Relative openness, manifold structure, and finite circles",
+    "deductions": [
+      "Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.",
+      "Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.",
+      "Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.",
+      "Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.",
+      "Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.",
+      "This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §5: Scope and continued original-target limitation",
+    "deductions": [
+      "The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.",
+      "The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.",
+      "The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.",
+      "Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §1: Scoped physical lower bound",
+    "deductions": [
+      "The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.",
+      "The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2: Physical solution and exact normalization",
+    "deductions": [
+      "Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.",
+      "Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.",
+      "For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.",
+      "Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.",
+      "Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.",
+      "Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: Full positive Hankel modulus identity",
+    "deductions": [
+      "The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.",
+      "An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.",
+      "Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.",
+      "The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: All-mode convergence and tail bound",
+    "deductions": [
+      "The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.",
+      "The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.",
+      "For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.",
+      "The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.",
+      "No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §4: Two modes and strict lower bound",
+    "deductions": [
+      "The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.",
+      "Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.",
+      "The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.",
+      "The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.",
+      "Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.",
+      "Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics",
+    "deductions": [
+      "The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.",
+      "The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.",
+      "A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.",
+      "The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations",
+    "deductions": [
+      "For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.",
+      "A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.",
+      "The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.",
+      "Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.",
+      "Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+

codex
{
  "verification_report": {
    "summary": "Fresh sequential verification of all three supplied scoped proofs found no critical errors or mathematical gaps. Part 1: the real-component selection and exp(kt) harmonic lift are valid; normal coordinates give the exact block diagonal coefficient structure; odd reflection produces a Lipschitz elliptic equation without an interface source. The height and Rellich identities, weighted Cauchy–Schwarz step, almost-monotone frequency, and smaller-radius polynomial LOWER bound are correct. Flat jets contradict that bound. The source interface matches [Kenig–Zhao, Proposition 3.10 and Corollary 3.28](https://arxiv.org/pdf/2102.07281v1), while the required special case is proved directly in the packet. Part 2: equality on E gives equality of every one-sided derivative by a common approaching sequence. Nontriviality on each connected individual exterior and Part 1 supply a finite common harmonic leading polynomial. Polynomial reflection gives rational angles with 2<=q<=m. A finite derivative cover of the fixed compact boundary bounds the order; the resulting finite angle set makes the exposed transverse locus closed. Connected local positive quadrants establish relative openness in the regular intersection manifold. Thus the locus is a compact embedded one-manifold and a finite union of constant-rational-angle circles, without requiring connectivity of the whole common exterior. Part 3: the physical coefficient-one modal expansion, Wronskian sign, and q_a=-i exp(-ix)S/a normalization are correct. The exact positive Hankel modulus identity matches [NIST DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#E17). Uniform absolute convergence and the correctly indexed infinite-tail estimate justify the actual boundary trace. Fresh exact rational arithmetic confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0, proving the strict bound at every boundary point for 0<ka<=9/14, including the endpoint. These conclusions retain the original hypotheses and all stated scope limitations. They establish neither unrestricted obstacle uniqueness nor a distinct exact same-far-field pair; the original problem remains UNRESOLVED. Historical Newton searches are diagnostic and were not used as absence evidence. Effective backend identity remains unverified; no Lean certification is claimed. Detailed checks, source instantiations, and fresh computation source/output are retained with this run.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
new file mode 100644
index 0000000000000000000000000000000000000000..744a59286598334fa9e53d632012b98ed1519b92
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/DEPENDENCY_GRAPH.mmd
@@ -0,0 +1,38 @@
+flowchart TD
+  H1["Part 1 hypotheses: smooth one side, zero trace, nonzero germ"] --> L["Real component and exp(kt) harmonic lift"]
+  L --> C["Normal coordinates: A = J G inverse, block diagonal"]
+  C --> R["Odd V, even Lipschitz A; weak PDE without interface source"]
+  R --> F["Height and Euclidean Rellich identities"]
+  F --> N["N prime >= -C N; finite solution-dependent frequency bound"]
+  N --> B["Polynomial lower bound for H"]
+  B --> J["Flat-jet contradiction: finite boundary order"]
+  KZ["Kenig-Zhao source interface checked"] -. "comparison only; direct proof retained" .-> F
+  EQ["Physical equal full complex far fields"] --> E["Rellich plus interior UCP: equality on E"]
+  REG["Smooth boundary Dirichlet regularity"] --> JM["All jets match along E sequences"]
+  E --> JM
+  PH["Connected individual exteriors and coefficient-one incidence"] --> NZ["Nonzero local germ at each boundary point"]
+  NZ --> J
+  J --> P["Common nonzero harmonic leading polynomial"]
+  JM --> P
+  TRANS["Two transverse tangent planes"] --> P
+  P --> ANG["Odd reflections and angular Fourier modes: rational angle, q <= m"]
+  ANG --> CONST["Continuous angle is constant on connected subsets"]
+  J --> COVER["Finite cover of fixed compact boundary: uniform order M"]
+  COVER --> FIN["Finite allowed angle set"]
+  ANG --> FIN
+  FIN --> CLOSED["Exposed transverse locus T is closed and compact"]
+  E --> OPEN["Connected positive quadrant proves T relatively open"]
+  TRANS --> OPEN
+  CLOSED --> CIRC["Compact embedded 1-manifold: finitely many circles"]
+  OPEN --> CIRC
+  CONST --> CIRC
+  BALL["Physical coefficient-one sound-soft ball"] --> MODES["Outgoing modal coefficients and correct Wronskian sign"]
+  MODES --> TRACE["q = -i exp(-ix) S / a"]
+  DLMF["Exact positive all-degree Hankel modulus identity"] --> TAIL["Absolute uniform convergence and analytic infinite tail"]
+  TRACE --> BOUND["Two-mode lower bound minus infinite tail"]
+  TAIL --> BOUND
+  EXACT["Exact positive rational endpoint margin"] --> BALLTHM["For 0 < ka <= 9/14: absolute normal trace > 1/(1000a)"]
+  BOUND --> BALLTHM
+  CIRC -. "necessary conditions only" .-> OPENARROW["OPEN: exclude every remaining distinct equal-data pair"]
+  BALLTHM -. "scoped result only" .-> OPENARROW
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
new file mode 100644
index 0000000000000000000000000000000000000000..1e9a54a7154a8c8d431701847283dadaec7c6faf
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/RESULT.md
@@ -0,0 +1,291 @@
+# C016 scoped proof verification
+
+Terminal verdict: **PROVED**, scoped only to Parts 1–3 of this packet.
+
+Run: `20260910T101454Z_0a1dce9c3f6f`. `RH_MODE=AUDIT_RH`.
+
+The original fixed-incidence inverse-obstacle alternatives remain **UNRESOLVED**. This artifact records fresh proof checking; it does not edit or promote canonical project claims.
+
+## Theorem statements and hypotheses
+
+1. Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.
+2. Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.
+3. Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14.
+
+Part 1 retains real k, a smooth one-sided hypersurface patch, a complex smooth-up-to-boundary Helmholtz solution with zero trace, and a nonzero germ on the adjoining solution side. Part 2 retains fixed k>0 and d, coefficient-one incidence, bounded open obstacles with smooth one-sided boundaries, connected individual exteriors, physical outgoing sound-soft fields, and equality of their complete complex far fields. Exposure to E and transverse normals are required only for the corresponding local conclusions. Part 3 retains the physical ball, fixed k and d, positive radius, and the stated range of ka.
+
+## Proof checks in supplied textual order
+
+### 1. boundary_finite_order §1: Nonzero component, locality, and harmonic lifting
+
+- Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.
+- For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.
+- The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.
+- Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step.
+
+No critical error or gap detected.
+
+### 2. boundary_finite_order §2: Actual boundary normal coordinates
+
+- At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.
+- partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.
+- The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.
+- Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly.
+
+No critical error or gap detected.
+
+### 3. boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients
+
+- Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.
+- Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.
+- With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.
+- The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.
+- The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall.
+
+No critical error or gap detected.
+
+### 4. boundary_finite_order §4: Frequency quantities and positivity
+
+- For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.
+- Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.
+- If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.
+- If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.
+- Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta.
+
+No critical error or gap detected.
+
+### 5. boundary_finite_order §4.1: Differentiating the height
+
+- T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.
+- The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).
+- On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.
+- These derivative identities hold a.e.; H is locally absolutely continuous on (0,R].
+
+No critical error or gap detected.
+
+### 6. boundary_finite_order §4.2: Euclidean Rellich identity
+
+- Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.
+- The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.
+- Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.
+- On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.
+- Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero.
+
+No critical error or gap detected.
+
+### 7. boundary_finite_order §4.3: Finite frequency and polynomial lower bound
+
+- Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.
+- Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.
+- N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.
+- Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).
+- Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii.
+
+No critical error or gap detected.
+
+### 8. boundary_finite_order §5: Contradiction with all boundary jets zero
+
+- Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.
+- A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.
+- Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).
+- Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.
+- This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate.
+
+No critical error or gap detected.
+
+### 9. boundary_finite_order §6: Source interface
+
+- The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.
+- Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.
+- Historical statements that another role read sources are provenance only; this audit checks the public source directly.
+
+No critical error or gap detected.
+
+### 10. boundary_finite_order §7: Limitations and examples
+
+- Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.
+- For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.
+- No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1.
+
+No critical error or gap detected.
+
+### 11. transverse_intersection §1: Local equality and one-sided jets
+
+- The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.
+- Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.
+- At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.
+- Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle.
+
+No critical error or gap detected.
+
+### 12. transverse_intersection §2: Finite nonzero leading term
+
+- Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.
+- The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.
+- Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.
+- For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.
+- A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2.
+
+No critical error or gap detected.
+
+### 13. transverse_intersection §3: Polynomial reflection and denominator bound
+
+- Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.
+- Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.
+- At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.
+- Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.
+- Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2.
+
+No critical error or gap detected.
+
+### 14. transverse_intersection §4, first paragraph: Connected-set angle constancy
+
+- Continuous outward normals make theta/pi continuous on the exposed transverse locus T.
+- The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.
+- Thus every connected subset of T, including every connected exposed transverse arc, has constant angle.
+
+No critical error or gap detected.
+
+### 15. transverse_intersection §4: Fixed-field uniform degree and closedness
+
+- At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.
+- The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.
+- Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.
+- For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.
+- Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact.
+
+No critical error or gap detected.
+
+### 16. transverse_intersection §4: Relative openness, manifold structure, and finite circles
+
+- Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.
+- Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.
+- Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.
+- Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.
+- Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.
+- This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected.
+
+No critical error or gap detected.
+
+### 17. transverse_intersection §5: Scope and continued original-target limitation
+
+- The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.
+- The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.
+- The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.
+- Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus.
+
+No critical error or gap detected.
+
+### 18. sphere_normal_zero §1: Scoped physical lower bound
+
+- The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.
+- The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem.
+
+No critical error or gap detected.
+
+### 19. sphere_normal_zero §2: Physical solution and exact normalization
+
+- Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.
+- Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.
+- For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.
+- Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.
+- Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.
+- Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem.
+
+No critical error or gap detected.
+
+### 20. sphere_normal_zero §3: Full positive Hankel modulus identity
+
+- The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.
+- An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.
+- Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.
+- The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!.
+
+No critical error or gap detected.
+
+### 21. sphere_normal_zero §3: All-mode convergence and tail bound
+
+- The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.
+- The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.
+- For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.
+- The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.
+- No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate.
+
+No critical error or gap detected.
+
+### 22. sphere_normal_zero §4: Two modes and strict lower bound
+
+- The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.
+- Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.
+- The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.
+- The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.
+- Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.
+- Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14.
+
+No critical error or gap detected.
+
+### 23. sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics
+
+- The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.
+- The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.
+- A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.
+- The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests.
+
+No critical error or gap detected.
+
+### 24. sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations
+
+- For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.
+- A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.
+- The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.
+- Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.
+- Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks.
+
+No critical error or gap detected.
+
+## Dependencies and public-source instantiations
+
+- **boundary_finite_order §6 / Kenig–Zhao §3.** For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio. Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports. Sources: [source 1](https://arxiv.org/pdf/2102.07281v1)
+
+  Retrieval: Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.
+
+- **transverse_intersection §1 / Rellich and outgoing asymptotics.** For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2). Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E. Sources: [source 1](https://arxiv.org/pdf/1209.0982)
+
+  Retrieval: Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.
+
+- **transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity.** A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary. Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption. Sources: [source 1](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)
+
+  Retrieval: Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.
+
+- **sphere_normal_zero §3 / positive all-degree modulus identity.** For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2). The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound. Sources: [source 1](https://dlmf.nist.gov/10.49#E17)
+
+  Retrieval: Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.
+
+- **sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization.** The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x). These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention. Sources: [source 1](https://dlmf.nist.gov/10.60#E7), [source 2](https://dlmf.nist.gov/10.50#E1), [source 3](https://dlmf.nist.gov/10.49#E1), [source 4](https://dlmf.nist.gov/10.49#E6)
+
+  Retrieval: Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.
+
+## Scope limitations and first open arrow
+
+No unsupported implication was found inside the three scoped proofs. Their constants and degree bounds are solution-dependent, and they give no uniform bound across varying obstacles or a full data fiber. The reflected PDE is not Euclidean continuation through an arbitrary physical wall. Rational constant-angle configurations, tangencies, disjoint or nested walls, and nonexposed contacts are not ruled out. The ball theorem does not assert absence of zeros at arbitrary ka. No historical Newton result, model consensus, or formalization status was used as theorem evidence.
+
+Exactly one first open arrow for the original target is recorded:
+
+> The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.
+
+This arrow is unproved. No exact distinct equal-far-field pair is constructed.
+
+## Reproduction and execution provenance
+
+Read `statement_checks.json` in array order and `reference_checks.json` for exact hypotheses and source matching. They snapshot the corresponding persistent memory channels. Read `ball_audit/BALL_AUDIT.md` for the independent all-degree coefficient derivation. Reproduce the exact arithmetic with the installed interpreter:
+
+```powershell
+& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T101454Z_0a1dce9c3f6f/ball_audit/exact_ball_check.py'
+```
+
+The retained raw log prints `EXACT_RATIONAL_CHECK_PASS` and the exact positive fraction `391812880563/1117994437000000`. Its finite l<=100 recurrence checks are supplementary; the arbitrary-degree result follows from the checked analytic identity. No installation, runtime replacement, branch/control edit, B operation, publication, merger, or Goal-status change was performed.
+
+The mathematical helper roles were explicitly requested as `gpt-6-astra / ultra`. Effective backend identity remains unverified. Historical search scripts, historical source-reading activity, and previous verifier results were not read or relied upon. No Lean build or axiom audit was run or claimed here.
+
+The frozen run input is `prompt.md`, SHA-256 `9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c`. `verification.json` is the machine-readable output; `CHECKSUMS.sha256` covers the final local evidence artifacts and input. Runtime `log.md` is intentionally excluded because it may continue changing as the run finishes.
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
new file mode 100644
index 0000000000000000000000000000000000000000..bf09b33889232b58792596db6b93f0c6cda8a9e0
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/STATE_DELTA.json
@@ -0,0 +1,43 @@
+{
+  "run_id": "20260910T101454Z_0a1dce9c3f6f",
+  "RH_MODE": "AUDIT_RH",
+  "terminal_verdict": "PROVED",
+  "terminal_verdict_scope": "Only the three supplied local/scoped mathematical candidates; fresh proof audit, not original-problem resolution.",
+  "verification_verdict": "correct",
+  "accepted_scopes": [
+    "Part 1: finite one-sided boundary vanishing order and the stated solution-dependent frequency lower bound.",
+    "Part 2: all five exposed-transverse-intersection conclusions for each fixed hypothetical equal-far-field pair under the unchanged original admissibility hypotheses.",
+    "Part 3: exact physical ball trace and analytic all-mode tail, with |partial_nu U|>1/(1000a) for every boundary point when 0<ka<=9/14."
+  ],
+  "critical_errors": [],
+  "gaps": [],
+  "canonical_changes": [],
+  "original_problem_status": "UNRESOLVED",
+  "first_open_arrow": "The necessary conditions proved here for a hypothetical equal-data pair imply D1=D2 for all original admissible obstacles.",
+  "hypotheses_changed": false,
+  "source_input": "prompt.md",
+  "source_input_sha256": "9d11dcc5b979bed89caa79adf8f407646a02575b0b2247e2512fe6662e64588c",
+  "allowed_history_visibility": "Supplied packet, required verifier skills, public primary sources, and fresh work only.",
+  "model_policy": {
+    "requested_model": "gpt-6-astra",
+    "requested_reasoning_effort": "ultra",
+    "helper_configuration": "gpt-6-astra / ultra explicitly requested",
+    "effective_backend": "UNVERIFIED"
+  },
+  "formal_proof_run": false,
+  "math_execution": {
+    "interpreter": "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe",
+    "script": "ball_audit/exact_ball_check.py",
+    "raw_log": "ball_audit/exact_ball_check.log",
+    "scope": "Exact rational endpoint arithmetic and supplementary finite coefficient consistency checks; all-order identity has independent analytic justification."
+  },
+  "done_when": {
+    "all_proofs_checked_in_textual_order": true,
+    "references_checked": true,
+    "all_findings_persisted": true,
+    "verification_output_required": "verification.json",
+    "verification_output_written_successfully": true,
+    "output_schema_validated": true
+  },
+  "authority_note": "This local delta proposes no canonical ledger or workflow edits. Only the project root adjudicator may promote claims in control state."
+}
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..3776e56fe1aacd388875b78244cd575d903a1d86
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/reference_checks.json
@@ -0,0 +1,80 @@
+[
+  {
+    "location": "boundary_finite_order §6 / Kenig–Zhao §3",
+    "referenced_statement": "For symmetric uniformly elliptic A with A(0)=I, Dini bounds |A-I|<=theta(r) and |grad A|<=theta(r)/r, zero Dirichlet solution on a Lipschitz domain and nonnegative <AX,n>, Proposition 3.10 gives almost-monotone frequency; Corollary 3.28 bounds the two-radius normalized height ratio.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/2102.07281v1",
+    "source_locations": [
+      "§3 equations (3.1)–(3.3)",
+      "Proposition 3.10",
+      "Remark 3.13, equation (3.14)",
+      "Corollary 3.28, equations (3.30)–(3.31)"
+    ],
+    "context_expansion": "Source Euclidean height uses tilde-eta=<AX,X>/|X|^2, exactly packet mu; do not confuse it with the separate intrinsic metric density also called mu in the paper. In the upper half-space, the boundary sign vanishes by block diagonality; theta(r)=Cr is Dini. Equation (3.30) bounds larger/smaller normalized height from above, hence smaller height from below. Packet proves its needed estimate directly and does not depend on source rigidity or metric-construction imports.",
+    "retrieval": "Root queried search_arxiv_theorems first; all five returned statements were unrelated. Built-in web then retrieved and checked the actual v1. No-match retrieval was not treated as falsity.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 / Rellich and outgoing asymptotics",
+    "referenced_statement": "For k>0, a distributional Helmholtz solution outside a ball with spherical L2 mass tending to zero vanishes outside that ball. An outgoing H2_loc exterior-ball solution has uniform expansion e^(ikr)a(xhat)/r+O(r^-2).",
+    "arxiv_match_found": true,
+    "web_match_found": true,
+    "source": "https://arxiv.org/pdf/1209.0982",
+    "source_locations": [
+      "Valter Pohjola, Proposition 2.8",
+      "Proposition 4.8"
+    ],
+    "context_expansion": "Apply to the scattered-field difference outside a ball containing both obstacles. Its far-field coefficient is zero in the common normalization, so the uniform O(r^-2) remainder has spherical L2 mass O(r^-2) tending to zero. A smooth cutoff extends it inside the containing ball if the source's globally H2_loc/distributional notation is needed. Interior analyticity extends equality only through E.",
+    "retrieval": "Independent helper audit_transverse queried arXiv theorem search first and obtained Proposition 4.8, then checked the actual paper. Root independently read the public propositions and their hypotheses through built-in web.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1 and sphere_normal_zero §2 / smooth boundary regularity",
+    "referenced_statement": "A weak H1_0 solution of a uniformly elliptic divergence-form Dirichlet problem on a bounded C^(s+2) domain, with C^(s+1) principal coefficients and H^s right-hand side, belongs to H^(s+2); smooth coefficients, smooth boundary and bootstrapping yield smoothness up to the boundary.",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf",
+    "source_locations": [
+      "John K. Hunter, Notes on Partial Differential Equations, §4.12",
+      "Theorem 4.31 and Corollary 4.32, printed p.116"
+    ],
+    "context_expansion": "Multiply each physical field by a smooth cutoff equal to one near the obstacle and zero near a containing sphere. On the smooth bounded truncated exterior it has zero boundary trace and solves -Delta v=k^2v+f0, with smooth f0 supported away from the obstacle. Repeated Sobolev regularity and embedding prove the required one-sided C-infinity derivatives, without invertibility or a spectral nonresonance assumption.",
+    "retrieval": "Helper arXiv theorem search returned irrelevant results; built-in web found and read the author-hosted notes. Root direct PDF fetch had an internal error, then built-in search independently returned the actual theorem text. This transient retrieval issue is not a mathematical gap.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3 / positive all-degree modulus identity",
+    "referenced_statement": "For each integer l>=0 and real x>0, |h_l^(1)(x)|^2=sum_(n=0)^l (2n)!(l+n)!/[2^(2n)(n!)^2(l-n)!] x^(-2n-2).",
+    "arxiv_match_found": false,
+    "web_match_found": true,
+    "source": "https://dlmf.nist.gov/10.49#E17",
+    "source_locations": [
+      "NIST DLMF 10.49.17–18"
+    ],
+    "context_expansion": "The source degree n and summation k are packet l and n. Source j_n,y_n are spherical Bessel functions; for positive real x their square sum is |j_n+i y_n|^2. The source formula is a finite exact identity, not a large-argument asymptotic truncation. Every coefficient, factorial, power of 2, and exponent matches. The top coefficient yields the stated double-factorial bound.",
+    "retrieval": "Helper audit_ball first queried search_arxiv_theorems with the full all-degree formula; three unrelated results were returned. Built-in web found the exact DLMF identity. Root independently read equations 10.49.17 and 10.49.18 and reconstructed the coefficient recurrence.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2 and §4 / standard spherical-Bessel normalization",
+    "referenced_statement": "The coefficient-one plane-wave expansion is sum_(l>=0)(2l+1)i^l j_l(z)P_l(cos alpha); W(j_l,y_l)=z^-2; the exact finite outgoing Hankel formula yields g0=-i and g1=-(1+i/x).",
+    "arxiv_match_found": null,
+    "web_match_found": true,
+    "sources": [
+      "https://dlmf.nist.gov/10.60#E7",
+      "https://dlmf.nist.gov/10.50#E1",
+      "https://dlmf.nist.gov/10.49#E1",
+      "https://dlmf.nist.gov/10.49#E6"
+    ],
+    "context_expansion": "These are standard special-function identities rather than an external-paper theorem cited by the packet. They were checked in DLMF by audit_ball, with root additionally checking the Wronskian and finite Hankel expressions. The positive real argument and integer degree agree with the problem. The packet's own Wronskian derivation has the same convention.",
+    "retrieval": "Public standard-reference checks supplement the local algebra; no retrieval helper model or paid API was introduced.",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+
diff --git a/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
new file mode 100644
index 0000000000000000000000000000000000000000..f07e4fa08808a39bb57fbad82c485fa3dea6a561
--- /dev/null
+++ b/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/verification/results/20260910T101454Z_0a1dce9c3f6f/statement_checks.json
@@ -0,0 +1,302 @@
+[
+  {
+    "location": "boundary_finite_order §1: Nonzero component, locality, and harmonic lifting",
+    "deductions": [
+      "Real k makes both real and imaginary parts real Helmholtz solutions with zero trace. If both germs were zero, the intersection of their zero neighborhoods would force the complex germ zero. A component with nonzero germ may therefore be selected.",
+      "For w(x,t)=exp(kt)a(x), partial_t^2 w=k^2 exp(kt)a, so Delta_(x,t)w=exp(kt)(Delta_x a+k^2 a)=0; exp(ikt) would have the wrong sign.",
+      "The connected incident solution component times an interval is connected. Interior harmonic analyticity and the identity principle propagate any open-set zero there. Apply to both components to infer the stated complex nonzero-germ consequence.",
+      "Smooth one-sided regularity, zero trace, and nonzero germ survive the product lift. No boundary unique continuation is assumed in this step."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §2: Actual boundary normal coordinates",
+    "deductions": [
+      "At the chosen origin the two surface tangent vectors, normal, and extra t-direction are orthonormal, so DmathcalF is invertible and G(0)=I. Shrinking the signed tubular chart places s>0 on the given solution side.",
+      "partial_alpha nu dot nu=0, and partial_alpha gamma dot nu=0, give G_alpha,s=0 for all s; G_ss=1. The product t-coordinate has no cross terms.",
+      "The gradient transformation DmathcalF^(-T) and Jacobian J yield the weak form with A_+=J G^(-1). This is a divergence-form equation without a zeroth-order term.",
+      "Smoothness and positive determinant on a sufficiently small closed half-box imply finite uniform ellipticity and Lipschitz bounds. A_+(0)=I, A_alpha,s=0 and A_ss=J hold exactly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §3: Odd solution reflection and Lipschitz coefficients",
+    "deductions": [
+      "Even reflection of smooth half-space coefficients is Lipschitz; A(0)=I gives |A-I|<=L|z| after shrinking. Symmetry, ellipticity, and the block diagonal property persist.",
+      "Zero boundary trace gives v_alpha=0 at s=0. For s<0, V_alpha=-v_alpha(Sz), while V_s=v_s(Sz). These limits agree across the interface, so V is C1 and its continuous first derivatives are locally Lipschitz from bounded one-sided second derivatives. Thus V is locally W2,infinity.",
+      "With S=diag(1,1,1,-1), A(Sz)=S A(z)S and grad V(Sz)=-S grad v(z). Lower-half change of variables gives the upper-half test phi-phi o S, whose trace is zero.",
+      "The zero-trace test is admissible by H1_0 density on its compactly supported upper-half domain; alternatively bounded classical fluxes directly agree. The common normal component of A grad V is J v_s, so no interface delta occurs.",
+      "The upper restriction ensures the reflected germ remains nonzero. V is a solution of a reflected variable-coefficient equation, not a Euclidean harmonic continuation through the physical wall."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4: Frequency quantities and positivity",
+    "deductions": [
+      "For eta=z/|z|, mu=1+eta dot(A-I)eta. Derivatives of eta are O(1/r) multiplied by A-I=O(r), yielding |grad mu|<=C, mu=1+O(r), and uniform positive mu.",
+      "Z=Az/mu=z+O(r^2), DZ=I+O(r), and div Z=m+O(r) a.e. Coefficients and V have enough Lipschitz/piecewise-smooth regularity for the subsequent identities.",
+      "If H(r)=0, continuity and positive mu force zero trace on the entire sphere. The zero-Dirichlet energy identity gives zero gradient and zero solution throughout the ball, contradicting nonzero germ.",
+      "If D(r)=0, V is constant in the ball; oddness or the zero interface value makes this constant zero. Thus H and D are positive and finite at every sufficiently small radius.",
+      "Integration by parts in the ball yields D(r)=integral_(sphere) V q with q=A grad V dot eta."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.1: Differentiating the height",
+    "deductions": [
+      "T=A eta-mu eta is tangential. Writing it using A-I bounds T by Cr and its tangential divergence by C; continuity across the equator rules out an interface surface measure.",
+      "The identity mu V_r=q-T dot grad_S V gives 2 mu V V_r=2Vq-T dot grad_S(V^2).",
+      "On the boundaryless sphere, integration by parts changes the latter term into +(div_S T)V^2. Hence H'=(m-1)H/r+2D+E_H, with |E_H|<=CH by the positive lower bound of mu.",
+      "These derivative identities hold a.e.; H is locally absolutely continuous on (0,R]."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.2: Euclidean Rellich identity",
+    "deductions": [
+      "Direct product differentiation of QZ-2(Z dot grad V)A grad V cancels the two Hessian contractions by symmetry of A; the remaining div(A grad V) term vanishes.",
+      "The displayed tensor identity has exactly (div Z)Q + Z_l(partial_l a_ij)V_i V_j -2(partial_i Z_l)V_l a_ij V_j.",
+      "Substituting DZ=I+O(r), div Z=m+O(r), |Z|<=Cr, and bounded grad A yields (m-2)Q+E with |E|<=Cr Q.",
+      "On each sphere Z dot eta=r and Z dot grad V=rq/mu exactly, so rD'-2r integral q^2/mu=(m-2)D+integral E.",
+      "Dividing by r gives D'=(m-2)D/r+2 integral q^2/mu+E_D with |E_D|<=CD. Continuity of A,Z,grad V cancels internal interface flux; the O(r) vector factor and bounded gradient eliminate a puncture contribution at zero."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §4.3: Finite frequency and polynomial lower bound",
+    "deductions": [
+      "Differentiating rD/H cancels all dimensional terms. The remaining positive term is (2r/H)[integral q^2/mu-D^2/H], with error bounded by CN.",
+      "Weighted Cauchy-Schwarz applied to D=integral(sqrt(mu)V)(q/sqrt(mu)) makes the bracket nonnegative.",
+      "N'>=-CN implies exp(Cr)N(r) is nondecreasing. Consequently N(r)<=exp(CR)N(R)=M for all 0<r<=R; M is finite for this fixed solution.",
+      "Using H'/H<=(m-1+2M)/r+C and integrating from the smaller to the larger radius gives log H(R)-log H(r)<=(m-1+2M)log(R/r)+C(R-r). Rearrangement gives the claimed LOWER bound for H(r).",
+      "Local absolute continuity and positivity justify logarithms and a.e. integration; continuity extends the inequalities to all radii."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §5: Contradiction with all boundary jets zero",
+    "deductions": [
+      "Flat Cartesian jets of u imply flat jets of the chosen component, the lifted w, and the pullback v by product and chain rules, including all t derivatives.",
+      "A straight segment from zero to a point in the closed positive coordinate half-box remains in it. One-sided Taylor estimates give |v(z)|<=C_j|z|^j for each integer j.",
+      "Odd reflection preserves this value estimate. The sphere measure factor and bounded mu imply H(r)<=C'_j r^(m-1+2j).",
+      "Choosing any integer j>M contradicts the previously established positive lower bound after division by r^(m-1+2M) and r tending to zero.",
+      "This proves existence of a finite nonzero jet, without an order-one conclusion or a family-uniform order estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §6: Source interface",
+    "deductions": [
+      "The independently derived §§2–5 carry the mathematical dependency. Source matching is recorded separately and does not import the source's metric-construction theorem, rigidity equality case, Dini flattening reduction, or inverse-scattering results.",
+      "Upper coordinate half-space boundary sign is zero because s=0 and A has no tangential-normal entries; theta(r)=Cr supplies the Dini and derivative bounds.",
+      "Historical statements that another role read sources are provenance only; this audit checks the public source directly."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "boundary_finite_order §7: Limitations and examples",
+    "deductions": [
+      "Zero on one component and nonzero on another demonstrates why nontriviality must concern the incident component or germ.",
+      "For k!=0, x1 sin(k x3) solves the stated equation, has zero trace and zero first normal derivative at the origin, but partial_1 partial_3 u=k. For k=0, x1 x3 gives the parallel example.",
+      "No two-domain matching, angle restriction, nonvanishing first derivative everywhere, Euclidean curved-wall continuation, or global inverse uniqueness is claimed by Part 1."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §1: Local equality and one-sided jets",
+    "deductions": [
+      "The difference of scattered fields is outgoing and has zero complex far field outside a ball containing both bounded obstacles. Rellich uniqueness makes it zero there; interior Helmholtz unique continuation extends zero through the connected unbounded common-exterior component E.",
+      "Local smooth Dirichlet elliptic regularity gives each field all Cartesian derivatives continuously up to its own smooth boundary. Derivatives of any smooth extension agree with these limits and hence are intrinsic.",
+      "At any a in the indicated exposed intersection, choose a_l in E tending to a. For each multi-index, equality on the open E yields equality of those derivatives at every a_l, and the two one-sided continuous limits yield equality at a.",
+      "Neither transversality nor connectedness of all of G1 intersection G2 is used in this jet-matching step. No PDE is asserted for arbitrary extensions across either obstacle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §2: Finite nonzero leading term",
+    "deductions": [
+      "Each connected exterior Gj contains infinity; a total field vanishing on an open subset would vanish throughout Gj by interior unique continuation. This contradicts Uj=p+O(1/|x|) with |p|=1.",
+      "The hypotheses of the independently checked Part 1 hold at every smooth boundary point of each Gj, so the common jet at a has a finite first nonzero degree m.",
+      "Zero boundary values imply m>=1. The Helmholtz equation and the lowest nonzero Taylor order imply Delta P_m=0: for m>=2 the degree m-2 coefficient is Delta P_m and the k^2 term contributes no coefficient at that degree. A polynomial zero on the exterior open tangent cone is zero identically. For m=1 harmonicity is automatic.",
+      "For each tangent vector v a smooth boundary curve a+tv+O(t^2) exists. Taylor expansion with all lower-degree terms zero gives 0=t^m P_m(v)+O(t^(m+1)), hence P_m vanishes on each tangent plane.",
+      "A nonzero complex linear polynomial cannot vanish on two distinct real planes, since their linear spans together are R3. Thus transversality forces m>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §3: Polynomial reflection and denominator bound",
+    "deductions": [
+      "Writing a harmonic polynomial as sum x1^j A_j, zero trace gives A0=0, and coefficient comparison in Delta P=0 gives (j+2)(j+1)A_(j+2)=-Delta_(x2,x3) A_j. Induction kills every even coefficient, proving reflection oddness also over C.",
+      "Oddness under each plane reflection makes P_m invariant under their composition. The composition is rotation through twice an angle equal to theta up to sign and supplement; either convention yields the same integer condition modulo 2pi.",
+      "At fixed r>0,z, a polynomial of total degree m in Cartesian variables has only angular Fourier frequencies |n|<=m. Oddness under phi->-phi removes n=0 and pairs opposite frequencies with opposite coefficients.",
+      "Because P_m is nonzero, some nonzero angular coefficient with 1<=|n|<=m is not identically zero. Rotation invariance gives exp(2in theta)=1, so n theta is an integer multiple of pi.",
+      "Writing theta/pi=p/q in lowest terms gives q dividing n and q<=m. Transversality 0<theta<pi yields q>=2."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4, first paragraph: Connected-set angle constancy",
+    "deductions": [
+      "Continuous outward normals make theta/pi continuous on the exposed transverse locus T.",
+      "The image of a connected subset is connected. Two distinct rationals can be separated by an irrational, so a connected subset of Q has at most one element.",
+      "Thus every connected subset of T, including every connected exposed transverse arc, has constant angle."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Fixed-field uniform degree and closedness",
+    "deductions": [
+      "At each boundary point of D1, Part 1 supplies a finite-order nonzero Cartesian derivative of its fixed physical field. The boundary-continuity of that particular derivative makes it nonzero on a relative neighborhood.",
+      "The closed bounded smooth boundary is compact; a finite subcover gives a maximum derivative order M and bounds the first nonzero Taylor degree at every point. This uses only a fixed field, never a family-uniform frequency estimate.",
+      "Increasing M to at least 2 handles vacuity. If D1 has empty boundary, T is empty. At points in T the allowed angles are in the finite set of reduced p*pi/q with 2<=q<=M and 1<=p<q.",
+      "For a convergent sequence in T, the limit lies in the two closed boundaries and in the closed boundary(E). Normals are continuous; limits of values in the finite angle set stay inside (0,pi). Therefore the limit is transverse and belongs to T.",
+      "Consequently T is a closed subset of the compact boundary intersection, and is compact. Transverse exposed points cannot accumulate at a tangent contact."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §4: Relative openness, manifold structure, and finite circles",
+    "deductions": [
+      "Independent smooth boundary normals make the two defining functions a submersion. Thus the regular transverse intersection I_reg is an embedded smooth 1-manifold without boundary locally parametrized by z.",
+      "Choose local defining functions rho_j positive in Gj and a coordinate box (rho1,rho2,z). Its common exterior is exactly the connected positive quadrant rho1>0,rho2>0.",
+      "Exposure a in boundary(E) makes this local quadrant meet E. Any connected subset of the common exterior meeting a component lies in that component, so the whole quadrant lies in E.",
+      "Every nearby (0,0,z) belongs to the boundary of this same quadrant, hence to boundary(E), and remains transverse. Thus T is relatively open in I_reg and inherits the 1-manifold structure without boundary.",
+      "Compactness supplies a finite cover by connected coordinate neighborhoods. Each lies in a single component, giving finitely many components. The standard classification of connected compact smooth 1-manifolds without boundary makes each an embedded circle.",
+      "This excludes loss of exposure at an endpoint into a bounded common-exterior cavity, without assuming the full common exterior is connected."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "transverse_intersection §5: Scope and continued original-target limitation",
+    "deductions": [
+      "The field sin(a x1)sin(b x2), for nonzero real a,b with a^2+b^2=k^2, is an entire Helmholtz solution with two orthogonal nodal planes. It is a local example only and fails the required coefficient-one-plane-plus-outgoing physical form.",
+      "The necessary angle conditions give the claimed contrapositive exclusions for an exposed irrational angle or a connected exposed arc of varying angle.",
+      "The proof supplies no contradiction for rational constant-angle configurations, tangent contacts, disjoint or nested boundaries, or nonexposed points. It does not establish either original alternative.",
+      "Independent helper audit reconstructed the same exposure and compactness steps without finding a counterexample. Acceptance rests on the deductions above and the Part 1 dependency, not helper consensus."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §1: Scoped physical lower bound",
+    "deductions": [
+      "The target concerns the unique coefficient-one plane-wave sound-soft field for a ball, 0<ka<=9/14, and all sphere directions. No arbitrary-frequency absence claim or original inverse-uniqueness result is asserted.",
+      "The 8760 historical Newton starts are labeled diagnostic; historical execution descriptions are not premises of the analytic theorem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §2: Physical solution and exact normalization",
+    "deductions": [
+      "Uniqueness under rotations fixing d makes the physical solution axisymmetric. The exact plane-wave Legendre expansion is exp(ikr mu)=sum (2l+1)i^l j_l(kr)P_l(mu), with incident coefficient one.",
+      "Projecting the smooth physical field onto one Legendre mode gives the radial spherical-Bessel equation. The outgoing scattered radial coefficient is -j_l(x)h_l(kr)/h_l(x) from zero Dirichlet trace at x=ka.",
+      "For real x>0, j_l,y_l are real and cannot vanish simultaneously since W(j_l,y_l)=x^-2. Thus h_l^(1)=j_l+i y_l is nonzero.",
+      "Using W(f,g)=fg'-f'g, W(j_l,h_l)=i/x^2. Therefore k[j_l'-j_l h_l'/h_l]=-ik/(x^2 h_l)=-i/(ka^2 h_l), giving the displayed normal-trace sign and factor.",
+      "Boundary differentiation is modewise on the smooth physical solution; the later uniformly convergent series has exactly these Legendre coefficients and identifies the actual trace by completeness and continuity. Unjustified infinite-series differentiation is not needed.",
+      "Since h_l=e^(ix)g_l/x, substitution gives q_a=-i e^(-ix)S/a and |q_a|=|S|/a. The normalization multiplies no incident field and changes no physical problem."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: Full positive Hankel modulus identity",
+    "deductions": [
+      "The formula |h_l(x)|^2=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)^2(l-n)!)]x^(-2n-2) matches the exact standard identity DLMF 10.49.17–18, after renaming indices. Because x>0 is real, j_l^2+y_l^2 is precisely |h_l^(1)|^2.",
+      "An additional arbitrary-degree check uses f=x h_l, Q=1-l(l+1)/x^2 and B=f conjugate(f): B'''+4QB'+2Q'B=0. The finite Hankel expression makes B an even polynomial in 1/x with constant term 1.",
+      "Coefficient comparison gives c_(n+1)=(2n+1)(l-n)(l+n+1)c_n/[2(n+1)], whose product is the stated coefficient. This confirms all-degree positivity analytically, independently of finite computational checks.",
+      "The top coefficient is ((2l-1)!!)^2, including l=0 under (-1)!!=1. Dropping the other nonnegative terms gives |h_l|>=(2l-1)!!/x^(l+1) and 1/|g_l|<=x^l/(2l-1)!!."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §3: All-mode convergence and tail bound",
+    "deductions": [
+      "The standard |P_l(mu)|<=1 for -1<=mu<=1 bounds every term by b_l=(2l+1)x^l/(2l-1)!!.",
+      "The exact consecutive ratio is b_(l+1)/b_l=x(2l+3)/(2l+1)^2. The rational factor strictly decreases for l>=0 and tends to zero.",
+      "For each fixed finite x, the positive majorant series therefore converges, proving absolute uniform convergence in mu on the entire closed physical interval.",
+      "The tail starts at l=N+1; its largest subsequent ratio is rho=x(2N+5)/(2N+3)^2. If rho<1, the geometric bound is b_(N+1)/(1-rho), with the indices exactly as supplied.",
+      "No floating-point residual or finite-mode agreement substitutes for this analytic infinite-tail estimate."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §4: Two modes and strict lower bound",
+    "deductions": [
+      "The exact low-degree Hankel expressions give g0=-i and g1=-(1+i/x). The displayed S01 and the signs of its real and imaginary parts are correct.",
+      "Expanding |S01|^2 gives 1-6x^2 mu/(1+x^2)+9x^2 mu^2/(1+x^2), equal to 1/(1+x^2)+[9x^2/(1+x^2)](mu-1/3)^2.",
+      "The tail begins with b2=5x^2/3 and its largest ratio is 7x/25, giving T(x)=(5/3)x^2/(1-7x/25) for x<25/7.",
+      "The leading bound (1+x^2)^(-1/2) decreases in x, whereas T increases on this interval. The reverse triangle inequality therefore gives |S|>=14/sqrt(277)-3375/4018 whenever 0<x<=9/14.",
+      "Exact rational computation confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0. Positivity of the compared quantities justifies taking square roots and preserves strictness.",
+      "Consequently |q_a|>1/(1000a) at every boundary point, including the poles and the endpoint ka=9/14."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §5 and supplied exact scalar script: Computation versus diagnostics",
+    "deductions": [
+      "The described grids have 160*31=4960 and 100*38=3800 starts, totaling 8760. Their historical absence of candidates is neither reproduced nor used to infer mathematical root absence.",
+      "The text explicitly lacks interval rounding control and a uniform numerical tail certificate for those searches. This does not invalidate the separately proved analytic tail inequality or limited theorem.",
+      "A fresh run of exact_ball_check.py with the user-prescribed installed Python used fractions.Fraction and printed the exact positive endpoint margin. Source and actual output are retained in ball_audit/.",
+      "The finite coefficient-recurrence checks for l<=100 are supplemental consistency tests. The all-degree identity is justified by the exact public formula and the independent analytic coefficient derivation, not extrapolation from these tests."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  },
+  {
+    "location": "sphere_normal_zero §§6–7: Fixed target, geometry, and provenance limitations",
+    "deductions": [
+      "For fixed k,d, a=x/k selects a valid ball without changing the wave amplitude, wavenumber, or incident direction. The ball is bounded open with analytic boundary and connected exterior.",
+      "A hypothetical zero at -1<mu<1 would generate a latitude circle by axisymmetry. Zero Dirichlet values force zero tangential derivatives, so q=0 would imply zero full boundary gradient on that circle.",
+      "The proof does not construct that hypothetical zero, exclude zeros at all larger x, or produce distinct physical equal-far-field obstacles. Those remain outside the asserted theorem.",
+      "Historical software use, source-reading claims, and effective backend identity are provenance rather than mathematical assumptions. No native Lean or other formal proof run is asserted by this fresh audit.",
+      "Requested helper configuration was gpt-6-astra/ultra; the effective backend remains unverified. Fresh helper findings were reconciled with root's independent formula and inference checks."
+    ],
+    "status": "checked",
+    "critical_errors": [],
+    "gaps": []
+  }
+]
+

2026-09-10T10:26:50.418135Z  WARN codex_core::hook_runtime: after_agent hook failed; continuing turn_id=01a08ad0-365e-7820-a517-d67582045ba7 hook_name=legacy_notify error=文件名或扩展名太长。 (os error 206)
tokens used
123,677
{
  "verification_report": {
    "summary": "Fresh sequential verification of all three supplied scoped proofs found no critical errors or mathematical gaps. Part 1: the real-component selection and exp(kt) harmonic lift are valid; normal coordinates give the exact block diagonal coefficient structure; odd reflection produces a Lipschitz elliptic equation without an interface source. The height and Rellich identities, weighted Cauchy–Schwarz step, almost-monotone frequency, and smaller-radius polynomial LOWER bound are correct. Flat jets contradict that bound. The source interface matches [Kenig–Zhao, Proposition 3.10 and Corollary 3.28](https://arxiv.org/pdf/2102.07281v1), while the required special case is proved directly in the packet. Part 2: equality on E gives equality of every one-sided derivative by a common approaching sequence. Nontriviality on each connected individual exterior and Part 1 supply a finite common harmonic leading polynomial. Polynomial reflection gives rational angles with 2<=q<=m. A finite derivative cover of the fixed compact boundary bounds the order; the resulting finite angle set makes the exposed transverse locus closed. Connected local positive quadrants establish relative openness in the regular intersection manifold. Thus the locus is a compact embedded one-manifold and a finite union of constant-rational-angle circles, without requiring connectivity of the whole common exterior. Part 3: the physical coefficient-one modal expansion, Wronskian sign, and q_a=-i exp(-ix)S/a normalization are correct. The exact positive Hankel modulus identity matches [NIST DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#E17). Uniform absolute convergence and the correctly indexed infinite-tail estimate justify the actual boundary trace. Fresh exact rational arithmetic confirms 196/277-(3375/4018+1/1000)^2=391812880563/1117994437000000>0, proving the strict bound at every boundary point for 0<ka<=9/14, including the endpoint. These conclusions retain the original hypotheses and all stated scope limitations. They establish neither unrestricted obstacle uniqueness nor a distinct exact same-far-field pair; the original problem remains UNRESOLVED. Historical Newton searches are diagnostic and were not used as absence evidence. Effective backend identity remains unverified; no Lean certification is claimed. Detailed checks, source instantiations, and fresh computation source/output are retained with this run.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
