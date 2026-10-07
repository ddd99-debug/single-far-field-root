# Exact convergent two-phase hostile test and its physical limit

AUTHOR_RESEARCH pending any explicit inclusion in a fresh statement. This is not an original scattering pair.

The sign restriction in the circular result cannot be dropped using leading-mode counting: for constant D4=-3 kappa^3 sin(alpha)/640, n=3 equation(C1) has the two independent periodic real solutions cos(kappa s), sin(kappa s). The following finite formula realizes this at the FULL local PDE and whole-sheet level, not just finite formal order.

Fix R>0,k>0, put t=x^2+y^2, K=k^2, kappa=1/R, mu=-3/(4R^2), and h(X)=3X^2-3(K+mu)X^4/16. Define g(t) as the Taylor polynomial through degree4 at t=R^2 of the real analytic function

 h(R-sqrt(t)) / [R (sqrt(t)/R)^(3/2)].

Only this finite Taylor polynomial is used; g is a real polynomial. Let L_t=4t partial_t^2+8 partial_t. For j=0,...,4 set

 f_j(z)=(-1)^j/j! * partial_K^j [sin(sqrt(K)z)/sqrt(K)],
 W(t,z)=sum_(j=0)^4 (-1)^j (L_t^j g)(t) f_j(z),
 U_*(x,y,z)=(x+i y) W(x^2+y^2,z).

The K derivatives in f_j act only on the displayed sine expression, not on g. Every f_j is entire in z, real for real z, odd, and satisfies (partial_z^2+K)f_0=0, (partial_z^2+K)f_j=f_(j-1) for j>=1; f0'(0)=1 and f_j'(0)=0 for j>=1. Since L_t lowers polynomial degree, L_t^5g=0. Direct telescoping proves

 (Delta+K)U_*=(x+i y)[L_t W+W_zz+K W]=0

on all R3. It is an entire Cartesian Helmholtz field with U_*=0 on the WHOLE plane z=0. No convergence theorem or numerical fit is needed.

Near the circle rho=R,z=0, use X=R-rho,Y=z, theta=s/R,a=1-X/R. Then

 V_*=a^(1/2)U_*=exp(i theta) F(X,Y),
 F=R a^(3/2) W(R^2a^2,Y).

F is real analytic, zero at Y=0, and F_Y(X,0)=h(X)+O(X^5). Its exact reduced equation is

 Delta_perp F+[K+mu/a^2]F=0.

Consequently F_0=F_1=F_2=0, F_3=H3, F_4=0, and F_5=-(K+mu)r^2 H3/16. This follows directly by the polynomial Cauchy recursion, or by differentiating the displayed exact equation and the exact initial Taylor coefficients. In particular no uncontrolled remainder is used to infer a zero sheet.

For X near0 write F(X,Xv)=X^3 G(X,v). The analytic quotient exists by the Taylor degree bound, and G(0,v)=3v-v^3. Its simple root v=sqrt(3) supplies a real analytic branch v=v(X) by the usual implicit function theorem. Reparametrizing by signed projection on v_alpha, alpha=pi/3, gives a whole analytic sheet r v_alpha+f_2(r)w_alpha through the circle, with f_2,2=f_2,3=0. The sheet is independent of theta and smooth around the ENTIRE circle. Its quartic coefficient is fixed by the complete n=3 equation already derived:

 f_2,4=mu/c3=-3 kappa^3 sin(pi/3)/640<0.

The first sheet is Y=0, so f_1=0. Both full sheets are exact zeros of U_*. Re U_* and Im U_* are independent on every full circular tube because W is real and nonzero and the factors are cos(theta),sin(theta). Their real Gram matrix on any rotational tube fluid sector has two strictly positive equal diagonal entries and zero off-diagonal entry. This is an exact local two-phase realization with a closed rational-angle contact curve and a compatible convergent full jet. It refutes extending the nonnegative-defect exclusion to all signs using the same mode argument.

It is NOT a physical original pair. If this entire U_* agreed on a fluid open set with an actual unit-plane field for a bounded obstacle, unique continuation on its connected exterior would make them equal throughout that exterior. On the far part of z=0 the entire U_* is zero, whereas the actual field has modulus at least1-O(1/r), a contradiction. This blocks exact realization of THIS field, not every other field sharing some finite wall jets or a different global continuation. No free closed/radiative data are identified.
