# Complete uniform forward estimate for the selected reflection test

This addition is lead author mathematics, assembled from the explicit kernels
and source formulas, with author C's independent author reconstruction as a
cross-check. It does not alter either earlier draft or inherit any verdict.

In the definitions of the standalone proof put V=3/20 and
Q=|H0(a)|+sqrt((9/100)^2+V^2)|H3(a)|. The exact Herglotz density of q_z is

 a_z(omega)=exp(i chi+iz(omega3-1))[-iH0(a)+zeta H3(a)P3(omega3)]/(4pi).

The identity follows by the full plane expansion: the integral of
P_l(omega3)exp(i omega.y)/(4pi) is i^l j_l(r)P_l(y3/r).
Its L1 norm is at most Q. Thus every fixed real Cartesian derivative of
q_z has absolute value at most Q, and that derivative of q_z-q0 is bounded
by 2Q|z|. These bounds hold on all real space and keep all translated degrees.
For g0=(1-t)q0+t p, G=1+Q bounds g0 and its fixed real derivatives,
uniformly in all the compact source parameters and t in [0,1].

Write eta=||rho_A||C2+||rho_B||C2+|z|. In the small graph neighborhood of
Lemma 3, let K_a=||T_a^-1|| and ||T_r-T_a||<=C_T||rho_A||C2.
Choose C_T K_a eta<1/2. The pulled densities
mu_r=-T_r^-1(g composed with X_A), mu_a=-T_a^-1(g0 composed with a theta)
then obey

 ||mu_a||2<=K_a sqrt(4pi)G,
 ||mu_r-mu_a||2<=2K_a[sqrt(4pi)(2Q|z|+G||rho_A||C2)
                      +C_T||rho_A||C2 ||mu_a||2]<=C_mu eta.

Indeed subtract the two exact boundary equations, retaining the actual
pulled normal and area kernels of Lemma 3. No real-wall inverse is used.
At the outer graph and a fixed closed spherical subannulus K of a<r<b,
the source/observation separation is uniformly positive. Kernel values and
their position, normal and area differences are bounded by fixed constants
times eta. Integrating against the densities with Cauchy--Schwarz gives

 ||U(X_B(.))-V_a[g0](b .)||L2(S2)<=C_M eta,
 ||U-V_a[g0]||L2(K)<=C_K eta,

where V_a[f]=f+P_(Ball a)[-f|r=a] is the complete round total field.
Every constant is finite and uniform on the stated compact parameters;
no numerical value is claimed. These estimates include source-center and
observation displacement, density, normal and reference-area changes.

Set m=||M0 p||L2(S2). Its nonzero degree-one coefficient gives

 m>=2sqrt(3pi)(b-a)/(b^2 sqrt(a^2+1))>0.

At an exact outer zero, M0q0=0 hence t m<=C_M eta. In particular every
possible zero in this neighborhood satisfies t<=C_M eta/m even when no
small-t premise was imposed. By linearity V_a[g0]=(1-t)U0+t V_a[p], so

 ||U-U0||L2(K)<=C_U eta,
 U0=exp(i chi)[phi0+(u+i v)phi3 P3].

The finite constant C_U can be chosen as
C_K+(C_M/m) sup_(u,v,chi)||V_a[p]-U0||L2(K).
The supremum is finite from the explicit U0 and the complete forward field.
Let N0=||phi0||L2(K)>0 and N3=||phi3 P3||L2(K)>0. Lemma 4 and contraction
of parity projections imply

 |sin chi|<=C_U eta/N0,
 |u cos chi-v sin chi|<=C_U eta/N3.

For L=[[0,1],[u,-v]], the smaller singular value is at least
|det L|/||L||F=u/sqrt(1+u^2+v^2). Consequently

 sin^2 chi+(u cos chi-v sin chi)^2>=beta^2,
 beta^2=(2/25)^2/[1+(9/100)^2+(3/20)^2]=32/5153.

Thus any exact positive-t zero in the spectral/forward neighborhood would
require eta>=beta/[C_U sqrt(N0^-2+N3^-2)]. Choosing delta smaller than
this positive bound and the spectral/forward/geometric neighborhoods gives
the claimed uniform exclusion. This is a bound for the specified mirror
subclass. It gives neither a protected unrestricted zero-state tube nor
any cumulative continuation cost outside the old section.
