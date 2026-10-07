# C090 A2: uniform analytic foundations for the actual outgoing obstacle problem

Author-complete supporting module, prepared for independent review. RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_WITH_FROZEN_DEPENDENCIES. Requested model gpt-6-astra/ultra; effective backend identity UNKNOWN. No verifier was called by this author. This module proves a local uniform forward theorem; it does not resolve either alternative of the original fixed-incidence problem.

## 1. Statement, exact class and conventions

Fix the original k>0 and d in S². Let D0 be any fixed nonempty bounded open set with C-infinity boundary Gamma0 and connected exterior. No connectedness of D0 or Gamma0, star-shapedness, spectral exclusion, analyticity or symmetry is assumed. The empty obstacle, if admitted, has no nonzero graph controls and the conclusions below are vacuous there. Let nu0 point from material into fluid.

Fix a finite smooth atlas of Gamma0, a tubular collar, and the corresponding C^{6,1/2} norm. There are epsilon>0 and finite constants with the following properties for EVERY real smooth g satisfying ||g||_{C^{6,1/2}}<epsilon. Put Xg(x)=x+g(x)nu0(x), Gamma_g=Xg(Gamma0), and Dg=Tg(D0), where Tg is the actual ambient diffeomorphism constructed below. This defines the same graph obstacle, preserves all components and preserves connectedness of its exterior.

Let E_g b be the unique outgoing solution of (Delta+k²)w=0 on the complete exterior with complete Dirichlet trace b. Let Lambda_g b=partial_{nu_g}E_g b and F_g b be its full normalized far field, with
w(r theta)=e^{ikr}F_g b(theta)/(4pi r)+O(r^-2).
Define P_g b=b composed with Xg. Let U_g=p_d+u_g^s be the actual sound-soft solution for p_d=e^{ik x dot d}, and q_g=partial_{nu_g}U_g. For testing only, let U_g^theta=e^{-ik theta dot x}+s_g^theta be the complete total field on this SAME obstacle and set K_g(theta,y)=partial_{nu_g}U_g^theta(y). These reciprocal testing fields are a Green-identity device; they introduce no matched physical incidence or free control.

The conclusions are:

1. P_g:H^{1/2}(Gamma_g)->H^{1/2}(Gamma0) and its inverse have uniformly bounded norms. The surface Jacobian J_g is retained, bounded above and below, and is a uniformly bounded W^{1,infinity} multiplier, as is J_g^{-1}. The same pullbacks are bounded at L² and H¹.
2. For any fixed enclosing ball B_L, the complete outgoing solution has a uniform H¹ bound on its actual truncated exterior, with input norm ||b||_{H^{1/2}(Gamma_g)}. In fixed coordinates this solution map is locally Lipschitz in operator norm as a function of g in C¹.
3. The conjugated DtN map P_g Lambda_g P_g^{-1}:H^{1/2}(Gamma0)->H^{-1/2}(Gamma0), interpreted with the pullback of distributions and its area density specified in Section 7, is uniformly bounded and locally Lipschitz in operator norm for g in C². The weighted conormal map is already Lipschitz in C¹.
4. The conjugated full far-field map F_g P_g^{-1}:H^{1/2}(Gamma0)->H^r(S²) is uniformly bounded and locally Lipschitz in operator norm in C¹, for every fixed finite r.
5. For any fixed beta<1/2,
sup_g ||P_g q_g||_{C^{1,beta}(Gamma0)}
 + sup_{g,theta}||P_g K_g(theta,.)||_{C^{1,beta}(Gamma0)} < infinity.
These maps are locally Lipschitz in C¹ norm under C⁴ changes in g. The same assertions hold with any fixed finite number of theta derivatives of K, with constants depending on that number.
6. H_g, II_g, a_g=(nu0 composed with Xg^{-1}) dot nu_g, and b_g=nu0 composed with Xg^{-1}-a_g nu_g have uniformly bounded C¹ norms in their natural charts. In particular all products and divergences of their coefficients required for the moving second trace are bounded uniformly.
7. The far-field map of the actual plane-wave obstacle, g -> f_{Dg}, is twice continuously differentiable along every smooth graph segment. It is in fact analytic as a map from a sufficiently small real C¹ graph neighborhood into L²(S²), after complexifying the coefficient formula locally. This last fact concerns the far-field values; it does not make rough H^{1/2} inputs admissible geometries.

The constants depend on D0,k, the chosen finite collar/atlas and L or r where appropriate. They are independent of the oscillation frequency of g, h or a test datum, and independent of the basepoint within the ball. They are not claimed uniform over all admissible D0.

## 2. An explicit safe geometric neighborhood

A compact smooth embedded boundary has a finite smooth atlas and a positive tubular radius rho. Choose a smooth cutoff chi supported in |s|<rho/2 and equal to one near s=0. In tubular coordinates x+s nu0(x), define
E(g)(x+s nu0(x))=chi(s)g(x)nu0(x),
and set E(g)=0 off the collar. Choose R so the closed collar and D0 lie strictly inside B_R. The linear extension E is supported away from S_R and has bounds
||E(g)||_{C^j} <= C_{E,j}||g||_{C^j(Gamma0)}, 0<=j<=6,
with analogous Holder bounds. All extension constants concern one fixed smooth collar.

Set Tg=Id+E(g). Require ||D E(g)||op,infinity <= 1/4. For all x,y in R³, the mean-value integral gives
(3/4)|x-y| <= |Tg(x)-Tg(y)| <= (5/4)|x-y|.
Tg is onto: for every y, x -> y-E(g)(x) is a contraction with contraction constant 1/4. Thus Tg is a global diffeomorphism, equals identity near and beyond S_R, and maps the full exterior homeomorphically to the full exterior of Dg. This proves safety without a separate componentwise construction.

Write M_g=DTg, c_g=det M_g, A_g=c_g M_g^{-1}M_g^{-T}. The singular values of M_g lie in [3/4,5/4], so
27/64 <= c_g <=125/64,
(1/4)|xi|² <= xi dot A_g xi <=4|xi|².
If ||D E(g)||,||D E(l)||<=1/4, elementary determinant and inverse identities yield the convenient overestimates
||c_g-c_l||infinity <=8||D E(g-l)||infinity,
||A_g-A_l||infinity <=32||D E(g-l)||infinity.                 (2.1)
Indeed det has derivative det(M)tr(M^{-1}delta M), bounded by 8||delta M|| in this set, and
M^{-1}-N^{-1}=M^{-1}(N-M)N^{-1},
with inverse norms <=4/3. Combining the two inverse factors and determinant gives a bound below32.

Differentiating the same finite rational matrix formulas gives uniform W^{5,infinity} bounds for A_g,c_g when ||g||C6<=1, and Lipschitz W^{j,infinity} difference bounds by C||g-l||C^{j+1}, j<=5. The denominators are bounded away from zero by the determinant estimate; no infinite-order geometric norm occurs.

The surface area density and normal are
J_g=|cof(M_g)nu0|,     nu_g composed with Xg=cof(M_g)nu0/J_g.   (2.2)
The two tangential singular values show 9/16<=J_g<=25/16. Formulas (2.2), their derivatives, and the induced inverse metric give uniform C⁵ bounds for J_g and the pulled normal, and C⁴ bounds for curvature. Thus conclusion6 follows. Bounds at first order for a,b only need fixed nu0 and these formulas.

## 3. The exact outgoing sphere operator and the reference inverse

Let Omega0=B_R minus closure(D0), V={v in H¹(Omega0):v|Gamma0=0}. The full exterior is connected; Omega0 is connected because excursions of an exterior path outside B_R can be replaced by paths in the obstacle-free spherical collar.

For spherical harmonic degree l, let h_l be the outgoing spherical Hankel function. Its elementary finite expression is
h_l(z)=e^{iz} sum_{j=0}^l i^{j-l-1}(l+j)!/[2^j j!(l-j)!] z^{-j-1}.
Substitution in the radial Helmholtz ODE proves it and its outgoing leading term. For real positive z, h_l(z) does not vanish because the real and imaginary solutions have Wronskian 1/z². Hence the exact exterior spherical DtN operator is
T_k Y_lm = t_l Y_lm,       t_l=k h_l'(kR)/h_l(kR).           (3.1)
It is a bounded H^{1/2}(S_R)->H^{-1/2}(S_R) map.

Here are the high-degree facts needed for the Fredholm proof, rather than a nonresonance assumption. Factor
h_l(z)=-i(2l-1)!! z^{-l-1} e^{iz} B_l(z),
B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{j=0}^{m-1}2(l-j)/(2l-j).
On a fixed complex disk, the product is bounded by1, and its difference from1 is at most m(m-1)/(2l); the omitted tail is bounded by m²/l. Summing m²|z|^m/m! and using Cauchy estimates gives B_l=e^{-iz}+O(1/l), with every fixed number of z derivatives. Thus
t_l=-(l+1)/R+O(1/l).
Consequently T_k-T_0 is compact H^{1/2}->H^{-1/2}, where T_0 Y_lm=-(l+1)Y_lm/R. The compactness follows directly by truncating spherical degrees: the weighted operator-norm tail tends to zero.

The form
a_ref,0(v,w)=integral_Omega0 grad v dot grad conjugate(w)
             + sum_lm (l+1)/R (gamma_R v)_lm conjugate((gamma_R w)_lm)
is coercive on V. For the lower bound, a hypothetical sequence of H¹ norm1 with form values tending0 has an L²-convergent subsequence; gradients tend0, so the limit is constant on the connected domain, and zero outer trace makes it zero, a contradiction. Compact H¹->L² follows from fixed smooth chart extension and Fourier truncation on a fixed cube. Trace boundedness follows from the fixed-chart half-space Fourier trace inequality.

The form
a_0(v,w)=integral_Omega0(grad v dot grad conjugate(w)-k²v conjugate(w))
           - <T_k gamma_R v,gamma_R w>                     (3.2)
is a compact perturbation of this coercive form. Its associated map mathcal A_0:V->V* is Fredholm of index zero. This is the elementary I+compact alternative obtained after identifying V with V* by the coercive form; finite-rank approximation gives index zero.

Its kernel is zero. Complete a kernel field outside S_R by its full outgoing harmonic series. The imaginary part of (3.2) gives
sum_lm Im(t_l)|(gamma_R v)_lm|²=0,
while the Wronskian gives Im(t_l)=1/[kR²|h_l(kR)|²]>0.
All coefficients vanish. The field is zero in the outer collar and then throughout the connected exterior by analytic continuation for the constant-coefficient Helmholtz equation. For example e^{kt}v(x) is harmonic in one extra variable, so harmonic interior analyticity suffices. Therefore mathcal A_0 is a bounded isomorphism. Put
M0=||mathcal A_0^{-1}||_{V*->V}<infinity.                   (3.3)

This proof has no exclusion of an interior Dirichlet eigenfrequency. It retains all components, every spherical harmonic and the complete radiation condition.

## 4. Uniform inverse in operator norm

Pulling the Helmholtz variational problem back by Tg gives
a_g(v,w)=integral_Omega0(A_g grad v dot grad conjugate(w)-k²c_g v conjugate(w))
          - <T_k gamma_R v,gamma_R w>.                    (4.1)
The outer term is EXACTLY unchanged, since Tg is identity near S_R. Use the H¹ norm on V. Equation(2.1) proves
||mathcal A_g-mathcal A_l||_{V->V*}
 <= C_A||g-l||C1,      C_A=(32+8k²)C_{E,1}.              (4.2)
Shrink epsilon to satisfy
epsilon<=1, C_{E,1}epsilon<=1/4, M0 C_A epsilon<=1/2.      (4.3)
Also retain the fixed collar requirement. Then
mathcal A_g^{-1}=(I+mathcal A_0^{-1}(mathcal A_g-mathcal A_0))^{-1}
                 mathcal A_0^{-1},
||mathcal A_g^{-1}||<=2M0.                               (4.4)
For any g,l in the ball the resolvent identity gives
||mathcal A_g^{-1}-mathcal A_l^{-1}||
 <=4 M0² C_A ||g-l||C1.                                 (4.5)
These are actual operator-norm estimates. Compactness of the graph ball, continuity on a noncompact set or a pointwise-in-g inverse assertion is not used.

The coefficient maps are analytic in a C¹ neighborhood because determinant is polynomial and matrix inversion is its convergent Neumann series. The inverse in (4.4) is analytic there as well. This supplies parameter differentiability in the same fixed Banach spaces.

## 5. Boundary lifting, whole outgoing solutions and full far fields

There is a fixed bounded right inverse L:H^{1/2}(Gamma0)->H¹(Omega0) of the inner trace, supported in the inner collar and zero near S_R. For completeness, on a flat half-space chart a lift of b has tangential Fourier transform e^{-t sqrt(1+|xi|²)} b-hat(xi). Integrating the squared function and all first derivatives in t bounds its H¹ norm by C integral sqrt(1+|xi|²)|b-hat|². Fixed charts, a partition of unity and a collar cutoff give L. The same construction gives the usual fixed finite-order trace estimate used below.

For b0 in H^{1/2}(Gamma0), define
W_g b0=Lb0-mathcal A_g^{-1}(a_g(Lb0,.)).
Then W_g b0 has trace b0, solves (4.1) against every member of V and has exact outgoing sphere relation. The physical field is W_g b0 composed with Tg^{-1} in B_R and its outgoing spherical completion outside. Uniqueness follows from the same reference-space invertibility (or physical exterior uniqueness). Equations(4.2)-(4.5) give
sup_g ||W_g||_{H^{1/2}->H¹}<infinity,
||W_g-W_l||_{H^{1/2}->H¹}<=C||g-l||C1.                   (5.1)

The completion is not a truncation. On R<=r<=L, the Hankel factorization in Section3 bounds
|h_l(kr)/h_l(kR)|<=C_L(R/r)^{l+1},
|partial_r(h_l(kr)/h_l(kR))|<=C_L(l+1)(R/r)^{l+1}.
The finitely many low degrees are absorbed into C_L. Integrating radially shows the H¹ norm on each finite annulus is bounded by C_L times the H^{1/2} sphere-trace norm. This proves the whole-outgoing local H¹ assertion. No global unweighted H¹ integrability at infinity is claimed.

If gamma_R w=sum b_lm Y_lm, its normalized far field has coefficients
4pi (-i)^{l+1} b_lm/[k h_l(kR)].                         (5.2)
The inverse denominator decays faster than every power of l by Section3. Thus the fixed sphere trace-to-far-field operator is bounded H^{1/2}(S_R)->H^r(S²) for every fixed r. Compose it with gamma_R W_g to obtain conclusion4, including operator-norm Lipschitz continuity.

For the actual coefficient-one plane, the pulled total field Z_g=U_g composed with Tg belongs to V and solves
a_g(Z_g,v)=<partial_r p_d-T_k p_d,gamma_R v>.             (5.3)
The right-hand side is independent of g. It is finite at every fixed k, and (4.4) gives a uniform H¹ bound. Since Tg is identity on the outer sphere, the scattered trace there is gamma_R Z_g-p_d. Equations(4.4), (5.2) and(5.3) prove the claimed analytic far-field dependence without imposing radiation on the total field.

The same construction with p_theta=e^{-iktheta dot x} gives the reciprocal testing total field. All its fixed finite theta derivatives satisfy the same equation with differentiated forcing. On the fixed sphere, those incident derivatives and their spatial derivatives are bounded uniformly for theta in S². Consequently the H¹ bounds are uniform in theta and in any fixed finite number of theta derivatives.

## 6. Uniform H^{1/2} pullback and multiplication

Choose the spectral Sobolev norms associated with I-Delta_Gamma on each complete compact surface. At L², change of variables gives
||b||²_{L²(Gamma_g)}=integral_Gamma0 |P_g b|² J_g dS0.
At H¹, the same formula with the induced inverse metric bounds the norm above and below by fixed multiples of ||P_g b||H1. The metric singular values and J_g bounds in Section2 make these constants independent of g. The argument is componentwise within one finite atlas and sums every component.

Here is an explicit interpolation argument that gives exactly exponent1/2. For the Hilbert pair (L²,H¹), define the squared quadratic K-functional by inf_{u=v+w}(||v||²L2+t²||w||²H1). In a Laplace eigenbasis with weights mu_j=1+lambda_j its value is
sum_j [t²mu_j/(1+t²mu_j)]|u_j|².
Integrating t^{-1}K(t,u)² dt/t gives (pi/2)sum_j mu_j^{1/2}|u_j|². Thus the interpolation norm is exactly a fixed constant times the spectral H^{1/2} norm. A linear isomorphism uniformly bounded at both endpoints and with uniformly bounded inverse is uniformly bounded on this interpolation norm: apply the endpoint bounds to each decomposition and take the infimum, then integrate. This proves conclusion1.

Multiplication by a W^{1,infinity} scalar is bounded at L² and H¹ by the product rule, hence on H^{1/2} by the same argument:
||ab||H1/2 <= C||a||W1,infty ||b||H1/2.                   (6.1)
Duality gives the analogous multiplier bound on H^{-1/2}. This proof needs only first derivatives of the multiplier. It does not assume H^{1/2} embeds in L-infinity.

Equivalently one may use the local fractional double-integral norm with kernel |x-y|^{-3}; Tg's uniform bilipschitz estimates and the two area factors give its uniform equivalence directly. The interpolation derivation also confirms compatibility with the spectral convention used in C089.

## 7. The DtN map: density, sign and operator continuity

Use the complex dual pairing linear in its distribution argument and conjugate-linear in its test argument. Define the weighted pulled conormal map C_g by
<C_g b0,psi0> = -a_g(W_g b0,L psi0).                    (7.1)
The minus sign comes from the fact that the truncated exterior's outward normal on the inner wall is -nu_g; the lift has no outer trace. The value is independent of the chosen lift: two lifts differ by an element of V, and W_g solves the homogeneous weak equation against V.

For smooth data, Green's formula and the area change identify
C_g b0 = J_g P_g(Lambda_g P_g^{-1} b0).                  (7.2)
Equation(7.1), the form bound and(5.1) prove
||C_g||_{H1/2->H-1/2}<=C,
||C_g-C_l||_{H1/2->H-1/2}<=C||g-l||C1.                (7.3)
The scalar pullback of the DtN output is therefore
tilde Lambda_g=J_g^{-1}C_g.
Multiplication by J_g^{-1} on H^{-1/2} is uniformly bounded by(6.1), and its multiplier-norm difference is O(||g-l||C2), because J uses first geometric derivatives and its W¹ difference uses second ones. Thus
||tilde Lambda_g||<=C,
||tilde Lambda_g-tilde Lambda_l||<=C||g-l||C2.           (7.4)
Together with the uniform trace/pullback norms, this proves the actual
Lambda_g:H^{1/2}(Gamma_g)->H^{-1/2}(Gamma_g)
bound uniformly in g. Formula(7.2) specifies which distribution pullback is meant and prevents accidental omission of surface area.

## 8. Finite-order boundary regularity, with its uniform mechanism

We now prove the finite estimate actually used for q and K, rather than infer it from C-infinity regularity at each basepoint. Fix nested collars N3 compactly inside N2 compactly inside N1, all meeting Gamma0 and all away from S_R. For every pulled homogeneous-inner-trace solution z of
-div(A_g grad z)-k²c_g z=f
near Gamma0, local boundary regularity gives
||z||H4(N3)<=C(||f||H2(N1)+||z||H1(N1)),               (8.1)
where C depends only on uniform ellipticity, the W^{3,infinity} coefficient bounds, the fixed charts and collar gaps. For solutions with f=0 it reduces to C||z||H1. A finite partition of unity covers the whole wall.

Here is the finite proof of(8.1). Flatten only the FIXED Gamma0. The transformed coefficient matrices have the same uniform ellipticity and W³ bounds up to fixed chart constants; the trace on the flat face is zero. At the H² step, test the weak equation with
-delta_{-h,a}(chi² delta_{h,a}z)
for each tangential direction a. Discrete integration by parts puts the leading term in the positive form integral chi² A grad(delta_h z) dot grad(conjugate(delta_h z)). The coefficient commutator is bounded by ||D A||infinity||grad z||L2||chi grad(delta_h z)||L2, and cutoff terms by C||z||H1 times the same quantity plus C||z||²H1. The f term is controlled by ||f||L2||grad(chi² delta_h z)||L2, using ||delta_{-h}v||L2<=||partial_a v||L2. Cauchy's inequality absorbs half the leading term. Passing h->0 gives all second derivatives with a tangential index. Expanding the PDE then gives
A_33 partial_33 z = -f - sum_{(i,j) not=(3,3)} A_ij partial_ij z
                   - sum_{i,j}(partial_i A_ij)partial_j z - k² c z,
up to the harmless overall sign convention for f. Since A_33 is uniformly positive, the remaining second normal derivative is controlled. This proves the H² estimate with f in L².

For order3, tangentially differentiate the equation once. The differentiated function still has zero boundary trace. Its source is the tangential derivative of f together with commutators div((partial_a A)grad z), and differentiated lower-order terms; these are in L² after the H² step when f is in H¹ and A in W². Applying the H² estimate gives all order3 derivatives containing a tangential index. Differentiate the displayed normal-solving equation once in the normal direction to obtain the remaining pure-normal derivative, using f in H¹, A in W², and already controlled terms.

For order4, repeat with two tangential derivatives. Commutators are sums of D^gamma A D^{3-gamma}z before the final divergence, with at most three derivatives of A and at most three already controlled derivatives of z in the L² source; equivalently first differentiate the order3 equations once tangentially. Apply H² to the double tangential derivative. This controls order4 derivatives with at least two tangential indices. Apply one normal derivative to the normal-solving equation already differentiated once tangentially to obtain derivatives with exactly one tangential index. Apply two normal derivatives to the original normal-solving equation last; all mixed derivatives on its right were just obtained. The remaining coefficient/source terms use at most A in W³ and f in H². This gives the pure fourth normal derivative. Cutoffs are taken on successively smaller collars; their fixed derivative bounds enter C. Approximation by smooth functions and the difference-quotient estimates justify each derivative step. This proves(8.1) with only FINITELY many coefficient derivatives.

For Z_g from(5.3), f=0 and the H¹ bound is uniform, so
sup_g ||Z_g||H4(N3)<infinity.                            (8.2)
Exactly the same reasoning applies to every fixed finite theta derivative of Z_g^theta, uniformly in theta.

We also need norm continuity, not just bounds. Let z=Z_g-Z_l. Its boundary trace is zero and
-div(A_g grad z)-k²c_g z
 = div((A_g-A_l)grad Z_l)+k²(c_g-c_l)Z_l.                (8.3)
Signs do not affect the estimate. On a slightly larger collar, Z_l has the uniform H⁴ bound. By the product rule the right side has H² norm at most C||g-l||C4, since A differences use at most three derivatives and hence at most four of g-l. Equation(4.5) already gives ||z||H1<=C||g-l||C1. Applying(8.1) to(8.3), with one more fixed nested collar, yields
||Z_g-Z_l||H4(N3)<=C||g-l||C4.                          (8.4)
The same proof works uniformly for reciprocal test fields and their theta derivatives. There is no assumption that the C^{6,1/2} ball is compact.

## 9. Actual q and reciprocity kernel

On Gamma0,
P_g q_g=(nu_g composed with Xg) dot M_g^{-T} grad Z_g|Gamma0.   (9.1)
The fixed trace theorem maps H³ volume gradients to H^{5/2}(Gamma0); it follows in a flat chart from the one-dimensional trace estimate at each tangential frequency and integration, and fixed smooth charts preserve it. Multiplication by the uniformly C³ coefficients in(9.1) is bounded on H^{5/2}: integer product estimates at H² and H³ followed by the same interpolation argument suffice. Thus(8.2) gives a uniform H^{5/2} norm of P_g q_g.

On a two-dimensional compact surface H^{5/2} embeds in C^{1,beta} for every beta<1/2. In a chart this is proved by Fourier Cauchy-Schwarz applied to first derivative differences, using |e^{ixi dot x}-e^{ixi dot y}|<=C_beta |xi|^beta |x-y|^beta and the integrability of |xi|^{2+2beta}(1+|xi|²)^{-5/2} in two dimensions when beta<1/2. It also bounds the undifferentiated function and its first derivatives. Hence the claimed C¹ bounds are consequences of a finite H⁴ estimate.

Equation(8.4), coefficient differences and the same trace/product/embedding argument prove C¹ Lipschitz continuity in g under C⁴ changes. For the reciprocal field replace p_d by p_theta throughout; its uniform forcing bounds were proved in Section5. Thus the same conclusion holds for K_g(theta,.) uniformly in theta, with its fixed finite theta derivatives.

The exact reciprocity representation has POSITIVE kernel K_g in the present normalization:
F_g b(theta)=integral_Gamma_g b(y)K_g(theta,y)dS_y.        (9.2)
To check both normalization and sign, put P=e^{-iktheta dot y} and U^theta=P+s^theta. Exterior Green representation with material-outward nu gives
F_g b(theta)=integral_Gamma_g[b partial_nu P-P partial_nu w].
The outgoing Green identity between w=E_g b and s^theta has zero infinity term. Since s^theta|Gamma=-P, it says
integral_Gamma_g[b partial_nu s^theta+P partial_nu w]=0.
Adding proves(9.2). It is a complex bilinear integral; no conjugation is hidden in K. If one writes it as a Hilbert-space duality pairing, the conjugate of the kernel is placed in the test slot.

After pullback,
F_g P_g^{-1}b0(theta)
 =integral_Gamma0 b0(x) [P_g K_g(theta,.)](x) J_g(x)dS0. (9.3)
The kernel, its first surface derivatives and its area density are uniformly controlled. The formula holds for smooth b first and extends by continuity to the relevant Sobolev pairings. For a term involving Lambda and a smooth multiplier, use H^{-1/2}-H^{1/2} duality; one must not assert that the pointwise product of two H^{1/2} functions lies in H^{1/2}.

## 10. What this gives for the critical second response

This section is a consequence, not a replacement for A1's moving-coordinate derivation. At a fixed actual basepoint with purely current-normal real velocities eta1,eta2, the actual second trace is
eta1 Lambda_g(eta2 q_g)+eta2 Lambda_g(eta1 q_g)
 +H_g q_g eta1 eta2.
By(9.2), each DtN term is bounded in every observation direction by
||K_g(theta,.)eta1||H1/2
 ||Lambda_g(eta2 q_g)||H-1/2
 <= C||eta1||H1/2||eta2||H1/2.
The curvature term is bounded by C||eta1||L2||eta2||L2. Uniformity follows from the proved multiplier/DtN bounds. Integrating over the finite sphere measure gives the uniform L²(S²) bilinear estimate.

For the original fixed graph coordinates at nonzero g, the velocity is generally not current-normal. A1's separately derived trace retains the tangential component and the straight-path acceleration. The coefficients provided by this module make its integral of eta b dot grad eta legitimate:
integral_Gamma_g 2K q a eta b dot grad eta
 =-integral_Gamma_g div_Gamma_g(K q a b) eta².
Each component is closed and all are retained; no boundary term is dropped. The divergence coefficient is uniformly bounded by Sections2 and9. This is the exact analytic input needed by that derivation, not an independent assertion that the fixed-normal formula may simply be integrated at moving basepoints.

## 11. Hostile tests and scope restrictions

**Interior resonance:** k may be any fixed positive number, including an interior Dirichlet eigenfrequency. Sections3-4 use the full outgoing sphere DtN and its strictly positive imaginary mode values, not a globally inverted single-layer trace.

**Multiple components and remote feedback:** one ambient diffeomorphism maps the entire obstacle and one variational problem is solved on its entire connected exterior. All components occur in V, the conormal pairing and reciprocity integral. No diagonal/componentwise surrogate replaces Lambda.

**Total versus outgoing fields:** U_g and U_g^theta are total fields. Their scattered parts and all Euler shape derivatives are outgoing. Equation(5.3) retains the incident forcing on the exact sphere. There is no standing-wave replacement.

**High oscillation:** take any smooth chart-supported g_n=A_n chi cos(n s1) with ||g_n||C6,1/2<epsilon; for example choose A_n=c n^{-7}, after controlling the fixed cutoff. The estimates use only the bounded finite C6,1/2 norm, so the same constants apply for all n. A control h is not estimated by its C6 norm in the critical bilinear estimate; that high norm restricts geometry, while the response bound uses H^{1/2}. No amplitude-only conclusion is drawn.

**Area and duality:** J_g is present in(7.2) and(9.3). The unweighted pulled Lambda needs multiplication by J_g^{-1}; its continuity is stated in C² for that reason. Pairing K eta with Lambda(eta q) uses a conjugated test slot if a sesquilinear convention is chosen.

**q zeros:** every use of q is multiplication. No division by q or assumption that q is pointwise nonzero is needed.

**Constants near poor geometries:** M0 can be large. Epsilon in(4.3) then becomes correspondingly small. The theorem does not say that support/reach bounds alone provide a global uniform inverse.

**Topology:** only actual smooth graph obstacles are asserted. Bilinear extension to H^{1/2} does not define obstacles for arbitrary rough controls or preserve their topology.

**Optical and optimization claims:** no conclusion on the sign of a residual-projected energy Hessian, no actual right inverse, and no contraction direction follows from this forward estimate.

## 12. Dependencies, source status and relation to known results

The whole fixed-domain sphere/Hankel/Fredholm construction is a REUSED dependency, reproduced with its proof above. It was read in the complete designated C089 source:
input/C089/phase083/SUBMITTED_PROOF_REQ1.md, Appendix F, lines96-164 in this supplied copy.
The source's fixed-domain existence is not substituted for the new explicit uniform neighborhood bound.

C089's A1_COMPLETE_SELECTED_PROOF.md, complete SELECTED_FOUNDATION module, supplies the same positive reciprocal identity and the full actual Euler trace. AMPLITUDE_NORM_PROOF.md was read in full; its s<1/2 obstruction remains unchanged and does not refute the present critical estimate. The retained verifier response concerns only the frozen C089 A-E and is not evidence that this module has been independently verified.

Primary sources actually obtained inside this author's directory:
* Costabel–Le Louer, paper_id=CLL2012-PartI, arXiv:1105.2474v2, theorem_id=Theorem4.5 and Corollary4.6; full theorem statements, the pseudo-homogeneous definitions, deformation/pullback conventions and complete relevant proofs were read. Its theorem4.5 says: if the pulled kernels and their derivatives through order p+1 are pseudo-homogeneous of the same class -m and pointwise C^{p+1} Gateaux, the pulled boundary integral operator is C^p Gateaux from the smooth deformation set to L(H^s,H^{s+m}), with derivative obtained by differentiating its kernel. Corollary4.6 applies this for kernels G(x_r-y_r), with G smooth away from0 and pseudo-homogeneous of class -m, giving C-infinity Gateaux differentiability and first kernel derivative (xi(x)-xi(y)) dot grad G(x-y)+G(x-y)div_Gamma xi(y). Its acoustic example includes e^{ik|z|}/(4pi|z|). These are the source's SMOOTH Frechet deformation topology statements. They corroborate the standard nature of the mechanism; this proof does not invoke them to infer the explicit C^{6,1/2} all-basepoint estimate without finite-order bounds.
* Bao–Ma–Lai–Li, paper_id=BMLL2025-preprint-v2, arXiv:2501.03719v2, theorem_id=Theorem3.3 and Section5.1; complete Dirichlet recurrence proof and local differential-form definitions were read. The paper treats smooth obstacle deformations, uses a fixed transparent sphere and derives recursive boundary data for higher derivatives. For scalar sound-soft scattering Section5.1 writes the second trace in directional-derivative form, including total incident-plus-scattered contributions. The paper's flow-based coordinate conventions must be translated before a straight normal-graph Hessian is used. No printed critical H^{1/2}-squared uniform neighborhood bound was located in the examined relevant material. This is not an exhaustive novelty determination. The final published version DOI10.1137/25M1723645 was not obtained and is not assumed identical to the preprint.
* Kress–Paivarinta, paper_id=KP1999, DOI10.1137/S0036139997332257: the SIAM abstract page is accessible; the attempted fulltext request failed. Only bibliographic/abstract context was checked. No theorem from this unavailable fulltext is used as a premise or excluded as a possible prior source of the estimate.

Native search requests and actual responses are preserved in native_search_001.json and native_search_002.json. The first query returned irrelevant results, none imported. Web retrieval and source limitations are preserved separately. No claim of novelty is made: the fixed-base critical bound is a direct standard duality corollary. The moving neighborhood result is a careful finite-regularity synthesis of standard forward and shape calculus, with its transport terms accounted for by the companion derivation.

## 13. First open arrow and reproducibility

There is no unproved implication claimed inside this author-complete local foundation module, subject to independent checking of the displayed derivation. The first open PHYSICAL arrow beyond it is:
for an actual nonzero two-obstacle residual R, find admissible real whole-wall controls that reduce that specific complete residual by a fixed fraction with a sufficiently small H^{1/2} cost and simultaneously remain in the high-regularity safe neighborhood.

This theorem proves no such direction, no quantitative controllability, no cumulative path regularity, and no non-diagonal equal-data limit. The original unrestricted alternative A/B remains unresolved.

Reproduction requires reading the exact proof and checking the finite algebra/energy/duality steps; no scattering simulation, sampled fit or unvalidated numerical output is a premise. The downloaded primary PDFs and their existing-Poppler extracted texts are under downloads/. The actual pypdf import failure is documented; no runtime or package was installed or changed. Every output is confined to this A2 directory, apart from the explicitly authorized append-only native memory records.

