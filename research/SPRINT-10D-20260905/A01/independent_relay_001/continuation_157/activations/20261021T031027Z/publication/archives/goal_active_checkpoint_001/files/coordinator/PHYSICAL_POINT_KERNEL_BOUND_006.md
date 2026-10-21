# Uniform physical observation kernel norms on the original box
Author derivation for the SAME frozen x0=r_* e2 and actual quartic Sigma, not an independent verification.

Put z=x0/rho and Z=|z|. The exact quartic radius r(theta) satisfies .786<r_*<=r(theta)<=Rmax<.89. Also y.nu>=r_*. The radial area Jacobian is J(theta)=r(theta)^3/(y.nu)<.9. Throughout rho<=.77, Z>1.02. With mu=theta.e2,
 |z-r(theta)theta|^2=(Z-r(theta))^2+2Zr(theta)(1-mu)
 >=a+b(1-mu),
 a=169/10000, b=8/5.
All inequalities follow from exact squared/polynomial comparisons; z is outside the entire containing ball, so no angular source contact is omitted.

Hence I2=integral_Sigma |z-y|^-2 dS and I4=integral_Sigma |z-y|^-4 dS obey
 I2 <=(2*pi*(9/10)/b)*log((a+2b)/a)<19,
 I4 <=4*pi*(9/10)/(a*(a+2b))<210.
For the first inequality use pi<22/7 and log((a+2b)/a)<53/10; the latter follows from the exact positive Taylor lower sum for exp(53/10). The companion Fraction script checks these rational inequalities. No quadrature or unknown geometric constant is used.

For real0<kappa<13,
 ||Phi_kappa(z-.)||_2 <sqrt19/(4*pi)<11/30,
 ||partial_nu_y Phi_kappa(z-.)||_2
 <=(kappa*sqrt(I2)+sqrt(I4))/(4*pi)<6.
The second line retains both terms of the full differentiated kernel and uses sqrt19<22/5, sqrt210<29/2, pi>3.

For the exact outgoing error w with trace g and normal trace q, exterior Green therefore gives
 |w(z)| <6G+(11/30)X.
Using the already proved full exterior estimate X<31G+(17/5)T yields the explicit improvement
 |w(x0/rho)| < (35/2)G+(5/4)T
uniformly on the ENTIRE ORIGINAL rho-k box. This replaces 60G+5T without changing any actual field or experiment. Apply it only after continuous G,T are genuinely certified; by itself it is not a nonzero physical response.

