# Concrete analytic domains for the complete-box point certificate
This instantiates the earlier two-parameter point plan for ANY frozen polynomial source family of degree<=5 with sum_(s,j)|a_sj|<2500, all exact sources in alpha K, alpha=750001/1000000. Check those bounds on the actually chosen family before use.

Use kappa0=19737/1600, h=177/1000, zeta=(kappa-kappa0)/h. On the original real kappa interval [304/25,1001/80], |zeta|<=1. Keep the same x0=r_*e2, z=x0/rho. Every source has |source.e2|<=alpha*r_*, so the real observation-source distance is >.4 for rho in [.76,.77].

For ONE complex rho coordinate in |rho-rho0|<=1/20, holding kappa real, |z-z0| <=.787*.05/(.76*.71)<.073. The same quadratic estimate as the surface proof gives Re((z-source)^2)>.4^2/2-.073^2>.27^2. Thus the positive-real square root is holomorphic and |r|>.27, |Im r|<.073. Since kappa<13, exp(13*.073)<3. The field magnitude is <1+2500*3/(12*.27)<2500.

For ONE complex kappa coordinate in |kappa-kappa_real|<=1/20, holding rho real, |zeta|<13/10. The coefficient sum is <2500*(13/10)^5<9300. Real source distance is in (.4,1.704), hence |exp(i*kappa*r)|<exp(.05*1.704)<11/10. The whole field magnitude is <1+9300*(11/10)/(12*.4)<2500. The incident field at this observation is exactly1. A common complex slice bound M=10000 is therefore safely available without an unknown inverse.

Interpolate rho on its ONE full interval with h_rho=1/200, and kappa on32 equal intervals with halfwidth h_kappa=141/25600, using16 Gauss-Chebyshev nodes in each coordinate. Total point nodes=16*32*16=8192 (not full-wall nodes). The same contour formula and Lambda16<3 give uniform tensor error
 E <= E(kappa)+3E(rho),
 E(v)=2*tau/(tau-h_v)*M*(h_v/(2*(tau-h_v)))^16, tau=1/20.
The exact Fraction value is <1e-13.

Compute the REAL part's tensor interpolant coefficients by the exact finite DCT formula with a0=1, a_m=2:
 c_mn=(a_m*a_n/16^2)*sum_ij f_ij cos(m theta_i)cos(n theta_j).
On every parameter patch, ReP >=c00-sum_(m,n)!=(0,0)|c_mn|. Bound arithmetic errors and the node-evaluation error. The l1 norm of the nodal-error-to-coefficient map is at most (1+2*15)^2=961, so a proven uniform node error eps contributes <=961eps to this lower bound. Include separate DCT cos/arithmetic error and E. Do not assume old anchor point output applies to a changed polynomial family.

This uses all kappa/rho values in the rectangle, so in particular covers the actual subset kappa=rho*k for the original full box. It is a certificate mechanism with PAID analytic domains; actual field evaluations, exact input binding and positive lower bound remain to be supplied.

