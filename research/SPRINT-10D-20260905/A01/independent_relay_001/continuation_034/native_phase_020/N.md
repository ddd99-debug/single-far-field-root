# Exact angular-weight outgoing propagation: complete new argument

This proof is independent of the numerical choice of the auxiliary base. Every field called outgoing below solves the actual exterior Helmholtz problem. A complex boundary embedding is used only to prove operator estimates by analytic continuation, never as a physical obstacle. Complex vector products and transposes in coefficient formulas are bilinear, not Hermitian; norms and sesquilinear test forms use the usual Hermitian convention.

## 1. Spaces, radial formulas and elementary functional facts

Let Y_lm be orthonormal spherical harmonics on S2. For an axisymmetric f=sum f_l Y_l0 put
||f||_(tau,p)^2=sum_(l>=0) exp(2tau l)(l+1)^(2p)|f_l|^2,
and denote this Hilbert space by A_tau^p. N Y_lm=l Y_lm. Spherical H^s is equivalently the norm with weights (l+1)^(2s). All coefficients in this proof use orthonormal harmonics, even when a formula is written using P_l. We use p=1/4 and positive angular widths.

Write H_l=j_l+i y_l. The entire j_l series is
j_l(z)=z^l/(2l+1)!! sum_(m>=0) (-z^2/2)^m/[m! product_(h=1)^m(2l+2h+1)].
The meromorphic y_l series on z!=0 is
y_l(z)=-(2l-1)!! z^(-l-1) sum_(m>=0) (-z^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].
For l=0 use (-1)!!=1. These formulas follow by inserting the leading powers in z^2 f''+2zf'+[z^2-l(l+1)]f=0 and its coefficient recursion; normalization at l=0 gives sin(z)/z and -cos(z)/z, and the recurrence f_(l+1)=(2l+1)f_l/z-f_(l-1) fixes the same solutions. They converge normally on compact sets away from0. The Wronskian is j_l y_l'-j_l' y_l=z^-2, by the ODE and the leading terms at0. In particular H_l(x)!=0 for positive real x.

Uniformly for z in a fixed positive compact interval, as l->infinity,
j_l(z)=z^l/(2l+1)!! [1+O(l^-1)],
y_l(z)=-(2l-1)!! z^(-l-1)[1+O(l^-1)],
H_l'(z)/H_l(z)=-(l+1)/z+O(l^-1).                         (1)
Here are bounds on the complete tails, rather than an appeal to a finite truncation. Successive absolute ratios in the j series are at most C/(l+1). In the y series, for l>=1 and every integer m>=1, m|2l-2m+1|>=l, so every successive absolute ratio is at most Z^2/(2l), where Z bounds |z|. For sufficiently large l the sum after its first term is bounded by r/(1-r), r=Z^2/(2l). Differentiation of the normalized sums gives an error bounded by 2sum m r^m=2r/(1-r)^2. The j/y ratio and its first derivative are smaller than every inverse power of l, by their factorial leading factors on a compact positive interval. These observations prove (1), including the logarithmic derivative. Finitely many lower l are controlled by continuity and the nonzero Wronskian; no low degree is excluded.

The exact finite formula
H_l(z)=(-i)^(l+1) exp(iz)/z sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2z)^m]
follows from the same recurrence. It proves the outgoing condition. It also justifies the usual spherical exterior solution with smooth boundary data and, by density, with H^(1/2) data. For clarity about infinite modes, reverse this finite polynomial about m=l. At fixed z0>0 its h-th reversed coefficient ratio in absolute value is at most z0^h/h!, since product_(j=0)^(h-1)(l-j)/(2l-j)<=2^-h. The absolute sum is at most exp(z0)(2l-1)!! z0^-l. Consequently, outside any larger sphere R1>R, the solution with boundary coefficient f_lm at R has normally convergent harmonic series, all fixed derivatives, and far-field series. The bound for r(partial_r-ik) at r>=R1 has an additional factor C(l+1)/r times a geometric ratio (R/R1)^l. It therefore tends uniformly to zero as r->infinity after summation. This retains the full outgoing condition, not only radial continuation on a bounded shell.

We will use two elementary Sobolev facts on a fixed spherical annulus b<|x|<R. The trace H^1->H^(1/2) is bounded and has a bounded right inverse. One direct proof decomposes in Y_lm and uses the one-dimensional trace inequality on an interval of length min(delta,1/(l+1)); multiplying by l+1 bounds the trace by the radial derivative and angular H^1 energy. For the right inverse use a cutoff times exp(-(l+1)(r-b)/b)f_lm in a collar at b. Integrating its radial and angular energies gives C(l+1)|f_lm|^2. A similar construction works at R. Compactness of H^1 into L2 on this annulus follows by making the high angular tail uniformly small using l(l+1), and applying the elementary one-dimensional H^1 compactness theorem to each of the finitely many remaining radial coefficients. The latter follows, for example, from their uniform 1/2-Holder control and finite-dimensional piecewise-linear approximations. Thus no special boundary regularity theorem is being imported for a moving complex domain.

## 2. Actual variational outgoing DtN near a sphere

An embedding X:S2->C3 is measured near b theta in C^2. Choose a fixed smooth radial cutoff chi equal1 near b and0 near a larger radius R. On the reference annulus define
Psi_X(r theta)=r theta+chi(r)[X(theta)-b theta].
For small C^1 perturbations its derivative B_X is close to I. Set d_X=det B_X and A_X=d_X B_X^-1 B_X^-T. These are holomorphic coefficient maps, close to1 and I; inverse and determinant are given by their convergent small-matrix series. For real embeddings sufficiently close to the sphere, Psi_X is a genuine diffeomorphism onto the physical annulus between X(S2) and the unchanged sphere R. This follows from a uniform Lipschitz perturbation bound, local invertibility, and the identity near the outer boundary. Extend by the identity outside R.

The exact outgoing DtN on the sphere R is diagonal:
T_R Y_lm=t_l Y_lm, t_l=k H_l'(kR)/H_l(kR).
By (1), t_l=-(l+1)/R+O((l+1)^-1), so it is bounded H^(1/2)->H^(-1/2). Moreover
Im t_l=1/[kR^2 |H_l(kR)|^2]>0.                              (2)

On V={v in H^1(b<|x|<R):v|_(r=b)=0} set
a_X(u,v)=integral [A_X grad u dot grad(conjugate v)-k^2 d_X u conjugate v] dx
             -integral_(r=R) (T_R u)conjugate v dS.          (3)
This bounded sesquilinear form depends holomorphically on X as an operator V->V*. It is uniformly close in that operator norm to a_b. The base operator is invertible for EVERY fixed positive k,b,R. To prove this without a shell spectral restriction, compare (3) with the positive form
a_+(u,v)=integral [grad u dot grad(conjugate v)+u conjugate v]dx
             +integral_(r=R) ((N+1)u/R)conjugate v dS.
Its Riesz operator is an isomorphism. The difference is compact: the volume term uses the compact H^1->L2 embedding; the boundary difference has diagonal t_l+(l+1)/R=O((l+1)^-1) between H^(1/2) and H^(-1/2), and is a norm limit of finite angular-rank maps. Thus a_b is an isomorphism times identity plus compact.

Its kernel is zero. For a homogeneous solution, use v=u and imaginary parts of (3). Equation (2) forces every outer boundary coefficient to vanish. The weak natural boundary condition also sets its radial derivative to zero. Each radial harmonic coefficient solves its smooth second-order ODE and has both Cauchy data zero at R, so is identically zero. For completeness, identity plus compact is invertible when injective: approximate the compact part by a finite-rank F so that the remaining operator has norm<1; factor out that invertible remainder. Identity plus the resulting finite-rank operator is invertible precisely when it is injective, by linear algebra on its finite-dimensional range. This also gives a bounded inverse. Therefore a_b^-1 exists, and a_X^-1 is given by a norm-convergent Neumann series for all sufficiently small complex embeddings.

For prescribed inner Dirichlet datum f in H^(1/2), take the fixed right inverse Ef of the trace and solve u=Ef+w with w in V, a_X(w,v)=-a_X(Ef,v). The norm of u in H^1 is at most C||f||_(H^(1/2)); differences from the base solution and holomorphic dependence follow from the same operator inverse. Define the conormal density on the reference sphere by
<Lambda_X f,g>=-a_X(u,Eg),                                  (4)
where Eg may be chosen zero near R. The MINUS sign is necessary: the annulus's inner outward normal is the opposite of the obstacle's exterior normal. The expression is independent of the extension Eg because u solves the equation against all zero-inner-trace tests. For real X,
Lambda_X f= j_X T_X f,
where j_X dOmega is the physical surface measure and T_X is the ACTUAL exterior outward-normal DtN. Indeed integration by parts gives that identity, and the exact condition T_R at R glues u to its outgoing spherical exterior solution with matching Cauchy data. There is no interface source at R. Conversely every actual outgoing solution gives (3). Uniqueness follows from the same variational inverse near the base. In particular this is not a freely chosen boundary operator.

Equations (3)--(4) prove, in the FIXED reference trace spaces,
||Lambda_X-Lambda_b||_(H^(1/2)->H^(-1/2))<=C||X-b theta||_(C^2),   (5)
with holomorphic dependence and a uniform bound. The extra C^2 in (5) is harmless; C^1 coefficient control already suffices. Multiplication by a C^2 function is bounded on H^(1/2) and H^(-1/2): prove H^1 and L2 bounds by the product rule and interpolate, then use duality. This will also handle gauge factors.

## 3. Complex rotations give the SAME angular weight

Suppose X is axisymmetric, SO(2)-equivariant, and extends holomorphically to the complex sphere points reached by a rotation R_z about the y axis for |Im z|<=tau, with a slightly larger fixed neighborhood and with uniform small C^2 rotated embeddings
X_z(theta)=R_-z X(R_z theta),
||X_z-b theta||_(C^2)<=C epsilon.                            (6)
No real obstacle is assigned to nonreal z. For a zonal polynomial f set f_z(theta)=f(R_z theta). The variational construction makes Lambda_(X_z)f_z holomorphic in z in H^(-1/2). For real z, covariance of the ACTUAL outgoing problem gives
Lambda_(X_z) f_z = (Lambda_X f) composed with R_z.
The finite degree-l harmonic projection on each side is holomorphic, so this identity extends to complex z degree by degree. This does not assume beforehand that Lambda_X f is angularly analytic.

For a zonal degree-l coefficient the exact rotation norm is
||Y_l0 composed with R_(i tau)||_(L2)^2=P_l(cosh(2tau)).
To prove the normalization, integrate the product of two degree-l zonal harmonics and use the addition formula. The resulting polynomial identity extends from real unit vectors to complex unit vectors v,w; take w=conjugate v and v dot conjugate v=cosh(2tau). Different harmonic degrees remain orthogonal in the reference L2 and Sobolev norms.

For tau>0 there are c_tau,C_tau>0 such that
c_tau exp(2tau l)/(l+1)^(1/2) <= P_l(cosh(2tau))
                                  <= C_tau exp(2tau l)/(l+1)^(1/2). (7)
Indeed the Legendre generating function gives the Laplace integral pi^-1 integral_0^pi[cosh(2tau)+sinh(2tau)cos t]^l dt. For the lower bound restrict to t<=(l+1)^-1/2. For the upper bound, divide the bracket by exp(2tau) to obtain 1-c(1-cos t), 0<c<1/2, use 1-c(1-cos t)<=exp(-2c t^2/pi^2), and integrate the Gaussian. Handle l=0 by increasing constants.

Apply (5) to X_z at z=i tau, subtracting the spherical operator. Parseval and (7) give the exact-weight estimate
||Lambda_X-Lambda_b||_(A_tau^(1/4)->A_tau^(-3/4))<=C epsilon. (8)
The quarter powers come from the (l+1)^(-1/2) in (7); they are not dropped. Initially this is proved for polynomials, and density gives the stated bounded operator. The same proof gives boundedness, analyticity in a holomorphic small-embedding parameter, and exact-weight estimates for analytic multiplication factors: rotate the multiplier as well and use the fixed Sobolev multiplication bound above. In particular a small multiplier remains small without reducing tau on its DATUM. Extra margins are imposed on the geometry, not subtracted from the datum's weight.

## 4. The actual common meridian map and regular gauge

Fix sigma>0 and a compact interval I contained in (0,1) for Q. Put L=log(1/Q), s0=log Q. Choose one fixed annulus r_-<|w|<r_+ with
r_- < min_(Q in I) Q exp(-sigma),
r_+ > max_(Q in I) Q^-1 exp(sigma),                          (9)
and strict margins. Let Phi be holomorphic on a neighborhood of its closed annulus, real-conjugation symmetric, and uniformly epsilon-close to bw. Constants below depend on this fixed annulus, k,b,sigma,I. Take epsilon small enough for univalence and positive regular revolution on the needed compact annulus. These also follow from closeness: near pairs use derivative estimates, separated pairs use compactness and the difference quotient. No global conformal exterior is assumed.

For r=exp s, w_+=r exp(i theta), w_-=r exp(-i theta), mu=cos theta, define
M(s,mu)=[Phi(w_+)-Phi(w_-)]/(w_+-w_-),
J(s,mu)=Phi'(w_+)Phi'(w_-),
Z=[Phi(w_+)+Phi(w_-)]/2.
At the diagonal, M has its derivative value. These are holomorphic in mu through +/-1 because they are symmetric in w_+,w_-. Uniform control on the fixed compact sets follows by local Taylor expansion near the diagonal and compact separation elsewhere; no straight chord across the excluded origin is used. M is close to b and J to b^2. The physical embedding is
X_r(theta)=(r M theta_1,r M theta_2,Z),                       (10)
with physical radius from the axis Y=r sin(theta)M. It bounds a real analytic ball and gives nested whole walls for r=Q,1, since the real annular map and its revolution are a small diffeomorphism of the standard annulus, including its regular axis points.

Let w(s)=sigma+s-s0. For s0<=s<=0, the arguments defining (10) on the angular ellipse of width w(s) satisfy
min |w_+|,|w_-| >= r exp(-w(s))=Q exp(-sigma),
max |w_+|,|w_-| <= r exp(w(s))<=Q^-1 exp(sigma).
Thus (9) supplies a UNIFORM extra angular margin delta>0 at every s, including both endpoints. Cauchy bounds apply to all fixed derivatives there. At r=1, the rotated embeddings in (6) with tau=sigma+L satisfy its hypotheses. The factors M,M_s have the same analytic control.

For an ACTUAL axisymmetric Helmholtz field u, direct differentiation of v=sqrt(Y)u gives v_ZZ+v_YY+[k^2+1/(4Y^2)]v=0. Pull back conformally and then set z=sqrt(M)u and y=exp(s/2)z. The result is
y_ss-(N+1/2)^2 y+[k^2 exp(2s)J+K]y=0,
K=[J/M^2-1]/[4(1-mu^2)].                                  (11)
At either pole J=M^2, so K is holomorphic there. To verify its exact pole limit, center w_+,w_- at m=r mu and put h=i r sqrt(1-mu^2). Then M=Phi'(m)+h^2 Phi'''(m)/6+O(h^4) and J=Phi'(m)^2+h^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(h^4). Hence K at mu=+/-1 equals -r^2 S(Phi)(+/-r)/6, where S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2. This proves removal at BOTH axes with controlled bounds. The final gauge sqrt(M), unlike intermediate sqrt(Y), is regular and nonzero there and preserves the regular spherical angular domain. The angular operator before the exp(s/2) gauge is (1-mu^2)partial_mu^2-2mu partial_mu. It has not been replaced by a flat angular operator.

Relative to the sphere the interior perturbation is the actual scalar multiplication
V_Phi(s,mu)=k^2 exp(2s)(J-b^2)+K.                            (12)
It is O(epsilon) on the uniform larger ellipses of widths w(s)+delta. Consequently it is a small multiplication operator on A_(w(s))^p uniformly in s, for p=1/4. Here is an explicit all-mode justification. The Legendre coefficients v_j of a holomorphic bounded function on a wider ellipse obey |v_j|<=C epsilon (j+1) exp(-(w(s)+delta/2)j), by truncating its Laurent/Chebyshev series and pairing with P_j. Multiplication by P_j in the orthonormal harmonic basis has bandwidth |l-m|<=j and entries of absolute value at most1, because its L2 operator norm is at most ||P_j||_infinity<=1. After exponential and polynomial conjugation, each entry is at most exp(w(s)j)(j+1)^|p|. Schur's row and column estimates therefore bound its norm by (2j+1)(j+1)^|p|exp(w(s)j). Summation gives the asserted O(epsilon) bound. No mode is cut off.

At the outer wall r=1 its reference area Jacobian is j_X=M sqrt(J): the meridian speed is sqrt(J) and Y/sin(theta)=M. The outward physical normal derivative is J^-1/2 partial_s. The TRUE outgoing boundary condition for y is therefore
y_s=B_Phi y,
B_Phi=1/2+M_s/(2M)+M^-1/2 Lambda_(X_1) M^-1/2.             (13)
This follows either by differentiating u=exp(-s/2)M^-1/2 y and using (4), or by substituting T_X=Lambda_X/[M sqrt(J)]. It retains every normal and gauge factor. Its base is
B_0 Y_l0=[1/2+kb H_l'(kb)/H_l(kb)]Y_l0.
Equation (8) and the same-weight multiplier bounds imply
||B_Phi-B_0||_(A_(sigma+L)^p->A_(sigma+L)^(p-1))<=C epsilon. (14)
The outgoing low-mode boundary condition is not replaced by -(N+1/2).

## 5. Exact spherical outgoing Green bounds

Let a=bQ and define phi_l(R)=j_l(kR)y_l(ka)-y_l(kR)j_l(ka),
A_l(s)=exp(s/2)phi_l(b exp s), C_l(s)=exp(s/2)H_l(kb exp s).
The Wronskian W(f,g)=fg'-f'g satisfies
W_R(phi_l,H_l(kR))=H_l(ka)/(kR^2),
W_s(A_l,C_l)=H_l(ka)/(kb)!=0.
Thus for L0=partial_s^2-(N+1/2)^2+k^2b^2 exp(2s), the exact inner-zero, outer-outgoing inverse kernel is
G_l(s,s')=kb A_l(min(s,s'))C_l(max(s,s'))/H_l(ka).           (15)
Its derivative jump is +1. It imposes A_l(s0)=0 and partial_s-B_0 at0; no shell Dirichlet resonance occurs, even in low degrees. The lift for a nonzero outer boundary load R_l in y_s-B_0y=R is
Z_l(s)=-G_l(s,0).                                         (16)
Indeed its outer Robin trace is +1 by the same Wronskian. The base Poisson factor for inner y(s0)=g is
D_l(s)=C_l(s)/C_l(s0).

Using (1) uniformly on R in [a,b], and estimating the TWO products of phi separately rather than dividing by their cancelling difference, gives
|G_l(s,s')|<=C/(l+1) exp(-(l+1/2)|s-s'|),
|D_l(s)|<=C exp(-(l+1/2)(s-s0)).                            (17)
The second product of phi contributes exp(-(l+1/2)(s+s'-2s0)), which is no larger than the first bound. The constants can be enlarged for the finitely many lower degrees, since their denominators H_l(ka) do not vanish and the real compact square is fixed. This gives full uniform bounds for all l and Q in I. Differentiating (15) in s costs at most C(l+1); further derivatives follow from the ODE away from its diagonal. These facts follow from the same differentiated series bounds in section1.

Let X be the Banach space with norm
||y||_X=sup_(s0<=s<=0)||y(s)||_(w(s),p),
requiring that exp(w(s)N)y(s) be continuous in the fixed polynomially weighted l2 space. The exact identity
w(s)-w(s')=s-s'
and (17) give
||G F||_X<=C||F||_X,
||Z R||_X<=C||R||_(sigma+L,p-1),
||D g||_X<=C||g||_(sigma,p).                               (18)
For the first estimate use Minkowski's integral inequality and
exp((w(s)-w(s'))l)exp(-l|s-s'|)<=1.
For the boundary lift use w(s)-w(0)=s and the factor (l+1)^-1 in (17). The base Poisson factor gives the last estimate. The continuity assertions follow by density of finite harmonic sums and these uniform estimates; dominated convergence handles the integral. Thus (18) retains the exact weight gain L. It does not assert a two-derivative elliptic gain at this critical increasing weight.

## 6. Constructing the ACTUAL deformed propagation

Solve, on this fixed space X,
y=Dg-G[V_Phi y]+Z[(B_Phi-B_0)y(0)].                        (19)
Sections4--5 show that the norm of the last two linear terms is at most C epsilon. Choose epsilon with C epsilon<1/2. The Neumann series therefore yields a unique solution in X, with
||y-Dg||_X<=C epsilon||g||_(sigma,p).                       (20)
This is a convergent all-mode correction including the true outgoing boundary perturbation, not a bounded-shell replacement.

We check physical identification, not just an abstract integral equation. Since sigma>0, all elements of X have uniformly smooth angular restrictions on the REAL sphere, with every angular derivative controlled by a fixed smaller positive exponential weight. The source V_Phi y and the outer load in (19) are correspondingly smooth there. The differentiated kernel bounds and its jump show that (19) is a classical solution of (11) in the real annulus, smooth in angle, C2 in s and then smooth by differentiating the equation; it has y(s0)=g and boundary condition (13). Equivalently these assertions follow first for finite angular approximations and then in real C^m by the exponential bounds. Inverting the regular gauge gives a true three-dimensional axisymmetric solution, including both poles. At the outer wall attach the ACTUAL outgoing exterior solution whose trace is M_1^-1/2 y(0). Formula (13) matches its normal derivative exactly. Green's identity therefore produces no surface source at the attachment. The glued field is an outgoing exterior Helmholtz solution for the inner obstacle, with datum Q^-1/2 M_Q^-1/2 g. Its uniqueness follows from the real variational exterior construction of section2 applied at the inner embedding (or its identical construction at radius a). Hence it is precisely the physical outgoing Dirichlet propagation E_Phi,Q of that datum. No equality in a buried component, exterior pole, or globally conformal map is assumed.

Define
K_Phi,Q=Q^-N M_1^(1/2) E_Phi,Q Q^-1/2 M_Q^-1/2.           (21)
Multiplication and composition order are as written. Equations (19)--(20) prove that K maps A_sigma^p boundedly to itself and
||K_Phi,Q-K_0,Q||<=C epsilon.
Its spherical diagonal is
K_0,Q Y_l0=Q^(-l-1/2) H_l(kb)/H_l(kbQ) Y_l0.              (22)
Every diagonal value is nonzero, and by (1) they tend to Q^(1/2) uniformly on I. The finitely many lower values have a positive minimum in modulus on compact I. Thus K_0,Q has a bounded inverse. Taking epsilon smaller once more, K_Phi,Q is boundedly invertible on A_sigma^p. In particular (21) maps onto the ENTIRE stated output space; this is not merely an upper bound on the chosen field. At fixed real Q the construction also depends holomorphically on a complexified small Phi in its fixed geometry norm: all variational inverses, gauge factors, multipliers and the final Neumann inverse are norm-holomorphic on the common bounded spaces. Uniformity for real Q in I is asserted; no unproved complex-Q change of exponentially weighted spaces is needed.

## 7. Domain test on the ACTUAL residual and its physical limit

Let q be any axisymmetric Helmholtz incidence entire on C3. Its complete traces q_a=q composed with X_Q and q_b=q composed with X_1 belong to A_sigma^p and A_(sigma+L)^p, respectively. In fact the strict geometric margins give a slightly larger ellipse for each trace. To see the axis condition without dividing by a square root, expand the entire rotation-invariant function in powers of the axial coordinate and of x_1^2+x_2^2; each invariant homogeneous Taylor polynomial has this form. On the embedded complex sphere these become Z and r^2(1-mu^2)M^2. Uniform convergence on compact sets proves holomorphy through mu=+/-1. The same fact follows by complexifying its SO(2) invariance. No angular density replaces q.

For the ACTUAL total field U=q+s with inner zero boundary,
F=U|_(outer)=q_b-E_Phi,Q q_a.                             (23)
Consequently M_1^(1/2)F belongs to A_(sigma+L)^p by (21). The complete actual residual is thus in the domain of the actual normalized outgoing inverse. The explicit outgoing correction with outer trace -F has inner trace
f=-Q^-1/2 M_Q^-1/2 K_Phi,Q^-1[Q^-N M_1^(1/2)F].            (24)
It is smooth on the whole real inner wall because sigma>0, and its outgoing extension is the actual solution just constructed. It has no source in the exterior of that inner obstacle. Adding it to U preserves q and cancels the WHOLE outer trace exactly, but generally changes the inner trace to f. Formula (24) is not a real normal displacement and is not a two-obstacle counterpair. The compatibility f=-gamma_a h_a with real h_a, together with the other shape terms, remains a separate equation. Thus this is a new actual complex outgoing range bridge, not a concealed solution of the nonlinear real-wall problem.

## 8. Relation to the actual prescribed-first-field family and original target

The proof above does not select or change a first field. It applies to any fixed holomorphic V on C minus0 in Phi_t=bw+tV and Q_t=qbar+t ell, for sufficiently small real t depending on the ONE annulus (9) and sigma. The complete phase019 carrying proof appended to this submission provides exactly that property for its actual Laurent V, both entire first wall velocities, its exact compatible u,chi and full W. It also supplies the actual corrected entire q_t. Applying (21)--(24) therefore uses the same trial walls, same incidence and same W; the finite compatibility cancellation is not rolled back or silently replaced. No unchanged certificate is being rerun as a new result: it is a carrying dependency of this actual-family application, while the new operator statement and proof are (3)--(24).

All normalizations above retain an arbitrary fixed k>0. For a different prescribed axis d use a real orthogonal rotation sending e_z to d. This preserves the Euclidean equation, outgoing condition, boundary traces and incident amplitude. The appended carrying proof gives the precise scaling of its dimensionless auxiliary base to the already fixed k. Nothing here supplies the pure-plane endpoint or narrows the original uniqueness class.

The exact original physical arrow remains a nonzero-parameter coupled real-wall/outgoing whole-boundary solution with the prescribed complete W and globally entire common incidence. This proof closes an actual deformed complex propagation estimate and the actual-residual domain test; it does not supply the conjugate real-wall inverse or a convergent nonlinear geometry correction.

## 9. Primary grounding and reproducibility

The direct variational proof was informed by Simon Chandler-Wilde, Zurich Summer School notes, sections1.5--1.7, especially Theorem1.14: the bounded-domain Helmholtz problem with the exact exterior spherical DtN is equivalent to the outgoing exterior problem, by matching Cauchy traces and the outgoing expansion. Its complete proof and Fredholm argument were inspected from the downloaded primary notes. Equations (1)--(5) supply the needed statement and proof here, including small complex embeddings and the sign of the inner conormal, so no uninspected general theorem about complex obstacles is imported. Riesz representation, elementary trace estimates and the compact-operator inverse argument are given in their used scope above.

Escapil-Inchauspe--Jerez-Hanckes, arXiv:2011.10344, Theorems3--4 and the carrying Cauchy-data derivative argument, were inspected as ordinary Sobolev shape-calculus background. They do not assert our exact exponential angular weight and are not used as a premise for (8). The periodic infinite-depth harmonic result arXiv:2201.04675 was already scope-checked in phase019 LIT2; it is not substituted for (13). The elementary harmonic rotation and radial formulas are proved above. No floating-point or finite-section computation is evidence for (19)--(24).

The exact new statement and this complete proof, together with the actual-family carrying proof, are materialized as UTF-8 bytes. No new runtime, package, model, service or formalization is required. Fresh independent verification must assess this entire statement and proof; no historical verdict is a premise.
