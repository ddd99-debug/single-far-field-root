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