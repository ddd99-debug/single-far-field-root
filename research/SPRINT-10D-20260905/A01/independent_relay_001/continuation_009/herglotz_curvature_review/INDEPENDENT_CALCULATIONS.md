# Independent checks of the Herglotz-curvature interface

Reviewer: azimuthal_audit / Peirce. These calculations review the new mapping and its scope; they do not modify any author source. The physical-ray lower-bound proof was authored by this reviewer and is explicitly treated as a separate carrying dependency, not relabeled an independent result of this review.

## 1. Normalization and the exact real-imaginary system

The positive m=1 basis is Y_l^+=Psi P_l'(t). The differentiated Legendre equation gives

    N_l=2pi integral_(-1)^1 (1-t^2)(P_l'(t))^2 dt
       =4pi l(l+1)/(2l+1).

There is no l=0 function in this basis. Write the inner outgoing trace coefficient as z_l=C_l+iD_l and the regular incident coefficient as A_l, with a_l=Im A_l. All radial j_l values at real radii are real. The two imaginary boundary equations are

    D_l=-q_a,l-j_l(a)a_l,
    Re(tau_l)D_l+sigma_l C_l=-q_b,l-j_l(b)a_l.

Substitution gives

    sigma_l C_l=n_l+[Re(tau_l)j_l(a)-j_l(b)]a_l.

For j=j_l(a), y=y_l(a), J=j_l(b), Y=y_l(b),

    Re(tau)j-J
       =[(Jj+Yy)j-J(j^2+y^2)]/(j^2+y^2)
       =y(Yj-Jy)/(j^2+y^2)=y sigma.

The denominator j^2+y^2 is strictly positive by the Wronskian. This identity holds even when y=0 and needs no Neumann quotient. For l>=2, sigma_l>0; hence C_l=n_l/sigma_l+y_l(a)a_l exactly. At l=1, both incident traces vanish because j1(a)=j1(b)=0. Thus the unchanged finite resonance is q_b,1=tau_1 q_a,1 and Re z_1 is free. A nonzero azimuthal m=0 or another paired sector cannot cancel this imaginary m=1 equation: the m=1 coefficient of Psi times a real shape is real.

The exact analytic modified defect is consequently

    N_H=N+R I_a-I_b,
    R(P_l')=Re(tau_l)P_l', I_R=sum j_l(R)a_l P_l'.

The l=1 contribution on the right is identically zero. Smooth outgoing trace implies rapid C_l. Multiplying it by the complete bound sigma_l<=C(ab)^l/(D_l E_l), and using D_l E_l>=(l!)^2 and the full polynomial bound |P_l'(t)|<=l3^l(1+|t|)^l, gives an entire bound C exp(C' sqrt(1+|t|)). The factor l is absorbed by the rapid sequence. This proves necessity of E2 for N_H, not sufficiency of E2 for the whole system.

## 2. Distribution harmonic normalization and complete degree bounds

For any complex orthonormal harmonic basis, the exact expansion of exp(i omega dot x) has coefficient 4pi i^l j_l(r) conjugate(Y_lm(omega)) multiplying Y_lm(theta). Choose Yhat_l1=Y_l^+/sqrt(N_l). Hence

    A_l=(4pi i^l/sqrt(N_l))<mu,conjugate(Yhat_l1)>.

For a distribution controlled by rotation words of length at most M, the degree-l rotation operators have L2 norm at most sqrt(l(l+1)); this follows from the sum-of-squares identity for -Delta_S and skew adjointness. A word of length at most M therefore has norm at most C(1+l)^M. The addition formula makes evaluation on the degree-l harmonic space have norm sqrt((2l+1)/(4pi)). Dividing by sqrt(N_l), which is comparable to sqrt(l), gives |A_l|<=C(1+l)^M, with the finite l=1 case included.

For a finite measure the exact bound reduces to

    |A_l|<=||mu||_TV (2l+1)/sqrt(l(l+1)).

Its square is 4+1/[l(l+1)], so its maximum for l>=1 is 9/2 at l=1. Thus the stated constant 3/sqrt(2) is correct. Real directions do not require a real density; arbitrary complex distributions are covered.

## 3. Complex sphere projection and the inner transfer gap

At theta_T=(sqrt(1+T^2),0,iT), the bilinear square is one, the Hermitian norm is sqrt(1+2T^2), and |Im(Rtheta_T)|=RT. The real azimuthal rotation average is an exact projector even at complex x, because the field is entire and the group action is real orthogonal. Such rotations preserve both the Hermitian norm and the norm of the imaginary part. Its m=1 value is sqrt(1+T^2)H_R(iT), with no missing factor of R: that factor, when present for a particular field, is already in its radial coefficient H_R.

The distribution estimate on the exponential kernel therefore gives

    |H_R(+-iT)|<=C(1+T)^M exp(RT)/sqrt(1+T^2).

The correct analytic imaginary part uses both signs:

    I_R(iT)=[H_R(iT)-conjugate(H_R(-iT))]/(2i).

It has the same bound; taking the numerical imaginary part of H_R(iT) instead would be wrong. The proof does not make that replacement.

The exact inner multiplier, without replacement by nu_l, satisfies |Re tau_l|<=C xi^l. Combining this with |j_l(a)|<=a^l/E_l, E_l>=2^l l!, the polynomial A_l bound, and the complete P_l' bound gives

    |R I_a(t)|<=C sum_l (1+l)^(M+1)
                           [(3a^2/(2b))(1+|t|)]^l/l!.

Applying powers of x d/dx to exp(x) yields polynomial times exp(c|t|), c=3a^2/(2b). Since a/b<3/4, c/b<27/32. Every finite mode is included in the constant. This is a deliberately nonsharp but strict gap. Together with the modified E2 necessity, it proves the exact polynomial-times-exp(bT) bound of the author statement. For M=0 the polynomial power is -1; strict smaller exponential terms are still absorbable for T>=1.

## 4. Low Neumann zeros, isolated sufficiency, and pole smoothness

Choose L so the normalized large-degree Neumann estimate makes y_l(a) nonzero for l>=L. The proposed tail b_l^H=-n_l/[y_l(a)sigma_l] is then well defined. If a smooth outgoing correction exists, b_l^H=a_l-C_l/y_l(a). The first term is polynomial; the second is rapid because C_l is rapid and |y_l(a)| tends to infinity. This proves necessity.

Conversely, polynomial b_l^H specifies polynomial harmonic moments of a distribution through the exact formula in Section 2. Pairing these moments with smooth harmonic coefficients converges and is bounded by a sufficiently high Sobolev norm, hence by some finite rotation seminorm. Taking A_l=i b_l^H for l>=L makes C_l=0 there. The imaginary outgoing coefficient is rapid. At every l<L with l>=2, use C_l=n_l/sigma_l+y_l(a)a_l without dividing by y_l(a), so a low Neumann zero creates no missing condition. At l=1 impose the unchanged resonance and choose the free real coefficient. There is no l=0 central mode.

Rapid coefficients in the nonunit basis remain rapid after multiplying by its polynomial norm. On any real r>=a the outgoing extension h_l(r)/h_l(a) preserves the needed smoothness, including derivatives at a. The quotient by Psi is a rapidly convergent P_l' series; each fixed derivative of P_l' on [-1,1] has a polynomial l bound. The quotient therefore extends as a real smooth function through both poles whenever its coefficients are real. This proves the stated central-block sufficiency, with no division at the poles. Other azimuthal pairs are outside this sufficiency claim.

## 5. Exact first-order freedom and the order-one forcing test

The complete homogeneous proof first removes the 0/2 pair using the full certified infinite commutator inverse. The sign Im tau_0<0 matters there: after that pair is removed there is no l=0 term, and the positive signs for every l>=2 force all higher modes to vanish in the real pairing identity. The remaining l=1 phase pair removes m=-1, leaving c i h1 Psi, c real. Thus the classification is not an assumption of finite azimuthal content for an arbitrary first velocity.

For this freedom f_R=f_p,R+c y1(R)/kappa_R. The quadratic cross terms have only m=0,2 because f_p has m=+-1 and W_p has m=0,2. The square term is a scalar multiple of Psi, hence entirely l=m=1. Its imaginary coefficient is c^2 y1(R), which automatically has the correct radius ratio. All nonresonant central coefficients, and therefore the exact N, are unchanged. The interpolation shift -kappa_R f_R Psi also has real central coefficients because f_R is real.

For the separate forcing test, the north-pole derivative functional <mu_*,phi>=(partial_u+i partial_v)phi(omega(u,v)) gives precisely

    v_*(x)=(i x_x-x_y)e^(ix_z)=i(x_x+i x_y)e^(ix_z).

It is an order-one distribution, and the transverse linear factor makes (Delta+1)v_*=0. Its m=1 quotient is iR e^(iRt), so I_R=R cos(Rt). With the prescribed test loads Q_R^*=-v_*(Rtheta), the complete second-order boundary equations are solved by incident v_* and zero outgoing correction. The modified central defect is exactly zero, while the unmodified defect is b cos(bt)-R[a cos(at)]. The strict inner type gives N_*(iT)=(b/2)e^(bT)(1+o(1)). This exactly shows that N not in E2 or an exp(bT) rate alone does not obstruct such a correction. These are prescribed test loads, not a demonstration that Q_R^*=f_R(W^+)' for any actual first-order solution.

## 6. A concrete topology countercheck

This independent example substantiates the necessity of the author's second-coefficient/strong-distribution-topology restriction. It is not part of the obstacle or actual-defect construction.

Choose h>0 and the complex direction zeta=(sqrt(1+h^2),0,ih), with zeta dot zeta=1. The globally entire Helmholtz wave

    v(x)=exp(i zeta dot x)

is not a real-direction distribution Herglotz wave: at real x=(0,0,-R) it equals exp(hR), whereas every finite-order real-direction Herglotz wave has a polynomial bound on real x by the exponential-kernel estimate with Im x=0.

Write its regular spherical expansion

    v(x)=sum_(l,m) A_lm j_l(r)Y_lm(theta).

Complexifying the exact plane-wave expansion gives A_lm=4pi i^l Y_lm#(zeta). The complex addition or polarization bound implies |A_lm|<=C B^l(1+l)^p for fixed B,p. For real epsilon define

    v_epsilon^reg(x)=sum_(l,m) exp(-epsilon^2 l^2)
                                      A_lm j_l(r)Y_lm(theta).

At every epsilon!=0 the normalized density coefficients A_lm exp(-epsilon^2l^2)/(4pi i^l) are rapidly decreasing, so they define a smooth density on the real sphere with precisely this Herglotz field. At epsilon=0 the series is the original v.

For every fixed derivative order j in epsilon,

    sup_(epsilon real) |partial_epsilon^j exp(-epsilon^2l^2)|
                                                     <=C_j(1+l)^j.

This follows by writing the derivative as l^j times a fixed Hermite polynomial in epsilon l times its Gaussian. On each compact real or complex spatial set, every fixed spatial derivative of the regular spherical term is bounded by a geometric factor times a fixed polynomial in l divided by a factorial. This follows from the complete solid-harmonic series; derivatives can also be bounded on a slightly larger compact by Cauchy's formula. The bound on A_lm and the 2l+1 multiplicity therefore permit normal convergence after every fixed spatial and parameter derivative, uniformly near epsilon=0. Consequently epsilon -> v_epsilon^reg is C-infinity into local smooth field topology, with v_0^reg=v.

Now set

    V_epsilon=(1-epsilon)U0+epsilon p+epsilon^2 v_epsilon^reg.

Every V_epsilon is a real-direction distribution Herglotz field: for epsilon!=0 its last term has a smooth density, and at zero it is U0. The path is C-infinity in local field topology and its second Taylor coefficient is v, which is not distribution Herglotz. Thus pointwise Herglotz membership, even together with local C-infinity parameter regularity, does not imply the required Herglotz second coefficient. In contrast, a strong-D' second jet supplies such a coefficient because testing the Herglotz kernels and their spatial derivatives over a fixed spatial compact is a bounded set of smooth test functions. The Herglotz map is continuous from strong D' into every local C^m seminorm.

The approximation here is not flat. Its even Gaussian expansion gives v_epsilon^reg-v=O(epsilon^2) in every fixed local smooth seminorm, generally with nonzero coefficient; the full incident path differs from (1-epsilon)U0+epsilon p+epsilon^2 v by O(epsilon^4). It supplies the same second jet only. Root separately reported a dyadic construction with a flat approximation conclusion; that different construction is not read or used as a premise of this example.

This exact example supports the author's stated scope restriction. It does not claim far-field agreement or any particular boundary shapes.
