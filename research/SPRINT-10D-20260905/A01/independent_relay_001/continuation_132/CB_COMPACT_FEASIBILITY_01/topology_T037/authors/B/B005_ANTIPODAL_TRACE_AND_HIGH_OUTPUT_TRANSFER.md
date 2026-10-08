# B005 — complete antipodal outgoing transfer, including a touching enclosing sphere

AUTHOR_RESEARCH; SAME second J037 geometry class, no new family. This proves the requested forward/transfer interface, conditional only at the final lower-field comparison on the lead's separately unpaid physical derivative bounds. It does not claim a finite zero or full-CB exclusion.

## 0. Object, dimensions and actual domains

Use dimensionless y=kx below; the original incidence is p=exp(i d.y) with coefficient one. Fix r0>0 and real smooth h on S2, a=||h||_infinity<r0. The two full materials have radial walls r0+h and r0-h, actual fields U_+,U_- on their WHOLE OWN exteriors, with zero values on ALL their walls and outgoing s_+,s_-. Put

R=r0+a, r_-=r0-a, L=||grad_S h||_infinity, W=sqrt(R^2+L^2),
A=4pi R W, c=r_-^2/W, C_Q=1+2sqrt(1+4R^2)/c.

Both materials lie in the closed ball B_R; the enclosing sphere may TOUCH one or both walls. The difference v=U_+-U_-=s_+-s_- is considered only outside B_R and by its own-side trace on its boundary. It is never evaluated in either solid. The plane cancels exactly, so v is outgoing. The actual angular modes are all retained.

The multiplier proof in B004, sections1–2, gives for each actual full wall source Q_j=partial_nu U_j

||Q_j||_L2(Gamma_j)<=sqrt(A) C_Q.                                 (1)

The constants are deliberately conservative. They are explicit geometry/source bounds, not hidden old inverse constants.

## 1. Trace bound at the touching sphere, with no gap assumption

The true scattered field is s_j(x)=-S_j Q_j(x), with kernel Phi(x,z)=exp(i|x-z|)/(4pi|x-z|). This complete Green representation is valid for x in its own exterior and has a continuous own-side limit for the smooth actual source at the wall.

For every z in the closed ball of radius R, the elementary spherical-shell integral is

integral_{S_R} |Phi(x,z)| dS_x = R.                              (2)

One verifies it directly in polar coordinates centered on the direction of z; the limiting case |z|=R is integrable and has the SAME value.

For x=R eta and z=r(omega)omega on either graph,

|x-z|^2=(R-r)^2+Rr|eta-omega|^2 >=R r_- |eta-omega|^2,
dS_z=r sqrt(r^2+|grad r|^2)domega <=R W domega.

Since integral_{S2}|eta-omega|^-1 domega=4pi,

integral_{Gamma_j}|Phi(x,z)|dS_z <= R W/sqrt(R r_-) =:B.           (3)

The L2 Schur bound from (2)-(3) is ||S_j||_{L2(Gamma_j)->L2(S_R)}<=sqrt(RB). It follows by Cauchy-Schwarz with weight |Phi| and Fubini, so applies equally at touching points; no Hilbert-Schmidt square-integrability claim is used. Converting surface to angular L2 norm on S_R gives

M:=||v(R,.)||_L2(S2) <=2 sqrt(B/R) sqrt(A) C_Q
 =2 sqrt[W/sqrt(R r_-)] sqrt(A) C_Q =:M_*.                       (4)

This is a paid finite bound independent of any positive clearance between S_R and the materials. Merely bounding the kernel pointwise by an inverse clearance would have failed here.

## 2. Exact complete Hankel-ratio bound

Let h_l denote the outgoing spherical Hankel function. B004 independently derives

|h_l(t)|^2=t^-2 sum_{j=0}^l c_j t^-2j,
c_0=1,
c_j/c_{j-1}=(2j-1)[l(l+1)-j(j-1)]/(2j),
c_l=[(2l-1)!!]^2.

All coefficients are positive. For l>=1, j=l-s gives

c_{j-1}/c_j =2j/[(2j-1)(l+j)(l-j+1)] <=2/[(l+1)(s+1)].

Iterating and summing the last-coefficient-normalized polynomial gives

1 <= sum_{s=0}^l [c_{l-s}/c_l] t^(2s) <=exp(2t^2/(l+1)),

hence for 0<X<Y and l>=1,

|h_l(Y)/h_l(X)| <=(X/Y)^(l+1) exp(Y^2/(l+1)).                   (5)

Independently, the finite Hankel polynomial term comparison yields |h_l(Y)|<=exp(Y)(2l-1)!!Y^(-l-1). With the same exact denominator lower bound this gives the alternative (X/Y)^(l+1)exp(Y). For l=0 the ratio is exactly X/Y. No asymptotic remainder or unknown high-order threshold is omitted.

In physical coordinates X=kR, Y=k(R+tau). In the dimensionless coordinates used here X=R, Y=R+tau. If N+2>=Y^2, then exp(Y^2/(l+1))<=e for ALL l>N. This is a sufficient finite threshold, not an optimal one.

## 3. Point estimate with the complete polynomial factor

Suppose Pi_N(F_+-F_-)=0 exactly, with ALL degrees0..N and every m, real/imaginary part. Since h_l(R) never vanishes, the outgoing v expansion has zero trace coefficients in these modes. For tau>0 set q=R/(R+tau)<1, Y=R+tau and E_N=exp(min(Y,Y^2/(N+2))). Then Cauchy-Schwarz, the full harmonic addition formula and (5) give at EVERY omega

|v(R+tau,omega)| <= M_* E_N/sqrt(4pi) * q^(N+2)
 *sqrt[(2N+3)/(1-q^2)+2q^2/(1-q^2)^2].                          (6)

Indeed the exact positive sum is

sum_{l=N+1}^infinity (2l+1)q^(2l+2)
 =q^(2N+4)[(2N+3)/(1-q^2)+2q^2/(1-q^2)^2].

Equation (6) includes the full l>N tail and its multiplicities; it is not an l=N+1-only approximation. An L2 trace suffices; an H1 trace is unnecessary. Since q<1, the outgoing expansion converges normally at R+tau. The fact that the trace sphere touches the wall is therefore harmless for this propagation step.

## 4. Explicit finite-order incompatibility IF the lead's lower-field budget is paid

This section is CONDITIONAL. Assume for this same actual pair that a maximum-absolute ray gives |v(R,omega_*)|>=2 kappa a, and that the true own-fluid continuation satisfies |partial_r v|<=C along [R,R+tau]. For tau=kappa a/C one then has |v(R+tau,omega_*)|>=kappa a. These lower/gradient bounds have NOT been established by B and are not consequences of (1).

Necessary feasibility inequality under these hypotheses:

kappa a <= right-hand side of (6), with tau=kappa a/C.            (7)

For an explicit sufficient exclusion order set delta=1-q^2, ell=log(1/q), n=N+2. From delta<=2ell and sqrt(2s+1)e^(-s)<=sqrt(2)e^(-s/2),

right-hand side of (6) <= M_* e/(sqrt(pi)delta) q^(n/2),

provided n>=Y^2. Thus (7) is impossible whenever

n>=Y^2,
n>= (2/ell) max(0, log[2 M_* e/(kappa a sqrt(pi)delta)]).          (8)

The factor2 makes the resulting upper bound <=kappa a/2. For a>=a_*>0 in one fixed geometry family and uniform positive kappa, finite C and the displayed source/geometric bounds, this gives a finite uniform output threshold. If a->0, delta~tau/R and ell~tau/R vanish; the estimate honestly degenerates. It does not claim an N-independent witness for antipodal finite-dimensional zeroes.

## Dependencies, first missing line and reproducibility

The carrying forward inputs are proved in B004 and this file: whole-field exterior representation; directly differentiated outgoing multiplier; two explicit Schur integrals; finite positive Hankel polynomial and its exact recurrence; full spherical harmonic expansion and addition formula. No unavailable paper theorem, old verdict, domain extension through a solid or finite forward truncation is used.

The first missing implication for the COMPLETE proposed antipodal exclusion is the lead's source-specific UNIFORM radial derivative lower bound and the associated actual gradient budget on the protected graph tube. B005 pays the formerly separate trace/high-output propagation piece but does not fill that missing implication. No mature unconditional carrying theorem is submitted for review by this author.

Reproduce (2)-(3) by the single polar integral; reproduce (5) by coefficient recurrence; reproduce (6) by summing the differentiated geometric series. Tiny exact algebra checks of these identities may supplement the proof but do not replace the analytic all-degree arguments.
