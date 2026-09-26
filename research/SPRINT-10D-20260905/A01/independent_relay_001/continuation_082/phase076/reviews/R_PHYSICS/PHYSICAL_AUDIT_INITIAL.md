# C082 R_PHYSICS — independent physical hostile analysis

Terminal verdict: CHECKPOINT.

## Assignment and exposure

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Requested model gpt-6-astra/ultra; backend identity UNVERIFIED. This report is authored only under phase_076/reviews/R_PHYSICS. No descendant, model session or verifier call was made. Original input and COMMON_INPUT were read first, then INITIAL_JUDGMENT was saved and native memory initialized/appended. Historical carrying files read: C081_SCOPE/C081_RESULT, phase075 B4 PROOF and CARRYING_FOUNDATIONS, and B2 PROOF_REPAIRED/REPAIR. They are proof context, not inherited acceptance. No current author proof had been read when Sections 1–5 were reconstructed. Lead subsequently assigned independent review of A3's frequency-transversality claim; Section 6 is a reconstruction before receiving its complete proof.

The original target is unchanged: the fixed positive k, fixed d, coefficient-one plane, arbitrary admissible smooth bounded obstacles with connected exterior, and full complex far field. Nothing below resolves either original alternative.

## 1. Exact complete-source constraint

Let D be an original obstacle, G its connected exterior, and U=p+s its physical total field. Suppose V is a bounded GLOBAL component of {U != 0} in G. The B4 cutoff proof gives w=1_V U in H^1(R^3), compactly supported, with zero trace across its complete boundary. Define zeta=(Delta+k^2)w as a distribution. Then, for Fourier convention exp(-i xi.x),

    zeta_hat(xi)=(k^2-xi.x) w_hat(xi).

For real |xi|=k, zeta_hat=0. In fact the same identity holds on the complex characteristic quadric xi.x=k^2, since compact support makes the distributional Fourier transforms entire. This is a multiplication identity, not a positivity theorem or a source-injectivity result.

For a complete smooth split boundary(V)=Sigma union Gamma_V, where Gamma_V lies on the OLD obstacle wall, let n point out of V, q=partial_n U on Sigma, and h=partial_nu U on Gamma_V, with nu pointing out of D. Since n=-nu on Gamma_V,

    zeta=-q delta_Sigma+h delta_GammaV.

With (Delta+k^2)Phi=-delta, the field representation is

    w=S_Sigma q-S_GammaV h.

Consequently only the COMPLETE signed source has vanishing on-shell moments. Neither summand is separately zero without an additional argument. For a rough or partially contacting boundary, the valid object remains zeta=(Delta+k^2)w; no surface-density representation is assumed.

For the zero extension U^0 across D,

    (Delta+k^2)U^0=h delta_boundaryD,
    (Delta+k^2)(U^0-w)=h delta_boundaryD-zeta.

Therefore the remainder is not homogeneous across a newly introduced nodal interface. Removing its compensating source is a false line.

## 2. Exact hostile source test, including a positive density

This is an AUXILIARY source test, not a physical obstacle counterpair. Put a=pi/k and

    w(x)=sin(k|x|)/(k|x|) for |x|<a,
    w(x)=0 for |x|>=a,

with its continuous value 1 at the origin. It is positive in the ball and has Dirichlet trace zero. Its outward derivative at r=a is q=-1/a. Integration by parts gives

    (Delta+k^2)w=(1/a) delta_S_a.

This is a NONZERO POSITIVE surface source. Its Fourier transform is

    4 pi a sin(a|xi|)/(a|xi|),

which vanishes for every |xi|=k. Its outgoing field is the compactly supported w (up to the sign convention of the Green resolvent), so its far field is exactly zero. Thus even positivity of this source density does not contradict one-frequency nonradiation.

The field has constant phase and does not satisfy the specified incident-plane condition. That is precisely the missing physical assumption; this test cannot be promoted to original alternative B.

## 3. All-mode affine incoming datum

Choose a sphere S_R enclosing D. Use orthonormal spherical harmonics Y_lm on the unit sphere, write z=kR, h_l=h_l^(1), and pull traces back by x=R omega. The outgoing exterior Dirichlet-to-Neumann map is diagonal:

    Lambda_out Y_lm = lambda_l Y_lm,
    lambda_l=k h_l'(z)/h_l(z).

The real-axis Wronskian j_l y_l'-j_l' y_l=1/z^2 ensures h_l(z) != 0 and

    Im lambda_l = 1/(k R^2 |h_l(z)|^2) > 0.

The physical total trace f=U|S_R satisfies the AFFINE relation

    partial_r U = Lambda_out f+b,
    b=(partial_r-Lambda_out)p.

The plane expansion has coefficient c_lm=4 pi i^l conjugate(Y_lm(d)) times j_l(kr). Therefore

    b_lm=-i c_lm/[k R^2 h_l(z)].

The vector b_l=(b_lm) is nonzero in EVERY degree l because
sum_m |Y_lm(d)|^2=(2l+1)/(4 pi). Individual m coefficients may vanish after choosing the axis, but no entire degree does. Thus b cannot be set to zero, replaced by freely chosen loading, or reduced to finitely many degrees.

These formulas follow directly from separation of variables and the Wronskian; no specialized external theorem is used. Their convergence is understood in the ordinary trace Sobolev spaces, or first through smooth physical traces and then by continuity.

## 4. Why outgoing positivity does not exclude V

On A_R=B_R minus closure(D), define

    a(u,v)=integral_A_R (grad u.grad conjugate(v)-k^2 u conjugate(v))
           -integral_S_R (Lambda_out u) conjugate(v),

for traces zero on the OLD physical wall. The physical problem is

    a(U,v)=integral_S_R b conjugate(v).

In particular the imaginary part at v=U is

    sum_lm |f_lm|^2/(k |h_l(kR)|^2)
       = -Im [ R^2 sum_lm b_lm conjugate(f_lm) ].

The positive outgoing quadratic form is balanced by the prescribed incoming cross term. Discarding the right side would silently replace the total field by a homogeneous outgoing one.

For a bounded restriction w=1_V U, its sphere trace is zero and its Dirichlet identity gives a(w,w)=0. It does NOT follow that a(w,v)=0 for every v. Indeed

    a(w,v)=-<zeta, conjugate(v)>

for smooth tests supported away from S_R, with the usual distributional pairing. The source generally does not vanish. The Helmholtz quadratic form is indefinite; a zero value is not a zero vector or a null vector of its associated operator.

The explicit ball field in Section 2 has a(w,w)=0 and nonzero zeta. It can be placed in a region disjoint from an arbitrary old obstacle solely as a test function. This shows why invertibility/uniqueness of the full physical boundary value problem cannot be applied to the truncated cavity field w.

At a cavity eigenfrequency the interior Cauchy relation is multivalued over Dirichlet data: several nonzero normal traces can correspond to zero Dirichlet trace. A single-valued interior DtN at that frequency has not been defined. Exterior outgoing DtN on S_R has no such real-frequency singularity.

## 5. Physical audit checklist

A complete claimed exclusion or construction must pass every item.

1. U is one actual total field p_d+s on its own exterior, with exactly the original coefficient and outgoing scattered part.
2. V is a bounded GLOBAL component of its complex nonzero set, not a chamber of a truncation or one real part.
3. Every OLD physical wall has zero total trace; its source remains in the complete distributional equation.
4. All nodal boundary pieces are retained. Smoothness, finite perimeter, an ordinary normal trace, or a finite surface decomposition must be proved or stated as extra scope.
5. The outgoing condition is imposed on s. On an outer sphere the condition for U has the nonzero b above and all harmonic degrees.
6. Any interior resonance uses the complete Cauchy relation, not an undefined single-valued DtN or a finite-dimensional invariant-flow assumption.
7. A zero energy value is not used as a coercive estimate. Interface sources and incoming cross terms are not deleted.
8. A complex source/eigenfield is not treated as freely realizable by changing a real wall. If boundary motion is used, its velocity is real and its whole-field trace equation is enforced.
9. A second obstacle is actually bounded, open, one-sided smooth, distinct, and has connected exterior. Every new wall has exact zero trace and the equality of full far fields is proved.
10. Matching finitely many modes, finite jets, or numerical residuals does not establish the complete condition.

Exactly one first open arrow for the source/Cauchy route remains:

    complete physical affine Cauchy compatibility, with all old walls,
    => exclusion of the bounded GLOBAL nonzero component.

No theorem in Sections 1–4 proves that arrow. The identities explain why several proposed short proofs fail; they do not establish impossibility of all future PDE arguments.

## 6. Preliminary independent A3 reconstruction: frequency transversality

### Exact proposed scoped statement

Keep TWO geometries fixed, keep d fixed, and for real k near k0>0 use p(k,x)=exp(ik x.d), coefficient one, on both obstacles. If their full far fields agree at k0 and their first k derivatives agree at k0, then the obstacles coincide. Equivalently, any distinct fixed pair whose far fields coincide at k0 has nonzero vector-valued derivative difference there.

This supplies additional derivative data. It is not original one-frequency uniqueness.

### Reconstruction and physical checks

Assume C^1 parameter dependence of each total field in compact C^1 norms up to its original smooth wall, and C^1 dependence of its full far field. A complete author proof must justify this standard direct-scattering regularity with exact hypotheses.

Let delta_s=s_1-s_2. Equality of far fields at k0 gives delta_s(k0)=0 throughout the unbounded common exterior E. Fix S_R outside both obstacles. Its full Cauchy pair for delta_s is zero at k0.

Differentiate the EXACT outgoing Green representation on S_R, with R independent of k. Every derivative of a Green kernel is multiplied by the zero Cauchy datum delta_s(k0) or partial_n delta_s(k0). The remaining formula represents partial_k delta_s(k0) by ordinary outgoing kernels at k0 with differentiated Cauchy densities. Its ordinary far field is exactly partial_k(F_1-F_2)(k0), by differentiating the corresponding fixed-sphere far-field formula; the kernel-derivative terms again vanish. If the derivative far fields agree, this outgoing homogeneous difference vanishes outside the sphere and then throughout E.

This step does not apply Rellich to partial_k s_j individually. Such a derivative satisfies

    (Delta+k0^2)partial_k s_j=-2k0 s_j

and generally has an O(1) leading term. In THREE dimensions it can still satisfy the bare radial Sommerfeld limit: partial_k[exp(ikr)/r]=i exp(ikr) has zero (partial_r-ik) residual. An earlier informal warning that it necessarily violates the bare Sommerfeld limit was too broad and is preserved as a rejected wording in memory. The forced equation and missing ordinary r^-1 far-field form are the actual issues.

Now take the FIXED comparison defect Omega=G_2 minus closure(E), choosing labels to make it nonempty. U_2(k0) has zero whole boundary trace as in the original B4 proof. Its derivative W=partial_k U_2(k0) does too: on its own OLD wall this follows by differentiating U_2(k)=0 with the wall fixed; on the other wall it follows by derivative equality from E and by differentiating U_1(k)=0 on that fixed wall. No equality inside hidden common-fluid pockets is asserted.

The original-wall zero extensions of U_2 and W are locally Lipschitz. The distance-cutoff argument therefore puts both u=U_2(k0)|Omega and v=W|Omega in H_0^1(Omega), with no smoothness premise on the defect boundary. Their weak equations are

    (Delta+k0^2)u=0,
    (Delta+k0^2)v=-2k0 u.

Test the second equation against conjugate(u), and the first equation against conjugate(v), conjugating the latter identity. Symmetry of the real Dirichlet form gives

    0=2k0 integral_Omega |u|^2.

Since k0>0 and u cannot vanish on the nonempty open Omega, this is a contradiction.

### Additional hostile scope tests

- If geometries vary with k, the boundary identity becomes W=-v_n partial_n U, not W=0. The proof does not apply.
- The common incident derivative is i(x.d)p. It cancels in the exterior difference, but it is not zero in the individual derivative equation.
- Replacing F by a common differentiable nonzero normalization C(k)F does not change derivative matching at a matched value: (C delta_F)'=C delta_F' there.
- Equality delta_F(k0)=0 alone supplies no equality of derivatives. Even the scalar analytic function k-k0 has a zero with nonzero first derivative. The original target remains open after transversality.
- The argument uses selfadjointness of the real Dirichlet form, not simplicity of the interior eigenvalue. Arbitrary multiplicity is allowed.

### Search and dependency status

Actual native theorem searches and a web search were performed. Native results did not contain this exact derivative-data theorem. Search results include classical Schiffer/irregular-defect literature and derivative/domain-derivative papers, but no precise external theorem has been imported here. Failure to locate an exact statement is not evidence of novelty. The complete A3 author proof and its exact dependency boundary still require audit.

## Reproducibility

Read the original input, B4 carrying proofs, and the complete repaired source split at the paths above. Sections 1–4 are exact algebra/integration by parts and modal calculations. Section 2 provides a fully explicit source countertest; no numerical computation or software environment is needed. The A3 reconstruction is conditional on the direct problem's C^1 frequency dependence pending the complete author proof. Search payloads are saved separately. No verifier or original-goal promotion occurred.

