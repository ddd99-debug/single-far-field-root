# Early independent formula — saved before any author exposure

Draft saved 2026-10-13 12:50 UTC. This is unverified advice. The method is
complex monomial inversion, not a reconstruction from an author's second-row
formula. All physical and one-sided-jet scopes of accepted fact
5c672a0e2a039ba2 remain in force. Work is on D0.

Write f1=sum(a_d t^d,d=2..7), f2=sum(b_d t^d,d=2..7), with a2=a,
a3=b,a4=c,a5=d1 and b2=e,b3=f,b4=g,b5=d2. Put u1=a7,u2=b7,
zeta=X+iY, zetabar=X-iY. A=h_n, ell=A'/A.

From the accepted exact conjugate operator, its degree-q term is

Q_q=(q+1)rho^q(D^2+Kc/4)
    +q(q+1)rho^(q-1) beta D
    +q(q+1)rho^(q-1)(D beta)/4
    +5(q+1)q(q-1)rho^(q-2)beta^2/24
    +1_(q=0) k^2,                       q=0,1,2,3,4.

Terms with zero prefactors and negative powers are absent. In particular
Q3=4rho^3 D^2+12rho^2 beta D+Kc rho^3+3rho^2(D beta)+5rho beta^2,
Q4=5rho^4 D^2+20rho^3 beta D+5Kc rho^4/4+5rho^3(D beta)+25rho^2 beta^2/2.

For a monomial c(s) zeta^p zetabar^q:

D: c -> c'-i(p-q)tau c,
Delta^-1: c zeta^(p+1)zetabar^(q+1)/[4(p+1)(q+1)].

This polynomial right inverse never divides by n-2. Pure harmonic terms
are fixed by the two ray values in odd degrees; in even degrees the first
ray fixes the C mode and the H mode is retained. At degrees n+2,n+4 their
coefficients are respectively z_n(C), y_n.

For r=n+6, BEFORE evaluation define

F=-Q0 W_(n+4)-Q1 W_(n+3)-Q2 W_(n+2)-Q3 W_(n+1)-Q4 W_n,
Si=[t^r]sum(W_(n+j) on actual wall i,j=0..5),
R2=integral_0^(pi/2)sin(r theta)F(cos theta,sin theta)dtheta
      +r(S1+sigma S2), sigma=(-1)^(n/2).

If F=sum c_pq zeta^p zetabar^q is homogeneous of degree r-2,
its projection is exactly

    r sum_(p,q both even) c_pq/[2(p+1)(q+1)].

No constant/zero mode is removed in this formula. At n=2 equal monomials
are added before interpretation; no limiting convention is needed.

Writing R2(y=0)=n(n+6)h_n G_n(C), the top wall term is

    G_n(C)=a7+b7+lower load,

because H_n(t,f1) has top shift n a7 and H_n(-f2,t) has top shift
sigma n b7, while cos((n+6)pi/2)=-sigma. This sign is independently
obtained directly from complex monomials.

The full y equation is Lambda_(n+4)y=-R2(y=0), where
Lambda_j y=j(j+2)/(j+1)[tau y'+(tau'/2+(j+1)delta)y].
Consequently its normalized period is

    P2_n(C)=[n(n+5)/(n+4)] int_0^L (w^2/tau) G_n(C) ds.

Changing C to C+eta adds the accepted origin m=n+2 first-obstruction
column, through every descendant of degree n+5. With the same monomial
representative,

    Delta R2=eta (n+2)(n+6)h_(n+2)F_(n+2),
    Delta P2_n=eta O_(n+2)=0 on D0.

A different periodic degree n+4 representative contributes Lambda_(n+4)chi;
after division by c_(n+4,1)h_(n+4) this is (chi/h_(n+4))', with zero period.

Outstanding at this early save: implement the full finite coefficient
recursion, record its explicit wall sums, prove the all-n rational denominator
bound, and check n=2 without deleting coincident/constant modes. The displayed
formulas will be audited and any correction will be recorded in PROOF.md.
