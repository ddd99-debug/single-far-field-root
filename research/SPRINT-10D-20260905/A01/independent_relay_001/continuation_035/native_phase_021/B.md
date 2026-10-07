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

