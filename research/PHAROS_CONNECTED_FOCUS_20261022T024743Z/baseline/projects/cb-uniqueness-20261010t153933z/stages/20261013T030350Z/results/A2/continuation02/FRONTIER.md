# A2 continuation02 — substantive natural return, 2026-10-13 04:44 UTC

AUTHOR-UNVERIFIED, no submission. Original strict nested CB pair, fixed
k,d and coefficient-one p, complete Dirichlet walls/own exteriors, full
shell eigenspace. Old deadline cancelled; no new deadline or Goal.

Use e=u-Ju so f=Le=-4ik p^2 conjugate(Tu). Both signs reverse relative
to continuation01, leaving the source quadratic unchanged. Put
alpha+i beta=conjugate(p)r, H=Re G_-, K_c=H cos(k d.(z-x)), and
K_s=H sin(k d.(z-x)). The complete two-wall condition gives

    K_c alpha=K_s beta, K_c beta=-K_s alpha,
    <K_c alpha,alpha>=<K_c beta,beta>=j,
    <K_c alpha,beta>=0, j=<alpha,K_s beta>,
    Re(G_- f,f)=4k^2 N+4j.

The real sine term is retained. For the positive full condenser kernel
K_R let E_R=K_c-K_R, Lambda_R=sup_x integral|E_R(x,z)|,
Q_R=(<K_R sigma_i,sigma_j>), M=(<sigma_i,sigma_j>), sigma=(alpha,beta).
The sharp matrix/Schur interval is

    L_R=lambda_max(Q_R-Lambda_R M)<=j
         <=U_R=lambda_min(Q_R+Lambda_R M).

Q_R is explicit in the actual Z=integral(u/p)^2 and complement Gram:

    Q11=k^2(N-2Re Z)-4k^2 S_b,
    Q22=k^2(N+2Re Z)-4k^2 S_a,
    Q12=-2k^2 Im Z+4k^2 S_ab.

PROOF (2.15) prints both scalar radical endpoints. The further sine
bound |j|<=kappa_s sqrt(det M) gives Uhat_R=min(U_R,kappa_s sqrt(det M));
kappa_s includes the complete inner-wall correction. Singular source
Grams are handled. Nonemptiness gives the phase-dependent lower price
on Lambda in (2.18), retaining Z and source correlations.

The sphere choice is paid variationally. For R2>R1,

    C_R1-C_R2=||grad(eta_R1^0-eta_R2)||^2,
    D_R2-D_R1=b_s(Lambda_R2-Lambda_R1)
               -m_beta^2(C_R1-C_R2)/(C_R1 C_R2).

C_R is the complete condenser capacity, b_s=||beta||^2, m_beta=-Im F(d).
Formula (2.28) adds the exact Uhat difference for choosing the best
upper estimate. For D_+ inside B_rho, the complete boundary error obeys

    |Lambda_R-Lambda_infinity|<=area(Gamma_+)/[4pi(R-rho)],
    C_infinity<=C_R<=C_inner+C_outer(infinity)/(1-rho/R).

PROOF (2.32)-(2.33) give the full error constant and an explicit finite
epsilon-optimal radius if the minimizing endpoint is infinity.

The quantitative limitation after optimization is exact. Let
H_R=Q_R-mm^T/C_R with m=(-Re F(d),-Im F(d)) and entries h_ij. Then

    D_R:=1/4[Re(G_- f,f)+4Lambda_R b_s
                  -4k^2N-4(Im F(d))^2/C_R]
        =h_ab^2/h_aa+W_R+J_R(beta)>=0.

W_R is the explicit joint-phase regression residual energy. J_R is
the exact nonnegative integral of |E_R| times
[beta(x)+sgn(E_R)beta(z)]^2/2, plus the row-supremum slack. The zero
denominator case is handled. Moreover the upper comparison gap equals
(Uhat_R-j)+D_R>=0. Thus this condenser/Schur comparison retains a
nonnegative remainder even at optimal R. This limits THIS comparison,
not every actual-source method; no universal-source test was repeated.

First unpaid implication, exactly:

    j<(Im F(d))^2/C_R-Lambda_R||beta||^2

for some admissible R, or a stronger original-source estimate implying
it. Concrete unused next input: xi=conjugate(p)partial_nu+ S_-q gives

    j=-k integral H sin(kt) Re xi(x)(d.nu_+(z))
       +integral H sin(kt) Re xi(x)Im xi(z),
    S_-q=p on the WHOLE Gamma_-.

These two terms need joint signed control from that affine source
equation. Main's new 04:34 backward-force note was read and its sign
checked. Its lawful form here is
integral delta p^2(alpha+i beta)^2=-2ik F(-d), retaining the spatial
rotation. It adds a total source lower cost, but no missing upper sign.

All new results remain candidates. N/X/CB/SC OPEN. No descendants,
computation, frozen native packet review, or publication.
