# Distributional incident jets versus locally smooth Herglotz-valued paths

Author: root, Device A, requested GPT-6 Astra / ultra. Written during continuation 009. This is a scope countertest, not a physical same-plane counterexample. No native verification verdict is used as a premise.

## 1. Definitions and exact claims

Fix k>0. For a distribution mu on the real unit sphere define

    E_k mu(z) = <mu(omega), exp(i k z dot omega)>, z in C^3.

Distribution pairings are complex linear in the test function. A finite measure and a smooth density are particular distributions; the coefficient-one incident plane wave is E_k delta_d. Here “distribution-Herglotz” means this entire class, not just the often narrower L2-density class.

Claim A. A globally defined smooth solution v of (Delta+k^2)v=0 is tempered if and only if v=E_k mu for a distribution mu on S^2. Such a representation is unique. It extends holomorphically to C^3 and satisfies

    |v(z)| <= C (1+|z|)^M exp(k |Im z|)                 (1)

for some finite M,C. In particular all these v have polynomial pointwise growth on R^3. Conversely any polynomially bounded smooth global Helmholtz solution is tempered and has this representation.

Claim B. Suppose an entire Helmholtz field v is a limit, in C^infinity on each real compact, of finite spherical regular waves. There is a C^infinity map I:(-epsilon_0,epsilon_0)->C^infinity_loc(R^3) such that

    I(0)=U0, I'(0)=p-U0, I''(0)=2v,
    I(epsilon)=(1-epsilon)U0+epsilon p+epsilon^2 v
                  + a remainder flat at epsilon=0,     (2)

where U0 and p are any fixed distribution-Herglotz fields. For every nonzero epsilon the correction to (1-epsilon)U0+epsilon p has a smooth finite spherical-harmonic Herglotz density. Thus every I(epsilon), including I(0), is distribution-Herglotz. Flatness in (2) holds after every fixed number of parameter and spatial derivatives on every fixed compact. Claim B does not assert any common distribution bound on the normalized second-order correction.

Claim C. If v in Claim B is not distribution-Herglotz, I cannot have a representing density curve that is twice differentiable at zero in D'(S^2). Nor can its normalized second-order densities be bounded uniformly by one fixed finite-order distribution seminorm. These conclusions do not contradict the field curve's C^infinity local smoothness.

Application D. Apply Claim B to the entire quadratic correction v2 of the complete c008 M47 construction, with its unchanged real graph coefficients f_R,g_R and auxiliary base U0=j1(r)Psi, k=1, p=exp(iz). The resulting Herglotz-valued incident path gives actual far-field difference O(epsilon^3) on those graphs in each fixed C^m observation norm. No equality at nonzero epsilon, no graph continuation to epsilon=1, and no pair for the original fixed coefficient-one plane wave is claimed.

## 2. Proof of Claim A without a normal-derivative shortcut

For a distribution mu on the compact sphere, continuity means that for some integer M and C,

    |<mu,phi>| <= C max_{j<=M} ||nabla_S^j phi||_infinity.

Differentiating the exponential in a finite smooth atlas bounds this expression by the right side of (1): each fixed tangential derivative produces a polynomial in z with uniformly bounded smooth coefficients, while |exp(i k z dot omega)|<=exp(k |Im z|). Complex differentiation under the continuous pairing proves holomorphy and the Helmholtz equation. Restriction to real z is polynomially bounded, hence tempered.

Conversely let v be a tempered distribution solving the equation, and take the Fourier convention Fv(xi)=int exp(-i x dot xi)v(x) dx. Its transform T satisfies

    (|xi|^2-k^2) T = 0.                               (3)

For any smooth compactly supported test function whose support is disjoint from |xi|=k, division by |xi|^2-k^2 in (3) shows T annihilates it. Thus T is supported on that compact sphere. We must also rule out normal derivatives of surface distributions; support alone would not do so.

Put g(xi)=|xi|^2-k^2. In a collar of the sphere, g is a smooth normal coordinate because grad g is nonzero there. Any smooth function phi that vanishes on the sphere factors in this collar as g psi: in coordinates (omega,t=g), the fundamental theorem of calculus gives

    phi(omega,t)=t int_0^1 partial_t phi(omega,s t) ds.

A cutoff equal to one near the sphere permits this factorization to be used with a compactly supported psi, without changing T(phi). Equation (3) therefore says T(phi)=0 whenever phi has zero restriction to the sphere. Choose a fixed smooth compactly supported extension operator L from test functions on S^2 to the collar, satisfying (L f)(k omega)=f(omega). Define nu(f)=T(L f). This is a continuous distribution on S^2, and the preceding annihilation gives

    T(phi)=<nu(omega),phi(k omega)>.

Fourier inversion yields v=(2pi)^(-3) E_k nu as distributions. The right side is a smooth entire function, so equality is pointwise for the original smooth v. A different Fourier normalization only changes the harmless nonzero factor in the density. Injectivity follows by applying the Fourier transform and testing arbitrary L f. This proves Claim A, including the elimination of all normal derivative terms.

## 3. Finite spherical waves and the M47 approximation hypothesis

Use orthonormal complex spherical harmonics Y_lm. The plane-wave expansion gives

    int_S2 exp(i k x dot omega) Y_lm(omega) dOmega
       =4pi i^l j_l(k|x|) Y_lm(x/|x|).                (4)

Consequently every finite sum sum c_lm j_l(kr)Y_lm(theta) is E_k of the smooth finite density (4pi)^(-1) sum i^(-l)c_lm Y_lm. Formula (4) follows either by orthogonality in the full plane-wave expansion or by the Funk-Hecke integral; the phases here match the plus sign in E_k. At x=0 take the regular entire extension.

For application D the complete M47 proof supplies regular coefficients c_lm=alpha_lm+i beta_lm with |c_lm|<=C B^l, and a finite set of azimuthal orders. This is more than enough for partial sums to converge in C^infinity on each real compact. One direct check uses the homogeneous solid harmonic H_lm(z)=r^l Y_lm(z/r) and

    j_l(k r)/r^l = k^l/(2l+1)!!
       * sum_{q>=0} (-k^2 z dot z/2)^q /
           [q! product_{s=1}^q (2l+2s+1)].             (5)

This is an entire function of z dot z. On |z|<=R the series factor is at most exp(k^2 R^2/[2(2l+3)]). The solid-harmonic reproducing identity

    H_lm(z)=(2l+1)!!/(4pi l!)
              * int_S2 (z dot omega)^l Y_lm(omega)dOmega

and Cauchy-Schwarz bound it by (2l+1)!! R^l/(sqrt(4pi) l!). Combining with (5) bounds the degree-l contribution by a polynomial in l times C(B k R)^l/l!. This summable majorant proves compact complex convergence; Cauchy estimates on a slightly larger compact give every fixed spatial derivative. Thus no density approximation theorem with hidden domain hypotheses is needed for D.

## 4. Explicit smooth dyadic interpolation

Let ||f||_n be the maximum of real spatial derivatives through order n on |x|<=n. By the approximation hypothesis choose finite regular waves p_n such that

    ||p_n-v||_n <= 2^(-n^2), n>=1.                  (6)

Choose a nonnegative C^infinity bump eta that is zero outside [1/2,2], strictly positive in (1/2,2), and flat at both endpoints. For 0<|epsilon|<1/4 put

    chi_n(epsilon)=eta(2^n |epsilon|)
                        / sum_{j>=1} eta(2^j |epsilon|),
    V(epsilon)=sum_{n>=1} chi_n(epsilon) p_n.          (7)

The denominator is positive. At each nonzero epsilon only finitely many (indeed at most three) terms occur. On any neighborhood avoiding zero all sums are locally finite and smooth. Dyadic rescaling and compactness of one dyadic fundamental interval show, for each q,

    |partial_epsilon^q chi_n(epsilon)| <= C_q |epsilon|^(-q)

on its support, with constants independent of n. Active indices satisfy |n-log_2(1/|epsilon|)|<1. Set V(0)=v. For any fixed spatial compact, derivative order m, parameter order q and power L, sufficiently small epsilon has all active n>=m and containing that compact. Since sum chi_n=1, (6) gives

    ||partial_epsilon^q(V(epsilon)-v)||_{C^m(K)}
       <= C_q |epsilon|^(-q) max_active_n 2^(-n^2)
       = O(|epsilon|^L).                              (8)

For q>0 the equality uses sum partial^q chi_n=0. The quadratic exponent n^2 dominates every fixed multiple of log_2(1/|epsilon|). Repeated difference quotients and (8) show V is C^infinity into C^infinity_loc, with every positive-order derivative at zero equal to zero. Each V(epsilon), epsilon nonzero, is a finite sum of fields (4), with a smooth finite harmonic density. Define I by (2) with V replacing v. This proves Claim B.

## 5. Distribution topology is the missing uniform condition

The map E_k:D'(S^2)->C^infinity_loc(R^3) is continuous when distributions carry their strong topology. To see this directly, for fixed real compact K and finitely many spatial derivatives, all test functions (ik omega)^alpha exp(i k x dot omega), x in K, form a bounded subset of C^infinity(S^2). Strong convergence of distributions is uniform on that set. If mu(epsilon) is twice differentiable at zero in D' and E_k mu(epsilon)=I(epsilon), continuity gives E_k mu''(0)=I''(0)=2v. This is impossible if v is not distribution-Herglotz, by Claim A.

Let lambda_epsilon be the unique finite-density distribution representing V(epsilon). Suppose |<lambda_epsilon,phi>|<=C||phi||_{C^M} uniformly for small nonzero epsilon, for one fixed M,C. Along epsilon_j->0 the functionals extend to a bounded subset of the dual of the separable Banach space C^M(S^2). Banach-Alaoglu and a diagonal extraction on a countable dense set yield a weak-star convergent subsequence with limit lambda. Its restriction to C^infinity is a distribution. Evaluating the exponential tests and using (8) gives E_k lambda=v, a contradiction. This proves Claim C. The assertion concerns the normalized second correction, not a claimed lower bound on the unnormalized densities of I.

## 6. Actual scattering application and exact limitation

The complete M47 proof establishes actual smooth radial graphs R+epsilon f_R+epsilon^2 g_R, R=a,b, and actual scattered far-field difference O(epsilon^3) under the incident I_0(epsilon)=(1-epsilon)U0+epsilon p+epsilon^2 v2. It also establishes uniform exterior Dirichlet solution estimates for these graphs for sufficiently small epsilon. Those are the only physical inputs used here; the full proof must accompany a fresh submission of D.

For each graph separately, scattering depends linearly on the incident boundary trace. The difference between incidents I(epsilon) and I_0(epsilon) is epsilon^2[V(epsilon)-v2]. By (8) it is flat in every fixed spatial norm on a ball containing all the graphs. Uniform Dirichlet-to-far-field bounds from the M47 collar argument therefore make the change in each actual far field flat as well. Subtracting the two obstacles preserves the existing O(epsilon^3) estimate. This proves D without asserting that finite matching becomes exact equality.

If the c009 two-saddle and incident-range candidates later prove that this v2 cannot be tempered, Claims B-C still apply: the incident curve can be Herglotz at each parameter while its second derivative leaves that class. Conversely a theorem expressly requiring a distribution-Herglotz second jet survives this countertest. The original target fixes one coefficient-one plane wave at one k,d throughout, and none of these auxiliary varying-incident paths supplies its missing global proof or exact physical counterexample.

## 7. Source and verification scope

Claim A is an independently written standard Fourier-distribution argument. Related primary literature located and read in this continuation: Barceló, Folch-Gabayet, Luque, Pérez-Esteva and Vilela, arXiv:2004.01508v1, definitions (7), (21)-(22) and Corollary 1.11; it characterizes spherical distribution extensions through weighted real-space growth. No quoted proof or Sobolev equivalence from that paper is a premise of the elementary argument above. Claim B is the explicit interpolation proof here. D relies on the complete c008 M47 proof, not its verifier verdict. Fresh verification status for this document is NOT_SUBMITTED at writing.
