Run_id: 20260909T153004Z_0cf835eb36c9. Statement: # M87: complete one-incidence symmetry theorem and finite rigid-orbit fibre

This is a complete combined supporting theorem for fresh independent checking,
not the original all-obstacle uniqueness theorem. Parts A and B below are
supplied in full, including every hypothesis and limitation. The theorem in
Part A is proved here; it is NOT an added assumption about the obstacle in
Part B. Author-status text inside the byte-preserved source statements records
their provenance, not a claim of current verification.

One additional explicit consequence of Part B's Section 5: if the physical
stabilizer H_F is infinite, it equals the ENTIRE group O(2) of orthogonal
motions preserving d and fixing c_k(F), not merely an abstract SO(2) subgroup.
Indeed full axial symmetry preserves every reflected point on the same
rotation orbit, and direct covariance makes each such reflection stabilize F.
The generic closed-subgroup classification listed in Part B remains true;
the strictly SO(2) alternative is thereby excluded for this physical H_F.
This strengthened wording was suggested by an independent preliminary attack
and follows from the complete supplied proof without an extra hypothesis.



# PART A — complete author statement

# C015: exact Euclidean Killing stabilizer of one plane-wave far field

Author-side complete proof candidate, 2026-09-09. No native verification or Lean run is claimed. This is an auxiliary symmetry theorem, not a solution of the unrestricted inverse-obstacle problem.

Fix k>0 and d in S^2. Let D be a nonempty bounded open subset of R^3 with C^infinity boundary in the usual one-sided-domain sense, and connected exterior G=R^3\closure D. D and its boundary need not be connected. Let

    U(x)=p(x)+s(x),  p(x)=exp(ik x dot d),

be its physical sound-soft field, with coefficient one, and let F be its full complex far field in the normalization s(r eta)=exp(ikr)F(eta)/r+O(r^-2).

For real omega,b in R^3 satisfying omega cross d=0, define

    X(x)=omega cross x+b,
    L_omega=(omega cross eta) dot grad_{S^2},
    beta=b dot d,
    T_X F=L_omega F+ik(b dot eta-beta)F.

Let A x=omega cross x, R_t=exp(tA), a_t=integral_0^t R_s b ds, and phi_t(x)=R_t x+a_t, t in R. This is the complete flow of X.

**Theorem.** The following are equivalent:

1. T_X F=0 on all of S^2.
2. (X dot grad-ik beta)U=0 throughout G.
3. X dot nu=0 everywhere on partial D, with nu directed into G.
4. phi_t(D)=D for every real t.

The key forward field W=(X dot grad-ik beta)U is genuinely outgoing, solves Helmholtz in G, and has far field exactly T_X F. The proof handles the linear growth of the rotational coefficient, zeros of the complex normal derivative, disconnected boundary components, and full flow preservation.

For arbitrary t, whether or not D is invariant, the transformed obstacle has the exact fixed-incidence far field

    F_{phi_tD}(eta)=exp(ik[t beta-a_t dot eta]) F_D(R_{-t}eta).

Its derivative at t=0 is -T_X F. This formula fixes both phase signs and does not assume inverse uniqueness.

**Classification for bounded nonempty D.** If the equivalent conditions hold, then either X=0, or omega!=0 and omega dot b=0. In the latter case

    c=(omega cross b)/|omega|^2,
    X(x)=omega cross (x-c),

so D is invariant under all rotations about the line c+R omega, parallel to d. A nonzero translation and a nonzero screw pitch are impossible. A transverse nonzero b is allowed: it specifies the displacement of the rotation axis. For this centered rotation the equivalent data condition is

    L_omega [exp(ik c dot (eta-d)) F_D(eta)]=0.

The real vector space of all such data-annihilating Killing fields has dimension at most one; when nonzero, it determines the unique continuous rotation axis parallel to d.

**Scope.** Equal far fields transfer these continuous geometric stabilizers between admissible obstacles. They cannot create a nonconstant equal-data family by the corresponding Euclidean flow. The theorem does not prove uniqueness from absence of a continuous stabilizer, and does not settle arbitrary finite/discrete rotational invariance or equality at only isolated parameter values. It says nothing terminal about nonrigid shape families. The original full problem remains unresolved.


# PART B — complete author statement

# A data-defined reference point and finite rigid-orbit ambiguity

Status: root candidate, not independently verified. This is a supporting result;
the complete original fixed-plane uniqueness problem remains unresolved.

Fix k>0 and d in S². D is any NONEMPTY original admissible obstacle: bounded
open in R³, C∞ boundary, connected exterior. Neither D nor its boundary needs
to be connected. Let F=U_D^∞(η;d,k) be its complete complex scattered far field
in the normalization u^s(rη)=e^{ikr}F(η)/r+O(r⁻²).

For a nonzero C¹ complex function F on S², define the real matrix and vector

    A(F)=∫S² |F(η)|² (I−ηηᵀ) dS(η),
    v(F)=Im ∫S² conjugate(F(η)) ∇S²F(η) dS(η),
    c_k(F)=−(1/k) A(F)⁻¹ v(F).

The tangential gradient is an ambient R³-valued vector. No phase branch or
division by F is used, including at its zeros. A is positive definite, so c_k
is well defined, real, and unchanged by multiplying F by a nonzero complex
constant. For R in O(3) with Rd=d and a in R³, put g(x)=Rx+a and

    (T_g F)(η)=exp(ik(a·d−a·η)) F(R⁻¹η).

Then F_{gD}=T_gF_D, A(T_gF)=R A(F) Rᵀ,
v(T_gF)=R v(F)−k A(T_gF)a, and c_k(T_gF)=R c_k(F)+a.
These identities also hold for reflections; no additional incidence is used.

Assume the companion COMPLETE Killing-symmetry theorem, with full proof
supplied separately: for X(x)=ω×x+b, ω×d=0, the identity
L_ωF+ik(b·η−b·d)F=0 is equivalent to invariance of D under the complete flow
of X. This hypothesis is a proved-dependency candidate to be checked jointly,
not an extra geometric assumption on D.

Define H_F={g=(R,a):R∈O(3),Rd=d,T_gF=F} and
H_D={g=(R,a):R∈O(3),Rd=d,gD=D}. Then H_D⊆H_F; each element of H_F fixes
c=c_k(F). Under g↦R, H_F is isomorphic to a closed subgroup of O(2), acting
on d⊥ about the line c+Rd. It is either finite, or SO(2), or O(2), up to
the just specified identification. If H_F is infinite, H_D=H_F.

Consequently the set of DISTINCT obstacles

    {gD : R∈O(3), Rd=d, F_{gD}=F_D}

is always finite. If H_F is infinite it has one member. If H_F is finite,
its size is the finite index [H_F:H_D]. In particular a nonidentity translation,
a nonzero-pitch screw motion, or a rotation with irrational angle divided by
2π cannot yield a distinct obstacle with these same fixed-plane data. Any
orientation-preserving rigid-motion counterpair within this orbit would have
to be related by a finite-order rotation about c+Rd. No such counterpair is
constructed or ruled out here. Reflections are included only in the finite
group alternative unless already forced by full axial symmetry.

LIMIT: this does not bound or classify noncongruent members of the full
inverse-scattering fibre, motions with Rd≠d, or the finite-order alternatives.
It does not prove the original uniqueness theorem. The empty obstacle, if
allowed, has F=0 and is uniquely distinguished from every nonempty sound-soft
obstacle by Rellich and the nonvanishing incident plane; c_k is not defined
for its zero data.
. Proof:
# Complete combined proof of M87

All mathematical dependencies between Parts A and B are present below.
The original fixed k,d, coefficient-one plane wave and connected individual
exterior remain exact. This does not resolve noncongruent equal-data pairs.



# PART A — complete author proof

# Proof: one-incidence Killing stabilizer equivalence

The proof is independent of previous local PASS labels or inverse-uniqueness statements. Only standard direct scattering facts are used, and the delicate boundary and infinity steps are supplied below. The incident field throughout is exactly p(x)=exp(ik x dot d), not a plane wave modulo an arbitrary unspecified coefficient.

## 1. Physical field, regularity, and an exact expansion near infinity

Write G=R^3\closure D and nu for the normal on partial D directed into G. The physical field U=p+s solves (Delta+k^2)U=0 in G, has zero Dirichlet trace, and s is outgoing. Smooth boundary regularity gives U smooth up to the boundary on every compact exterior collar. In particular

    q=partial_nu U

is continuous and smooth on partial D. Exterior Green representation, followed by cancellation of the entire incident-wave contribution, gives

    s(x)=-integral_{partial D} Phi_k(x-y)q(y)dS_y,
    Phi_k(z)=exp(ik|z|)/(4*pi*|z|),   x in G.                (1)

This applies to the full boundary even when D or its boundary is disconnected. Compact smooth boundaries have finite surface measure and q is bounded. The representation is used only where the kernel is separated from the boundary.

Here is a convenient exact form of the differentiable far-field expansion. Let r=|x|, eta=x/r and z=1/r. For r greater than a ball containing D, define

    sigma(z,eta,y)=sqrt(1-2z eta dot y+z^2|y|^2),
    K(z,eta,y)=sigma(z,eta,y)^(-1)
       * exp(ik [sigma(z,eta,y)-1]/z).

Choose the square root that equals one at z=0. The quotient in the exponent has a removable value -eta dot y at z=0. Since y ranges over a compact surface, K is smooth in (z,eta) on a common neighborhood of {0} times S^2, with every required derivative uniformly bounded in y. Formula (1) therefore yields exactly

    s(r eta)=exp(ikr)/r * a(1/r,eta),                       (2)
    a(z,eta)=-(1/(4*pi)) integral_{partial D} K(z,eta,y)q(y)dS_y.

The function a is smooth at z=0, and

    F(eta)=a(0,eta)=-(1/(4*pi)) integral_{partial D}
                               exp(-ik eta dot y)q(y)dS_y. (3)

Thus F is in particular smooth (indeed real analytic) on S^2. Equations (2)-(3) justify radial and angular differentiation, not just a pointwise undifferentiated O(r^-2) statement. A different fixed nonzero scalar far-field normalization multiplies all terms of the proposed data identity by that same scalar and does not affect it.

We use the standard Rellich conclusion in its precise applicable form: an outgoing Helmholtz field outside a ball, with zero full far field, vanishes outside that ball. Analytic unique continuation extends this equality to any connected source-free domain on which both fields are defined. Direct sound-soft uniqueness follows by applying this conclusion to the difference of two solutions: the imaginary part of Green's identity with zero boundary trace gives k times the far-field L^2 norm equal to zero, and Rellich and unique continuation give the zero difference. This is direct-problem uniqueness, not an inverse theorem.

Finally U is not identically zero on G, since U=p+O(1/|x|) and |p|=1 at infinity. Also F is not identically zero: otherwise Rellich and connectedness give s=0 in G, and p could not have zero trace on the nonempty boundary of a nonempty bounded obstacle.

## 2. The Killing operator really produces an outgoing field

Let X(x)=A x+b, with A x=omega cross x, real omega,b, and omega cross d=0. Set beta=b dot d and

    W=(X dot grad-ik beta)U.

The incident term is annihilated exactly:

    X dot grad p=ik[(omega cross x) dot d+b dot d]p
               =ik beta p,

because omega cross d=0. Hence

    W=(X dot grad-ik beta)s.                                (4)

The commutator [Delta,X dot grad] is zero: Delta X_j=0, while

    2 sum_{i,j}(partial_i X_j)partial_i partial_j

vanishes by skew-symmetry of A and symmetry of the second derivatives. Thus (Delta+k^2)W=0 throughout G. This local calculation needs no prior assertion that the flow of X preserves G.

To prove radiation and compute its far field, write b_T=b-(b dot eta)eta. In polar coordinates,

    X dot grad=L_omega+(b dot eta)partial_r+r^(-1)b_T dot grad_{S^2}.

Substitute the exact expansion (2). It gives

    W(r eta)=exp(ikr)/r * A_X(1/r,eta),                      (5)

where

    A_X(z,eta)=L_omega a+ik(b dot eta-beta)a
       +z[b_T dot grad_{S^2}a-(b dot eta)a]
       -z^2(b dot eta)partial_z a.                         (6)

Every term in (6) is smooth up to z=0. Therefore

    A_X(0,eta)=L_omega F+ik(b dot eta-beta)F=T_X F,           (7)

and, uniformly on S^2,

    (partial_r-ik)W
       =exp(ikr)[-r^(-2)A_X(1/r,eta)
                 -r^(-3)partial_z A_X(1/r,eta)]
       =O(r^-2).                                          (8)

This is the genuine Sommerfeld condition. The apparently growing coefficient omega cross x differentiates only angular variables; it does not create an incoming wave or an order-one radial term. Equations (5)-(8) give the exact far-field expression claimed in the question.

It follows immediately from Rellich and connectedness of G that

    T_X F=0 on S^2  implies W=0 throughout G.              (9)

Conversely W=0 plainly implies T_X F=0 by (7).

## 3. The normal derivative is nonzero on a dense boundary subset

We do not assume q is everywhere nonzero, and we do not assume that the smooth boundary is analytic.

Suppose q vanished identically on a nonempty relatively open patch P of partial D. Choose a small ball B_0 meeting the boundary only in that patch, so that the usual smooth boundary coordinates split it into its D side and its G side. Define V on B_0 to equal U on the G side and zero on the D side. Both the Dirichlet and normal-derivative traces vanish on the separating patch.

For a test function compactly supported in B_0, Green's identity on the G side shows that (Delta+k^2)V=0 in distributions: the interface boundary terms are zero precisely because both traces vanish. V is locally bounded, so the distribution is well defined. Elliptic regularity for the constant-coefficient equation makes V smooth and real analytic on B_0. Since V vanishes in the nonempty open D side, analytic unique continuation gives V=0 on B_0. Then U vanishes on a nonempty open part of the connected exterior G and therefore throughout G. This contradicts its behavior at infinity.

Hence q has no relatively open zero patch. Since q is continuous,

    N={x in partial D:q(x)!=0}

is an open dense subset of the whole boundary, including every boundary component. No assertion about the measure or structure of the remaining zero set is required.

On partial D, the zero Dirichlet trace implies all tangential derivatives of U are zero, so

    grad U=q nu,
    W=(X dot nu)q.                                         (10)

The term -ik beta U vanishes on the boundary. If W=0 in G, its smooth exterior trace in (10) gives X dot nu=0 on N. Continuity of X dot nu and density of N imply

    X dot nu=0 everywhere on partial D.                    (11)

Thus the nodal normal-derivative attack does not invalidate the argument. An open component of invisible boundary would invalidate it if the exterior were disconnected; a concrete countertest is recorded later.

## 4. Tangency implies preservation by the complete flow

The ambient affine vector field is globally Lipschitz and its complete flow is

    phi_t(x)=R_t x+a_t,
    R_t=exp(tA),
    a_t=integral_0^t R_s b ds,             t in R.           (12)

It satisfies a_t'=R_t b=A a_t+b, the group law a_{t+s}=a_t+R_t a_s, and phi_{-t}=phi_t^{-1}. The matrices R_t are orientation-preserving isometries. From omega cross d=0,

    R_t d=d,   a_t dot d=t beta.                            (13)

Assume (11). The restriction of X to the compact smooth manifold partial D is a smooth tangent vector field. It has complete integral curves there: a finite-time escape is impossible on the compact manifold, and the usual local existence theorem extends each curve. Uniqueness of the ambient ODE identifies those integral curves with (12). Hence

    phi_t(partial D)=partial D for all t in R.              (14)

The equality, rather than only inclusion, uses the inverse flow. This proof applies to the entire boundary without requiring it to be connected.

Now let x be in D. Its orbit can never meet partial D, because phi_t(x) in partial D would imply x=phi_{-t}(phi_t(x)) in partial D by (14). A continuous path beginning in the open set D cannot leave it without meeting its boundary. Therefore phi_t(x) stays in D for all t, and using the inverse again gives

    phi_t(D)=D for all real t.                              (15)

Thus tangency suffices for full flow invariance; it is not merely an infinitesimal or local-in-time assertion.

## 5. Reverse implication and exact transformation phases

It is useful to establish covariance for every transformed obstacle D_t=phi_t(D), even before assuming (15). Affine isometries preserve smoothness, boundedness and connected exterior. Define on G_{D_t}

    V_t(x)=exp(ik t beta) U_D(phi_{-t}(x)).                 (16)

By (12)-(13),

    p(phi_{-t}(x))=exp(ik[x dot d-t beta]),

so the incident part of (16) is exactly p(x), with coefficient one. Helmholtz and the zero Dirichlet condition are preserved by the isometry. The transformed scattered field is outgoing: one can either transform the compact boundary-layer representation (1), or substitute the isometry into (2). The resulting compact-source kernel has the same differentiable outgoing form. Direct-problem uniqueness gives

    U_{D_t}(x)=exp(ik t beta)U_D(phi_{-t}(x)).               (17)

For x=r eta,

    phi_{-t}(x)=R_{-t}(x-a_t),
    |phi_{-t}(x)|=r-eta dot a_t+O(r^-1),
    phi_{-t}(x)/|phi_{-t}(x)|=R_{-t}eta+O(r^-1).

Using (2) in (17) yields the exact far-field law

    F_{D_t}(eta)=exp(ik[t beta-a_t dot eta])F_D(R_{-t}eta).  (18)

In particular,

    d/dt|_{t=0} F_{D_t}=-L_omega F+ik(beta-b dot eta)F
                       =-T_X F.                           (19)

These signs are sometimes reversed by confusing active obstacle motion with pullback of the field; (16)-(19) keep those operations separate.

If D_t=D for all t, equation (17) is the finite equivariance

    U_D(phi_t(x))=exp(ik t beta)U_D(x), x in G.             (20)

Differentiating (20) at zero gives W=0 in G, hence T_X F=0. Alternatively, differentiating the unchanged far field in (18) gives the same conclusion. This completes all equivalences stated in STATEMENT.md.

For completeness, the infinitesimal data equation also integrates exactly on S^2. If T_X F=0, differentiate the right side of (18). At rho=R_{-t}eta, the equation gives

    d/dt F(R_{-t}eta)=-L_omega F(rho)
                     =ik(b dot rho-beta)F(rho).

The exponential prefactor has logarithmic derivative ik(beta-a_t' dot eta), and a_t'=R_t b implies a_t' dot eta=b dot rho. The derivatives cancel. Hence the right side of (18) equals F for every t. No argument from a zero derivative at one point to constancy of an arbitrary function is being used: the same first-order equation holds on the whole sphere and the group action is explicit.

## 6. Translation, screw pitch, and the correct rotation center

If omega=0, the flow is phi_t(x)=x+t b. A nonempty bounded D cannot be invariant for all t when b!=0, since the orbit of any point is unbounded. Thus the data equation has no nonzero translation solution. As an independent data-side check, F is nonzero on some open subset, whereas (b dot eta-b dot d) cannot vanish on an open subset of S^2 unless b=0.

Now let omega!=0, e=omega/|omega|, and decompose b=b_parallel+b_perp, where b_parallel=(b dot e)e. Put

    c=(omega cross b)/|omega|^2.

Then omega cross c=-b_perp, and therefore

    X(x)=omega cross (x-c)+b_parallel,
    phi_t(x)=c+R_t(x-c)+t b_parallel.                       (21)

Taking the component along e in (21) gives

    (phi_t(x)-c) dot e=(x-c) dot e+t(b dot e).

If b dot e!=0, every orbit is unbounded. Hence the equivalent symmetry conditions for bounded nonempty D force b_parallel=0, or omega dot b=0. The flow is then a pure rotation about the line c+R omega, and (because omega cross d=0) that line is parallel to d. Adding any vector parallel to omega to c does not change the line or X.

A nonzero b_perp is not a prohibited translation: it is exactly the center correction for a displaced rotation axis. For an arbitrary chosen center c with X(x)=omega cross(x-c), one has b=-omega cross c and beta=0. Define the centered-data phase

    F_c(eta)=exp(ik c dot (eta-d))F_D(eta).

Since c dot (omega cross eta)=-(omega cross c) dot eta=b dot eta,

    L_omega F_c=exp(ik c dot(eta-d))T_X F.                  (22)

Thus the condition means that the correctly centered far field is invariant under the full rotations about the direction omega. In general it does not mean that uncorrected F_D is axisymmetric about an axis through the coordinate origin.

Let S_F be the real vector space of pairs (omega,b) with omega cross d=0 and T_X F=0. It has dimension at most one. Indeed every nonzero member has omega=lambda d with lambda!=0. Given two members X_0,X with parameters lambda_0,lambda, the linear combination lambda_0 X-lambda X_0 has zero rotational part and still annihilates F. It must be the zero translation. Hence X=(lambda/lambda_0)X_0. If S_F is nonzero, its axis in (21) is therefore unique among axes parallel to d.

## 7. Concrete counterattacks and assumption boundaries

### 7.1 Vanishing normal derivatives and disconnected boundary

The proof needs only the open dense set where q!=0, not pointwise nonvanishing. A zero point, curve, or more complicated closed subset of q cannot support a nonzero continuous function X dot nu while that function vanishes on the dense complement. Whole boundary components with q identically zero would be open zero patches and are excluded by Section 3 because G is connected. Multiple separated obstacles remain allowed.

Connected exterior is essential. To see this sharply if that hypothesis is dropped, take d=e_3, an outer ball B_{3/k}(0), and a small off-axis inner ball Q=B_{1/(4k)}((1/k,0,0)) compactly inside it. Set

    D=B_{3/k}(0)\closure Q.

It is bounded, nonempty and has two smooth boundary components, but its complement has an unbounded component and the cavity Q. On the unbounded component use the ordinary outer-ball total field; in Q take total field zero. This solves the Dirichlet equations on both exterior components and is outgoing at infinity. Its far field is that of the centered outer ball, which is axisymmetric about d by the direct rotational covariance. Thus T_X F=L_{e_3}F=0 for X=e_3 cross x. But X's rotations move the off-axis cavity, so D is not invariant. On the cavity boundary q=0 identically. This violates only the connected-exterior hypothesis relevant to the failed forward inference and is not a counterexample to the theorem or original admissible class.

### 7.2 A translated ball checks the center and phase signs

Take d=omega=e_3, an arbitrary centered sound-soft ball with nonzero far field F_0(eta) depending only on eta_3, and translate it by c=(a,0,0), a!=0. Direct covariance gives

    F_D(eta)=exp(-ik a eta_1)F_0(eta_3).

Its actual axial generator is X=e_3 cross(x-c), so b=(0,-a,0). Direct differentiation gives

    L_{e_3}F_D=ik a eta_2 F_D,
    ik(b dot eta-beta)F_D=-ik a eta_2 F_D.

The terms cancel exactly. Omitting b, or reversing the translation phase sign, produces a nonzero residual on an open set. This is a precise test that the lateral b correction is necessary.

### 7.3 Incident direction and data type cannot be changed

If omega cross d!=0, the incident contribution to X dot grad p is a nonconstant linear function of x times p; subtracting ik b dot d does not remove it. W need not be outgoing, and this proof and theorem do not cover that case. General all-incidence covariance theorems cannot be silently substituted for this single-incidence statement.

The full complex F is essential. Pure translation changes F by exp(ik ell dot(d-eta)), so its modulus is unchanged although a bounded nonempty obstacle is not translation invariant. Thus replacing the data equation by a phaseless invariance condition would give false geometric conclusions.

### 7.4 Full flow, discrete symmetry, and the remaining original problem

If F_{phi_tD}=F_D throughout an interval containing t=0, equation (19) yields T_X F=0 and the theorem forces phi_tD=D for every t. Hence this Euclidean flow cannot give a nonconstant continuous equal-data family. Equality at isolated t values does not yield that derivative condition. A finite-order rotational invariance alone is not treated by this theorem. If powers of an individual rotation are dense in a continuous rotation subgroup, continuity may of course supply the full subgroup invariance; that is a different hypothesis from arbitrary isolated finite symmetry.

If two admissible obstacles have the same F, each possesses exactly the same Killing stabilizers described here. This can transfer a known continuous axial symmetry to every equal-data competitor. It does not identify the obstacles themselves. A trivial S_F does not rule out several nonsymmetric obstacles in the same data fiber, nor a nonrigid shape family. No inference to unrestricted uniqueness, to nonexistence of all possible counterexamples, or to completion of the original Goal is made.

## 8. Final dependency and verification status

The standard ingredients are direct sound-soft well-posedness, Green representation, elliptic regularity and analytic unique continuation, Rellich's lemma, and ordinary smooth ODE existence/uniqueness. The proof gives the exact differentiated infinity representation, the C^infinity-boundary zero-extension argument, and the complete affine flow, so neither analytic-boundary assumptions nor unexplained growth/flow claims are hidden.

This is a complete author-side scoped proof with explicit counterattacks. No native verifier or Lean formalization has been invoked. Literature comparison and retrieval limits are recorded in SOURCES.md; no novelty or original-problem solution is claimed.


# PART B — complete author proof

# Complete proof of the data-center candidate, conditional only on the
# separately supplied complete continuous Killing-symmetry theorem

## 1. Nonzero data and positive definite matrix

For a nonempty admissible D, F cannot vanish identically: the outgoing
Rellich lemma and connected exterior imply u_D^s=0 throughout its exterior;
its continuous trace would give exp(ikx·d)=0 on ∂D, impossible. Exterior
elliptic regularity and a compact enclosing-sphere representation give a
smooth (indeed analytic) far field, so the integrals are finite.

For any real z≠0,

    zᵀ A(F)z=∫ |F(η)|² (|z|²−(z·η)²) dS.

The integrand is nonnegative. Since a continuous nonzero F is nonzero on a
nonempty open subset of S², that subset contains points other than ±z/|z|,
and a smaller positive-measure open set where both factors are strictly
positive. Thus the integral is positive. This proves invertibility without
any lower bound on |F| at all directions. A is a real symmetric matrix and
v is real by definition. Multiplying F by a nonzero complex constant scales
A and v by the same positive modulus squared, and hence leaves c_k fixed.

## 2. Exact physical covariance at the same coefficient-one incidence

Let y=R⁻¹(x−a) and define

    U_g(x)=exp(ik a·d) U_D(y).

Since R is orthogonal and Rd=d, the incident part is exactly
exp(ik a·d) exp(ik R⁻¹(x−a)·d)=exp(ikx·d). The scattered part solves the
same Helmholtz equation in the transformed connected exterior, is outgoing,
and has zero total trace on g∂D. Existence and uniqueness of the physical
exterior Dirichlet problem therefore identify U_g with U_{gD}. Reflections
cause no change to the Laplacian or outgoing condition.

Uniformly for η∈S² and x=rη,

    |x−a|=r−a·η+O(r⁻¹),
    R⁻¹(x−a)/|x−a|=R⁻¹η+O(r⁻¹).

The ordinary uniform far-field expansion gives

    u_{gD}^s(rη)=e^{ikr}/r
       exp(ik(a·d−a·η))F(R⁻¹η)+O(r⁻²).

Thus the stated formula for T_g is exact for the far-field coefficient.
The maps T_g form an action: for g=(R,a), h=(S,b), their composition has
(RS,Rb+a), and b·d=(Rb)·d; substitution gives T_gT_h=T_{gh}.

## 3. Transformation of the integrals

Write P_η=I−ηηᵀ, ξ=R⁻¹η, and Q(η)=exp(ik(a·d−a·η)). Since surface measure
is orthogonally invariant and P_η=R P_ξ Rᵀ,

    A(T_gF)=∫|F(ξ)|²P_η dS=R A(F) Rᵀ.

The sphere-gradient chain rule, valid for every orthogonal R, yields

    ∇S(T_gF)(η)=Q(η)[R(∇SF)(ξ)−ik F(ξ)P_η a].

Multiplying by conjugate(T_gF), taking imaginary parts and integrating gives

    v(T_gF)=R v(F)−k ∫ |F(ξ)|²P_η a dS
            =R v(F)−k A(T_gF)a.

Consequently

    −k⁻¹ A(T_gF)⁻¹v(T_gF)
       =−k⁻¹ R A(F)⁻¹v(F)+a=R c_k(F)+a.

Every g with T_gF=F fixes c_k(F). In particular for such g its translation
is necessarily a=c−Rc. This point is a data-defined reference; nothing here
identifies it with the geometric centroid or places it inside the obstacle.

## 4. Closed stabilizer and elementary subgroup classification

Continuity of g↦T_gF in C(S²), and the exact action law, make H_F a closed
subgroup of the rigid motions preserving d. Every element fixes c. Such
motions are precisely x↦c+R(x−c) with Rd=d, so H_F identifies with a closed
subgroup K of the compact orthogonal group of the plane d⊥, namely O(2).
The embedding and its inverse are continuous, so K really is closed.

For completeness the only fact about compact groups needed here is elementary.
K_+=K∩SO(2) is a closed subgroup of circle rotations. If it has nonzero angles
arbitrarily close to zero, their integer multiples approximate every angle:
given target θ and angle ε_n→0, choose the nearest integer multiple of ε_n,
whose distance to θ modulo 2π is at most |ε_n|/2. Closedness then gives all
circle rotations. If zero is isolated in its angle set, compactness implies
K_+ is finite (an infinite subset of a compact circle would have an accumulation
point, and pairwise quotients would accumulate at zero). A finite subgroup
is cyclic: choose its smallest positive angle; Euclidean division of other
angles leaves no positive smaller remainder, and division of 2π shows the
angle is 2π/N. Finally, K has at most two cosets of K_+ distinguished by
determinant. Thus an infinite K contains all SO(2); it equals SO(2) if it has
no reflection, and equals O(2) if it has one. A finite K is cyclic or dihedral,
though this name is not needed for the finite-index conclusion.

## 5. Infinite stabilizer forces actual full axial symmetry

If H_F is infinite, it contains every rotation about c+Rd. Differentiating
T_{g_t}F=F at t=0 gives the zero Killing generator of the companion theorem
with ω=d (or a nonzero scalar multiple) and b=−ω×c. Here b·d=0 and ω×d=0.
The sign of the derivative is the negative of L_ωF+ik(b·η−b·d)F; its vanishing
is independent of that overall sign. The complete companion theorem gives
g_tD=D for every real t. Its proof must check genuine outgoingness, connected
exterior propagation, density of nonzero boundary normal derivative, and
complete flow invariance; this note does not replace it by an assumption
that D was symmetric to start with.

A set invariant under every rotation about a line is also invariant under
every reflection in a plane containing that line. Indeed, in coordinates
relative to c, each point is specified by axial height z and transverse
radius r; all transverse angular positions at the same r,z belong to its
rotation orbit, including its image under each such reflection. This covers
r=0 as well. Thus every rigid motion preserving d and fixing c preserves D
once all these rotations do. In particular H_F⊆H_D. The opposite inclusion
always follows from the covariance and uniqueness of the physical field,
so H_F=H_D in the infinite case.

## 6. Count of actual obstacles, and excluded rigid motions

Equal-data images gD are exactly the images of elements g∈H_F. Two elements
g₁,g₂ give the same obstacle if and only if g₂⁻¹g₁∈H_D, so distinct images
are in bijection with the cosets of H_D in H_F. This is a set bijection and
does not require H_D to be normal. In the infinite case the index is one;
in the finite case it is a finite integer. Every nonidentity orientation-
preserving element of finite K is a finite-order rotation around c+Rd.

A nonzero translation fixes no point, so cannot lie in H_F. A genuine screw
motion with nonzero axial displacement likewise fixes no point. An irrational
angle rotation generates a dense subgroup of circle rotations, so its
presence in the closed H_F makes H_F infinite and forces gD=D. This excludes
distinct images of all three stated forms. It does not exclude a finite-order
rotation or reflection when H_F is finite, and says nothing about a distinct
obstacle outside this same-incidence rigid orbit.

## 7. Exact algebraic attacks on signs and hidden phase assumptions

The formulas apply to arbitrary nonzero C¹ sphere functions, so synthetic
tests can check the data algebra without pretending to construct an obstacle.
For F_a(η)=exp(ik(a·d−a·η)), A=(8π/3)I and v=−k(8π/3)a, giving c_k(F_a)=a.
This verifies the minus sign and the full three-dimensional translation,
including a parallel to d. Reversing the phase sign reverses c_k; a constant
global phase disappears. This is an auxiliary data test, not physical obstacle
far-field realizability.

For F(η)=1+i t η₁ with real t, elementary sphere moments give

    A=(8π/3)diag(1+t²/5,1+2t²/5,1+2t²/5),
    v=(8πt/3)e₁,
    c_k=−t/[k(1+t²/5)] e₁.

The integrals follow from ∫η_i²=4π/3, ∫η_i⁴=4π/5,
∫η_i²η_j²=4π/15 for i≠j and parity. These moments follow directly from
rotational invariance and spherical coordinates. They show that the reference
point need not vanish for data with even modulus; modulus symmetry alone
cannot substitute for complete complex-data symmetry. For F=η₁, whose
zero set is a full great circle, A remains strictly positive and v=0. Thus
zeros of F and absence of a global phase branch are harmless for this proof.

No floating-point computation or spectral truncation is used. All remaining
physical burden lies in the exact covariance, standard exterior uniqueness,
and the explicitly supplied complete Killing-symmetry dependency.


# Complete accompanying file: SOURCES.md

```text
# Primary-source comparison and dependency ledger

Retrieval date: 2026-09-09. This is a bounded comparison, not a complete priority search. No novelty claim is made. Mathematical claims of this package are proved in PROOF.md; neither a previous PASS label nor an all-incidence inverse theorem is a dependency.

## S1. Generalized Karp invariance theorem: exact quantifiers

T. Ha-Duong, *An invariance theorem in acoustic scattering theory*, Inverse Problems **12** (1996), 627-632, DOI [10.1088/0266-5611/12/5/007](https://doi.org/10.1088/0266-5611/12/5/007). The [author-uploaded complete journal paper](https://www.researchgate.net/publication/231111093_An_invariance_theorem_in_acoustic_scattering_theory) was read, including Sections 2-3, Lemma 2.1, Corollary 2.1, Theorem 3.1, and Lemmas 3.1-3.2 and their proofs. The scanned journal pages establish 1996; the hosting page's 1999 metadata is inconsistent. Publisher retrieval failed, so access was through the identified author upload.

Equation (12), used by Theorem 3.1, quantifies over every observation direction, every incidence direction, and each orthogonal transformation in the subgroup. It is simultaneous covariance of the two-direction far-field function. The setting permits disconnected obstacles but requires connected exterior. Corollary 2.1 is the direct covariance implication. Lemma 3.1 uses vanishing total-field Cauchy data on a boundary patch and the behavior at infinity. The global converse employs an all-incidence density argument in Lemma 3.2.

Application here: related primary precedent and an assumption check only. It does not provide the fixed-single-incidence Killing equivalence. Our boundary argument uses distributional zero extension across a smooth surface; it does not assume an analytic boundary or import the global converse.

## S2. Translation phase convention

Bo Zhang and Haiwen Zhang, *Recovering scattering obstacles by multi-frequency phaseless far-field data*, Journal of Computational Physics **345** (2017), 58-73, DOI [10.1016/j.jcp.2017.05.022](https://doi.org/10.1016/j.jcp.2017.05.022), [author manuscript](https://arxiv.org/html/1610.05879), [PDF](https://arxiv.org/pdf/1610.05879).

Equation (1.9), Theorem 2.1 and the accompanying proof were inspected. Their translation factor is exp(ik ell dot(d-eta)), consistent with this package. The paper's obstacle setting is two-dimensional. Its proof refers onward for the translation identity; it is not imported as a three-dimensional theorem. Our three-dimensional affine-isometry law is derived directly in PROOF.md Section 5. The source also provides a primary comparison for the loss of translation information in modulus-only data.

## D. Standard dependencies and where the delicate steps are supplied

| Ingredient | Precisely required here | Treatment |
| --- | --- | --- |
| Direct sound-soft scattering | Smooth exterior solution for smooth incident data, outgoing scattered field, and uniqueness for connected exterior | Standard direct-problem framework; uniqueness argument stated in PROOF.md Section 1 |
| Exterior Green representation | The full-boundary simple-layer representation with physical total normal derivative | Formula (1), with incident contribution canceled; no interior nonresonance assumption |
| Rellich's lemma | Zero full far field of an outgoing Helmholtz field outside a ball implies that field vanishes there | Exact standard statement used in Sections 1-2 |
| Interior unique continuation | A Helmholtz solution zero on an open subset of a connected source-free domain is zero everywhere | Constant-coefficient analytic elliptic regularity |
| Smooth boundary regularity | Local smoothness of the zero-Dirichlet physical field up to each boundary patch | Used to define continuous q and boundary derivatives |
| Boundary Cauchy uniqueness | Both traces zero on an open C-infinity patch imply local vanishing | Proved by zero extension and distributional Helmholtz regularity in Section 3 |
| Differentiation at infinity | Rotation and translation derivatives preserve radiation with the stated far field | Exact smooth a(1/r,eta) expansion and equations (5)-(8), not differentiation of an unsupported remainder |
| Smooth ODE existence and uniqueness | Complete boundary tangent curves agree with the ambient affine flow | Compactness, explicit flow and inverse-flow argument in Section 4 |

No boundary integral equation invertibility at an interior eigenfrequency is used. No assumption of connected obstacle, connected boundary, analytic boundary, nonvanishing q at every boundary point, or inverse-scattering uniqueness is used.

## Retrieval limits

Search results also exposed bibliographic leads on Ramm's symmetry papers and related Karp extensions. They were not used as mathematical evidence because their primary theorem/proof scope was not established in this bounded task. The absence of a located identical single-incidence statement is not evidence of novelty. No broad original-problem literature verdict is made.

```


# Complete accompanying file: RESEARCH_NOTES.md

```text
# Actual derivation and counterattack record

Date: 2026-09-09. Scope: independently test the supplied one-incidence Euclidean Killing equivalence. No new native verifier, Lean, environment change, Git operation, extra agent, or public write was performed. This directory is the entire write scope.

## Initial candidate and the first two genuine hazards

The proposed field was W=(X dot grad-ik b dot d)U. The condition omega cross d=0 cancels the incident plane exactly. The algebraic Helmholtz commutator vanishes for a real affine Killing field. These observations alone were insufficient: the rotation coefficient grows like |x|, and an undifferentiated far-field O(r^-2) remainder does not justify applying that derivative.

The resolution was an exact large-radius representation from the physical boundary layer. Compactness of the integration surface makes the normalized kernel smooth in z=1/r through z=0. Polar differentiation then gives the full coefficient A_X, including the z and z^2 terms, and a uniform O(r^-2) Sommerfeld residual. This both proves genuine outgoing behavior and fixes the far-field formula without a formal remainder argument.

The second hazard was to replace q=partial_nu U by an assumed nowhere-zero function. That assumption is not needed or asserted. If q vanished on an open patch, zero extension of the total field across that patch would solve Helmholtz distributionally, so analytic interior continuation would force the physical field to vanish globally. Thus q!=0 is dense, and continuity forces X dot nu to vanish everywhere. This works for a C-infinity boundary and for each disconnected boundary component because the exterior is connected.

## Exact phase and flow checks

I derived the complete affine flow before asserting any invariance. The identities a_t'=R_t b=Aa_t+b and a_t dot d=t b dot d are necessary to normalize the transformed total field back to the same coefficient-one plane wave. The active-obstacle covariance has angular pullback R_{-t}; its derivative is minus the proposed data operator. Direct calculation of a laterally translated ball confirmed both this sign and the transverse b correction.

Tangency alone was checked globally: the vector field restricted to the compact boundary is complete; ambient ODE uniqueness identifies those curves with the affine flow. The inverse flow gives boundary equality. A point of D cannot leave D without crossing that preserved boundary, so the entire open obstacle is invariant for all real times. No assumption of a connected boundary or a small-time-only flow is involved.

## Counterattacks actually resolved

| Attack | Outcome and certificate |
| --- | --- |
| Rotational growth destroys radiation | Fails: exact polar operator and smooth coefficient A_X give the Sommerfeld estimate |
| Nodes of q conceal a moving boundary | Fails inside the stated class: q!=0 is open dense and X dot nu is continuous |
| Disconnected obstacle or boundary invalidates continuation | Fails when exterior remains connected; continuation is on that exterior, not through the obstacle |
| Dropping connected exterior is harmless | False: the explicit off-axis cavity inside a centered ball retains centered-ball far field but moves under axial rotation; its cavity normal derivative vanishes identically |
| Tangency permits a later crossing of boundary | Fails: complete compact-boundary flow and the inverse flow rule out any crossing |
| Any nonzero b is an excluded translation | False: b perpendicular to omega is the rotation-center correction, demonstrated by the translated-ball example |
| A nonzero axial screw pitch can preserve bounded D | Fails: the exact axial orbit coordinate grows linearly for all time |
| Different incident-direction rotations use the same W | False: unless omega cross d=0 an unremoved linear-times-plane incident contribution remains |
| Modulus data suffice | False: ordinary translations leave modulus unchanged while moving a nonempty bounded obstacle |
| One isolated finite symmetry gives the infinitesimal condition | Unsupported and not used; full continuous flow invariance is the proved equivalence |
| No continuous stabilizer implies inverse uniqueness | Unsupported and explicitly rejected; noncongruent or nonrigid ambiguity remains outside this theorem |

The off-axis cavity and translated-ball tests are exact objects, not numerical experiments. The cavity is deliberately outside the admissible class and identifies an indispensable hypothesis. No counterexample satisfying every theorem hypothesis was found.

## Literature use and non-overlap

Primary theorem/definition/proof reading was used to check quantifiers and translation conventions, as recorded in SOURCES.md. The related all-incidence group theorem was not promoted into a single-incidence theorem. Source searching stopped once these comparisons were established; no broad claim of priority or a resolution of the original inverse problem was attempted.

The root is independently developing a data-defined center and finite Euclidean-orbit classification. This package does not define that center, prove that classification, or depend on it. Its one-dimensional infinitesimal stabilizer conclusion follows only from the present equivalence and the impossibility of a nonzero translational infinitesimal stabilizer.

## Completion and limitations

STATEMENT.md and PROOF.md were read back in full after writing. The tested candidate survives with the originally proposed sign and all of its stated hypotheses. It is a complete author-side proof of this auxiliary theorem, pending independent verification by the root. No native acceptance, machine checking, novelty, exact distinct obstacle pair, or original Goal completion is claimed.

```


# Complete accompanying file: RESUME.md

```text
# Resume / bounded handoff

Status: complete author-side proof candidate for the C015 Killing-symmetry auxiliary task. No native verifier or Lean run. Original inverse-obstacle Goal remains unresolved.

## Files

- STATEMENT.md: exact hypotheses, four-way equivalence, finite covariance, bounded-flow classification, scope.
- PROOF.md: full proof, exact outgoing coefficient, C-infinity boundary zero extension, complete flow, phase and center checks, exact counterattacks.
- SOURCES.md: primary-source theorem quantifiers, translation convention, explicit standard-dependency ledger and retrieval limits.
- RESEARCH_NOTES.md: actual derivation hazards, attempted counterattacks, non-overlap with root's further data-center work.
- FROZEN.sha256: hashes of these five substantive files, generated after the final author-side readback.

## Main result to verify

For a nonempty bounded sound-soft C-infinity open obstacle D with connected exterior, one fixed k>0 and d in S^2, and exactly p=exp(ik x dot d), let F be the full complex far field. For real X(x)=omega cross x+b with omega cross d=0, put beta=b dot d. Then

    L_omega F+ik(b dot eta-beta)F=0 on S^2

if and only if the complete flow of X preserves D. Equivalently W=(X dot grad-ik beta)U vanishes in the exterior, or X dot nu vanishes everywhere on the boundary.

The derivative field is genuinely outgoing. The proof does not divide by q at its nodes and does not require analytic boundary, connected D, connected boundary, or an interior spectral nonresonance assumption.

For phi_t x=R_t x+a_t, exact active-obstacle covariance is

    F_{phi_tD}(eta)=exp(ik[t beta-a_t dot eta])F_D(R_{-t}eta),

with derivative at zero equal to minus the proposed operator.

Boundedness excludes nonzero translations and nonzero screw pitch. Nontrivial possibilities are pure rotations about one line parallel to d; a transverse b records an off-origin axis. The real infinitesimal stabilizer has dimension at most one.

## Critical review targets

1. PROOF.md (1)-(8): physical full-boundary representation and exact smooth expansion justify the rotational derivative despite its growing coordinate coefficient.
2. Section 3: zero extension supplies boundary Cauchy uniqueness for C-infinity, and only density of q!=0 is used.
3. Section 4: compact boundary plus inverse flow upgrades tangency to full preservation of the open D, including disconnected boundaries.
4. Equations (16)-(22): same coefficient-one incidence, active transformation sign, screw decomposition and center phase.
5. Section 7: disconnected-exterior cavity is an assumption countertest, not an admissible counterexample; no inference from trivial stabilizer to uniqueness.

## Literature boundary

The related generalized Karp theorem read in primary form quantifies over all observation and all incidence directions. It is not the present single-incidence converse. The translation source is two-dimensional and used only for convention comparison; all three-dimensional covariance calculations here are supplied in the proof. See SOURCES.md for exact links and reading scope.

## Unproved / out of scope

No claim is made that any two different admissible obstacles with the same far field are related by a Euclidean flow. No unrestricted uniqueness conclusion, nonrigid-family exclusion, arbitrary finite-symmetry converse, or terminal original-problem result follows. The root's separate data-defined-center and finite-orbit analysis has not been included or assumed.

Only this private runtime directory was written. The C014 halfspace and concrete-ball packages remain frozen and unchanged.

```


# Fresh complete verification boundary

Verify the ENTIRE combined theorem and every proof step afresh, including the full Killing equivalence and the full finite rigid-orbit classification. No prior PASS, helper confidence, or contract label is a mathematical premise. Audit the full-boundary Green representation sign, differentiable exact a(1/r,eta) kernel, smooth uniform derivatives, genuine outgoingness of unbounded-coordinate rotation operator, zero far-field Rellich/UCP on connected exterior, C-infinity boundary zero-extension with both traces zero, q nonzero on a dense boundary subset rather than everywhere, complete boundary flow and invariance of the whole possibly disconnected open obstacle. Verify the affine flow covariance, coefficient-one fixed d, exact phase and active-motion derivative signs, screw/translation exclusion and one-dimensional Lie algebra. Then audit positive definiteness of A for all nonzero C1 complex sphere data including zeros, real vector v, scalar-invariance of c, all O3 transformations with Rd=d including reflections, A/v/c transformation, the exact stabilizer action and closedness, fixed data-defined point, elementary O2 subgroup classification, equality H_D=H_F in the infinite case, and finite actual-obstacle coset count without assuming normality. In the infinite PHYSICAL case verify the strengthened full O2 conclusion, since every reflection acts within an axial rotation orbit. Check all exact auxiliary sign/moment and cavity countertests; none is an admissible equal-data pair. Do not claim a geometric centroid, a point inside D, general noncongruent fibre finiteness, uniqueness for arbitrary finite-order symmetries, changed incident direction, or original-goal completion. The complete proof of Part A discharges Part B's stated companion dependency in this combined submission; it is not an extra assumption of symmetry on an obstacle. Public source comparisons are bounded and not novelty claims; check their exact all-incidence/two-dimensional limits and every instantiated standard direct-PDE fact. No numeric or Lean certification is asserted. Return every critical error or gap even if a narrow subset of the claim is valid.


Use AGENTS.md to verify the above proof for the statement.