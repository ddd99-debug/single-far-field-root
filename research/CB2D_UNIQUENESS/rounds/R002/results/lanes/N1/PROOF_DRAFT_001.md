# N1: analytic wall and the complete source obstruction

RH_MODE=RETHLAS_ONLY. Round R002, author N1. This is a branch calculation, not a proof of N2 or CB2D. The original fixed k,d, unit plane wave, true normal orientations, and every resonant shell mode are retained.

## 1. Precise nested hypothesis

Let D_- and D_+ be the original legal Jordan materials, with cl(D_-) compactly contained in D_+. Put A=D_+\cl(D_-). Assume, for the purpose of the N2 contradiction, that the actual field U=p+s for D_- also vanishes on Gamma_+. Here p(x)=exp(ik d dot x), only s is outgoing, and k,d were fixed before the obstacles. The actual normal q_- is measured in the direction from D_- to A. On Gamma_+ the normal nu_+ points from D_+ to its exterior.

## 2. Analyticity of the outer wall, including critical zeros

**Claim.** Gamma_+ is a real-analytic embedded curve. This does not assert analyticity of Gamma_-.

**Dependencies.** Interior analyticity of constant-coefficient Helmholtz solutions, analytic implicit function theorem, and uniqueness of analytic continuation. No boundary analytic regularity theorem is used.

**Proof.** Fix x0 on Gamma_+. Some real phase projection h=Re(exp(-i beta)U) is not identically zero near x0; otherwise U vanishes on an open ball, then throughout its connected true exterior, contradicting the plane-wave plus outgoing asymptotics. Since x0 has positive distance from cl(D_-), h is real analytic in a full ball. Let m be its least nonzero Taylor degree. The degree m-2 part of (Delta+k^2)h=0 shows that its leading homogeneous polynomial P_m is harmonic. In two dimensions it has the form r^m(A cos(m theta)+B sin(m theta)) with (A,B) nonzero.

Take a regular C-infinity parameter gamma(s) of Gamma_+ with gamma(0)=x0. The limiting tangent direction e(theta0)=gamma'(0)/|gamma'(0)| is a zero of P_m on the unit circle. Every such angular zero is simple. The expression

    Q(t,theta)=t^(-m) h(x0+t e(theta))

extends real analytically across t=0 by the convergent Taylor series, and Q_theta(0,theta0) is nonzero. Hence its zero locus near (0,theta0) is theta=Theta(t), with Theta analytic. For small s, set t(s)=s |(gamma(s)-x0)/s|. This is a smooth signed radial coordinate with t'(0)=|gamma'(0)|>0. The quotient (gamma(s)-x0)/t(s) has angle tending to theta0 on both sides of zero. After inverting t(s), the curve's angle solves Q(t,theta(t))=0 and therefore equals Theta(t) by local uniqueness. Thus its image is x0+t e(Theta(t)), an analytic regular arc. This includes m>1 and every point with grad U=0. Compactness gives an analytic atlas for Gamma_+.

**Scope.** The argument needs a full physical neighborhood of x0. It cannot be applied to Gamma_-, at which U is given only on the fluid side.

## 3. Full physical source sequence with signed integer order

Choose any o and R such that cl(D_+) is strictly inside C_R(o), and write d=(cos alpha,sin alpha). Use mean Fourier coefficients in the polar angle about o. With H_m=H_m^(1)(kR), the outgoing DtN symbol is lambda_m=k H_m^(1)'(kR)/H_m. The signed integer expansion of p is

    p(o+r e(theta))=exp(ik d dot o) sum_(m in Z) i^m exp(-im alpha) J_m(kr) exp(im theta).

The Wronskian J_m Y_m'-J_m' Y_m=2/(pi kR) gives

    b_m=[(partial_r-Lambda_out)p]_m
       =-2i exp(ik d dot o) i^m exp(-im alpha)/(pi R H_m),
    H_(m+1) b_(m+1)=i exp(-i alpha) H_m b_m,  m in Z.

For negative integers, J_-m=(-1)^m J_m and H_-m=(-1)^m H_m; the same Wronskian and recurrence remain valid. There is no absolute-value substitution in the recurrence. Since J_m and Y_m have no simultaneous positive real zero, every denominator is nonzero. The actual U satisfies precisely this b on the same physical circle.

The equivalent normalized sequence

    a_m=(i pi R/2) H_m b_m

has a_m=exp(ik d dot o) i^m exp(-im alpha). Thus |a_m|=1 for every m and a_(m+1)=i exp(-i alpha)a_m. This is much stronger than b_m nonzero.

## 4. What an exterior conformal chart does and does not provide

Let f map |w|>1 conformally onto the exterior of D_+, with f(w)=a w+c+O(1/w), a>0. Analyticity of Gamma_+ permits conformal extension to a sufficiently thin collar across |w|=1. It does not imply that f extends as a univalent map all the way to Gamma_-.

On every region where this chart is valid, set v=U composed with f, h=d dot f, n=|f'|^2. Then

    Delta v+k^2 n v=0,
    Delta log n=0,  Delta h=0,  |grad h|^2=n,
    div(exp(2ik h) grad(exp(-ik h)v))=0.

The physical measurement circle pulls back to gamma_R=f^(-1)(C_R(o)), which is generally not a parameter circle. With lambda=|f'| and T_f g=g composed with f, its exact condition is

    (partial_nu_w-M_lambda T_f Lambda_out T_f^(-1))v
      =lambda (b composed with f) on gamma_R.

Normal density transforms by q_x ds_x=(partial_nu_w v)ds_w. No trace, source mode, or phase may be discarded. An annulus chart g:{rho<|z|<1}->A makes both shell boundaries circles and yields a positive log-harmonic weight, but does not by itself supply any exterior extension or permit replacement of gamma_R by a parameter circle.

## 5. First direct conformal attack and its exact unpaid step

In a shell annulus chart, angular differentiation preserves zero boundary traces but satisfies

    (-Delta-k^2 n)partial_theta v=k^2 n_theta v.

Thus projection onto any angular index couples it to every Fourier mode of n. The exact source recurrence in section 3 is an exterior condition on a physical circle, and neither log-harmonicity of n nor analyticity at the outer wall diagonalizes that coupling. The R001 A1 and A2 examples retain the listed local constraints but have a different incident sequence; they prohibit removing the source recurrence, not the current full target.

A sharper possible statement would be: every shell eigenfunction that continues to the full exterior with the allowed physical growth has a de-Hankel source sequence a in l2(Z). That statement would immediately exclude the plane wave because |a_m|=1. No proof of this statement has been obtained. Finite dimensionality of the shell eigenspace does not imply l2 regularity of its incoming angular distribution. This is the precise gap in this attempted improvement.

## 6. Next independent attack

Study the actual Cauchy continuation across the analytic outer wall through a nonlocal Helmholtz reflection operator, including its integral remainder. The question is whether the second complete zero wall forces a genuine continuation orbit or a restriction on the incoming angular singularity. A pointwise Schwarz reflection law is unavailable for a curved Helmholtz wall, and the unknown inner wall is not thereby analytic.

First open branch arrow: the complete fixed source, together with the two actual zero walls, forces an impossible incoming-source or continuation condition. The sections above do not establish that arrow.

## Reproduction and current status

The calculations are exact, with no numerical certificate. Recheck the signed radial coordinate in section 2, the signed-order Wronskian in section 3, and the physical circle pullback in section 4. External Bessel references are the NIST DLMF identities 10.4.1, 10.4.3, 10.5.2, and 10.12.1--10.12.3 already fully stated in the assigned R001 A draft. No whole-problem verifier has been invoked.

Terminal status for this draft: CHECKPOINT.
