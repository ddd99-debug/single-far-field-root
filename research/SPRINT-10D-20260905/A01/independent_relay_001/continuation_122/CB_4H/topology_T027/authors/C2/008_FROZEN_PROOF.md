# Finite-order compatibility and the same cap pair

The statement of the final theorem is 007_FROZEN_STATEMENT.md, version 002. Definitions below precede the theorem. Only a scoped local finite-boundary-order theorem is imported; its exact statement, complete source and scope appear before use. No source verdict is a premise.

# lemma lem:quadrant-mixed-potential

## statement

Let w and q be real C-infinity functions up to the corner of a planar quadrant. Suppose w has finite nonzero vanishing order there, satisfies (partial_x^2+partial_y^2)w+q w=0 in the quadrant, and is zero on both coordinate faces. Then q_xy at the corner is zero. Smoothness up to the corner means the true-side jets are jets of a local smooth extension; the extension need not solve the PDE. Either sign of each quadrant coordinate is allowed.

## proof

Translate the corner to zero. Let m be the least nonzero Taylor order of w, and write its homogeneous Taylor pieces P_j. Both face traces give P_j(x,0)=P_j(0,y)=0. The lowest PDE identity gives Delta P_m=0. A real homogeneous harmonic polynomial in two variables has the form r^m(A cos(m theta)+B sin(m theta)). The first face zero makes A=0, and the second makes m even. Write

    P_m=a r^m sin(m theta),  a!=0,  m>=2 even.

These are polynomial identities; using theta in the positive quadrant makes no assertion that w solves the PDE there if the actual quadrant has other signs.

Write q=q_0+q_1+q_2+..., where

    q_2=(q_xx(0)/2)x^2+q_xy(0)xy+(q_yy(0)/2)y^2.

The next equation, Delta P_(m+1)=0, and the two face zeros imply P_(m+1)=0, since its degree is odd. Since Delta(r^2 P_m)=4(m+1)P_m, the degree m equation has the complete solution

    P_(m+2)=-q_0 r^2 P_m/(4(m+1))
             +b r^(m+2) sin((m+2)theta).

The remaining homogeneous harmonic term has this form because it too vanishes on both axes. At degree m+2, with n=m+4,

    Delta P_n=-q_0 P_(m+2)-q_2 P_m.                      (1)

The linear potential term multiplies P_(m+1)=0, so it is absent. The as-yet-unspecified P_(m+3) cannot occur in (1), because the operator has no first derivatives.

Put P_n=r^n f(theta). The zero traces give f(0)=f(pi/2)=0. Integrating f''+n^2 f against sin(n theta) on [0,pi/2] is zero: integration by parts leaves [sin(n theta)f'-n cos(n theta)f] at the endpoints, which vanishes because n is even and f vanishes there. The q_0 P_(m+2) term in (1) has only angular frequencies m,m+2, orthogonal to n on that interval. The x^2 P_m and y^2 P_m terms have only frequencies m-2,m,m+2, also orthogonal; sin(0 theta)=0 when m=2. Thus (1) requires

    0=-a q_xy(0) I_m,
    I_m=int_0^(pi/2)sin((m+4)theta)cos(theta)sin(theta)sin(m theta)dtheta.

Product-to-sum gives

    I_m=1/4[int sin(2theta)cos(4theta)dtheta
              -int sin(2theta)cos((2m+4)theta)dtheta]
       =1/4[-1/3+1/((m+1)(m+3))]
       =-m(m+4)/(12(m+1)(m+3)).

All integrals have endpoints 0,pi/2. For verification of the second equality, if j is even then the integral of sin(2theta)cos(2j theta) is 1/(1-j^2), as follows by integrating the two sine terms in its product-to-sum formula; take j=2 and j=m+2. The factor I_m is nonzero for every positive even m. Since a!=0, q_xy(0)=0. Only finite Taylor coefficients through order m+4 were used.

# lemma lem:exact-geometry-and-exposed-faces

## statement

The frozen cap pair consists of distinct smooth ball-like materials with connected whole boundaries and connected own exteriors. It is invariant under all rotations about d. In coordinates X=kx/(cL), its common unbounded exterior near the exposed equatorial circle has exactly the local form

    |X|>1+|mu|,  mu=X_3/|X|.

Its two exposed faces there are the genuine wall pieces |X|=1+mu for mu>0 and |X|=1-mu for mu<0.

## proof

In stereographic coordinates (q_1,q_2,t), t=(r-1)/epsilon, the unsheared plus cap is the image of

    t^2+eta_0(q_1^2+q_2^2)<1.

This is bounded and convex since eta_0 is nondecreasing, convex and unbounded. Its boundary gradient is nonzero: when t!=0 the t derivative is nonzero; when t=0, eta_0=1 occurs at a radius where eta_0'>0. Every ray from the origin intersects the boundary once with strictly positive radial derivative. Its smooth radial parametrization proves it is a smooth ball. The physical radial coordinate is in [1-epsilon,1+epsilon], and the stereographic missing pole is separated, so the map is a diffeomorphism on the compact closure. The reflected cap has the same properties.

For completeness each unsheared own exterior is connected. At fixed r with |r-1|<epsilon, increasing the stereographic radius cannot decrease the defining function. Thus a fluid point can move toward a direction with no material and then radially connect the inner and outer fluid. Points in the free inner or outer radial ranges already have angular paths, and the missing pole has a free neighborhood. These paths include all fluid points; boundary points are not part of the exterior. This supplies connectedness without assuming anything about the common fluid.

The shears have radial derivative 1+/-c mu chi lambda_r'>1-cw L_lambda>1/2. They are identity near zero and infinity, have positive radius on their support (r>=1/4 and displacement <epsilon/4), and are smooth global radial diffeomorphisms preserving angular directions. Consequently their images remain smooth balls with connected own exteriors. Positive scaling preserves these facts. The two caps differ near the north and south poles, where the angular shear is zero and only the corresponding cap is present. Their entire formulas depend on r,mu, so both are axially invariant.

Take |mu|<w/2. The cap radial support lies in the plateau lambda_r=1 and chi=1. For mu>0 its plus outer radius is exactly c+c mu. Its minus outer radius is c-c mu-epsilon F(mu), where

    F(mu)=1-sqrt(1-eta_0((1+mu)/(1-mu)))>0.

The radial material intervals overlap strictly in this belt: their center separation is at most 2cw<epsilon/2, and their half widths exceed epsilon sqrt(999/1000), by the elementary eta bound stated and checked in C1/006. An even simpler local argument suffices here: at mu=0 both intervals have common positive width 2epsilon, so by continuity they overlap in some neighborhood of the seam. Hence the common fluid above both outer faces is exactly r>c+c mu for mu>0. Reflecting gives r>c-c mu for mu<0. That local outer region reaches infinity along the same radial ray and therefore belongs to O. Normalizing by c gives the claimed exact local faces.

The flat opposing-wall terms remain nonzero off the equator. Nothing in this proof equates either complete wall to its analytic exposed continuation or removes an inner/hidden face. All caps lie inside dimensionless radius 17/16, so the fixed sphere 30pi/k strictly encloses them for L<=15pi.

# lemma lem:actual-source-and-finite-order

## statement

For each frozen material, its actual original-p total field is axisymmetric and smooth to its whole own wall. The real part has finite nonzero vanishing order at every own wall point. If R_L=0, the two actual fields agree throughout O.

## dependencies

The scoped imported statement is the finite-boundary-order lemma of inputs/c108/C033/EXPOSED_COMPONENT_COMPLETE.md, section "Lemma 1: finite boundary vanishing order, with a direct proof": a real nonzero Helmholtz solution on a connected one-sided neighborhood of a C-infinity graph, smooth to and zero on that graph, has a nonzero finite-order derivative at every graph point. No uniform bound is claimed. Its complete proof in that file uses the harmonic lift, a signed weighted boundary-frequency identity and a polynomial lower bound; its boundary extension is only a smooth jet extension. The complete source was read. Historical locator in that file: phase009 N.md Lemma1. This is a local project proof, not an external paper; paper_id and arXiv_id are not applicable. theorem_id=C033-carried-Lemma1.

The same complete C033 source proves the usual smoothness, all-mode Rellich and connected interior-continuation facts in the required physical scopes. No global exposed-wall result or verdict is imported. Exterior uniqueness is reconstructed below.

## proof

An outgoing homogeneous Helmholtz solution with zero trace on a bounded smooth obstacle's whole wall is zero if its exterior is connected. Indeed the imaginary Green identity over fluid inside a large sphere makes the imaginary outer flux zero. The full outgoing expansion makes the limit of that flux k times the squared L2 norm of the far field. It follows that the whole far field vanishes. The C033 full spherical-mode Rellich proof gives zero outside a sphere, and its connected continuation proof gives zero on the entire own exterior. No interior eigenvalue enters this argument.

Rotate the actual total field about d. The whole obstacle, original p, equation, and outgoing condition on the scattered part are unchanged, so exterior uniqueness makes the rotated solution identical to the original. This proves actual axisymmetry without deleting any angular degree or prescribing arbitrary chamber fields.

Physical smooth boundary regularity gives smoothness to every own wall, as proved in the C033 source. Re U cannot be zero on an open subset of its own exterior: interior continuation would make it zero everywhere, whereas along x=(2pi n/k)d it equals 1+O(1/n). This contradiction uses the coefficient-one original p and the outgoing scattered decay. Its real part therefore satisfies the precise nontriviality hypothesis of the quoted finite-order lemma at each own wall.

If R_L=0, the difference of the scattered fields is outgoing outside Sigma with zero Dirichlet trace there. The same outgoing uniqueness argument for the sphere gives zero outside Sigma. Connected continuation propagates equality through O only. In particular each actual field takes the other's true zero trace on its exposed wall face. No equality on H follows from this step.

# lemma lem:local-transformed-equation

## statement

Near the exposed seam, any actual common axisymmetric field under R_L=0 transforms to a smooth two-variable field W with zero values on a=1 and b=1 and equation

    W_aa+W_bb+Q(a,b)W=0,
    Q=1/(4a^2)+1/(4b^2)+16(cL)^2/(a^2+b^2)^3.

The actual common fluid maps locally to a<1,b<1. The mixed derivative satisfies Q_ab(1,1)=24(cL)^2>0.

## proof

Put X=kx/(cL), kappa=cL, and u(X)=U((cL/k)X). This is the same actual field in new coordinates, so (Delta_X+kappa^2)u=0 and its incident term is exp(i kappa X_3). Invert only locally near |X|=1:

    Z=X/|X|^2,  R_inv=|Z|,  v(Z)=R_inv^-1 u(Z/R_inv^2).

Here is a direct check of the Kelvin identity. The Jacobian of Z/R_inv^2 is R_inv^-2 times the orthogonal reflection I-2 ZZ^T/R_inv^2. Its componentwise Laplacian is -2 Z/R_inv^4 in three dimensions. In differentiating R_inv^-1 u(Z/R_inv^2), these latter first-derivative terms cancel the two product-gradient terms, since the reflection sends Z to -Z and Delta(R_inv^-1)=0 away from zero. Therefore

    Delta_Z v=R_inv^-5 (Delta_X u)(Z/R_inv^2),
    (Delta_Z+kappa^2 R_inv^-4)v=0.

No global inversion of the scattering problem or new source at zero is used.

Set a=sqrt(R_inv+Z_3), b=sqrt(R_inv-Z_3). Equivalently

    Z=(ab cos(phi),ab sin(phi),(a^2-b^2)/2),
    R_inv=(a^2+b^2)/2.

These coordinates are smooth near the seam a=b=1. Direct differentiation gives the Euclidean metric

    ds^2=(a^2+b^2)(da^2+db^2)+a^2b^2 dphi^2.

Thus for the actual axisymmetric v,

    Delta_Z v=(v_aa+a^-1 v_a+v_bb+b^-1 v_b)/(a^2+b^2).

Multiplying the transformed equation by a^2+b^2 and substituting W=sqrt(ab)v removes both first derivatives and gives the stated Q. In particular

    partial_a partial_b [16 kappa^2/(a^2+b^2)^3]
      =768 kappa^2 ab/(a^2+b^2)^5,

while the other two potential terms have zero mixed derivative. At a=b=1 this is 24 kappa^2.

For the exact face map, |X|=1+mu is equivalent to |X|^2=|X|+X_3 and hence R_inv+Z_3=1, or a=1. The minus face gives b=1. The inequalities |X|>1+|mu| give a<1,b<1, and vice versa locally. Both are true exposed half-faces from the exact geometry lemma, so the same transformed field has zero trace on each. It is smooth at the corner because it is the restriction of the smooth own-side field and its common jets. This assertion extends jets smoothly, not the homogeneous physical field through solid.

# theorem thm:same-cap-original-plane-exclusion

## statement

For the unchanged physical k>0,d,p and the exact cap family, cutoffs, scaling, actual fields and fixed Sigma defined in 007_FROZEN_STATEMENT.md, R_L=Tr_Sigma(U_+^L-U_-^L) is nonzero for every L in [5pi,15pi], including L=10pi. Equivalently, the complete complex far fields of these two actual sound-soft obstacles differ. This is a statement about that same cap subclass, not the entire CB class.

## proof

Fix such an L and suppose R_L=0. The preceding lemmas give the actual common field on O and the transformed equation on a<1,b<1 with both genuine coordinate-face zero traces. Take its real part. The finite nonzero order of Re U_+ at the exposed circle is preserved by the local smooth coordinate diffeomorphisms and nonvanishing positive weights. In coordinates (a,b,phi), the actual field is independent of phi. If all two-variable derivatives vanished, all three-variable derivatives would vanish, contradicting the finite-order lemma. Consequently Re W has a finite nonzero two-dimensional order at (1,1).

Translate x=a-1,y=b-1. Lemma lem:quadrant-mixed-potential applies to Re W and Q and requires Q_ab(1,1)=0. Lemma lem:local-transformed-equation computes this derivative as 24(cL)^2>0. This is a contradiction. Thus R_L!=0. The full outgoing uniqueness/Rellich equivalence gives the far-field conclusion with every angular mode retained.

Each U_j used here remains the full actual response on its own complete exterior, including all hidden and comparison cells and all original walls. No equality was propagated to H, no field was evaluated in the opponent's solid, no layer-density identity in solid was converted to a physical homogeneous field, and no free reflected/eigenfield coefficients were introduced. Any full whole-pocket Cauchy system induced by hypothetical equal data would necessarily induce the impossible smooth exterior germ just excluded.

Scope: no quantitative lower bound, resonance assumption, simple spectrum, finite-mode model, or terminal all-CB claim is proved. Beyond this cap subclass, the first open arrow remains a rigidity or matching argument applicable to arbitrary admissible CB pairs. Reproduction is the displayed finite Taylor calculation, the displayed exact metric/Kelvin derivatives, and the complete cited C033 finite-order proof. The small exact program in 003 is diagnostic support only, not a premise of this proof.
