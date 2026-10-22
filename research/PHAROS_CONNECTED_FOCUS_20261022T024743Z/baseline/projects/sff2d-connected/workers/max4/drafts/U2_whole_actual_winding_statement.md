Fix k>0 and d in S^1 before choosing any geometry, and let e be the counterclockwise quarter-turn of d. For phi in R/(2pi Z) define
    n(phi)=cos(phi)d+sin(phi)e, t(phi)=-sin(phi)d+cos(phi)e,
    h_eta(phi)=1+eta sin(3phi), rho_eta=h_eta+h_eta''=1-8eta sin(3phi),
    X_eta(phi)=h_eta(phi)n(phi)+h_eta'(phi)t(phi).
There exists eta_0 in (0,1/8) such that the following holds for every fixed eta in (0,eta_0). Let B_eta be the bounded interior of X_eta. This is a nonempty bounded connected analytic strictly convex obstacle with a complete embedded one-sided connected boundary and connected complete exterior.

For every K>0 set D_K=(K/k)B_eta. Let U_(D_K) be the actual solution of
    (Delta+k^2)U_(D_K)=0 in R^2\closure(D_K),
    U_(D_K)=0 on the complete boundary,
    U_(D_K)-exp(ikd.x) satisfies the two-dimensional outgoing Sommerfeld condition.
The incident coefficient is exactly one. Let nu be the material-to-fluid normal and q_(D_K)=partial_nu U_(D_K).

Parametrize the reference wall counterclockwise by arclength s modulo 2pi, starting at g_1=X_eta(-pi/2). The shadow arc is 0<s<pi, ending at g_2=X_eta(pi/2). Write kappa(s)=1/rho_eta(phi(s)). Let Ai be the standard decaying Airy solution of Ai''(z)=z Ai(z), let a_1>0 be the smallest number with Ai(-a_1)=0, and put
    lambda=sqrt(3)a_1/2^(4/3), N=K^(1/3),
    S_1(s)=integral_0^s kappa(v)^(2/3)dv,
    S_2(s)=integral_s^pi kappa(v)^(2/3)dv (0<=s<=pi),
    Gamma(s)=lambda min(S_1,S_2) on shadow, Gamma=0 on illumination.
Let U_K solve (Delta+K^2)U_K=0 on the complete exterior of B_eta, with zero complete wall trace and U_K-exp(iK d.X) outgoing. Define
    w_K(s)=K^(-1)partial_nu U_K(X_eta(s)).
Then q_(D_K)((K/k)X_eta(s))=k w_K(s).

There exist a fixed compact arc J=[s_-,s_+] contained in (0,pi), constants c>0 and K_0>1, an integer m_0, and infinitely many pairwise disjoint closed intervals [K_m^-,K_m^+], m>=m_0, with K_m^- and K_m^+ tending to infinity, with these properties:

(T1) For every real K>=K_0, on the complete complementary wall,
    inf_(s outside int J) exp(N Gamma(s)) |w_K(s)| >= c K^(-1/3).

(T2) The map w(s,K):=w_K(s) is continuous on the complete reference wall times [K_0,infinity). On the entire boundary of each rectangle J x [K_m^-,K_m^+] it satisfies
    exp(K^(1/3)Gamma(s)) |w_K(s)| >= c (K_m^-)^(-1),
and
    deg(w,(s_-,s_+) x (K_m^-,K_m^+),0)=-1
with domain orientation ds wedge dK and target orientation d(Re w) wedge d(Im w). The same degree holds for (s,K)->q_(D_K)((K/k)X_eta(s)). Actual zeros inside may be multiple or degenerate.

(T3) Both endpoint sources q_(D_(K_m^-)) and q_(D_(K_m^+)) are everywhere nonzero on their respective COMPLETE walls, and
    wind_CCW q_(D_(K_m^+)) - wind_CCW q_(D_(K_m^-)) = +1.
The winding is the degree of the normalized complex source as its complete wall is traversed counterclockwise. In particular the universal assertion that every nowhere-zero original-plane normal source has winding zero is false.

All constants may depend on the fixed eta,k,d. The theorem imposes no nonresonance condition, modified incident wave, free density or launch, canonical nonvanishing assumption, or parameter derivative bound on an actual approximation error. It makes no assertion that the winding is monotone or unbounded across the gaps between the displayed intervals. It constructs no second obstacle, isolated rank-two two-wall kernel, or equality of complete far fields.
