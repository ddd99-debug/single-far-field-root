# B2 continuation02 — complete next orthogonal obstruction

AUTHOR/UNVERIFIED working derivation. Same Stage08, original T0 and current
subscription-only stop. No native submission, review of max2/34, descendants,
new model/account, or physical construction. Previous bodies are untouched.

## First saved formulas

Use the continuation01 periodic wall-adapted frame, alpha=pi/2 and nowhere
zero twist tau. Write rho=kappa1 X+kappa2 Y, h=1-rho,
D=partial_s-tau(-Y partial_X+X partial_Y), beta=D rho,
K=kappa1^2+kappa2^2. The real unit W=h^(1/2)U obeys the exact jet equation

    [Delta_perp + D(h^-2 D) + k^2+K/(4h^2)
                   +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.

Its transverse-degree-preserving and degree-one/two pieces are

    L0=D^2+k^2+K/4,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                      +3rho(D beta)/2+5beta^2/4.

For an origin n in 2*N, all four required equations are therefore

    W_n=A H_n,
    Delta W_(n+1)=0,
    Delta W_(n+2)=-L0 W_n,
    Delta W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.

Each section also retains its COMPLETE original-wall Taylor substitution.
In particular W_(n+3) contributes to the final boundary row when quadratic
wall jets do not vanish, even though it does not occur in its PDE source.

Let f_(1,2)=a, f_(2,2)=e. The entire first correction is

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].

Put b=f_(1,3), f=f_(2,3), u=(b+f)/tau,
psi(s)=integral_0^s u, t0=tau'/(2tau). When psi(L)=0,

    A=h_n=sqrt(|tau(0)|/|tau|)exp[-(n+1)psi],
    A'/A=-t0-(n+1)u,
    A''/A=(-t0-(n+1)u)^2-t0'-(n+1)u'.

The target below is the fully evaluated integral
O_n divided by n(n+3)/(n+2), retaining all a,e,b,f and fourth jets.
No monotonicity conclusion is asserted before that evaluation.
