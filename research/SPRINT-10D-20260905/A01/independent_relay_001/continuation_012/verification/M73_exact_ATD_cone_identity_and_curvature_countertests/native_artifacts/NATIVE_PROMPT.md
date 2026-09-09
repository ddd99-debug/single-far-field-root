Run_id: 20260909T061726Z_1bec7f4651ae. Statement: # Scoped exact results from the ATD portability check

Author-side candidate, 2026-09-09; no fresh native verification has been run here. The original fixed-plane-wave uniqueness problem remains unresolved.

Fix k>0. Let C={x1,x2,x3>0}, with faces S1={x3=0}, S2={x2=0}, S3={x1=0} restricted to its closure, and use the outward cone normals -e3,-e2,-e1. Let rho in C^3 satisfy Re rho_j<0 and rho dot rho=-k^2, where the dot product is bilinear. Put v=exp(rho dot x), P=b dot x and let a,eta be constants. All face integrals below are over the full faces.

1. The exact completed integral

       F=eta*a integral_S1 v
         +sum_j integral_Sj P*partial_nu(v)
         -sum_j=2,3 integral_Sj partial_nu(P)*v

   equals

       (eta*a-b3)/(rho1*rho2)
       -k^2*[b1/(rho1^2*rho2*rho3)
             +b2/(rho1*rho2^2*rho3)
             +b3/(rho1*rho2*rho3^2)].

   For admissible CGO rho=tau*d+i*sqrt(tau^2+k^2)*d_perp, the tau^-2 coefficient is therefore proportional only to eta*a-b3. All tangential linear contributions are of order tau^-4. This identity also has a coordinate-free Green version for every decaying trihedral cone with the same anchored plane.

2. Choose eta=a=1 and the entire local Helmholtz field

       f(x)=cos(k*x3)+sin(k*x3)/k+sin(k*x1)/k.

   Then P=x1+x3. Choose the paper's cone angle phi0=pi/2 and its allowed directions

       d=-(1,1,1)/sqrt(3),   d_perp=(1,-1,0)/sqrt(2).

   The coefficient of tau^-2 in F is zero, whereas the exact spherical-coefficient quantity printed as (6.41) in arXiv:2604.12835v1 is sqrt(3)/(k*sqrt(2*pi))>0. Thus that local coefficient-extraction implication is not a consequence of the Helmholtz equation, the specified geometry, or the exact integral (6.37). No physical obstacle realization of this local field is claimed.

3. With all normals outward from P_h=C intersect B_h, the precise Green identity for an analytic Helmholtz field f=P_N+delta is equation (G) in PROOF.md. The expression printed as Appendix B, (B.2), differs from it by the anchored-face term stated there. For the exact local Dirichlet data u'=u=sin(k*x3)/k, P_N=x3, the printed left side minus printed right side is exactly

       -2 integral_(S1 intersect B_h) exp(rho dot x) dS.

   Its tau^2-scaled limit for the directions above is -12/5, so the printed local identity fails under that explicit normal convention. Correcting the same left side requires retaining the actual normal trace. Alternatively, the changed trace-based left side in equation (D) of PROOF.md has an exact anchored Dirichlet trace error and no anchored normal load. Its full-cone expression is -k^2*integral_C P_N*v minus integral_S1 P_N*partial_nu(v). This is only a local algebraic repair, not a quantitative or global theorem.

4. If an analytic Helmholtz field U vanishes on a C^3 graph x3=h(x1,x2), with h(0)=0 and grad h(0)=0, and q=U3(0), then for i,j<=2

       Uij(0)=-q*hij(0),      U33(0)=q*Delta h(0).

   The exact flattened operator is (H) in PROOF.md. A spherical Bessel example verifies nonzero curvature terms. Hence neither Euclidean odd reflection nor tangent-plane Dirichlet coefficient relations transfer unchanged to a curved surface. The precise tangent-face Laplace moment of the quadratic correction is given in (M).

These are finite local identities and portability diagnostics, not a claim that the paper's physical main theorem is false. They do not exclude a different corrected ATD argument, do not realize an equal-data physical pair, and do not resolve the original unrestricted obstacle problem.
. Proof:
# Exact cone identities and the first curved-boundary corrections

This is a self-contained proof of STATEMENT.md. The source comparison and actual reading limits are recorded separately. Its local analytic fields are not asserted to be physical fixed-plane scattering fields of an admissible obstacle.

## 1. The complete cone integral

Fix k>0 and C={x1,x2,x3>0}. Label its faces S1={x3=0}, S2={x2=0}, S3={x1=0}; all face coordinates not fixed to zero are positive. Normals are outward from C, namely -e3,-e2,-e1. Let Re rho_j<0 and rho dot rho=-k^2. Set v=exp(rho dot x), P=b1*x1+b2*x2+b3*x3.

Exponential decay makes every integral of a polynomial times v absolutely convergent. Apply Green's second identity to C intersect {epsilon<|x|<R}. The boundary integrals at radius R vanish exponentially as R tends to infinity. Those at radius epsilon vanish as epsilon tends to zero, since P=O(epsilon), grad P=O(1), v=O(1), grad v=O(1), and the spherical area is O(epsilon^2). Because Delta P=0 and Delta v=-k^2*v, the result is

    sum_j integral_Sj (P*partial_nu(v)-v*partial_nu(P))
    = -k^2 integral_C P*v.

Adding back the S1 normal derivative and using partial_nu1(P)=-b3 gives

    F=(eta*a-b3) integral_S1 v - k^2 integral_C P*v.       (1)

This is also valid on any truncated-at-infinity trihedral wedge on which the CGO decays, with its actual outward normals and with S1 contained in the same anchored plane. In that version one replaces the explicit moments by their geometric integrals. Tangential b contributes only to the volume integral.

For the orthant, the elementary one-dimensional formulas, for Re r<0,

    integral_0^infinity exp(r*t)dt=-1/r,
    integral_0^infinity t*exp(r*t)dt=1/r^2,

and Fubini give

    integral_S1 v=1/(rho1*rho2),
    integral_C x1*v=1/(rho1^2*rho2*rho3),
    integral_C x2*v=1/(rho1*rho2^2*rho3),
    integral_C x3*v=1/(rho1*rho2*rho3^2).

Substitution proves statement item 1, including all signs.

For rho=tau*d+i*sqrt(tau^2+k^2)*d_perp with real unit perpendicular d,d_perp, write zeta_tau=rho/tau. If d lies strictly in the negative dual cone, zeta_tau tends to zeta=d+i*d_perp, and its relevant linear factors have nonzero real parts. Surface moments have order tau^-2, and linear volume moments have order tau^-4. Therefore

    lim_(tau->infinity) tau^2*F
      =(eta*a-b3)/(zeta1*zeta2).                           (2)

In the general cone version (1), the same argument gives the anchored surface moment times eta*a-b3. Changing the auxiliary wedge angle or the tangential axes cannot create a tangential first-degree contribution at order tau^-2. This follows from the completed boundary expression, not from a truncation of individual face terms.

## 2. The admissible phase and the local spherical-coefficient test

Choose

    phi0=pi/2,
    psi1=arccos(-1/sqrt(3)),    psi2=5*pi/4.

Then psi1 belongs to (pi/2,pi), and psi2 belongs to (phi0+pi/2,3*pi/2), exactly the angular ranges in (6.7). The parametrization (6.21) gives

    d=-(1,1,1)/sqrt(3),    d_perp=(1,-1,0)/sqrt(2).

These are perpendicular unit vectors. For x in the positive orthant,

    -d dot x=(x1+x2+x3)/sqrt(3) >= |x|/sqrt(3).

Thus a strict decay constant, for example 1/(2*sqrt(3)), is available. All three phase components have negative real part, and rho dot rho=-k^2 exactly.

Take eta=1 and

    f(x)=cos(k*x3)+sin(k*x3)/k+sin(k*x1)/k.

Every summand solves (Delta+k^2)f=0 and is entire in C^3. At zero, f(0)=1 and its linear Taylor term is P=x1+x3. In particular the local nonzero-value assumption of the detailed three-dimensional expansion holds. With a=1, b=(1,0,1), (1) reads

    F=-k^2*[1/(rho1^2*rho2*rho3)
            +1/(rho1*rho2*rho3^2)].                       (3)

Therefore lim tau^2*F=0. The tangential coefficient changes the tau^-4 term but does not change that limit.

For exact comparison, use the spherical-wave normalization printed in (3.5) and (6.25)--(6.26):

    f(0)=2*sqrt(pi)*a_0^0,
    P=(4*pi*i*k/3)*
      [sqrt(3/(4*pi))*a_1^0*x3
       +sqrt(3/(8*pi))*(a_1^(-1)*(x1-i*x2)-a_1^1*(x1+i*x2))].

Thus the coefficients of this f are

    a_0^0=1/(2*sqrt(pi)),
    a_1^0=-i*sqrt(3)/(2*k*sqrt(pi)),
    a_1^1=i*sqrt(3)/(2*k*sqrt(2*pi)),
    a_1^(-1)=-i*sqrt(3)/(2*k*sqrt(2*pi)).

Substitution back into the displayed polynomial gives exactly x1+x3. The first absolute-value term in (6.41) is

    |a_1^0 + sqrt(3)*i*eta*a_0^0/k|=0,

whereas the remaining terms satisfy

    |a_1^1|+|a_1^(-1)|=sqrt(3)/(k*sqrt(2*pi))>0.          (4)

Equations (3)--(4) give a concrete local countertest to the asserted first-step implication from (6.41), and to assigning nonproportional tau^-2 contributions to these tangential coefficients in (6.37).

This is deliberately not advertised as a physical counterexample to Proposition 6.3: f has not been shown to be the total scattering field for a coefficient-one incident plane wave and a bounded admissible obstacle. The exact integral identity (1), however, holds for every set of local coefficients, including any physical ones. To rescue a physical-class conclusion from a different coefficient condition, one would have to supply an additional physical restriction on those coefficients or redo the extraction. No such restriction is proved here.

The test uses eta=1 to avoid relying on the excluded eta-identically-zero case of the paper's bounded-impedance class. It also avoids all questions about taking a point value of a merely L-infinity impedance.

## 3. The exact localized identity and Appendix B test

Let h>0, P_h=C intersect B_h, S_j^h=S_j intersect B_h for j=1,2,3, and S4=C intersect partial B_h. Set S_j^tail=S_j minus S_j^h. On S4 use the radial outward normal; on the flat faces keep the normals of Section 1.

Let f be any analytic Helmholtz solution on a neighborhood of closure(P_h), and write f=P_N+delta, where P_N is its leading homogeneous harmonic Taylor polynomial. Define

    Atilde=sum_(j=1..3) integral_Sj P_N*partial_nu(v)
           -sum_(j=2..3) integral_Sj partial_nu(P_N)*v.

Green's identity on P_h gives the following exact expression:

    Atilde =
       integral_S1^h v*partial_nu(f)
       -sum_(j=1..3) integral_Sj^h delta*partial_nu(v)
       +sum_(j=1..3) integral_Sj^tail P_N*partial_nu(v)
       -sum_(j=2..3) integral_Sj^tail partial_nu(P_N)*v
       +sum_(j=2..3) integral_Sj^h partial_nu(delta)*v
       +integral_S4 [v*partial_nu(f)-f*partial_nu(v)].      (G)

To verify every sign, start from integral_partialP_h
(f*partial_nu(v)-v*partial_nu(f))=0. Split f=P_N+delta on the three flat faces. Retain the negative normal-derivative terms of P_N only on faces 2 and 3 on the left. Move the face-1 term and the cap to the right. Finally add the three polynomial tails and subtract the two derivative tails to replace finite faces by complete faces. This gives (G) term for term. No impedance or Dirichlet condition was used.

If a second local Helmholtz field u vanishes on S1^h and f=u', the first term of (G) can equivalently be written

    integral_S1^h v*partial_nu(u'-u)
    +integral_S1^h v*partial_nu(u).                       (5)

Both signs are positive. A zero Dirichlet trace of u does not remove its normal derivative.

Now compare (G) with the complete printed (B.2) on page 58, under the explicit outward-P_h convention stated on page 39 and the face normals (6.20). All its remainder, tail and cap terms match those in (G). Its first two anchored terms are instead

    integral_S1^h (u'-u)*partial_nu(v)
    -integral_S1^h v*partial_nu(u').                      (6)

The prime on u' in the second integral was checked in the original PDF page, not guessed from the extraction. Thus the printed right side minus the correct right side is exactly

    integral_S1^h (u'-u)*partial_nu(v)
    -2*integral_S1^h v*partial_nu(u').                    (7)

For an exact local test take u'=u=sin(k*x3)/k, P_N=x3 and delta=u'-x3. These are analytic Helmholtz fields, both with zero trace on S1^h. At that face partial_nu(u')=-1. The left side of (B.2) minus its printed right side is, by (7),

    -2*integral_S1^h exp(rho dot x) dS.                  (8)

For the phase in Section 2, rho/tau tends to zeta and zeta1*zeta2=5/6. Rescale the two face coordinates by tau. The truncated quadrant expands to the whole quadrant, and the integrand has an integrable exponential majorant because Re zeta_tau,j=-1/sqrt(3). Dominated convergence gives

    lim tau^2*integral_S1^h exp(rho dot x)dS
        =1/(zeta1*zeta2)=6/5.

Hence the tau^2-scaled residual in (8) tends to -12/5, which is nonzero. This is an exact local identity countertest, including all polynomial tails and the spherical cap through (G). No unestimated remainder is being used to create a mismatch.

The correct formula is (G), or (G) with its first term decomposed as (5). Even after an algebraic correction, the normal trace cannot simply be declared a far-field error: the equal local fields in this example have a nonzero normal trace. These local data do not purport to satisfy the original global scattering setup or to form two distinct physical obstacles.

### 3.1 A corrected trace-based Dirichlet identity

The root author proposed changing which anchored term is kept on the left. Direct independent derivation gives the following exact repair at the local-identity level. Define

    L_D=sum_(j=2,3) integral_Sj P_N*partial_nu(v)
        -sum_(j=1..3) integral_Sj partial_nu(P_N)*v,

where v is still the exponential test function, and f=u' is the local total field. To avoid the two common uses of the letter v, all field terms below are written as f. Define

    Tail_D=sum_(j=2,3) integral_Sj^tail P_N*partial_nu(v)
           -sum_(j=1..3) integral_Sj^tail partial_nu(P_N)*v.

For f=P_N+delta and u=0 on S1^h, Green's identity gives

    L_D =
       -integral_S1^h (f-u)*partial_nu(v)
       -sum_(j=2,3) integral_Sj^h delta*partial_nu(v)
       +sum_(j=1..3) integral_Sj^h v*partial_nu(delta)
       +Tail_D
       +integral_S4 [v*partial_nu(f)-f*partial_nu(v)].      (D)

To check (D), start from the same full Green identity, but remove the term integral_S1^h f*partial_nu(v) instead of the term involving partial_nu(f). Split f on the remaining faces and add the stated tails. This is an exact finite-domain equation; it has an anchored trace error and no uncontrolled anchored normal trace.

For a homogeneous harmonic P_N on the full cone, its completed left side satisfies

    L_D=-k^2*integral_C P_N*v
        -integral_S1 P_N*partial_nu(v).                  (10)

Thus the boundary polynomial restriction to the anchored plane is the Dirichlet quantity being tested. For P_N=b dot x in the orthant,

    L_D=-rho3*[b1/(rho1^2*rho2)+b2/(rho1*rho2^2)]
        -k^2*integral_C P_N*v.

Its tau^-2 term is tangential, while its normal linear term enters only at order tau^-4. In particular P_N=x3 has zero anchored trace and no tau^-2 term, exactly as expected for a nontrivial local Dirichlet solution.

Equations (D)--(10) are the extent of this repair. No uniform higher-order extraction, lower bound, stability theorem, global reflection argument or curved-boundary extension is inferred from them.

## 4. What changes for a curved zero surface

Let U be analytic and solve (Delta+k^2)U=0 near zero. Suppose U(y,h(y))=0 for a C^3 real graph, where y=(x1,x2), h(0)=0, grad h(0)=0. Write q=U3(0) and B=(h_ij(0))_(i,j<=2).

One differentiation of the boundary identity gives U_i(0)=0 for i<=2. A second differentiation gives

    U_ij(0)=-q*B_ij,      i,j<=2.

Since U(0)=0, the Helmholtz equation at zero gives

    U33(0)=q*tr B.

The mixed derivatives U_i3 are not determined by these equations. The complete quadratic Taylor polynomial is therefore

    q*x3 + sum_(i=1,2) U_i3(0)*y_i*x3
       -(q/2)*y^T B y +(q/2)*(tr B)*x3^2.                (9)

This formula includes the trace-free part of the second fundamental form, not just its trace. If tr B vanishes but B does not, the tangential quadratic term can still be nonzero.

The exact flattening formula makes the changed equation explicit. Set V(y,s)=U(y,s+h(y)). The original equation becomes

    [Delta_y -2*grad h dot grad_y partial_s
       +(1+|grad h|^2)*partial_ss
       -(Delta_y h)*partial_s+k^2] V=0.                 (H)

This follows by applying partial_xi=partial_yi-h_i*partial_s for i<=2 and partial_x3=partial_s twice. In particular the constant-coefficient flattened Helmholtz operator gives at zero

    (Delta_y+partial_ss+k^2)V(0)=q*tr B.

Euclidean reflection is an isometry and preserves the original constant-coefficient Helmholtz equation only in the flat setting. Odd reflection of the flattened V generally changes its second normal derivative across s=0 when q*tr B is nonzero. The extra variable-coefficient terms in (H) must be retained in a curved reflection or curved ATD argument.

An exact example verifies that the correction is real and not formal. Let R=pi/k, use coordinates centered at the north pole of the sphere with center (0,0,-R), and put

    U(x)=j0(k*|x+(0,0,R)|),
    h(y)=sqrt(R^2-|y|^2)-R.

The radial j0 field solves Helmholtz and is analytic on a neighborhood of this sphere. Here q=-1/R, B=-I/R and

    U33(0)=2/R^2,
    U(y,0)=-|y|^2/(2*R^2)+O(|y|^4).

Thus the actual curved surface is a zero surface, whereas its tangent plane is not. This example is a local Helmholtz diagnostic, not the prescribed coefficient-one-plane scattering field.

## 5. An explicit curvature moment at the ATD scale

Formula (9) identifies the first trace term that a tangent-plane substitution would miss. Fix complex zeta1,zeta2 with negative real parts, set alpha=-zeta1, beta=-zeta2, and take a sufficiently small fixed quadrant disk Q_h={y1,y2>0, |y|<h}. Then

    U(y,0)=-(q/2)*y^T B y+O(|y|^3).

The Laplace integral on the tangent face has the rigorous asymptotic

    integral_Qh U(y,0)*exp(tau*(zeta1*y1+zeta2*y2))dy
      = -q/tau^4 *
        [B11/(alpha^3*beta)
         +B12/(alpha^2*beta^2)
         +B22/(alpha*beta^3)]
        +O(tau^-5).                                    (M)

Indeed, rescale y=z/tau. The quadratic moments on the full quadrant are obtained from integral t^m*exp(-alpha*t)dt=m!/alpha^(m+1). Extending Q_h to the full quadrant costs an exponentially small polynomial tail. The C^3 Taylor remainder is bounded by C|y|^3 and contributes at most C*integral |y|^3 exp(-c*tau*|y|)dy=O(tau^-5). These estimates are uniform on compact strictly decaying sets of zeta.

A normal derivative of a CGO on the tangent plane adds a factor of order tau, so (M) becomes a tau^-3 curvature contribution to the corresponding flux term. The actual surface trace U(y,h(y)) is identically zero; consequently a correct curved identity must include the geometry terms that compensate this tangent-plane surrogate. It cannot use the flat trace equations unchanged at the next order.

For completeness, the geometric phase itself changes by

    exp(rho dot (y,h(y)))
      =exp(rho' dot y)*exp(rho3*h(y)).

At y=z/tau and rho=tau*zeta+O(tau^-1), its first relative correction is

    (zeta3/(2*tau))*z^T B z.

The surface Jacobian has first correction of order tau^-2, while the normal vector changes by -B*z/tau in its tangential components. These orders follow from Taylor expansion and the same exponential-tail bounds. This is a precise interface for a possible corrected curved ATD calculation, not a proof of a nonzero global contrast.

## 6. What can actually be reused in the original problem

Local analyticity of a comparison field on a ball lying in its exterior, Green's identity on an artificial domain, exact decaying exponential Helmholtz solutions and local Laplace moments are portable. A coefficient-one-plane total field cannot vanish on any unbounded zero set, because the outgoing scattered part is O(1/|x|) while the incident modulus equals one. In particular a complete affine zero hyperplane is immediately excluded for any bounded obstacle.

A bounded planar zero component is different. The analytic identity theorem only continues its trace within the same connected component of the plane minus the obstacle. The classical polyhedral proof uses plane reflection, preservation of the Helmholtz operator under that isometry, and the finite flat boundary faces to produce further planar pieces along an exterior path. Those are the genuinely geometric ingredients; a local analytic zero curve or curved surface is not a substitute.

The 2026 text's whole-affine-hyperplane wording and the earlier paper's connected planar-component terminology must therefore be distinguished. Neither permits an arbitrary bounded curved zero patch to be extended to infinity.

For an original C-infinity boundary, analyticity of the field is only assured on the exterior side. Even when an additional zero surface lies strictly inside that exterior and is analytic by the classical M32/Malgrange argument, equations (9), (H) and (M) still show that it need not be flat. No new curved reflection principle, uniform finite-order extraction, physical restriction on jets, or nonvanishing completed coefficient has been established here. The original uniqueness problem remains open within this work.


# Fresh complete verification boundary

Independently verify the ENTIRE four-part statement and full proof, including all original-normal signs, completed cone cancellation, exact admissible CGO phases, spherical harmonic normalization and coefficient value, every finite-face/tail/cap term of G and the printed B.2 comparison, exact -12/5 asymptotic, the complete changed Dirichlet identity D, and the curvature/flattened-operator/Laplace-moment claims. Directly check the cited primary paper Diao/Liu/Tao arXiv:2604.12835v1 (https://arxiv.org/pdf/2604.12835v1), especially (6.7),(6.19)-(6.26),(6.37),(6.41), printed pp38-39,46-47,58-59, rather than relying on a search abstract or source extraction alone; note the prime on u-prime in B.2. A local analytic Helmholtz test is NOT proved to be a physical original-plane scattering field. Thus these are exact local algebraic/extraction countertests and an explicit local Dirichlet repair, NOT a counterexample to the paper physical main theorem or to original unrestricted uniqueness. Do not infer those stronger claims. In the optional final geometric-phase paragraph the displayed normal correction -Bz/tau is for the upward graph unit normal; the earlier cone-face normal remains outward -e3. Verify actual portability boundaries without silently adding a physical local-jet realization. Any referenced source needed by an accepted ancillary statement should be fetched and read completely in its relevant proof scope. No old verifier result or author review is a premise. No numerical result is a PDE certificate. The original Goal remains ACTIVE/UNRESOLVED.


Use AGENTS.md to verify the above proof for the statement.