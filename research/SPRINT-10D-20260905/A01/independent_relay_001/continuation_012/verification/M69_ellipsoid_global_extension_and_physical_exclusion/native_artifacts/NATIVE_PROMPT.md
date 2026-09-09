Run_id: 20260909T051722Z_2689d55a8e51. Statement: # Ellipsoidal Dirichlet eigenfunctions have global regular Helmholtz extensions

Complete scoped author candidate. No verification outcome is a premise.

For any positive real numbers a_1,a_2,a_3, any orthogonal matrix Q, any center c in R^3 and any k>0, define the solid ellipsoid

    Omega={x: sum_(j=1)^3 [(Q^T(x-c))_j]^2/a_j<1}.

The numbers sqrt(a_j) are the semiaxes. For EVERY complex weak solution

    u in H_0^1(Omega),       (Delta+k^2)u=0 in Omega,

there exists a unique function E in C-infinity(R^3) such that

    (Delta+k^2)E=0 throughout R^3,       E|Omega=u.

Thus E is regular and real analytic at every real-space point. This includes the entire eigenspace at k^2, all multiplicities, all three unequal axes, both kinds of spheroids, and the sphere. It does not require a separated representation, a simple spectrum, or a limiting argument in the axes. If k^2 is not an eigenvalue, the statement contains only the zero solution.

The proof establishes global regular extension in real space. It makes no claim of an exponential-type bound, a Herglotz density, or an extension-norm estimate uniform in shape or eigenvalue.

As an ORIGINAL-PHYSICAL-CLASS consequence, let D be any bounded one-sided C-infinity open obstacle with connected exterior G=R^3 minus closure(D). Fix the original k>0 and real unit d, and let

    U=exp(ikd dot x)+u^s,
    (Delta+k^2)U=0 in G,       U=0 on the whole boundary of D,

where u^s is outgoing. There does not exist any solid ellipsoid Omega of positive semiaxes, any center or orientation, for which

    closure(Omega) is contained in G
       and U vanishes on the whole boundary of Omega.

This conclusion requires containment of the entire closed solid ellipsoid, not merely its surface. It puts no symmetry, convexity, star-shapedness, connectivity of D itself, or connectedness of any pairwise common exterior into the original obstacle hypotheses. It does not exclude arbitrary closed zero surfaces, prove equality on hidden overlap components, or solve the original fixed-plane uniqueness/exact-pair alternative.

The complete proof uses:

- Standard analytic Dirichlet boundary regularity, with the full applicable primary theorem, definitions and proof read and precisely located.
- A polynomial-coefficient operator K commuting with the Laplacian and preserving every element of the fixed finite-dimensional Dirichlet eigenspace.
- Self-adjoint finite-dimensional diagonalization, replacing any unproved separation-completeness assumption.
- A smooth hyperbolic Cauchy construction beyond a genuine analytic collar, with finite-strip existence, uniqueness and all-order estimates proved by Galerkin approximation.
- The exact commutator equation propagating the Helmholtz residual from zero initial data.
- Ordinary Helmholtz analytic continuation and the impossibility of a nonzero globally regular outgoing solution.

The underlying ellipsoidal extension assertion was previously announced, with an exponential-type strengthening, in Khavinson's Seattle 2019 lecture, PDF page 17, crediting K–HSS and H. Render as unpublished. This known announcement is acknowledged; it is not used as a proof or claimed as a new discovery here. The present proof and scoped physical application are supplied in full in PROOF.md.

Tags: UNCONDITIONAL_FROM_STANDARD_ELLIPTIC_REGULARITY; ORIGINAL_PHYSICAL_CLASS_WITH_AN_EXPLICIT_SOLID_ELLIPSOID_IN_THE_EXTERIOR.
. Proof:
# Global regular extension of every ellipsoidal Dirichlet eigenfunction

Complete author proof. No native-verification outcome is a premise.

Scope tags: UNCONDITIONAL_FROM_STANDARD_ELLIPTIC_REGULARITY for the extension theorem; ORIGINAL_PHYSICAL_CLASS_WITH_AN_EXPLICIT_SOLID_ELLIPSOID_IN_THE_EXTERIOR for its scattering application.

The assertion about ellipsoidal eigenfunctions is already announced in Khavinson's Seattle 2019 lecture, PDF p. 17 (handwritten p. 15), with a stronger exponential-type conclusion and credits to K–HSS and H. Render, both marked unpublished. That slide was actually viewed. It is not used as a proof and no priority claim is made here. The proof below uses a commuting differential operator and a hyperbolic continuation problem, not an assumed complete separated-wave expansion.

## 1. Exact assertions

Let a_1,a_2,a_3 be arbitrary positive real numbers and A=diag(a_1,a_2,a_3). They are the squared semiaxes. Let

    Omega_A={x in R^3: x^T A^-1 x<1}.

For every k>0 and every complex weak Dirichlet eigenfunction

    u in H_0^1(Omega_A),       (Delta+k^2)u=0 in Omega_A,     (1.1)

there exists a unique E in C-infinity(R^3) satisfying

    (Delta+k^2)E=0 on R^3,       E=u on Omega_A.              (1.2)

In particular E is real analytic throughout real space. “Global regular extension” here means (1.2); no Herglotz representation, exponential-type bound, or norm estimate uniform over ellipsoids or eigenvalues is claimed. Translated and rotated ellipsoids satisfy the same result. Repeated axes, including every spheroid and the sphere, are included directly.

For the physical consequence, let D be any bounded one-sided C-infinity open obstacle with connected exterior G=R^3 minus closure(D). Fix k>0, d in the real unit sphere, p(x)=exp(ikd dot x), and a physical total field

    U=p+u^s,   (Delta+k^2)U=0 in G,   U=0 on boundary D,

with outgoing scattered field u^s. There is no solid ellipsoid Omega, of any positive semiaxes, center or orientation, such that

    closure(Omega) is contained in G
       and U=0 on the WHOLE boundary of Omega.              (1.3)

The containment concerns the whole closed solid ellipsoid. Merely placing its surface in G is not the same hypothesis. No claim about an ellipsoid surrounding D, or about arbitrary closed zero surfaces, follows from this application.

## 2. Regularity and finite dimension, with the external input explicit

We use the standard smooth Dirichlet regularity and analytic boundary regularity for a scalar uniformly elliptic operator with analytic coefficients on a bounded analytic domain. In the present case the needed analytic estimate is:

    for Lu=0, u|boundary Omega_A=0,
    ||u||_(H^m(Omega_A)) <= C_u C_0^(m+1) m!,   m>=0,       (2.1)

where L=Delta+k^2, C_0 depends on the fixed domain and k, and C_u is finite for each solution. The estimate does not require k^2 to avoid the Dirichlet spectrum.

A complete primary proof of the applicable analytic shift estimate was read in Costabel–Dauge–Nicaise, “Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains,” author version 8 February 2010, Theorem 2.7.1 and its proof, printed pp. 104–107. Its analytic class is defined by factorial Sobolev bounds in (1.16)–(1.19), printed pp. 26–27. The boundary-operator and ellipticity definitions used by that theorem were also read, Definitions 2.2.20 and 2.2.31. [Author full text](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf).

Here the system is scalar, its principal part can be written -Delta, its boundary operator is the order-zero trace, and both interior and boundary right-hand sides are zero. The boundary is analytic since x^T A^-1 x=1 has nonvanishing gradient there. The complementing condition is immediate: for a nonzero tangential covector, the decaying solution of the frozen principal half-space equation is a scalar multiple of exp(-|xi'|t), and its zero trace forces that scalar to vanish. The lower-order term -k^2 does not change this check. Smooth elliptic boundary regularity first gives H^2 and then C-infinity regularity up to the boundary from (1.1); the usual proof uses tangential difference quotients in flattened boundary charts and the equation to recover the second normal derivative, followed by iteration. Thus all hypotheses of the analytic estimate apply even at resonance.

For completeness, (2.1) provides an actual exterior collar, not just one-sided Taylor jets. Sobolev embedding, applied to derivatives on this fixed smooth bounded domain, gives uniform derivative bounds C_u C_1^(|alpha|+1)|alpha|!. Taylor series centered at a boundary point therefore converge in a ball of radius bounded below. Their sums agree with u on the inner part, by Taylor's theorem with the same factorial remainder bounds. They solve L=0 throughout their balls by analyticity, since L applied to the sum vanishes on the inner open part. Overlaps patch after shrinking to a boundary collar: use small normal-coordinate boxes with overlaps meeting the interior, where equality is known, and analytic identity there. Compactness of the boundary gives a common collar width. This proves an analytic solution on a neighborhood of closure(Omega_A).

This local extension assertion is also explicitly stated as Theorem 4.2, printed p. 217, in Nacinovich–Shlapunov–Tarkhanov, “Duality in the spaces of solutions of elliptic systems,” Ann. Scuola Norm. Sup. Pisa 26 (1998), 207–232. Its complete statement and the following explanation were read from the primary PDF; it attributes the boundary result to Morrey–Nirenberg. [Primary text](https://www.numdam.org/article/ASNSP_1998_4_26_2_207_0.pdf). The original 1957 publisher page did not provide its full proof during this task, so no original-full-text read is claimed.

Let V_k be the vector space in (1.1), including zero. It is finite dimensional. Indeed weak testing gives ||grad u||_2^2=k^2||u||_2^2. If V_k had an infinite L^2 orthonormal sequence, it would be bounded in H_0^1. Compactness of H_0^1(Omega_A) into L^2 would give an L^2 convergent subsequence, contradicting orthonormality. All its elements are smooth up to the boundary by the preceding regularity statement.

Only this fixed eigenspace will be diagonalized. Neither simplicity of the eigenvalue nor completeness of a special-function separation system is needed.

## 3. A commuting operator that preserves the whole eigenspace

Write r=|x| and define the rotation fields

    R_ij=x_i partial_j-x_j partial_i       (i<j).

Set

    K=sum_(i=1)^3 a_i partial_i^2+sum_(i<j)R_ij^2,
    C(x)=A+r^2 I-xx^T.                                      (3.1)

Direct expansion of the rotations yields

    sum_(i<j)R_ij^2=r^2 Delta-(x dot grad)^2-x dot grad
                    =r^2 Delta-xx^T:Hess-2x dot grad.

Consequently

    K=div(C grad),           div C=-2x.                      (3.2)

The convention is (div C)_j=sum_i partial_i C_ij. In particular K is a differential operator with globally polynomial real coefficients. Since each rotation commutes with Delta, as can be checked on a smooth test function by the product rule, and constant-coefficient partial_i^2 also commute with Delta,

    [L,K]=0.                                                 (3.3)

We next prove the load-bearing boundary assertion K(V_k) subset V_k.

At x in boundary Omega_A put

    m=|A^-1 x|,       nu=A^-1 x/m,       q=partial_nu u,
    M=A-xx^T.

Since x^T A^-1 x=1,

    x dot nu=1/m,        M nu=0,        C nu=r^2 nu.           (3.4)

Use the convention II(v,w)=v dot D_w nu on tangent vectors; for the outward unit sphere it is positive. The ellipsoid has

    II(v,w)=v^T A^-1 w/m.                                   (3.5)

On a zero Dirichlet surface grad u=q nu. Differentiating the zero tangential trace along a curve on the boundary gives

    Hess u(v,w)=q II(v,w)

for tangent v,w. For example this has the same sign as Hess u(v,v)=u_r/r on a spherical boundary. Because Lu=0 and u=0 there,

    u_nunu=-q tr_T II.                                      (3.6)

There is no mixed normal contribution from M in (3.2), because M nu=0 and M is symmetric. Using (3.6) to eliminate r^2 Delta u, the trace of Ku is

    Ku|boundary
       =q [tr_T(M II)-2x dot nu].

The trace in brackets is exactly zero:

    tr_T(M II)=tr(M A^-1)/m
              =(3-x^T A^-1 x)/m=2/m,
    2x dot nu=2/m.                                          (3.7)

Here the tangential trace equals the ambient trace because M annihilates the normal. Hence Ku has zero trace. Equation (3.3) gives LKu=0, and Ku is smooth on the closure, so Ku belongs to H_0^1 and thus to V_k. This argument covers all eigenfunctions, including those with critical boundary points; no division by q occurred.

For u,v in V_k, integration by parts in the smooth ellipsoid gives

    integral (Ku) conjugate(v)
         =-integral C grad u dot grad conjugate(v)
         =integral u conjugate(Kv).                         (3.8)

The boundary terms vanish because u and v both have zero trace. Thus the endomorphism K of the finite-dimensional Hermitian space V_k is self-adjoint. There is an L^2 orthonormal basis u_1,...,u_N of V_k with

    Ku_j=mu_j u_j,             mu_j real.                   (3.9)

If V_k is zero there is nothing to extend. Otherwise every u in V_k is a finite linear combination of these basis elements. Large multiplicity and coincident axis parameters cause no change to this reasoning.

## 4. The exterior equation is a regular hyperbolic Cauchy problem

Fix one basis element u and its number mu. The analytic collar from Section 2 has both Lu=0 and (K-mu)u=0: the latter vanishes in the interior and is an analytic expression, hence remains zero in its local extensions.

Define

    P=K-r^2 L
      =(A-xx^T):Hess-2x dot grad-k^2 r^2.                   (4.1)

Make the global invertible linear change x=A^(1/2)y and use ordinary polar coordinates y=rho omega, omega in S^2. These are ordinary spherical coordinates AFTER an invertible linear map, not confocal ellipsoidal coordinates. Only rho>1 is used for continuation. Set

    a(omega)=omega^T A omega>0.

In these coordinates the principal matrix A-xx^T becomes I-yy^T. Its eigenvalues are 1,1,1-rho^2. In particular it is strictly hyperbolic with radial time for every rho>1; each sphere rho=constant is noncharacteristic. Calculation gives

    P=(1-rho^2)(partial_(rho rho)+(2/rho)partial_rho)
         +rho^-2 Delta_(S^2)-k^2 rho^2 a(omega).             (4.2)

Thus (P-mu)u=0 is equivalent, for rho>1, to

    u_(rho rho)+(2/rho)u_rho
       -c(rho)Delta_(S^2)u+V(rho,omega)u=0,                 (4.3)

where

    c(rho)=1/[rho^2(rho^2-1)]>0,
    V(rho,omega)=[k^2 rho^2 a(omega)+mu]/(rho^2-1).

All coefficients are smooth on (1,infinity) times S^2, bounded with all derivatives on every compact time strip inside that cylinder. The sign of V is irrelevant to finite-time existence because a positive ||u||^2 term can be included in the energy.

The compact analytic collar contains 1<=rho<=1+delta for some delta>0. Choose rho_0 with 1<rho_0<1+delta. Take the values of u,u_rho there as C-infinity Cauchy data for (4.3). The degeneracy at rho=1 is therefore never used as a Cauchy surface.

## 5. Complete smooth existence and uniqueness on all finite time strips

Here is the elementary hyperbolic fact needed, including its global-in-time scope. On a compact time interval I contained in (1,infinity), consider

    w_tt+b(t)w_t-c(t)Delta_(S^2)w+V(t,omega)w=0,             (5.1)

with c>0, b smooth, V smooth, and smooth Cauchy data at t_0 in I. There is a unique C-infinity solution on I times S^2. The statement holds for complex data as well. There is no restriction on the length of the finite interval I.

To prove this, let Pi_N be the orthogonal projection onto spherical harmonics of degrees at most N. Solve the finite-dimensional linear ODE

    w_N''+b w_N'-c Delta_(S^2)w_N+Pi_N(Vw_N)=0

with projected initial data. Its continuous coefficients give a solution throughout I. Pi_N commutes with Delta_(S^2) and with Lambda^m=(1-Delta_(S^2))^(m/2). For every nonnegative integer m use

    E_m(t)=||w_N'||_(H^m)^2
             +c(t)||grad_S w_N||_(H^m)^2+||w_N||_(H^m)^2.

Equivalently the gradient term is ||(-Delta_S)^(1/2)Lambda^m w_N||_2^2, so no coordinate convention is needed. On I this energy is uniformly equivalent to
||w_N'||_(H^m)^2+||w_N||_(H^(m+1))^2.

Differentiate E_m, substitute the projected equation, and take real parts of the L^2 pairings. The principal Laplacian term cancels with the derivative of the gradient energy. The remaining terms are bounded using the upper bounds for b, c', 1/c and the multiplication estimate

    ||V(t,.)f||_(H^m(S^2))<=C_m||f||_(H^m(S^2)).

For integer m this estimate follows in a finite atlas by the Leibniz rule and the bounded derivatives of V, or by equivalence of covariant and spectral Sobolev norms. Since Pi_N is a contraction in these norms, the constants are independent of N. One obtains

    |E_m'(t)|<=C_(m,I) E_m(t).                             (5.2)

Gronwall bounds E_m uniformly in N on the full interval, forward and backward from t_0. All initial norms are bounded by the corresponding smooth-data norms. The equation then bounds w_N'' in every fixed lower Sobolev order; time differentiation of the equation iterates this to every finite number of time derivatives.

Compact Sobolev embeddings on S^2 and these uniform derivative bounds yield, by successive compactness and a diagonal subsequence, convergence in every C^r norm on I times S^2. One can equivalently first take convergence in lower Sobolev norms and use the higher bounds to obtain C^r convergence. Pi_N(Vw_N) converges to Vw in each such lower norm: split the difference into Pi_N(V(w_N-w)) and (Pi_N-I)(Vw). Thus the limiting smooth function solves (5.1) and has the prescribed Cauchy data.

The same energy estimate for the difference of two smooth solutions, with zero initial data and N omitted, gives zero difference. This proves uniqueness and completes the existence argument.

For an equation on the full cylinder rho>1, apply this theorem to increasing finite intervals starting at a fixed time rho_0>1, and also to one short interval extending below rho_0. Uniqueness makes all the solutions agree on overlaps. They produce one C-infinity solution for every finite rho>=rho_0 and on a neighborhood of the initial slice. Constants in (5.2) may depend on the outer endpoint; no uniform bound as rho tends to infinity is required or claimed.

Apply this result to (4.3). On its overlap with the original analytic collar, uniqueness identifies the constructed solution with the collar solution. We can therefore glue the original solution on and inside the ellipsoid to the constructed solution outside. At this stage it is a C-infinity function on all R^3 satisfying (P-mu)u=0, and it satisfies Lu=0 at least on an open neighborhood of the closed ellipsoid.

## 6. The continued function still solves Helmholtz

The step from a solution of P to a solution of L must be proved; it is not supplied merely by the matching initial values of u.

Let E_x=x dot grad. Since [L,K]=0 and

    [L,r^2]=4E_x+6,

one has the exact operator identity

    [L,P]=-(4E_x+6)L.                                      (6.1)

For the smooth continued u set v=Lu. Applying L to (P-mu)u=0 and using (6.1) gives

    (P-mu-4E_x-6)v=0.                                     (6.2)

On the initial collar v is identically zero. In particular both v and its rho derivative vanish on rho=rho_0. Under x=A^(1/2)y, E_x=rho partial_rho. Dividing (6.2) by 1-rho^2 yields another equation of the form (5.1):

    v_(rho rho)
      +[2/rho+4rho/(rho^2-1)]v_rho
      -c(rho)Delta_(S^2)v
      +[k^2rho^2 a(omega)+mu+6]/(rho^2-1) v=0.             (6.3)

Its coefficients satisfy exactly the same finite-strip conditions, and its principal part is unchanged. The uniqueness just proved forces v=0 on every finite strip. Therefore Lu=0 globally.

This proves the global regular extension of each basis element in (3.9). Extending an arbitrary eigenfunction by the corresponding finite sum proves existence in (1.2), with no question of convergence of an infinite separated expansion.

For uniqueness, the difference of two global extensions solves Helmholtz and vanishes on the nonempty open ellipsoid. Such a solution is real analytic on every ball. One direct reason is that exp(kt) times the solution is harmonic in the four real variables (x,t), hence analytic; restricting to t=0 gives analyticity in x. Real-analytic unique continuation on connected R^3 proves that the difference is zero. The same argument gives real analyticity of the constructed extension.

The construction never encounters a focal set, since the original eigenfunction already covers the entire ellipsoid and its interior, and the exterior construction uses the global smooth product (1,infinity) times S^2. Repeated axes never appear in denominators: only positivity and invertibility of A are used. Thus sphere and prolate, oblate or triaxial cases require no limiting argument. Orthogonal changes of x and translations commute with the physical Laplacian and transfer the conclusion to every real ellipsoid.

## 7. The exact physical exclusion

Assume for contradiction that (1.3) holds. Because the whole closure(Omega) is contained in G, U is analytic on a neighborhood of that closure. Its restriction u=U|Omega is smooth up to the ellipsoid boundary, has zero trace and belongs to H_0^1(Omega). It satisfies (1.1).

This restriction is not identically zero: otherwise Helmholtz unique continuation would give U=0 in connected G, contradicting U=p+O(1/|x|) at infinity. It is thus a nonzero Dirichlet eigenfunction, regardless of the multiplicity of k^2.

By the extension theorem there is E regular on all R^3 with LE=0 and E=u on Omega. Both E and U are analytic solutions on connected G and agree on its nonempty open subset Omega. Hence

    E=U on G.

Consequently s_0=E-p is a globally regular homogeneous Helmholtz solution that agrees with the physical outgoing scattered field outside a ball. It is outgoing there with the usual uniform far-field expansion.

There is no nonzero globally regular outgoing solution at real k>0. Indeed Green's identity on B_R gives

    Im integral_(S_R) conjugate(s_0) partial_r s_0=0,

because the volume integral ||grad s_0||^2-k^2||s_0||^2 is real and there is no inner boundary or singularity. The outgoing expansion gives, as R tends to infinity,

    k integral_(S^2)|s_0^infinity|^2=0.

The far field vanishes. To see the resulting Rellich conclusion directly, expand the solution outside a fixed sphere in spherical harmonics. Each outgoing radial coefficient is a constant multiple of h_l^(1)(kr), whose leading exp(ikr)/r coefficient is nonzero. Zero far field forces every constant to vanish. Thus s_0=0 outside that sphere and then everywhere by analytic continuation.

It follows that E=p. But the plane wave has no zero at any real point, whereas E has zero trace on the whole nonempty ellipsoid boundary. This is a contradiction and proves (1.3) impossible.

This application uses no convexity or symmetry assumption on the original obstacle D, no pairwise common-exterior connectivity, and no replacement incident field. Its additional geometry is exactly the hypothetical solid ellipsoid compactly contained in G. It neither supplies zero trace on a hidden component of another physical exterior nor proves equality of fields there.

## 8. Prior scope, failed shortcuts and evidence boundaries

The complete c006 CLOSED_ZERO_SURFACE_CATALOG proof and its M32 submitted counterpart were compared. They prove analyticity and a finite catalog for complete compact smooth zero surfaces of one physical field, with precise conditional crossing-extension limits. They do not prove that every eigenfunction of a real triaxial ellipsoid extends globally, and the new theorem is not a corollary of real analyticity or finite cardinality alone. The present physical consequence excludes only the ellipsoidal solids satisfying (1.3); it must not be substituted for the catalog's broader surface hypotheses.

The initial separated-wave route was deliberately not used. The 2005 numerical ellipsoidal-wave implementation appeared only as a bibliographic search lead, not an accepted completeness or extension theorem. DLMF 30.13 gives prolate spheroidal separation and interior-eigenvalue formulas, but does not by itself establish arbitrary triaxial global extension or all-eigenspace completeness. No convergence claim is inferred from those formulas.

Local analytic continuation alone was also insufficient: a general analytic elliptic solution can develop a singularity away from its first collar. What prevents that here is the special boundary-preserving K, finite-dimensional diagonalization and the exterior hyperbolic energy argument, together with the exact propagation equation for the Helmholtz residual.

The published lecture announcement was found after the independent initial judgment and commuting-operator route had been saved. Its stronger exponential-type statement is acknowledged as prior knowledge, not proved or imported here. Complete primary-source retrieval and reading scopes, including failed browser fetches and successful local PDF downloads, are listed in SOURCE_COVERAGE.md and SOURCE_BINDING.json. Full source PDFs and extracted text remain private literature files and are not mathematical artifacts to export publicly.

No mathematical numerical test, native verifier, Git action, B activity, installation or further worker was used. The original full inverse-obstacle alternative remains unresolved by this scoped result.


# Fresh complete verification boundary

Independently verify EVERY assertion of the complete supplied scoped statement and the entire proof. In particular audit analytic boundary regularity at resonance and actual collar, the boundary-preserving commuting operator at critical points, finite-dimensional diagonalization for all multiplicities and repeated axes, the global finite-strip hyperbolic Galerkin construction and exact propagation of the Helmholtz residual, and the original-plane scattering exclusion with closure of the WHOLE SOLID ellipsoid inside G. The Khavinson lecture announcement is a disclosed prior statement, NOT a proof premise. No prior verifier verdict is evidence. No exponential-type or Herglotz conclusion is claimed. This is a complete scoped theorem and physical corollary, NOT a proof of unrestricted single-far-field uniqueness. The original Goal remains unresolved. Do not add a missing geometric, spectral or boundary hypothesis silently.


Use AGENTS.md to verify the above proof for the statement.