# Executed downstream attacks within mechanism P

Status: AUTHOR_RESEARCH unless an exact claim is separately included in a submitted statement. This note is not wholesale covered by req1. The objective is the original physical matching mechanism, not a fourth route.

## 1. Signed linear span is not a physical signed quadratic correction

For one real normal graph, the actual expansion is G(t)=G(0)+t J1(rho)+(t^2/2)J2(rho)+o(t^2). Replacing rho by -rho reverses J1 but leaves J2 unchanged. The span conclusion in S(B) uses arbitrary signed linear combinations of these outputs; those combinations do not define an obstacle or its scattering field. Therefore the first unsupported arrow is already visible in the exact physical Taylor expansion. No abstract operator example is offered as a refutation of a physical theorem.

The new downstream calculation DERIVATION_03_SIGN_CONE and P_E tests this missing sign against the ACTUAL full mismatch J=||Q g_B||^2/2. It retains ||QJ1 rho||^2 in the objective Hessian. That positive term is smoothing; a negative order-minus-one symbol of the exact second response overcomes it on a localized real high-frequency control. A nonzero local minimum must instead have the monotone variable phase-lock db=lambda dtheta,lambda>=0 on phase-regular nonzero-g patches. This is not a proof that such a minimum exists or that no other descent direction works.

## 2. Exact local hostile test built from an actual unit-plane background

Choose an actual smooth bounded C with a nonempty flat boundary patch and a ball B positively separated from it, keeping connected exteriors. Such a C is obtained by replacing a small graph patch of a sphere by a flat graph using a smooth cutoff; a sufficiently small graph modification is an ambient diffeomorphism, so it preserves one-sidedness and exterior topology. Use the original fixed k,d and unit amplitude. Its ACTUAL field U has zero trace on the flat patch. Odd reflection across the flat plane matches the first derivatives and solves homogeneous Helmholtz distributionally (the value jump and normal jump are both zero). Elliptic analyticity therefore makes U analytic in a full neighborhood of this patch, and g is real analytic there. There is a smaller patch where g!=0 and dtheta!=0: otherwise g's phase would be constant on some nonempty patch, contradicting the actual fixed-plane Cauchy argument in P section4. Thus R,theta,conjugate(g) are analytic on this smaller patch. This concrete reflection proof avoids needing an additional analytic-boundary regularity theorem for the test. The earlier two-analytic-ball formulation is preserved in ATTACK_v1_analytic_boundary.md and was not submitted to the verifier.

Prescribe v_local=0 and partial_nu v_local=i theta conjugate(g) on that patch. Analytic boundary coordinates turn Helmholtz into a noncharacteristic analytic normal Cauchy equation. The analytic Cauchy theorem gives an exact local homogeneous solution. Its multiplier b=theta obeys the real annihilator condition and the nonnegative principal-symbol relation exactly. This is a local adjoint model based on the actual U, NOT an outgoing solution on the complete exterior, NOT prescribed boundary data on all B/C, NOT a stationary physical objective and NOT a counterpair.

In the flat coordinates just constructed the exact reduction is especially explicit. Set W=(v,v_t,v_x,v_y), with initial data W(0,x,y)=(0,i theta conjugate(g),0,0). Solve W0_t=W1, W1_t=-partial_x W2-partial_y W3-k^2 W0, W2_t=partial_x W1, W3_t=partial_y W1. The tangential compatibility W2=partial_x W0 and W3=partial_y W0 follows by differentiating their differences in t and using the zero initial differences. This proves that the local analytic system solution is precisely a Helmholtz field with the prescribed Cauchy data; no independent cavity load is identified with a physical global adjoint.

The theorem used here was actually retrieved and its full seven-page proof read: Marc Chaperon, 'On the Cauchy-Kowalevski theorem', January9,2007, section2 theorem and Lemmas1-2. Its exact applicable statement is: an analytic first-order system partial_t W=f(t,x,W,partial_x W) with analytic initial germ has one local analytic solution when the initial jet lies in the analytic domain. Reduce the scalar second-order Helmholtz equation in analytic normal coordinates to this system using W=(v,partial_t v,partial_x1 v,partial_x2 v). The tangential derivative compatibility is preserved by the system and its initial data. Chaperon's proof uses convergent analytic coefficient norms, bounded integration/derivative composition, a small anisotropic scaling and an analytic inverse argument. The hypotheses are analytic here; no C-infinity ill-posed Cauchy existence is asserted. Primary PDF/text, exact URL/hash and actual retrieval are in primary/chaperon_ck.* and CK_RETRIEVAL.json.

This test defeats the proposed LOCAL implication 'variable monotone phase-lock is incompatible with homogeneous Helmholtz and zero wall trace'. It does not refute its possible GLOBAL exclusion by outgoingness, the entire C wall, or the prescribed B data.

## 3. Attempted global phase-lock contradiction: exact retained infinity and B terms

At a hypothetical nonzero stationary residual, let U=U_(B union C), z=Q g_B and v=v_z with v|B=conjugate(z), v|C=0. Both are actual fields on the same connected G, but only v and U-p are outgoing. On all solid walls U=0. The outgoing-outgoing bilinear Green identity for v and U-p is zero. The exact representation of v gives, with the solid-outward normal and exp(ikr)/r far-field convention,

    4pi v^infinity(-d)
       =integral_(B union C) [v partial_nu p-p partial_nu v]
       =integral_(B union C) [v partial_nu U-U partial_nu v]
       =integral_B conjugate(z) g_B
       =||z||^2.                                          (A1)

Orthogonality of the fixed complex projection gives the last equality. In particular the backward value is positive real. It is NOT zero, and the C relation Re(gq)=0 does not remove this B term. Its sign is compatible with an outgoing adjoint; it is not a full-plane incidence for v.

The actual radiation flux is

    k ||v^infinity||^2=Im integral_B z partial_nu v.          (A2)

The entire C Dirichlet trace is zero, so it contributes no term to this identity. The remaining B Neumann response is not prescribed by z. Re(gq)=0 cannot replace it by zero or a sign contradiction. Thus the attempted conversion of the C phase relation into zero adjoint radiation fails at precisely this retained B response. No normal source is erased.

## 4. Normal expansion and the failed maximum-principle transfer

Let t>0 be fluid normal distance near a nonzero-g C patch, H the mean-curvature coefficient in Delta=partial_t^2+H(t)partial_t+Delta_Gamma(t), and H'=partial_t H at0. From zero trace and Helmholtz,

    U=t g-(H/2)t^2 g+(t^3/6)[(H^2-H'-k^2)g-Delta_Gamma g]+O(t^4),
    v=t q-(H/2)t^2 q+(t^3/6)[(H^2-H'-k^2)q-Delta_Gamma q]+O(t^4).

Where q=i b conjugate(g), Re(gq)=0 and its tangential Laplacian is zero. Direct expansion gives

    Re(Uv)=-(t^4/3)|g|^2 grad b dot grad theta+O(t^5).        (A3)

Indeed Re(grad g dot grad q)=-|g|^2 grad b dot grad theta, and the real t^4 coefficient is -(1/6)Re(g Delta q+q Delta g). For strict monotone phase-lock this can be negative just outside C, whereas (A1) gives Re(Uv)>0 sufficiently far down the ray x=-r d because p=e^-ikr and v=e^ikr v^infinity(-d)/r+O(r^-2). A real sign change follows along a fluid path. It is not a complex zero of U, v or an entire wall.

The first unsupported line in a suggested maximum-principle contradiction is that Re(Uv) would obey a scalar sign-preserving homogeneous equation. It does not: exactly

    (Delta+2k^2)Re(Uv)=2 Re(grad U dot grad v).

The right side has no available sign, and the positive zeroth-order coefficient supplies no maximum principle. Thus the actual phase-lock system has survived this global flux/product test. This is a failed proof transfer, not evidence of an existing physical stationary point.

## 5. Quantitative correction test

The actual negative-direction proof selects rho_n=chi cos(n psi), whose C^m size grows like n^m. Its negative second variation has size c/n at the fixed geometry. Normalizing to bounded C^m size gives a second variation of order n^(-2m-1), not a uniform gain. The permitted physical Taylor step can shrink further with n and the background. Therefore this proof cannot be iterated into a bounded right inverse or an attained zero by calling its high-frequency directions 'controls'. It supplies a real strict descent at the stated stationary geometry, not a rate or compact admissible sequence.

The first remaining global control question is whether the WHOLE-C monotone phase-locked residual adjoint can occur, or whether a different, controlled physical correction destroys it. Even resolving that question negatively would leave endpoint compactness/attainment and the no-common-component/general-contact original alternatives. No original conclusion is drawn from the local test, the flux identities, or the compactness of a response map.

## 6. Executed quotient repair and its retained B obstruction

A further attempted repair compares v with i conjugate(U) using R=v/(i conjugate(U)) on fluid sets where U!=0. It satisfies exactly

    div(conjugate(U)^2 grad R)=0.

Near a nonzero-g C patch, the matching zero traces give R=b+O(t^2) and partial_t R=0 at t=0. It is tempting to treat this as a real weighted Neumann equation with decay at infinity. Both required premises fail. The coefficient conjugate(U)^2 is complex and can vanish, so the equation has no positive weighted-energy implication. More decisively, at B the ACTUAL data are U=0 but v=conjugate(z). Since z!=0 and g_B has no open zero patch, an open B patch has both z and g_B nonzero. There

    R=conjugate(z)/(i conjugate(g_B)t)+O(1),
    conjugate(U)^2 partial_t R
          -> i conjugate(z) conjugate(g_B).

Thus R is not a regular homogeneous Neumann field on the whole exterior boundary; it has a retained B pole/flux. The suggested global energy/maximum-principle proof stops at this explicit physical boundary term. This neither constructs the phase-locked adjoint nor proves its impossibility.
