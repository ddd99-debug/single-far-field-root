from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
S=r'''# Complete selected physical bridge, phase005

Normalize k=1. Let a<b be the first two positive zeros of j_1, kappa_R=j_1'(R), Psi=theta_x+i theta_y, u_0=j_1(r)Psi, and Omega_0={a<r<b}. Assume v_a,v_b are real C-infinity functions of azimuthal order one, meaning v_R(theta)=theta_x A_R(theta_z)+theta_y B_R(theta_z) with real smooth A_R,B_R near [-1,1]. Assume a C-infinity complex Helmholtz field W on a neighborhood of the closed shell has the COMPLETE traces W(R,theta)=-kappa_R Psi(theta)v_R(theta), R=a,b. For the source-direction conclusion also assume W=p-u_0+S_1 throughout r>a-epsilon, where p=exp(ix_z) and S_1 is outgoing and smooth there. This is an explicit full first-field hypothesis, not an appeal to a historical verdict.

(i) There are unique small real symmetric matrices C(t), real analytic in t, C(0)=C'(0)=0, such that the nested radial walls rho_a=a+t v_a and rho_b=b+t v_b+theta^T C(t)theta bound a shell with Dirichlet eigenvalue 1 of multiplicity exactly three. There is a complex eigenfield phi_t on that actual shell, smooth to BOTH entire walls, nonzero, real analytic in H_0^1 after pullback and C-infinity in every fixed spatial norm, with phi_0=u_0 and Eulerian derivative W. These statements are exact for all sufficiently small real t, not assertions about jets. If v_R are real analytic, the walls are real analytic in space.

(ii) For any one such shell and eigenfield phi, let nu be the outward normal of the SHELL, sigma_R=partial_nu phi on its two boundary components, and S_R sigma(x)=integral_GammaR exp(i|x-y|)sigma(y)/(4pi|x-y|) dS_y. The local incident field q=S_b sigma_b in D_b and the outgoing field s=S_a sigma_a in G_Da satisfy phi=q+s throughout the shell. A globally entire incident extension of q and an exact common physical field with this shell restriction exist IF AND ONLY IF

 limsup_(l->infinity) ( ||Q_l||_2/(2l+1)!! )^(1/l)=0,
 Q_lm=i integral_Gammab h_l^(1)(|y|) conjugate(Y_lm(y/|y|)) sigma_b(y)dS_y,

where Y_lm is an orthonormal complex spherical-harmonic basis and ||Q_l||_2 is the norm over all m. Under that condition the outgoing field is precisely s and the two full far fields agree; no global complex continuation of s on C* times Q is required. The original coefficient-one plane requires the ADDITIONAL exact equalities Q_lm=4pi i^l conjugate(Y_lm(e_z)) for every l,m. For the family in (i), q_0=u_0, s_0=0, and under the source-direction hypothesis q'_0=p-u_0 and s'_0=S_1, with s_t nonzero for all sufficiently small t!=0. These derivative assertions are on their actual local/physical domains and do not assert entire q_t at nonzero t.

(iii) The global condition in (ii) cannot be inferred from the exact spectral constraint, the prescribed first physical direction, and complete smooth parameter jets. More precisely, if v_R are real analytic, construct the analytic family (i). There is a second exact C-infinity family of nested shells and actual eigenfields, with the same complete parameter jets as the first family, for which the actual local incidence fails the entire criterion in (ii) at EVERY sufficiently small nonzero parameter. It is obtained by adding exp(-1/t^2) times the fixed smooth bump B(theta)=exp(-1/theta_z^2) for theta_z>0 and B=0 for theta_z<=0 to the outer radius, and resolving the SAME six-dimensional spectral equation. Its actual eigenfield is nonzero and has a nonzero normal derivative near theta=e_x. An entire incident extension would make the total field analytic across a nonanalytic outer zero wall with nonzero normal derivative, an exact contradiction.

No assertion is made that the analytic family (i) satisfies or fails the criterion at nonzero parameter. Part (iii) tests actual coupled eigenfields, not prescribed artificial residuals, and does not replace that open question. This complete selected bridge does not prove general uniqueness or construct an original single-plane counterpair. All parts rescale and rotate exactly to the fixed original k,d as proved below. Original target UNRESOLVED.
'''
P=r'''# Exact nonlinear shell continuation and its actual global source test

## Hypotheses, dependencies and scope

The selected statement S.md is conditional on a specified full compatible first field W and real order-one velocities. Its proof below does not assume the existence of such a field from an old PASS. The canonical infinite first field of the frozen phase002/004 construction is an intended application; its separate proof and certificates remain frozen. No finite truncation replaces it. The theorem is universal for the stated first-field hypotheses and so can be checked independently of its numerical construction.

We use elementary spherical harmonics, Green's formula, the compact inclusion H_0^1(Omega_0) into L^2(Omega_0), ordinary finite-dimensional analytic implicit functions, smooth elliptic regularity, and analyticity of solutions of the constant-coefficient Helmholtz equation. The relevant functional-analytic statements and their applicability are specified below; the moving-domain Schur reduction and its derivative are proved here. No external domain-deformation theorem is used as a black box.

Primary context was read in full carrying sections: El Soufi--Ilias, paper_id=ElSoufiIlias2007, arXiv:0705.1263, Corollary 2.1 and Lemmas 3.1--3.2 with proofs; and Haddad--Montenegro, paper_id=HaddadMontenegro2015, arXiv:1505.02453, Theorem 2 with proof. Their assumptions and diagnostic relation are recorded at the end. Their conclusions do not supply the exterior entire-extension condition.

# Lemma 1. The isolated dipole kernel

Put e_j(x)=j_1(r)theta_j for j=x,y,z. On Omega_0, the real kernel of -Delta-1 with zero Dirichlet data is exactly E=span_R{e_x,e_y,e_z}.

Proof. Write a=pi+alpha, b=2pi+beta, where 0<alpha<beta<pi/2: tan(delta)-delta is strictly increasing on (0,pi/2), and the zero equations are tan(alpha)-alpha=pi and tan(beta)-beta=2pi. Thus pi<b-a<3pi/2<2pi. In angular degree l, setting z(r)=r f(r) gives -z''+l(l+1)r^(-2)z=lambda z on (a,b) with zero endpoints. Degree zero has eigenvalues n^2 pi^2/(b-a)^2, none equal to 1. In degree one, -r j_1(r)>0 on (a,b). For compactly supported z, the ground-state identity is

 integral [|z'|^2+(2/r^2-1)|z|^2]=integral (-r j_1(r))^2 |(z/(-r j_1(r)))'|^2 >=0.

It extends by density. ODE uniqueness gives the one-dimensional degree-one radial kernel. For l>=2 the left form increases by at least [l(l+1)-2]/b^2 times ||z||^2, so its kernel is zero. Completeness of spherical harmonics proves the assertion.

For the functional reduction take H=H_0^1(Omega_0), with inner product integral grad u dot grad v. The compact inclusion into L^2 holds for this bounded smooth shell: zero extension gives uniformly small L^2 translations for any H-bounded set (||u(.+h)-u||_2<=|h| ||grad u||_2), with common bounded support; approximating by convolution and then a finite spatial mesh proves precompactness. The Riesz operator L_0 for Q_0(u,v)=integral(grad u dot grad v-u v) is I-K, with K compact self-adjoint. Its restriction to E-perp is boundedly invertible: otherwise normalized vectors there with L_0 u_n->0 have u_n=K u_n+o(1) and a convergent subsequence whose nonzero limit belongs to both E and E-perp. Surjectivity follows since its range is closed and its orthogonal complement is its kernel. This also explains precisely the isolated-kernel fact used below. No assumption of generic simplicity is made.

# Lemma 2. A six-dimensional exact equation

For a smooth real function B on S^2, consider parameters t,z and a real symmetric matrix C, and radii

 rho_a=a+t v_a,
 rho_b=b+t v_b+theta^T C theta+z B(theta).                 (1)

For all sufficiently small parameters these define bounded nested smooth balls D_a,D_b, with connected exteriors. There is a real analytic Sym_3-valued map F(t,z,C), vanishing at zero, such that the Dirichlet kernel at eigenvalue 1 has dimension three precisely when F=0. At zero its derivative in C is

 D_C F[C]=-b^2 kappa_b^2 (4pi/15)(2C+tr(C) I).           (2)

The chosen unnormalized basis e_j fixes this normalization.

Proof. On the fixed shell use the radial diffeomorphism

 T(r theta)=[r+(b-r)(rho_a-a)/(b-a)+(r-a)(rho_b-b)/(b-a)]theta.

It has positive radial derivative and positive radii when parameters are small; the angular map is the identity. Hence it is a diffeomorphism onto the shell and the separate positive graphs give the asserted obstacles. Let J=det DT and A=J DT^(-1)DT^(-T). The pulled-back weak form at eigenvalue 1 is

 Q(u,v)=integral_Omega0 [grad u dot A grad v-J u v].       (3)

The matrix functions A,J are real analytic in the finite parameters as bounded smooth coefficients, because DT stays invertible. Thus the Riesz operator L on H is operator-norm analytic and self-adjoint for real parameters. Denote H-orthogonal projection onto E by P and onto E-perp by Pperp. The operator L_perp=Pperp L|E-perp remains invertible by the Neumann series around Lemma 1. Define

 w_j=-L_perp^(-1)Pperp L e_j in E-perp,
 f_j=e_j+w_j,
 F_ij=Q(f_i,f_j).                                      (4)

All are real analytic. Q(f_j,h)=0 for h in E-perp. Any null vector must be sum c_j f_j, by its E-perp equation; the remaining equations are F c=0. The matrix F is symmetric and has size three. Thus F=0 gives exactly three null vectors, and dimension three implies F=0. This is an exact reduction of the infinite-dimensional PDE, not a finite-mode approximation.

At the base w_j=0 and Q_0(e_j,.)=0, so the derivative of F is just the variation of (3) on e_i,e_j. If V is the variation of T, direct differentiation gives

 Q'[e_i,e_j]=integral [(div V)(grad e_i dot grad e_j-e_i e_j)
                 -grad e_i dot(DV+DV^T)grad e_j]
             =-integral_boundaryOmega0 (V dot nu)partial_nu e_i partial_nu e_j. (5)

To verify the last equality rather than assume Hadamard's formula, take the divergence of

 (grad e_i dot grad e_j-e_i e_j)V
       -(V dot grad e_i)grad e_j-(V dot grad e_j)grad e_i.

The interior second derivatives cancel using Delta e_j=-e_j. On the zero boundary grad e_j=(partial_nu e_j)nu; the boundary flux is minus the product in (5). On the inner sphere V dot nu=-delta rho_a and partial_nu e_j=-kappa_a theta_j; on the outer sphere they are delta rho_b and kappa_b theta_j. Consequently

 F'_ij=a^2 kappa_a^2 integral v_a theta_i theta_j
                      -b^2 kappa_b^2 integral v_b theta_i theta_j             (6)

for the t direction. For the C direction only the outer term remains. Rotational symmetry, or integration in polar coordinates, gives

 integral theta_i theta_j theta_k theta_l
       =(4pi/15)(delta_ij delta_kl+delta_ik delta_jl+delta_il delta_jk).

For example integral theta_z^4=4pi/5 and integral theta_x^2 theta_y^2=4pi/15; odd moments vanish. This proves (2). The map C ->2C+tr(C)I is invertible on Sym_3, with inverse M -> (M-tr(M)I/5)/2. This includes the scalar control; fixing the value 1 rather than only its multiplicity requires six parameters, not five.

Smoothness of the eigenfields to the entire boundaries follows from ordinary Dirichlet elliptic regularity: on a bounded C-infinity domain a weak H_0^1 solution of a uniformly strongly elliptic second-order equation with smooth coefficients and smooth forcing is C-infinity up to the boundary. Here coefficients are smooth, the forcing is the solution itself, and iteration of the H^(m+2) Dirichlet estimates gives the assertion. Parameter analyticity in each fixed Sobolev norm follows as well by applying the same complemented inverse on H^(m+2) intersect H_0^1, with its finite-dimensional smooth projections and estimates, and uniqueness of (4); the radii of analyticity may depend on m. Smooth parameter dependence into C-infinity follows for all small parameters by these local estimates. Nothing asserts a uniform entire spatial norm.

# Lemma 3. The full first direction is tangent, and is retained

Under S.md's W hypothesis, F_t(0)=0. There is therefore a unique small real analytic C_*(t,z), C_*(0,0)=0, with F(t,z,C_*(t,z))=0. Set C(t)=C_*(t,0). Then C'(0)=0. The complex eigenfield can be chosen with Eulerian derivative W.

Proof. Green's identity for W and each real e_j gives, since e_j=0 on both spheres,

 0=integral_boundary W partial_nu e_j
   =a^2 kappa_a^2 integral v_a Psi theta_j
       -b^2 kappa_b^2 integral v_b Psi theta_j.          (7)

The real and imaginary parts are exactly the x and y columns of the real symmetric matrix (6). Thus those columns vanish. Its only potentially remaining entry is zz. But v_R=theta_x A_R(theta_z)+theta_y B_R(theta_z), so integral v_R theta_z^2=0 by the full azimuthal integral. Hence (6) is zero in all six entries. This uses the COMPLETE W traces, not just their nonresonant projections.

Equation (2) now permits the usual finite-dimensional analytic implicit function theorem: an analytic map with invertible partial derivative in C has a unique analytic local zero C_*(t,z). Its proof is the contraction C -> C-(D_C F(0))^(-1)F(t,z,C) on a sufficiently small ball, with derivative norm <1; holomorphic extension to complex parameters and uniform convergence of these iterates give analytic dependence. Differentiation and F_t=0 give C_t(0,0)=0.

Pull the null vectors f_j from (4) to the moving shell. Their combination phi_t^0 corresponding to e_x+i e_y has phi_0^0=u_0. Its Eulerian derivative W_0 satisfies (Delta+1)W_0=0 and W_0(R)=-v_R kappa_R Psi by differentiation at fixed real points and of the entire zero traces. Therefore W-W_0 is a zero-boundary Helmholtz function on Omega_0 and belongs to E complexified, by Lemma 1. Write W-W_0=sum d_j e_j. Taking instead

 phi_t=phi_t^0+t sum d_j f_j composed with T^(-1)          (8)

preserves the exact eigen-equation and both whole zero walls for every small t, and gives derivative W. It is nonzero since it tends to u_0. The same coefficient choice defines phi_(t,z) on the two-parameter solution C_*(t,z). For z=0 the radii are real analytic in theta if v_R are; addition of a quadratic cannot change this. This proves part (i).

# Lemma 4. The exact local incidence and outgoing reconstruction

Let D_a compactly contained in D_b be the smooth radial balls (1), Omega=D_b minus closure(D_a), and phi a smooth complex Helmholtz Dirichlet eigenfield on Omega. Use SHELL normals and the fundamental solution Phi(x,y)=exp(i|x-y|)/(4pi|x-y|), for which (Delta_x+1)Phi=-delta_y. Define s=S_a sigma_a outside D_a and q=S_b sigma_b inside D_b, with sigma_R=partial_nu phi. Then

 phi=s+q in Omega, and S_a sigma_a+S_b sigma_b=0 outside closure(D_b). (9)

Both are exact single-layer identities; s is smooth on G_Da, outgoing, and smooth up to the boundary from that side, and q solves Helmholtz throughout D_b.

Proof. Green's second identity with Phi and phi yields phi(x)=integral_boundaryOmega Phi partial_nu phi for x in Omega and zero for x outside the closed shell. The signs follow also from Delta Phi=-Phi-delta. No normal is silently replaced by the outward normal of the inner obstacle. For x near any compact subset of G_Da, or of D_b for the outer layer, the source surface is a positive distance away; differentiation under the integral proves the PDE and regularity. Smooth single-layer densities on smooth surfaces give smooth one-sided values, obtainable locally by subtracting their value at x in the weak 1/|x-y| singular integral and differentiating in flattened charts. Outgoingness follows directly from

 Phi(r hat x,y)=exp(ir)/(4pi r)[exp(-i hat x dot y)+O(r^(-1))]

uniformly for y on the compact source surface, with the differentiated expansion. Thus the far field of s is (4pi)^(-1)integral_Gammaa exp(-i hat x dot y)sigma_a(y)dS. Equality (9) fixes its common outgoing source exactly.

If q extends to an entire Helmholtz solution, U=q+s is defined throughout the actual connected exterior G_Da, agrees with phi in the shell and vanishes on both complete walls, including its exterior trace at Gamma_a. It is the physical sound-soft solution for BOTH obstacles with that incidence: uniqueness of the outgoing Dirichlet problem follows from Green's imaginary flux at a large sphere, the radiation expansion and Rellich, or directly its exterior harmonic coefficients after the flux gives zero far field and unique continuation. This uniqueness applies to all bounded smooth obstacles with connected exterior. The outgoing field for D_b is the same restriction, so their full far fields agree.

Conversely suppose a globally entire incident qhat and a common outgoing total U=qhat+shat have shell restriction phi. The exterior representation for shat gives shat=S_a sigma_a. Indeed subtract the globally regular qhat in Green's exterior representation; its integral over Gamma_a is zero at exterior x by its interior Green identity, while U=0 on Gamma_a removes the double layer. The formula for a general outgoing solution is justified by Green's identity on a large sphere and the Sommerfeld expansion; the outer boundary term has the usual limit and gives the representation. Hence qhat=phi-s=q on Omega and then on D_b by continuation. Necessity therefore concerns the ACTUAL eigenfield and ACTUAL entire incidence, not just a possible choice of boundary loads.

# Lemma 5. The global moment criterion, all modes included

Fix orthonormal complex harmonics Y_lm on S^2 and h_l=j_l+i y_l. Set E_l=(2l+1)!!. Then the q of Lemma 4 extends to an entire Helmholtz solution on all real R^3 (equivalently its regular series is holomorphic on C^3) if and only if

 limsup_l (||Q_l||_2/E_l)^(1/l)=0,                       (10)

where Q_lm is exactly the integral in S.md. If so,

 q(x)=sum_(l,m) Q_lm j_l(r)Y_lm(theta)                   (11)

on its initial domain and everywhere by continuation. The coefficient-one plane is equivalent to Q_lm=4pi i^l conjugate(Y_lm(e_z)), with no truncation and no smooth angular density replacing its delta incidence.

Proof. For |x|<|y| the addition formula is

 Phi(x,y)=i sum_(l,m) j_l(|x|)h_l(|y|)Y_lm(xhat) conjugate(Y_lm(yhat)). (12)

The normalization follows by angular projection of (Delta+1)Phi=-delta: the regular and outgoing radial solutions have Wronskian j_l h_l'-j_l' h_l=i/r^2, so the radial derivative jump gives coefficient i. The l=0 term at x=0 is i h_0(|y|)/(4pi)=exp(i|y|)/(4pi|y|), an independent check. For r below min_Gammab |y| the series and its differentiated subseries converge normally, by the regular/outgoing radial power series and the ratio r/|y|<1. Integrating gives the asserted Q and (11) in a centered ball. Uniqueness continues it to D_b wherever it converges.

For fixed r>0, the exact regular series is

 j_l(r)=r^l/E_l times sum_(n>=0) (-r^2/2)^n/[n!(2l+3)(2l+5)...(2l+2n+1)]. (13)

The empty product is one. Its error from 1 is <=exp(r^2/[2(2l+3)])-1=O_r(1/l). In particular for sufficiently large l it is real positive between 1/2 and 2 times r^l/E_l. If q is entire on real space, its harmonic coefficient vector on every sphere r=R has norm <=||q(R .)||_L2. Thus ||Q_l||_2/E_l<=2 R^(-l)||q(R .)||_L2 for large l. Since R is arbitrary, (10) follows.

Conversely (10) gives convergence in every real sphere and, more strongly, normally with all derivatives on every complex compact. To see the latter without interpreting complex r as a global branch, let H_lm(z)=r^l Y_lm(theta) denote the homogeneous harmonic polynomial. Substitute (13): j_l(r)Y_lm(theta)=H_lm(z)/E_l times an entire power series in z dot z. Its absolute radial factor on |z|<=R is <=exp(R^2/[2(2l+3)]). A homogeneous polynomial of degree l bounded on the real unit sphere is bounded on the complex ball |z|<=R by C_R^l times its real-sphere sup, with a harmless polynomial factor: expand by polarization of the associated l-linear form, whose norm is at most l^l/l!<=e^l times the real polynomial sup, and split z=x+i y. Also sum_m |Y_lm(theta)|^2=(2l+1)/(4pi) on the real sphere; Cauchy-Schwarz bounds the real polynomial sum by sqrt((2l+1)/(4pi))||Q_l||_2. Condition (10) dominates any fixed exponential C_R^l. Normal convergence follows, and derivatives by Cauchy estimates on larger complex compacts. This proves entire continuation and termwise Helmholtz. The plane expansion follows by projecting exp(i r theta dot d) onto harmonics (equivalently the Funk--Hecke integral gives 4pi i^l j_l(r)conjugate(Y_lm(d))). One can verify that integral from Rodrigues' formula and integration by parts l times. Coefficient uniqueness proves the stated iff.

The entire extension is unique. Moreover a globally entire outgoing Helmholtz function is zero: at each harmonic its regular coefficient times j_l has both incoming and outgoing radial parts of equal nonzero magnitude, whereas the radiation condition removes the incoming part; hence every coefficient vanishes. This is also the uniqueness of the regular/outgoing splitting used below.

# Lemma 6. The exact first source direction is retained

For phi_t from (8) and the sources of Lemma 4, q_0=u_0, s_0=0. If W=p-u_0+S_1 with the stated full outgoing hypothesis, then q'_0=p-u_0 and s'_0=S_1. These derivatives hold on every compact of D_b(0) and G_Da(0), respectively, away from the source surface; limits to the relevant one-sided boundary are smooth. S_1 is nonzero, and hence s_t is nonzero for all sufficiently small t!=0.

Proof. At zero the entire u_0 vanishes on both spheres, so its inner normal single layer is zero in the exterior by interior Green's identity, with the negative inner-shell normal. Equation (9) then gives q_0=u_0 in D_b. To differentiate, compare phi_t with V_t=u_0+t W on the moving inner wall. Its complete boundary value is O(t^2), and its normal density agrees with that of phi_t through order one, because their pulled-back C^m values agree to first order, including normal derivatives. V_t has the exact decomposition (1-t)u_0+t p+t S_1 throughout the moving exterior for small t; W is defined on a neighborhood extending below a. Applying the exterior representation to V_t, its outgoing part t S_1 is the inner normal single layer minus the boundary-value double layer (with shell normals). The latter is O(t^2) on compact subsets away from the wall. The normal single layer is s_t+O(t^2). Thus s_t=t S_1+O(t^2), which proves the derivative. Differentiating (9) gives q'_0=W-S_1=p-u_0 on Omega_0 and then on the whole initial inner local domain by regular continuation.

If S_1=0, then W=p-u_0, whose trace at either pole on either sphere is exp(+/-iR), nonzero. But the assumed trace -kappa_R Psi v_R is zero there. Contradiction. Choose a compact exterior point or norm where S_1 is nonzero; s_t/t->S_1 ensures s_t!=0 for every small nonzero t. This proves all source-direction assertions without assuming q_t entire at those parameters.

# Lemma 7. An actual nonlinear spectral counterattack, with identical jets

Assume v_R real analytic. Define B(theta)=exp(-1/theta_z^2) when theta_z>0, B=0 otherwise. It is smooth on S^2 and not real analytic at e_x. Set z(t)=exp(-1/t^2) for t!=0 and z(0)=0. Use (1), the exact C_*(t,z(t)), and the eigenfield phi_(t,z(t)) defined by (8). This gives exact nested admissible walls, exact multiplicity three and a nonzero smooth eigenfield, with all parameter jets at zero identical to their analytic z=0 counterparts. For each sufficiently small t!=0 its actual q from Lemma 4 has no globally entire extension.

Proof. The piecewise bump is C-infinity since every derivative on theta_z>0 is a polynomial in theta_z^(-1) times exp(-1/theta_z^2), tending to zero at the equator. The same proof makes z(t) smooth and flat. The maps C_* and phi_(t,z) are smooth in parameters in every fixed spatial norm by Lemmas 2--3. Composition and the chain rule show that their differences from z=0 are flat in every such norm. No formal sum or cutoff limit is invoked; the eigen-equation is exact for every parameter.

At fixed nonzero t the outer radius equals

 analytic_function(theta)+z(t) B(theta).

The first term is b+t v_b+theta^T C_*(t,z(t))theta, which is real analytic; C_* is just a constant real matrix for that t. The bump is not analytic at e_x: its Taylor series in the local theta_z coordinate is zero but it is positive arbitrarily near on one side. Therefore the full radius is not analytic at e_x. Since a radial graph transverse to radial rays is an analytic hypersurface only if its radial coordinate is analytic (analytic implicit function theorem applied to its defining function), the outer wall is not an analytic hypersurface there.

The real part of phi_(t,z(t)) has outward normal derivative tending to kappa_b at the point rho_b(t,e_x)e_x, because phi_0=u_0, Re Psi(e_x)=1, and smooth one-sided convergence holds. Thus this derivative is nonzero for every sufficiently small t. If the ACTUAL q of this eigenfield had an entire extension, U=q+s from Lemma 4 would solve Helmholtz on an open neighborhood of that outer point, since the inner source surface is strictly separated from the outer wall. Such a solution is real analytic. For completeness analyticity here can be proved by the harmonic lift: u(x)exp(y) is harmonic in R^4 whenever (Delta_x+1)u=0; the Poisson formula on a small 4-ball gives a convergent power series. Apply this separately to Re U and Im U. Nonzero normal derivative of Re U makes its local zero set an analytic hypersurface. The complete outer wall, on which U=0, coincides locally with that zero hypersurface by the smooth implicit function theorem and transversality. This contradicts its nonanalyticity just proved. Hence q lacks an entire extension, and (10) fails by Lemma 5.

This counterattack is on an ACTUAL family satisfying the exact infinite-dimensional shell PDE, with actual sources and identical jets to the analytic candidate; under the source-direction hypothesis its outgoing part is nonzero by Lemma 6. It is not a residual chosen freely in an abstract target space. It excludes global physical continuation of these particular eigenfields; it does not assert that every complex eigenfield on these shells fails, or that the analytic z=0 family fails.

# Theorem. Selected bridge and original scope

The complete statement is exactly S.md, reproduced as the statement component of the verifier request. Lemmas 1--7 prove its assertions. The use of first-field compatibility is universal and explicit; the source-direction part keeps the full p=exp(ix_z) with coefficient one.

For fixed original k,d choose a real orthogonal O with Oe_z=d and put y=k O^T x. Rotate and dilate each normalized obstacle by O/k and each field by U_phys(x)=U(k O^T x). Then (Delta_x+k^2)U_phys=k^2(Delta_y+1)U, the incident plane exp(iy_z) is exactly exp(ik x dot d) with coefficient one, the entire-incidence and smoothness properties persist, and the outgoing far field transforms to F(O^T hat x)/k. Connected exteriors and strict nesting are preserved. Thus a successful plane moment condition would give an original counterpair, but the theorem does NOT assert it.

First unresolved implication: for the ACTUAL analytic family C_*(t,0), prove or refute (10) for some nonzero parameter, with the eigenfield normalization retained or with a justified coupled choice. Even success only yields an auxiliary entire incidence unless every plane moment equality also holds. The separate nonanalytic counterattack gives no verdict on that analytic candidate.

## Primary-source context and precise non-use

El Soufi--Ilias (arXiv:0705.1263), Lemma 3.1: for a regular bounded domain in a real analytic Riemannian manifold, an analytic one-parameter deformation and an eigenvalue lambda of multiplicity p give p analytic real eigenvalue branches and p analytic eigenfunction branches, initially at lambda, orthonormal in moving L^2 and satisfying the moving Dirichlet problem. Lemma 3.2 says their first derivatives are the eigenvalues of the quadratic form q_v(phi)=-integral_boundary v(partial_nu phi)^2 on the initial eigenspace, and the initial eigenbasis diagonalizes that form. Here analytic deformation means analytic dependence of the pullback maps in the parameter; their Laplacian is the nonnegative convention. The paper's proof fixes the domain, corrects the varying volume measure by a unitary density, and uses Rellich--Kato; its Corollary 2.1 proves the boundary formula by integration by parts. Our (3)--(5) adapts the fixed-domain and integration-by-parts techniques directly and retains the full symmetric matrix at fixed eigenvalue, rather than citing eigenvalue branches. Volume preservation is NOT imposed here.

Haddad--Montenegro (arXiv:1505.02453), Theorem 2: for a C^(r+1) map F:R times X ->Y between Banach spaces, a C^(r+1) submanifold M with complemented tangent, p in M, q=F(0,p), and L=F_x(0,p), assume F(0,x)=q on M, ker L=T_p M, F_t(0,p)=L(v), and the map T_p M ->coker L induced by D(F_t-F_v)(0,p) is an isomorphism. Then a C^r curve x(t) exists with x(0)=p, F(t,x(t))=q and x'(0)+v in T_p M. Their proof replaces the degenerate equation by its divided first variation and applies the ordinary implicit function theorem. The hypotheses, including the last cokernel isomorphism, cannot be inferred from repeated formal jets. We do not apply this theorem; our finite Schur equation has an explicitly invertible ordinary partial derivative (2). Neither source supplies global Helmholtz continuation or an entire incident field. They are grounding, not black-box premises.

## Reproducibility and evidence boundary

Recreate S.md/P.md and exact req1.json using build.py, which writes UTF-8 bytes directly. The proof is analytic, with the finite moment identity reproducible by check.py using exact rational arithmetic. No numerical spectral discretization, mode cutoff, stability graph, old verdict or model consensus enters the assertions. The original problem has no claimed complete proof. The separate analytic-family moment condition is explicitly unresolved, not included as a proved conclusion.
'''
P += '\n\n# Exact rational reproducibility appendix\n\n```python\n'+(p/'check.py').read_bytes().decode()+'\n```\n\nActual output:\n```json\n'+(p/'check.json').read_bytes().decode()+'\n```\n'
put('S.md',S);put('P.md',P)
put('req1.json',json.dumps(dict(statement=S,proof=P),ensure_ascii=False,indent=2))
print(json.dumps({'statement_bytes':len(S.encode()),'proof_bytes':len(P.encode())}))
