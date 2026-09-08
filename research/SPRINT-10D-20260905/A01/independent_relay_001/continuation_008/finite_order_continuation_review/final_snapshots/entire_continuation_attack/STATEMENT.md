# Canonical complex-radius poles and failure of fixed entire function spaces

Dependency tag: UNCONDITIONAL_FROM_THE_SPECIFIED_CANONICAL_FIRST_ORDER_CONSTRUCTION_AND_ITS_COMPLETE_CARRYING_PROOF.

Set k=1. Let a<b be the first two positive zeros of j_1, and use the exact complete canonical coefficients Y_l and real first velocities f_a,f_b of `COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`. For R=a,b write

    kappa_R=j_1'(R), h_l=j_l+i y_l,
    T_a,l=1, T_b,l=h_l(b)/h_l(a),
    K_R(t)=sum_(l>=2) T_R,l Y_l P_l''(t).

Let Q={theta in C^3:theta_x^2+theta_y^2+theta_z^2=1}, with complex bilinear squares, and define Psi=theta_x+i theta_y, Psi_minus=theta_x-i theta_y. The holomorphic extension of the canonical velocity is

    f_R(theta)=-[Psi K_R(theta_z)+Psi_minus K_R#(theta_z)]/kappa_R,
    K_R#(t)=overline(K_R(overline(t))).

Each K_R is nonzero entire. Each f_R is holomorphic on Q, has finite exponential type in ||theta||, and restricts to the real analytic real first velocity on S^2.

**1. Additive-radius obstruction.** For every R=a,b, every sufficiently small nonzero real epsilon, every complex lambda!=0, and every entire Helmholtz field v extending holomorphically to C^3, the genuine real boundary residual

    theta -> v((R+epsilon f_R(theta))theta)
                  +lambda h_0(R+epsilon f_R(theta)),
    h_0(r)=-i exp(ir)/r,

has no holomorphic extension to all Q. The real radius is positive for small epsilon. The monopole lambda h_0 is outgoing at k=1 and is smooth on r>=a, with a finite spherical expansion; it can be arbitrarily small in an outgoing A2 coefficient space.

Explicitly choose real t_0 in (-1,1) with K=K_R(t_0)!=0 and s_0^2=1-t_0^2. The holomorphic curve

    theta(z)=((z+s_0^2/z)/2,(z-s_0^2/z)/(2i),t_0), z in C*,

lies in Q and contains the real latitude |z|=s_0. The complex radius vanishes at the nonzero roots of

    K z^2-(R kappa_R/epsilon)z+s_0^2 bar(K)=0.

Every such zero produces a genuine pole, of its multiplicity, in the outgoing term. An entire incident term is holomorphic there and cannot cancel that pole. Equality on the real latitude and the one-variable identity theorem rule out a different entire angular extension.

It follows that the full nonlinear whole-boundary map cannot take values in O(Q) on any open product neighborhood containing the continuous canonical shape direction and an independently variable outgoing monopole direction at the base (v,outgoing)=(U_0,0). In particular a fixed A1 or finite-exponential-type target cannot give that proposed formulation a nonlinear right inverse.

**2. Nonvanishing exponential-radius test.** With the same canonical first velocity, put

    rho_R,epsilon(theta)=R exp(epsilon f_R(theta)/R).

For every real epsilon this radius is positive on S^2 and nonzero holomorphic on Q. For every epsilon!=0 the trace h_0(rho_R,epsilon) is holomorphic on Q but satisfies no bound

    |F(theta)|<=C exp(A(1+||theta||)^p)

with finite C,A and 0<p<infinity. Thus log-radius coordinates remove the complex-zero obstruction but do not close any finite-order/type target containing the canonical input direction. They are not shown to fail in the all-growth space O(Q).

**3. Exact Banach Taylor-radius test.** For arbitrary fixed R>0, A>0 and 0<p<infinity, let

    X_(A,p)={F entire: sup_(t in C)|F(t)|exp(-A|t|^p)<infinity}.

The Taylor series in epsilon of h_0(R+epsilon t) has coefficients a_n t^n with

    a_n=-i exp(iR)(-1)^n R^(-n-1)sum_(j=0)^n(-iR)^j/j!,
    limsup_n ||a_n t^n||_(A,p)^(1/n)=infinity.

Every coefficient is an entire polynomial, but the parameter series has zero convergence radius in each fixed X_(A,p). This last example uses the explicitly stated zonal direction f=t; it is not substituted for the canonical direction in conclusions 1 and 2.

These are counterexamples to specific open product-domain and fixed-growth function-space formulations. They do not rule out a correlated exact solution manifold, a different parametrization with a suitable all-growth analytic scale, or any other convergence method. They do not construct an original fixed-plane equal-data pair, prove nonlinear continuation, or resolve the original uniqueness Goal.
