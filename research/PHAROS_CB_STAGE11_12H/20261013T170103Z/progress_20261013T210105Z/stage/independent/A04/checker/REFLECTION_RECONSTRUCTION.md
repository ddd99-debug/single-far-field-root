# Independent reconstruction of the full periodic reflection

Checker sub42; advice only, not a fact. 2026-10-13.
Sources: preserved actual fact-graph 49bf and 5c, both full statement/proof;
A04 FIRST_FORMULAS exposed. This derivation checks its mechanism independently.

## 1. Lawful negative column

Fix an ACTUAL positive even integer n and set m=-n-6<=-8. For a signed
integer p=n or m use the coefficients of accepted49bf (1)–(6), with C=0,
and form a FINITE column

 A_p = h_p sum_(j=0)^5 r^(p+j) sum_q(c_(j,q) cos((p+q)theta)
                                      +s_(j,q) sin((p+q)theta)).

At p=m this is a finite homogeneous Laurent expression on the punctured
normal plane, not a polynomial jet or physical origin. The complex angular
basis is z^(p+(j+q)/2) bar(z)^((j-q)/2); integer negative exponents cause
no issue on a punctured sector. The transverse Laplacian is still
((p+j)^2-(p+q)^2) times the degree-minus-two expression. Every inverse
factor (j-q)(2m+j+q), j<=5, q<j, is nonzero: 2m+j+q<=-16+8<0.
The Z denominators m+1,m+2 and final projection factors m+1,m+3,m+5
are also nonzero. The auxiliary transport origins m+2,m+4 are nonzero.

Finite graph substitutions use generalized binomial polynomials; for signed
integer exponents these are precisely the actual finite Laurent Taylor
coefficients near t>0 on each ray. The ray signs sigma_p=(-1)^(p/2)
remain lawful at signed EVEN integers. No arbitrary-real-parameter sine,
cosine or ray substitution is used.

Divide all lower PDE/wall equations by h_p and factor out sigma_p on wall 2.
The resulting coefficient equations are rational in p, since
h_p'/h_p=ell0-(p+1)u. They vanish for every positive even p by accepted49bf.
Clearing their finite denominators proves polynomial identities before
evaluation at m. Thus all lower PDE equations and both full wall substitutions
through p+5 hold at m as well. This includes the even compatibility at p+4,
which uses the FULL Z_p and its derivatives; it is not an assumption that a
negative physical solution exists.

On D0, psi,w,h_p,I0,IR,DeltaLambda,DeltaV are periodic. Hence BOTH columns,
including every forced coefficient, are periodic in s. No integration constant
or primitive is silently zeroed.

## 2. Exact divergence and actual moving sides

Use flat coordinate measure ds dX dY after the accepted real conjugation
W=h^(1/2)U. Let v=(1,tau Y,-tau X), D=v dot partial, div(v)=0. For the
full accepted operator L=Delta_perp+D(h^-2 D)+real multiplication potential,

 B L A-A L B = div J,
 J=(0,B A_X-A B_X,B A_Y-A B_Y)+v h^-2(B D A-A D B).

This identity retains the entire potential (which cancels because it is
multiplication) and differentiates h,tau and all coefficients in D. It is
not a constant-coefficient substitute for the tube equation.

Set A=A_n, B=A_m. Their first PDE defects are
L A=-h_n r^(n+4)G_n(theta)+O(r^(n+5)),
L B=-h_m r^(m+4)G_m(theta)+O(r^(m+5)),
where G_p is exactly accepted G_6. Their first wall traces are
A|wall_i=S_(n,i) t^(n+6)+O(t^(n+7)) and similarly for B.
Here S_(p,1)=h_p U_(1,6), S_(p,2)=sigma_p h_p U_(2,6).
Every lower residual vanishes, which is essential for all order estimates.

The actual sector has angular endpoints theta_1(s,r)=O(r),
theta_2(s,r)=pi/2+O(r). The volume density BLA-ALB starts at r^-2;
after multiplying by r, its first power is r^-1. Shifting either angular
endpoint by O(r) cannot alter that coefficient. Higher PDE defects or higher
sections paired with the first defect also contribute only powers >=r^0.

The outward conormal DENSITIES of the actual sides, parametrized by (s,t),
are (f1_s,f1_t,-1) and (-f2_s,-1,-f2_t), respectively. Thus the longitudinal
conormal factors v dot N are tau t+O(t^2) and -tau t+O(t^2). D preserves
homogeneous transverse degree; hence its conormal contribution has two more
powers of t than the leading transverse derivative. Pairing it with the
first wall trace gives degree n+m+7=1, not the residue degree -1.
Higher transverse conormal corrections, evaluation on the curved graph,
and the side Jacobian similarly increase degree. Parametrizing by radius
instead of t also preserves the residue, since t=r+O(r^3).

At the rays the leading OUTWARD conormal derivatives are
wall 1: -n h_n t^(n-1), -m h_m t^(m-1);
wall 2: n sigma_n h_n t^(n-1), m sigma_m h_m t^(m-1).
Consequently the total lateral residue is

 m h_m(S_(n,1)-sigma_m S_(n,2))
 -n h_n(S_(m,1)-sigma_n S_(m,2)).                       (R1)

The radial cap flux is a Laurent series without logarithms. Its radial
derivative has no r^-1 coefficient: derivative of the constant term is zero.
This statement applies to the full cap integral with moving angular limits;
the associated side terms have already been retained by the divergence theorem.
At s=0,L the whole sectors and all coefficients coincide, so the end-cap
fluxes cancel. Equivalently the FULL s flux integrates to zero on the circle.
There is no pointwise replacement of an s derivative by zero.

## 3. Residue and normalization

Because m=-n-6,
sin(m theta)=-sin((n+6)theta), sin(n theta)=-sin((m+6)theta).
The volume residue is therefore

 h_m Pi_(n+6)(h_n G_n)-h_n Pi_(m+6)(h_m G_m).          (R2)

For each of the signed even arguments, the elementary angular integrals
are the accepted projection coefficients; none of their denominators vanish.
Equating the integrated residues (R1),(R2), and using n+6=-m,m+6=-n,
gives integral(h_m R_n-h_n R_m)=0, where R_p=(p+6)h_p E_p.
Now h_n h_m=tau(0) w^2/tau, since tau has one sign on the connected loop.
Thus the identity is

 0=tau(0) integral (w^2/tau)(n E_m-m E_n)
   =nm tau(0)[F(m)-F(n)].                             (R3)

Since nm tau(0) is nonzero, F(n)=F(-n-6) for every positive even n.
Accepted49bf proves rationality FIRST: F=P/((n+1)(n+3)(n+5)), deg P<=8.
The difference of the two rational functions has infinitely many regular
zeros, so it vanishes identically as a rational function. This extension
uses algebraic rationality, not trigonometric substitution at real n.

## 4. Changing the constant for the high-coefficient calculation

The accepted constant-response law holds for every positive even n and every
real constant eta. Therefore one may separately choose, for each n,

 C(n)=-n^2(n+3)/(n+2) Lambda(0)-n/(n+2) V_old(0).

This yields the complete forced coefficient
Z_n=-n(n+3)/(n+2) I-n^2(n+3)/(n+2) A
    -2n/((n+1)(n+2)) J-n/(n+2) Vaux,
where A=(a^2-e^2)/2,I=I0/w,J=IR/w. It changes ALL propagated states by
the exact accepted response, and leaves the integrated F unchanged on D0.
Both expressions are rational; equality for all positive even n consequently
identifies their rational extensions as well. A parameter-dependent constant
is lawful here because it is a separate constant in s for each column.
