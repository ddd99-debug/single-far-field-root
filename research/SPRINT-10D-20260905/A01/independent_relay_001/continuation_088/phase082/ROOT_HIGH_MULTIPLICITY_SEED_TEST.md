# Exact higher-multiplicity radial seed for the incidence-return hostile test

Status: ROOT AUTHOR RESEARCH, not independently accepted. This is a bounded input to the original native lead, not a second controller or a selected terminal route. It directly responds to the fact that the R4 first seed has a simple ground eigenspace. No original-plane counterpair is claimed. The new part is an explicit degenerate seed and its use in testing the actual two-real-wall incidence-return mechanism; the finite-angular propagation tool itself is old.

Fix the original k>0 and d. Use dimensionless t=2*pi and let

 X=(-15+sqrt(40*t^2-375))/4,
 A=(sqrt(t^2+4*X)-t)/2, B=A+t,
 a=A/k, b=B/k.

Then X>0, A>0, AB=X, B-A=2*pi and

 2*X^2+15*X+75-5*t^2=0.

The real-positive square roots are meant. Positivity uses t^2>15. In fact X<5 because the quadratic at X=5 equals 200-20*pi^2>0, while it is negative at zero; pi<22/7 implies pi^2<10. Hence A<X/(2*pi)<5/6<pi, so sin A is nonzero. These are fixed finite positive radii, not a limiting construction.

## Exact l=3 shell resonance, in addition to radial l=0

The explicit outgoing spherical Hankel function is

 h_3^(1)(x)=exp(i*x)/x * (1+6*i/x-15/x^2-15*i/x^3)
           =exp(i*x)/x^4 * (F(x)+i*G(x)),
 F(x)=x^3-15*x, G(x)=6*x^2-15.

This follows directly by the standard three-term spherical-Bessel recurrence starting with h_0=-i exp(ix)/x and h_1=-exp(ix)(1+i/x)/x; it can also be checked in the radial ODE. Since B-A=2*pi, the imaginary part of h_3(B) conjugate(h_3(A)) has numerator

 G(B)*F(A)-F(B)*G(A)
 = (A-B)*(6*A^2*B^2+75*A*B-15*(A^2+B^2)+225)
 = 3*(A-B)*(2*X^2+15*X+75-5*t^2)=0.

Writing h_3=j_3+i*y_3 shows the real two-endpoint Dirichlet determinant is zero. The function

 R_3(r)=j_3(A)*y_3(k*r)-y_3(A)*j_3(k*r)

vanishes at r=a and r=b and is not zero identically by the Bessel Wronskian. Multiplying it by all seven degree-three spherical harmonics gives seven independent shell Dirichlet eigenfunctions at k^2. The radial function sin(k*(r-a))/r gives an additional independent degree-zero eigenfunction, since k(b-a)=2*pi. Thus the FULL eigenspace E of the shell has dimension at least eight. No claim that these are all modes is needed or made. This seed is not excluded by a simple-eigenspace argument.

## Actual auxiliary physical seed and complete traces

For auxiliary I_0=sqrt(4*pi)*j_0(k*r), the actual common total field for BOTH balls B_a and B_b is

 U_0(r)=sqrt(4*pi)*exp(-i*A)*sin(k*(r-a))/(k*r).

Its scattered part is the actual outgoing function

 s_0(r)=-sqrt(4*pi)*exp(-i*A)*sin(A)*exp(i*k*r)/(k*r),

which is nonzero. The singularity at the origin is inside both materials. The full physical outward normal traces are

 q_a=sqrt(4*pi)*exp(-i*A)/a,
 q_b=sqrt(4*pi)*exp(-i*A)/b.

Thus exp(i*A)*q_a and exp(i*A)*q_b are real nonzero constants. This is an exact legal auxiliary-Herglotz same-data pair only; original p_d has NOT been matched.

## Candidate return obstruction using the existing R4 argument

Suppose a C1 curve of arbitrary real smooth normal graphs on BOTH walls, with this starting seed and common incident derivative I'_0=beta*p_d+Hg (beta!=0, g smooth), preserved full equal far fields. The genuine shape derivatives coincide in the common far exterior by Rellich. Let v be the first wall's derivative on r>a. It has boundary values -h_1*q_a at r=a and -h_2*q_b at r=b, with h_j real. Therefore w=Im(exp(i*A)*v) is a real Helmholtz field whose restriction to the shell belongs to the FULL E.

All of E, including the seven l=3 functions, has finite angular support: each nonzero degree l obeys l(l+1)<=k^2*b^2 by the full radial energy identity. The coefficient of every higher degree vanishes on a<r<b, hence on all r>a by its radial ODE. Each surviving fixed-degree radial solution is O(1/r), so w=O(1/r) uniformly at infinity. This uses the old finite-angular extension method accurately, not a claim that E is radial.

But v=beta*p_d+Hg+an outgoing shape response. Smooth Herglotz Hg and the actual outgoing response are O(1/r). Thus w has leading part Im(exp(i*A)*beta*exp(i*k*x.d)), which has nonzero constant amplitude on an unbounded sequence, a contradiction.

This extension would eliminate the specified C1 incidence-return mechanism even at an explicitly high-multiplicity exact seed. It does not imply that all original-plane counterpairs lie on such a path. It does not rule out flat, nonsmooth, disconnected or other-seed mechanisms, and does not produce an original-plane near root. Please independently verify the polynomial identity, admissibility, normal phases and full derivative/continuation assumptions before any promotion. Use existing R4/R3 and nonauthor roles; the original native lead retains route choice.
