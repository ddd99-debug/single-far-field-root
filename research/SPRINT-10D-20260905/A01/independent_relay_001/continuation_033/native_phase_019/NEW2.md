# New proof of the actual-source bridge

The complete carrying physical base and inverse, with their full certificate, precede this proof. They are proof text, not verdict premises. No historical assertion concerning nonlinear continuation is imported. Throughout this proof a dot between complex vectors is bilinear; absolute vector norms are Hermitian. In particular |sqrt(z dot z)| is NOT identified with the Hermitian norm of z.

## 1. A small complex radial exterior problem

For a complex C2 function r on the real unit sphere close to the positive constant a, put X(theta)=r(theta)theta and
N(theta)=r(theta)^2 theta-r(theta) grad_S r(theta), J(theta)=sqrt(N dot N).
Use the square root near a^2. N dOmega is the oriented normal area element, and J dOmega the area element, at real positive r. Set G(x,y)=exp(i R)/(4pi R), R=sqrt((x-y) dot (x-y)), on the branch near a|theta-omega| when x=X(theta),y=X(omega). Define the pulled-back combined operator
T_r=1/2 I+K_r-i V_r,
K_r phi(theta)=integral N(omega) dot grad_y G(X(theta),X(omega)) phi(omega)dOmega,
V_r phi(theta)=integral G(X(theta),X(omega)) J(omega)phi(omega)dOmega.

Here are direct operator estimates and branch checks. The C1 distance from X to a theta is small, so
|(X(theta)-X(omega)) dot (X(theta)-X(omega))-a^2|theta-omega|^2| <= C delta |theta-omega|^2.
Take delta small enough that the ratio to a^2|theta-omega|^2 lies in |z-1|<1/2. The branch R is then globally fixed by its convergent square-root series; |R| is bounded above and below by positive constants times |theta-omega|. This remains true for complex deformations, without conjugating their coefficients. The identity N(omega) dot dX_omega(v)=0 for tangent v, followed by the C2 Taylor remainder in a sphere chart, gives
|N(omega) dot (X(theta)-X(omega))| <= C |theta-omega|^2.
The difference from the sphere expression satisfies the same estimate with factor delta. For non-near pairs compactness gives the identical bound after increasing C. Since grad_y G is a scalar multiple of (x-y) exp(iR)(1-iR)/R^3, both kernel differences from their sphere kernels are bounded by C delta/|theta-omega|. The kernels themselves have bound C/|theta-omega|. Also J and N are holomorphic functions of r and its first derivatives, uniformly near a.

Schur's estimate, proved by Cauchy-Schwarz with kernel weights and then Fubini, bounds the L2 operator norm by the square root of the two absolute integral suprema. The integral of |theta-omega|^-1 on S2 is uniformly finite. Therefore
||T_r-T_a||_(L2->L2)<=C delta.                                     (1)
For holomorphic C2-valued r, the operators are holomorphic in operator norm: remove |theta-omega|<h, where Schur gives a uniform O(h) error, use ordinary holomorphy for the nonsingular cutoff kernels, and let h decrease to zero. This also proves compactness of K_a and V_a by approximating by continuous kernels. No assumption of analytic boundary densities has entered.

The inverse at the sphere is explicit. The addition formula for the outgoing fundamental solution is
G(x,a omega)=i sum_(l,m) j_l(a)H_l(|x|)Y_lm(x/|x|) conjugate(Y_lm(omega)), |x|>a.
It follows by projecting the fundamental solution onto orthonormal harmonics, solving the two radial ODEs, and matching the radial derivative jump -delta using j_l H_l'-j_l' H_l=i/r^2. Differentiation in source radius gives the double-layer coefficients. Thus T_a acts on degree l by
tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)].                              (2)
For a>0, H_l(a) is nonzero by the same Wronskian. The real functions j_l,j_l' cannot both vanish at a, by uniqueness of their radial ODE with zero Cauchy data. Hence tau_l!=0. The convergent j_l power series and the finite Hankel polynomial, both displayed in the carrying proof, give for fixed a
j_l(a)=a^l/D_l(1+O(1/l)), H_l(a)=-i(2l-1)!!a^(-l-1)(1+O(1/l)),
j_l'(a)=l a^(l-1)/D_l(1+O(1/l)).
The derivative estimate follows either by differentiating the absolutely convergent j_l series or its recurrence. Consequently tau_l tends to 1/2. Equations (2) and orthogonality prove bounded invertibility of T_a on L2, with no resonance exception. Taking delta smaller in (1), the actual Neumann series around T_a gives T_r^-1, holomorphic and uniformly bounded.

For real smooth r, the potential (D-i S)phi with phi=-T_r^-1(q composed with X) is the outgoing Dirichlet scattered field. To fix the trace convention, the local planar singular part of grad_y(1/(4pi|x-y|)) integrated from the exterior gives +phi/2; the complementary integral is K. This follows by integrating epsilon/(4pi(|v|^2+epsilon^2)^(3/2)) over a tangent disk and taking epsilon to zero; the error from a C2 graph is weakly singular as above. The single layer is continuous. These identities hold first for smooth densities and then in L2 trace by density and the bounded operators. Thus the exterior trace is T_r phi=-q. The potential is outgoing, because its sources occupy a bounded real surface. Exterior uniqueness follows by Green's identity and the outgoing spherical expansion: the imaginary flux at infinity is the sum of the squared outgoing coefficients, so homogeneous zero boundary trace forces all coefficients zero and then unique continuation gives zero throughout the connected exterior. It follows that this potential is exactly the physical field, with its usual smooth regularity up to a smooth boundary. This reasoning also identifies the continuation in complex parameters uniquely from real parameters; it does not postulate a physical obstacle at complex parameters.

## 2. Complex rotations of the ACTUAL source

Let R_z be the rotation about the y-axis through complex angle z. For real theta, (R_z theta)_3 lies in closure(E_eta) when |Im z|<=eta: its real and imaginary components are linear combinations of two orthogonal real components of theta, with factors cosh(Im z),sinh(Im z). Since eta<L, Cauchy estimates on E_L show that
r_z(theta)=rho((R_z theta)_3)
is holomorphic as a C2(S2)-valued function in a slightly larger strip, and ||r_z-a||_C2<=C_(eta,L)||rho-a||_E_L there. It is 2pi-periodic in Re z. The smallness in section 1 is therefore uniform on |Im z|<=eta. The incident field for the rotated problem is q_z(x)=q(R_z x). Its trace is bounded by M as defined in the statement (shrink epsilon so |r_z|<A). Thus the actual continued combined density satisfies ||phi_z||_L2<=C M for every such z. This density was obtained by inversion of the exterior equation, not prescribed independently.

The degree-l outgoing coefficient vector of the continued potential is
c_lm(z)=i integral phi_z(omega){N_z dot grad_y[j_l(|y|) conjugate(Y_lm(y/|y|))]-i J_z j_l(|y|)conjugate(Y_lm(y/|y|))}dOmega, y=r_z(omega)omega.       (3)
Conjugation here conjugates the FIXED harmonic coefficients, not the complex point y. The radial branch at the source is r_z, close to a. Formula (3) follows by differentiating the addition formula; it also defines the holomorphic moments directly at complex z. The regular solid Helmholtz functions in braces are entire, so no source pole is introduced.

Uniformly on |r_z|<A with |r_z|>a/2, the j_l series bounds its value by C A^l/D_l and its first derivative by C(l+1)A^l/D_l (the constant absorbs a^-1). On the real sphere the addition theorem and its differentiated version give
sum_m |Y_lm|^2=(2l+1)/(4pi),
sum_m |grad_S Y_lm|^2=l(l+1)(2l+1)/(4pi).
The latter follows by rotational invariance of the sum and integration of -Delta_S Y_lm=l(l+1)Y_lm. Inserting these bounds in (3), using the bounded N_z,J_z and Cauchy-Schwarz, gives, with deliberately loose polynomial power,
||c_l(z)||_2<=C M (l+1)^3 A^l/D_l.                               (4)

For real z, covariance of the physical exterior equation and its uniqueness give s_z(x)=s_0(R_z x). Each finite degree vector therefore transforms by the harmonic rotation matrix of degree l. Both sides of that finite-vector equality are holomorphic in z, by (3); the identity theorem extends it to the entire connected strip. Since the original field is axisymmetric, its sole coefficient in degree l is c_l=c_l0(0). At z=i eta,
||c_l(i eta)||_2=|c_l| sqrt(P_l(cosh(2eta))).                      (5)
For clarity, this normalization is exact. Orthogonality and the addition theorem give
integral P_l(v dot theta)P_l(w dot theta)dOmega=4pi P_l(v dot w)/(2l+1)
for real unit v,w. Both sides are polynomials and extend to complex unit vectors. Taking v=R_(i eta)^T e_z and w=conjugate(v), and using v dot w=cosh(2eta), proves (5) with the stated normalized Y_l0.

The elementary Laplace integral
P_l(cosh(2eta))=pi^-1 integral_0^pi [cosh(2eta)+sinh(2eta)cos t]^l dt
follows from the Legendre generating function by integrating a geometric series. On 0<=t<=(l+1)^-1/2 the bracket is at least exp(2eta)(1-c_eta/(l+1)), with 0<c_eta<1/2. Bernoulli's inequality then makes its lth power at least exp(2l eta)/2. Hence
P_l(cosh(2eta))>=exp(2l eta)/(2pi sqrt(l+1)).                     (6)
Combining (4)--(6) yields assertion 1 with power 4. There is no unsigned substitution for a selected high-degree source: the estimate follows from the exact vector covariance of the actual source.

Put sigma=A exp(-eta). On every compact real radial interval r>=r_min>sigma the finite Hankel polynomial gives |H_l(r)|<=C (2l-1)!!r^(-l-1), uniformly in l. This follows also from its reversed finite sum with coefficients bounded by C^j/j!, as in the carrying proof. Any fixed spatial derivative adds only a polynomial in l and constants depending on r_min and the compact interval. Therefore the full outgoing series, with all Cartesian derivatives, converges normally on compact subsets of |x|>sigma; use local spherical charts, or homogeneous harmonic polynomials, to include the poles. It solves the original THREE-dimensional Helmholtz equation there, and agrees with the actual physical field for sufficiently large real r by (3) at z=0. Its original outgoing behavior and far field are thus unchanged. This is stronger than an off-axis meridian continuation and uses no removability assumption at the axis.

## 3. From the annular map to a regular radial graph, with variable Q

Write the meridian circle parameter as w=Q z and define on an inversion-symmetric compact annulus in z
A_Phi(z)=Phi(Qz)/(bQz),
R(z)=bQ sqrt(A_Phi(z)A_Phi(1/z)),
Zeta(z)=z sqrt(A_Phi(z)/A_Phi(1/z)).                             (7)
All square roots are the branches close to 1. Then Phi(Qz)=R(z)Zeta(z), Phi(Q/z)=R(z)/Zeta(z), and the complex axial coordinate divided by radius is J(Zeta), J(w)=(w+w^-1)/2. At Phi=bw, R=bQ and Zeta=z. If 0<L1<L0 and Qe^(-L0)>r0, Qe^(L0)<r1, uniform smallness of Phi-bw on the given annulus makes Zeta and its derivative uniformly close to the identity on closure{e^-L0<=|z|<=e^L0}. Its inverse z=z(Zeta) exists on the smaller annulus e^-L1<|Zeta|<e^L1 and is holomorphic and close to the identity. Here is a precise elementary justification: on a fixed small disk centered at any point of the smaller annulus, the equation z=Zeta-[Zeta(z)-z] is a contraction, with a uniform margin and derivative <1/2; the resulting local inverses agree by injectivity. Injectivity on the compact annulus follows from a uniform bound on the difference quotient of the perturbation, obtained from local derivative bounds and compactness for separated pairs.

The identities Zeta(1/z)=1/Zeta(z) and R(1/z)=R(z) imply that R(z(Zeta)) is invariant under Zeta->1/Zeta. It consequently descends to a holomorphic radial function rho(mu) on E_L1. At Zeta=1 or -1 there is no branch singularity: write Zeta=exp(s) or -exp(s), so the invariant holomorphic function is even in s; J(Zeta)=+/-cosh(s), and s^2 is holomorphic in mu-1 or mu+1 locally. This also proves Cartesian smoothness at the two poles. On the real circle this is exactly the radial graph of the revolved meridian curve. Its radius is positive and close to bQ, so it bounds an analytic ball with connected exterior. The angular change is a diffeomorphism by the same near-identity estimates. Norms of rho-bQ on a smaller ellipse tend uniformly to zero with ||Phi-bw||. All assertions are uniform for Q near qbar after choosing strict margins first.

For rc in (r0,qbar), the reflection-radius inequality permits a choice
log(qbar/rc)<eta<L1<L0<log(qbar/r0), with qbar exp(L0)<r1.
These inequalities persist for Q near qbar after reducing margins. Choose A>bqbar so close that A exp(-eta)<b rc. Apply section 2 with base radius bqbar and take the perturbations smaller to ensure that every physical point in the revolution of rc<=|w|<=Q has |x|>=b rc-||Phi-bw||>A exp(-eta). This proves assertion 2, including a neighborhood of the closed target annulus. It does NOT assert a bound at the limiting r0 for one fixed norm threshold. The inequality r1>Q^2/r0 is kept with margins; Q is not silently replaced by qbar.

For the axisymmetric incidences used below, the M-bound may also be replaced by a bound in terms of ACTUAL exterior Cauchy data, without renormalizing the field. Fix an exterior sphere of radius Rext larger than all these obstacles and the finite-dimensional incidence space E spanned by q0, p and the selected finite regular controls. If
U_lm(Rext)=a_lm j_l(Rext)+c_lm H_l(Rext),
then the Wronskian gives exactly
a_lm=(Rext^2/i)[U_lm(Rext)H_l'(Rext)-partial_r U_lm(Rext)H_l(Rext)]. (8)
Choose finitely many coefficient functionals which distinguish E; these exist by finite dimensionality and uniqueness of its full regular series. The resulting finite matrix has a bounded left inverse on E. Equation (8) therefore bounds every coefficient of q in a fixed basis of E, hence M on its fixed complex ball, by the L2 norms of both actual traces U and partial_r U on Rext. Constants depend on E,Rext and the chosen margins, not on a fabricated source or an original normalization factor. The fixed coefficient-one plane has not been weakened.

## 4. Application to the full prescribed first field

Take any exact compatible u,chi of the carrying construction. Its real entire functions h_a,h_b have Laurent expansions
h_a(J(z))=sum A_n z^n, h_b(J(z))=sum B_n z^n,
A_-n=A_n real, B_-n=B_n real.
They converge normally on C minus {0}. Define qbar=a/b and
ell=(A0-qbar B0)/b, v0=B0,
v_n=2(B_n-qbar^(n-1)A_n)/(1-qbar^(2n)),
v_-n=2(qbar^(n-1)A_n-qbar^(2n)B_n)/(1-qbar^(2n)), n>=1,
V(w)=w sum_(n in Z) v_n w^n.                                   (9)
Normal convergence of V on every compact annulus follows directly from the Laurent convergence of the two entire angular functions, since their coefficients decrease faster than every geometric sequence. Equation (9) gives
v_n+v_-n=2B_n,
qbar^(n+1)v_n+qbar^(1-n)v_-n=2A_n.
Thus the real normal velocities of Phi_t(e^(i theta)) and Phi_t(Q_t e^(i theta)), Phi_t=bw+tV, Q_t=qbar+t ell, are exactly h_b and h_a. The inner mean includes b ell. Tangential velocities only reparametrize the curve. For every fixed compact annulus, Phi_t is univalent and has nonzero derivative for sufficiently small |t|, by the difference-quotient estimate in section 3. Real t gives real-conjugation symmetry and positive Im Phi(s+iy)/y, by continuity from b and the analytic extension of this quotient at y=0. These facts yield the two genuine smooth real trial walls; no zero trace is inferred from their construction.

In this application EVERY control is explicitly axisymmetric: a finite combination of j_l(r)P_l(mu). Thus q_t and the actual U_t are invariant under real rotations around e_z by exterior uniqueness, and F_t is a function of mu alone. The unrestricted-control assertion in req1 was false and is not retained. Fix any H>0. Because V is holomorphic on C minus0, choose annuli as large as needed to make the inner radial graph holomorphic on an ellipse of width L_a>eta and the outer radial graph holomorphic on an ellipse wider than H. Choose eta and A>a with sigma=A exp(-eta)<b exp(-H) with strict slack. Sections 1--3 apply uniformly on a sufficiently small complex t disk as well: the densities are holomorphic in both t and the rotation variable, and covariance extends first in rotation and then in t by the identity theorem. This is a parameter continuation of the actual real physical fields.

The outgoing multipole series at r=rho_b,t(mu) converges normally for mu in a neighborhood of closure(E_H), because |rho_b,t(mu)|>sigma exp(H) after shrinking the t disk. Indeed |P_l(mu)|<=exp(Hl) on closure(E_H), from the positive Laurent formula for P_l(J(z)) or the Laplace integral, and the previous radial estimates give a convergent geometric majorant with all fixed derivatives. The radial branch is the one close to b. The allowed incidence q_t is a finite sum of axisymmetric regular solid modes and the complete plane; evaluating it at this radial graph is holomorphic, including mu=+/-1. Consequently the SAME actual mismatch F_t is holomorphic in t and mu on this fixed domain.

At t=0 the actual inner field is U0. Differentiate its exact inner zero trace. The Eulerian derivative satisfies Helmholtz, has incident derivative p-q0 and outgoing remainder, and has trace -gamma_a h_a. The outgoing Dirichlet uniqueness just proved identifies it with the COMPLETE W in the carrying construction, not its first few modes. Differentiating the outer trace gives F'_0=W(b)+gamma_b h_b=0 on the whole sphere. Also F_0=0. Holomorphy and Cauchy's formula in t therefore give ||F_t||_E_H<=C_H|t|^2 on a smaller disk. The base outgoing field is nonzero; its nonzero l=0 coefficient stays nonzero by continuity for small t. This establishes assertion 3 for the actual whole exterior problem, with the first field and all plane moments preserved.

## 5. The actual residual is in the projected base inverse domain

On the real interval define G_t=Im(B^# exp(-i chi)F_t)/gamma, where # denotes conjugation of fixed coefficients; its complex extension is the difference of a holomorphic function and its # divided by 2i gamma. It has an O(t^2) norm on each fixed smaller ellipse for real t. A holomorphic function on E_H has Legendre coefficients bounded by C_(H,H') exp(-H'n) for every H'<H. To see this without a coefficient-asymptotic assumption, truncate its symmetric Laurent/Chebyshev series at degree n-1; Cauchy's estimate on an intermediate ellipse gives an exponentially small uniform polynomial approximation on [-1,1]. Pair with P_n and use its orthogonality to lower-degree polynomials and |P_n|<=1. The resulting factor 2n+1 is absorbed by the strict width margin.

Let d=log(b/a). In the shifted rows r=n+3 of the exact A, normalization divides by a quantity bounded below by c(a/b)^(n+1) for n>=32, and by fixed nonzero constants in the head. Hence the normalized forcing of G_t is O(t^2 exp(-(H'-d)n)). The bounded inverse already proved in the carrying construction supplies its unique bounded solution after omitting rows 0,1,2, with norm O(t^2). This solution has the claimed exponential weight as well. Fix 0<omega<H'-d and keep its finite actual head. In the tail conjugate by w_n=exp(-omega n). The one-M off-diagonal entries have only positive shifts 2,4,6, whose weights are <=1; their unweighted sum is <.04. All backward and opposite-parity entries have the superfactorial bound C rho_n from the carrying proof, so their weighted sum tends to zero, including the factors exp(3omega) on the most backward shift. For sufficiently large N the tail norm is <1/2. Its finite-head forcing and the actual normalized forcing lie in this weighted space. The weighted Neumann solution is bounded, so uniqueness of the unweighted tail with the fixed head identifies it with the actual solution. The head is O(t^2), which also gives the O(t^2) weighted bound. This proves assertion 4 only for the specified projected base equations. It does not invert the derivative at a deformed wall.

## 6. Exact finite entire controls for the two compatibility coordinates

First determine ALL radial resonances. For phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a), a zero at b is equivalent to j_l(b)-E_l j_l(a)=0. Degrees 0 and 3 vanish by the exact base algebra. Degrees 1,2,4,5,6 are nonzero by the complete outward certificate appended below. For l>=7, if phi_l vanished at a,b, multiply
-(r^2 phi_l')'+l(l+1)phi_l=r^2 phi_l
by phi_l and integrate. The boundary term is zero, whereas the left minus right is at least integral r^2(phi_l')^2+[l(l+1)-b^2]phi_l^2>0 for a nonzero solution, since b^2<49<56<=l(l+1). Contradiction. The radial Cauchy derivative at a is nonzero, so phi_l is not identically zero. This proves exact resonance set {0,3}.

Every complex polynomial F with Legendre coefficients F_0=F_3=0 is therefore an actual mismatch of a finite regular incidence: choose its regular coefficient in degree l to be exp(i chi)F_l/[j_l(b)-E_l j_l(a)]. The resulting q is entire and its phase-normalized mismatch is F. The scalar forcing is
L F=Im(B^# F)/gamma, B=alpha+beta(u+iv)P3, alpha!=0, v!=0.        (10)

For any finitely supported real scalar forcing g, solve rows >=3 by the full bounded shifted inverse and let C(g) in R2 be the residual in rows 1,2, namely (A h-g)_(1,2). This is a linear map. Suppose the vectors C(L F), with F ranging over the preceding finite polynomials, did not span R2. Choose a nonzero real vector c annihilating all of them, and set Lambda(g)=c dot C(g). For finite scalar sequences g this is a well-defined linear functional. Write lambda_n=Lambda(P_n) and d_n=2/(2n+1), and use the formal coefficient sequence psi_n=lambda_n/d_n. No convergence of a series for psi is assumed or needed; multiplication by P3 has finitely many terms in each coefficient. Self-adjointness of polynomial multiplication with the Legendre weights follows from integrating P3 P_l P_n.

Apply Lambda(L F)=0 first to real F=P_l, then F=iP_l, for every l not in {0,3}. Equation (10) implies that BOTH formal sequences M psi and alpha psi+u beta M psi are supported in {0,3}; the nonzero constants v,beta,gamma may be divided out. Thus psi itself is supported in {0,3}. Since M_(6,3)>0, the condition that M psi have no degree6 coefficient forces psi_3=0. Hence psi, and therefore lambda, is supported only in degree0. But for g=P_1 or P_2 the shifted forcing is identically zero, its unique bounded solution is zero, and C(g)=-e_1 or -e_2. Thus lambda_1=-c_1 and lambda_2=-c_2, contradicting c!=0. The span is R2.

It follows, by ordinary finite-dimensional linear algebra, that two members of this finite-polynomial incidence space give independent compatibility vectors. They may be fixed at the exact selected u,chi. This supplies two finite regular entire controls with an invertible REAL two-coordinate matrix. It is not a claim that the particular earlier numerical degrees 2,4 form such a pair. No finite cutoff or approximate determinant is used in this surjectivity argument. Their multiplication by t^2(1-t) preserves q'_0=p-q0 and q_1=p exactly. The finite-dimensional actual Cauchy-data estimate (8) applies to their span as well.

The preceding finite-dimensional surjectivity argument can be made explicit. For j=1,2 put F_j=(gamma zeta/(alpha v))P_j and define Q_j as in the statement. Their denominators are nonzero by the radial proof above. Their actual phase-normalized mismatches are F_j, and
   B^# zeta=alpha zeta+beta |zeta|^2 P3
implies Im(B^# F_j)/gamma=P_j exactly. The second term is wholly real, so no higher degree survives. The shifted forcing in every row >=3 is zero, hence its unique bounded solution is zero. Therefore C(L F_1)=-e_1 and C(L F_2)=-e_2. These explicit axisymmetric controls work for every exact compatible u,chi in the stated interval with their given constants; no numerical determinant or unspecified cutoff chooses them. Their t^2(1-t) factors preserve the complete first field and the plane endpoint. This proves the strengthened part4.

## 7. Nonlinear flux removes a remaining constant only after the other equations

Let the actual real shell lie between its entire smooth inner and outer walls, with U=0 on the whole inner boundary. Green's identity with U and conjugate(U) gives
integral_(Gamma_b) Im(conjugate(U) partial_nu U)dS=0.             (11)
There are no missing surface sources: the inner term is zero because its value trace is zero; its normal derivative need not vanish. The orientation on Gamma_b is the outward shell normal. This identity uses the actual field in this connected shell, not equality of fields in an unproved buried component.

The base gamma0=e^(i chi)B(mu) never vanishes for real mu, as proved in the carrying construction. If Re(conjugate(gamma0)U)=0, then U=i gamma0 f with a real smooth f. If all nonconstant modes of f vanish, f is a real constant c. Substitution in (11), using the actual positive Jacobian J_b dOmega, gives
0=-c integral Re(conjugate(gamma0)partial_nu U)J_b dOmega.
At the base the integral is b^2 integral |gamma0|^2 dOmega>0. It remains positive under the stated small C1 changes of the real geometry and uniform change of the actual normal derivative. Hence c=0 and the whole outer trace vanishes. This is assertion 5. It does not assert either of its projected trace hypotheses and supplies no inverse for them.

## 7a. Actual complex normal zeros and bounded elimination

Fix a finite ellipse E_H. In the source argument of section4 choose stricter radial and angular margins than H. Its normally convergent outgoing series can then be differentiated on the actual inner and outer radial graphs, with uniform holomorphic dependence on t and mu on a neighborhood of closure(E_H). For a radial graph r=rho(mu), the oriented normal is proportional to theta-grad_S rho/rho, with normalization sqrt(1+(1-mu^2)(rho'(mu)/rho)^2) on the branch near1. This is holomorphic in mu, including +/-1, when rho is sufficiently close to its constant base in a slightly larger ellipse. Contracting with the gradient of the axisymmetric field gives its actual normal derivative; no division by sin theta is needed. Thus the phase-normalized outer derivative c_t tends to B uniformly on E_H as t tends0, and its # tends to B^#. At the inner wall the corresponding limit is gamma(1+zeta P3).

At the outer base,
   zeta B^#-conjugate(zeta)B=alpha(zeta-conjugate(zeta))=:D0!=0.
Consequently D_t=zeta c_t^#-conjugate(zeta)c_t has modulus at least |D0|/2 throughout the ellipse for all sufficiently small real t. The parameter neighborhood depends on H, as before. In particular the two normal factors have no common complex zero there, without requiring that either factor separately be zero-free. Define h by the formula in the statement. Its numerator times c_t is D_t f, using c_t f^#=c_t^# f. Hence c_t h=-f everywhere. On the real interval numerator and denominator are purely imaginary, so h is real. Its holomorphic norm is bounded by 4|zeta| ||f||/|D0|. Uniqueness follows on the open set c_t!=0 and then by the identity theorem. This argument explicitly cancels every individual complex zero. At the inner wall replace D0 by gamma(zeta-conjugate(zeta)); the same proof applies.

The complete compatibility identity is indispensable. A condition involving only one real projection of f does not imply it, and is not assumed to do so. This proves part6 while leaving the deformed propagation inverse unresolved.

## 8. Primary grounding, original scaling, and first open implication

The operator method is independently proved above in the needed C2-small spherical setting. Its primary technique antecedent is Dolz--Henriquez, 'Parametric Shape Holomorphy of Boundary Integral Operators with Applications', arXiv:2305.19853, Theorem3.2 (weakly singular kernel holomorphy), Theorems4.3/4.5, Corollaries4.8/4.9 and Lemma4.10. Their full relevant proofs were read from the downloaded paper. Their parameter space is an affine l^p-summable family of bi-Lipschitz Lipschitz-boundary maps, with piecewise C1,1 regularity for the double layer; (b,p,epsilon)-holomorphy means uniform bounded extensions on specified admissible parameter polyellipses, not entire angular dependence of a field. The proof cuts off the singular kernel, uses L1/Linfinity estimates and interpolation, and passes in operator norm before taking inverses. Our nonlinear rotation parameter is handled directly by (1), rather than silently identifying it with their affine parameter model. We do not import their conclusion as an all-radius or coupled real-wall inverse. No external reflection theorem is a premise. The carrying construction supplies its own elementary radial proofs and complete certificate, with its exact cited conventions.

For the originally fixed k,d choose a real orthogonal O with Oe_z=d and y=k O^T x. Transform every constructed normalized trial obstacle by x=Oy/k and every field by composition with y. Helmholtz becomes Delta_x+k^2, outgoing remains outgoing, radii and normal displacements scale by 1/k. The incident endpoint is exp(i y_z)=exp(ik d dot x) with coefficient exactly one. Normalized same-field identities and bounds transform by these explicit factors; no claim of a two-obstacle equality is made where the normalized mismatch is nonzero.

The fixed-margin source/axis estimate is now proved for the actual trial family, and its actual residual has a projected analytic base correction. Two finite entire controls cover the two finite compatibility coordinates, and the constant flux equation is redundant if the other actual nonlinear trace equations are solved. The FIRST UNPROVED PHYSICAL ARROW remains a nonzero-parameter solution of those coupled real-wall/outgoing equations with the full first field and globally entire incidence. A right inverse at the DEFORMED walls, including the complex phase-zero constraints and loss of angular width, has not been proved. The exact plane endpoint is downstream. Original Goal UNRESOLVED.

## 9. Reproducibility

The new all-mode estimates and compatibility argument are analytic. check.py deterministically extracts only the radial interval definitions from the complete carrying code, evaluates the five possible extra resonances using directed 100-digit Decimal intervals, and writes CERT.json. All other degrees are handled by the energy inequality in section6. The complete executed source and output are appended. They are not a nonlinear numerical certificate. No package, service setting, model, formalization or frozen source is changed.
