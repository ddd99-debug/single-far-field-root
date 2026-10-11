# General first-wall parameter: two coupled full branch logarithms

Main synthesis, 2026-10-11 18:28UTC. UNVERIFIED continuation advice.
This is outside the allocated X20 whole review and changes none of its
candidate or submission bytes. It extends the architecture of the ops1821
a=0 angular calculation, not its claimed analytic scope. No new origin,
geometry or physical data is chosen; all notation below is from accepted652aba.

## 1. Full first-wall gauge, without exchange symmetry

Write x,y for the first-wall straightened variables. Reopened accepted652aba
statement part1 and proof PartF section2: with the exact original maps

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    J=Phi_+'(x)Phi_-'(y), A=k^2 J,
    B=J [1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    Ltheta=kappa^2(partial_theta^2+1/4),

the full equation is 4 W_xy+(A+B Ltheta)W=0. The first wall is x=y.
A and B generally are NOT symmetric under x,y exchange when a!=0.
The accepted first-wall map S uses its triangular integral R, not the
symmetric Goursat inverse applied indiscriminately to h(x)-h(y).

For a general prescribed pair of pure data define the Goursat Volterra
operator

    I0 V=(1/4) integral_0^x ds integral_0^y dt V(theta,s,t),
    Gcal=(I+I0(A+B Ltheta))^(-1)

coefficientwise. Each application of I0 raises BOTH transverse exponents;
the angular derivatives preserve them. This operator is used formally here;
no bounded inverse on arbitrary analytic inputs is asserted.

For an ACTUAL canonical formal column let h(theta,x)=W(theta,x,0),
and j(theta,y)=-W(theta,0,y). Both have the SAME leading term

    F_sigma(theta) t^q, F_sigma=exp(i sigma mu(q)theta)/(2i),

where q is an EXISTING origin, q in3N, mu(q) an actual positive integer.
All higher coefficients and both nonresonant characters remain. The first
wall determines j from h through accepted S. In general j is NOT h.

Put Y_+=Gcal[h(theta,x)] and Y_-=Gcal[j(theta,y)]. Then

    W=Y_+-Y_- .                                             (1)

Each branch satisfies the same full differential equation, by direct mixed
differentiation of its Volterra equation, and (1) has precisely the two pure
data of W. Formal Goursat uniqueness identifies it with W coefficientwise.
This is not an assumed two-exponential WKB representation.

## 2. Exact two logarithms and every finite-q angular term

I0 preserves divisibility of Y_+ by x^q and Y_- by y^q. The quotients after
division by F_sigma have constant term1, so define scalar FORMAL logarithms

    chi_+=(1/q)Log(Y_+/(F_sigma x^q)),
    chi_-=(1/q)Log(Y_-/(F_sigma y^q)).                       (2)

The shifted Fourier coefficients are periodic since mu(q) is an integer.
At each transverse degree the logarithm is a finite algebraic expression.
Neither its analyticity nor a common zero-free neighborhood is assumed.
Their axis data are

    chi_+(theta,x,0)=f_+(theta,x), chi_+(theta,0,y)=0,
    chi_-(theta,0,y)=f_-(theta,y), chi_-(theta,x,0)=0,
    h=F_sigma x^q exp(q f_+), j=F_sigma y^q exp(q f_-).

Let lambda_q=-kappa^2 b(q+1)(q+2), and for a scalar chi abbreviate

    D_q(chi)=chi_theta^2+2i sigma (mu(q)/q)chi_theta
                 +(1/q)chi_thetatheta.

Dividing the full PDE by its nonzero formal branch, then multiplying by
x/q^2 or y/q^2, gives respectively

    4(1+x chi_+,x) chi_+,y +(4x/q)chi_+,xy
      +(x/q^2)(A+B lambda_q)+kappa^2 x B D_q(chi_+)=0,      (3+)

    4(1+y chi_-,y) chi_-,x +(4y/q)chi_-,xy
      +(y/q^2)(A+B lambda_q)+kappa^2 y B D_q(chi_-)=0.      (3-)

Here subscripts after commas mean derivatives, not branch indices. A,B and
every angular derivative remain in their original order. A,B are independent
of theta for this exact constant-a gauge; the full theta-dependent second
wall is retained below. No angular derivative is interchanged with its
evaluation. In the a=0 symmetric case j=h and the minus branch equals the
swapped plus branch; (3+) reduces after Z=kappa x to ops1821 equation(A).

The first wall and the second wall now give TWO exact coupled equations.
At x=y=t, formal exponentials of units are injective, so

    chi_+(theta,t,t)=chi_-(theta,t,t).                     (4)

Use the ACTUAL full second-wall coordinates from accepted652aba,

    x2=Psi_+(exp(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    y2=Psi_-(exp(-i alpha)(t-i a2 t^4-i g(theta)t^5)),
    g(theta)=epsilon cos(r theta).

Because exp(2i alpha q)=1 for the existing q in3N, its full unit-log equation is

    Log(exp(-2i alpha) x2/y2)
       +chi_+(theta,x2,y2)-chi_-(theta,x2,y2)=0.            (5)

The ratio in the logarithm is a formal unit after canceling the common t.
The scalar factor F_sigma cancels between the two branches. Equations(3)--(5)
retain the entire inverse maps, all powers of g, and the original full PDE.
For a!=0 it would be incorrect to replace chi_- by chi_+(theta,y,x).

## 3. What is and is not a new estimate

This exact branch system is merely an organization of the complete canonical
column. The unknown f_- is already determined by the full first-wall map S
from f_+, so it introduces no independent physical data or extra kernel.
Condition(4) expresses that determination rather than assuming equality of
the two axis functions. Every later canonical origin remains an independent
input when fields are assembled; (2) is taken one complete column at a time.

A uniform bound ||f_+||_(rho,tau)<=M over existing q and both signs would give

    ||h||_(rho,tau) <= (1/2)rho^q exp(qM+tau mu(q)),

and accepted S plus the exact coordinate maps supply the full field with
their stated fixed losses. A separate bulk-log norm or new estimate for f_-
is not necessary after this axis bound. Such an axis bound is SUFFICIENT,
not claimed necessary for signed-column convergence. It is NOT proved here.

The first unpaid step is quantitative determination of the actual axis data
from BOTH wall equations and the exact finite-q branch PDEs. Formal Volterra
uniqueness, a Cauchy theorem for arbitrarily prescribed data, a q->infinity
phase, or finite log coefficient cancellations do not give it. The existing
full forced Schur/source transformation remains necessary for nonhomogeneous
residuals; this homogeneous-column organization is not license to erase it.

## 4. Dimension caution for the separate MAIN08 consumer

Ops1821 correctly notes rank_R(C diag(a))<=2 rank_C C. Thus MAIN08's extra
kernel condition requires m-1<=2 rank_C C; ONE complex relation cannot give
it for m>=4. For m=3, the determinant remains proportional to |A|^2-|B|^2,
with both signed components retained. No boundary rank or degenerate crossing
is obtained from this algebra. It is a conditional source consumer, distinct
from the missing analytic column estimate above.

All statements newly derived in this note remain UNVERIFIED main advice.
N/X/CB/SC stay OPEN. Original stage deadline and X20 review scope are unchanged.
