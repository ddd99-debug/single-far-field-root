# Actual second-order self-phase test at the complex physical dipole

AUTHOR EXPLORATION; no existence or original conclusion. This is a necessary second-order condition, conditional on a genuine first-order reconstruction as in REDUCTION.md. It is not an assigned phase on an arbitrary shell.

At wall r_j put c_j=j_1'(r_j), s=sin(theta), and q_j=c_j s exp(i phi). Write the first derivative for the linear incidence homotopy as

    W=W_0(r,mu)+exp(2i phi)W_2(r,mu)-q0.

The complete zero-wall condition is W_0=f_j, W_2=conjugate(f_j). The real normal velocity is

    v_j=-(f_j exp(-i phi)+conjugate(f_j)exp(i phi))/(c_j s).

Let g_0=partial_r W_0 and g_2=partial_r W_2 at that wall. The necessary second variation with arbitrary REAL acceleration b is

    Z=-2v partial_r W-b q+Hcurv v^2 q.

Since the incidence homotopy is linear, Z must be purely outgoing. The coefficient of exp(i phi) in the imaginary part after removing that azimuthal phase is therefore prescribed as

    R_j(mu)=2/(c_j s) Im[f_j g_2+conjugate(f_j)g_0].

The acceleration contribution in this sector is real; the curvature contribution is also real. The radial derivative of -q0 contributes only azimuthal sectors 0 and 2 when multiplied by v. Thus it cannot change this self-phase imaginary datum. The quotient is smooth in the m=1 spherical class because f_j is divisible by s^2.

## The lowest resonant moment DOES NOT give an obstruction

Use B_l(mu)=s P_l'(mu), so B_1=s. Its squared integral is 2l(l+1)/(2l+1). If R_{j,1} denotes the coefficient at l=1, then

    R_{j,1}=3/(2c_j) Im integral_-1^1 [f_j g_2+conjugate(f_j)g_0] dmu.

The IMAGINARY PART of the integral is the sum of radial currents of the m=0 and m=2 parts of W. Different azimuthal sectors are orthogonal on integrating phi; -q0 has zero radial current. For a genuine Helmholtz W the divergence-free current Im(conjugate(W)grad W) gives a real constant C such that the imaginary part of this integral equals C/r_j^2. Its complete complex value need not obey that law. Since j_1(r_j)=0, the Wronskian gives

    c_j y_1(r_j)=-1/r_j^2,
    R_{j,1}=-(3C/2)y_1(r_j).

Hence the compatibility relation

    R_{b,1}y_1(a)-R_{a,1}y_1(b)=0

holds AUTOMATICALLY. Claiming a nonzero lowest resonant defect as a generic quadratic obstruction would conflict with this exact conservation law. A finite truncation can violate the trace identities and produce a spurious defect.

## The remaining full angular tail is consequential

For l different from 1 write the outgoing m=1 component of Z as z_l h_l^(1)(r)B_l(mu). Real imaginary-trace data on both spheres determine

    Re z_l=[R_{a,l}j_l(b)-j_l(a)R_{b,l}]/phi_l(b),
    Im z_l=[y_l(a)R_{b,l}-R_{a,l}y_l(b)]/phi_l(b),
    phi_l(b)=y_l(a)j_l(b)-j_l(a)y_l(b).

The native phase-1 shell argument proves that only l=1 is resonant at these consecutive j1 zeros. Thus the displayed denominators are nonzero for l!=1, but they supply no automatic convergence of the outgoing series. The outgoing coefficients must satisfy sufficient bounds for Z and its boundary derivatives throughout r>=a. Arbitrary smooth prescribed R_a,R_b need not meet these bounds. This is a genuine necessary physical test of the proposed construction, not a proof about arbitrary obstacles.

For a reproducible projection, let P_j(mu)=Im[f_j g_2+conjugate(f_j)g_0]=sum p_{j,n}P_n(mu). Then

    R_{j,l}=2(2l+1)/(c_j l(l+1))
               *sum_(n<=l-1,l-1-n even) p_{j,n}.

This follows by expanding P_l' and Legendre orthogonality. The full tails and the endpoint zero identities must be controlled before cancellation in this expression can be used. A numerical high-mode test must vary the first-order truncation too, so that a fake second-order blow-up from an unresolved first-order tail is not mistaken for a theorem.

## One known first-order freedom cannot alter the high self-phase data

One may add the actual homogeneous first-order direction W_h=i alpha h_1^(1)(r) sin(theta)exp(i phi), alpha real. Its wall velocity is the real constant v_h=alpha y_1(r_j)/c_j. Expanding the second-order source gives

    Delta R_j=-2 alpha^2 y_1(r_j) B_1(mu).

Thus this particular free direction leaves every l>=2 self-phase datum unchanged. Cross products with the forced m=0/m=2 components lie in sectors m=0 and m=2. There is also a REAL m=1 cross term with the original -q0 contribution; it does not contribute to R_j. This calculation does not classify or exclude any other homogeneous first-order directions.

An independent author audit of the pre-clarification text and scripts is stored privately under .runtime/c018_reduction_audit_001/c2_audit_001/. It supplies these clarifications and the precise error amplification bound for finite traces. It is not the actual native fresh verifier and is not an infinite-tail certificate.
