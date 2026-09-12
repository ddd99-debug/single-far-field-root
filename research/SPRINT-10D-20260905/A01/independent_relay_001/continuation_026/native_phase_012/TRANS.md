# The actual PDE cancellation at a candidate source saddle

Author downstream derivation, outside req1. Its purpose is to test the applicability of the attempted signed saddle asymptotic, not to assert regularity of the actual field at an unproved continuation point. Symbols and exact source are those of N and ATTACK. In particular rho(mu,xi)=b+A_b(mu)xi+D xi^2, xi=w Psi, and s^2=1-mu^2. All products are bilinear.

## Exact geometry

At fixed azimuth phi, partial_mu xi=-mu xi/s^2, and partial_phi xi=i xi. Therefore

 J=rho^2+grad_S rho dot grad_S rho
  =rho^2+s^2 rho_mu^2-2mu xi rho_mu rho_xi-xi^2 rho_xi^2,

where the displayed rho_mu is at fixed xi. Set

 H=rho+xi rho_xi,
 G=s^2 rho_mu+2mu rho,
 Phi=log(s^2/(xi rho)).

Then Phi_xi=-H/(xi rho), Phi_mu=-G/(s^2 rho), and the EXACT identity is

 J=(rho-xi rho_xi-2mu rho_mu)H+rho_mu G.

Consequently every joint stationary point of ATTACK's phase, away from xi rho s=0, is a characteristic point J=0 of the actual limiting outer wall. This calculation retains the dependence xi=w sqrt(1-mu^2)exp(i phi); differentiating at fixed xi in the spherical metric would be incorrect.

## Actual source and the first integration-by-parts amplitude

Suppose, CONDITIONALLY, that the actual limiting Eulerian field U extends holomorphically to such a wall point, and is zero on the wall there. Write its wall radial derivative as U_r=Psi B(mu,xi). On the chart in question Psi!=0. The actual outward-shell density is then beta=J B. This is an identity for the actual field, with its normal derivative; it does not license prescribing B freely or asserting that it continues.

Define the vector field in the two coefficient variables

 V=xi(rho-xi rho_xi-2mu rho_mu)partial_xi+s^2 rho_mu partial_mu.

The preceding identity gives

 beta/rho = -B V(Phi).

The complete source contour integrand is exp(m Phi) F_m(rho) beta/rho. On any justified integration chain without boundary contributions, one integration by parts rewrites its integral as

 (1/m) integral exp(m Phi) div(F_m(rho) B V) dxi dmu.

With boundary contributions they must be retained; the identity is local algebra and does not establish an admissible global contour. It already shows why replacing beta by a nonzero independent amplitude at a stationary point is inconsistent with a holomorphic actual field there.

## Helmholtz trace condition cancels the next limiting amplitude as well

For a Helmholtz germ zero on r=rho, writing U=(r-rho)b_tilde in spherical coordinates gives, on J=0,

 -2 grad_S rho dot grad_S b+(2rho-Delta_S rho)b=0, b=U_r|wall.

Proof: in Delta+1=partial_r^2+2r^-1 partial_r+r^-2 Delta_S+1, substitute U=(r-rho)b_tilde and evaluate at r=rho. The coefficient of partial_r b_tilde is 2J/rho^2, so vanishes at J=0; multiplying the remaining identity by rho^2 gives the displayed condition. There is no division by b or by J.

For b=Psi B the chain rule gives

 (grad_S rho dot grad_S b)/Psi
 = (s^2 rho_mu-mu xi rho_xi)B_mu
   -(mu rho_mu+xi rho_xi)(B+xi B_xi),

and

 Delta_S rho=s^2 rho_mumu-2mu rho_mu-2mu xi rho_muxi-xi^2 rho_xixi-2xi rho_xi.

The divergence in (mu,xi) is

 div V=Delta_S rho+H-2mu rho_mu.

At a joint stationary point H=G=0, xi rho_xi=-rho and rho_mu=-2mu rho/s^2. Thus

 V=2xi rho(1+mu^2)/s^2 partial_xi-2mu rho partial_mu,
 div V=Delta_S rho+4mu^2 rho/s^2.

Substituting these relations in the exact trace condition yields

 div(B V)=0

AT THAT POINT. Since F_m tends to1 locally with its derivatives (ATTACK's full finite formula and Cauchy estimates), the first limiting amplitude after integration by parts also vanishes there. The terms from derivatives of F_m, higher saddle corrections, possible boundary chains and higher actual B derivatives remain. No all-orders cancellation is asserted.

## Consequence for the attempted attack

The naive nonzero-leading-amplitude saddle proof has not been obtained. If a proposed contour makes U holomorphic at the saddle, it must include these two forced cancellations. If it reaches a singularity of the actual field instead, the type, coefficient and continuation component of that actual singularity must be established independently. Neither case is decided by arbitrary-load inverse failure, a geometric stationary point or the first field. This is the precise new PDE constraint found while executing the source-tail test, not evidence that the original family fails or that the source is entire.
