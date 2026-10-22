## 1. Statement and fixed physical sequence

Fix k>0 and d in S^1, and let e be its counterclockwise quarter-turn.
Fix epsilon=1/1000 and 0<delta<=epsilon/40000. For real theta put

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j=+,-.

Primes denote theta derivatives. Let B_j be the bounded interiors of
these analytic strictly convex support curves. Choose ONCE any complete
balanced sequence supplied by fact_id 459d8bd60c5aab79 for these data.
For each sufficiently large integer m write K=K_m, L=K/k,
N=K^(1/3), E=log(2+K)/K. Its parameters s_K>0,phi_K,psi_K obey

    |s_K-1|+|phi_K|+|psi_K|<=C_* E,
    |K_m-pi m/(161epsilon/60)|
                    <=C_* log(2+pi m/(161epsilon/60)).

The constant C_* is fixed. With R_omega the counterclockwise rotation,
the actual physical obstacles and rescaled walls are

    A_+=L s_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-,
    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K).

Then closure(A_-) is contained in A_+, Y_j'=rho_(K,j)T, and
ds_Y=rho_(K,j)dtheta is positive rescaled arclength. The inner radius
is exactly rho_(K,-)(theta)=rho_-(theta+psi_K); the outer radius is
s_K rho_+(theta+phi_K). The sequence is fixed before every constant,
angle, cutoff, expansion order, and weight interval used below.

Let U_j be the independently solved sound-soft total field in the
complete exterior of A_j for the SAME coefficient-one plane exp(ikd.x).
Thus (Delta+k^2)U_j=0, U_j has zero boundary trace, and U_j-exp(ikd.x)
is outgoing in the two-dimensional Sommerfeld sense. Let nu_j point
from material into the exterior. For tau,sigma>=0 and a in S^1 define

    q_j=partial_(nu_j)U_j, Q(v)=(Re v,Im v)^T,
    P_j(tau,a)=integral_(boundary A_j)
          exp(2tau a.x)(a.nu_j)Q(q_j)Q(q_j)^T ds,
    w_j(theta)=q_j(LY_j(theta))/k, W_j=Q(w_j),
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L)
       =integral exp(2sigma a.Y_j)(a.n)W_jW_j^T ds_Y.

The sequence has P_+(0,a)=P_-(0,a) for all a. No equality of full
far fields is assumed. Matrix inequalities are inequalities of real
quadratic forms, and I_2 is the real identity matrix of order two.

Let Ai solve Ai''(x)=x Ai(x), with
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as x tends to +infinity.
Let a_1>0 be the least zero modulus Ai(-a_1)=0. Define

    beta=sqrt(3)a_1/2, lambda=beta/2^(1/3),
    R=1+epsilon, r_b=1+2epsilon/3, m_delta=1+96delta,
    t_p=lambda R^(-2/3), T_g=lambda r_b^(-2/3),
    T_delta=lambda m_delta^(-2/3),
    T_hi=(T_g+T_delta)/2.

The candidate conclusion is that there exist fixed t_lo,c_*,K_0 with

    0<t_lo<t_p<T_g<T_hi<T_delta<lambda, c_*>0,

such that for EVERY selected K>=K_0, EVERY t in [t_lo,T_hi],
and EVERY a in S^1,

    P_+(tN/L,a)-P_-(tN/L,a)>=c_* k^2 L N^(-4) I_2.       (1)

Constants may depend on the already fixed geometry, k,d and sequence,
but not on K,t,a. In particular all direction sequences depending on K
are included. Only a finite prefix of the original sequence is removed.

