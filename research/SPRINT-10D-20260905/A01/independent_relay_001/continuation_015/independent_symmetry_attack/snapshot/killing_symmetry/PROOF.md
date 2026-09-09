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
