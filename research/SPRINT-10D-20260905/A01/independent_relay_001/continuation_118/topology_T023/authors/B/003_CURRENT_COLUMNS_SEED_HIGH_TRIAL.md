# B003 — current two-column recovery with the fixed seed high inverse

AUTHOR_RESEARCH. This is the distinct second trial after B002's generic whole-seed trial. Same physical S_b and current rows; no new state or interval. All identities below concern the complete infinite real system. They are not a finite-head scattering calculation.

## 1. Precise inherited hypothesis and norms

Use B002's Acal=[T V;L qQ] and Acal0=[T0 0;L0 Id] on X_sigma x R^2, where X_sigma is the full unnormalized Legendre Hilbert space corresponding to A_sigma^(1/4). A product norm has coordinate projections/injections of norm one (the sum norm is sufficient). Retain the norm in which the OLD C105 U1/U11 margin is paid; if a different product norm is used its conversion must be paid before using this margin.

Let M0cal bound ||Acal0^-1||, D bound ||Acal-Acal0||, and theta=M0cal D<1/2. This is the quantitative old normalized state-neighborhood hypothesis, after the isometric control-sign change d=-k. It is not established on a new domain. M0cal>=1, since Acal0^-1(0,q)=(0,q). Put m0=||T0^-1||<=M0cal. Every block difference has norm <=D; in particular ||V||<=D, ||L-L0||<=D and ||qQ-Id||<=D. The current exact high inverse and full inverse exist by the old proof; no Khat inverse is inferred merely from that existence.

## 2. Pay the new finite matrix, rather than assume it

Define the actual two-column seed-high return matrix

    Khat=L T0^-1 V-qQ.                                  (B3.1)

This contains the CURRENT L, V and qQ, not C111's spherical columns or finite dual row. Define Ectl as the control-component projection and Ictl as the control injection. Direct multiplication gives

    Khat+Id=-Ectl Acal0^-1(Acal-Acal0) Ictl
                      +(L-L0)T0^-1 V.

Consequently

    ||Khat+Id|| <= theta + m0 D^2
                    <= theta + theta^2/M0cal <3/4.       (B3.2)

The inverse is therefore a convergent real 2x2 Neumann inverse, with

    ||Khat^-1|| <= [1-theta-m0 D^2]^-1 <4.               (B3.3)

This uses precisely the paid whole old margin. It does not shrink tau_old or assert the same margin at a new state. If the actual norm binding does not supply theta<1/2, B3.2 is a sufficient test to check, not a license to invent a smaller anchor.

Let K=L T^-1 V-qQ be the TRUE current matrix. The exact comparison is

    Khat-K=L T^-1(T-T0)T0^-1 V.                          (B3.4)

Thus ||Khat-K||<=||L|| ||T^-1|| m0 ||T-T0|| ||V||. The two small factors are genuine: the seed Q high block is exactly zero, so V=O(epsilon_b), and T-T0=O(epsilon_b). On the existing section epsilon_b<=C_sec t_b this gives an OLD-LOCAL O(t_b^2) matrix comparison with every factor retained. It is not a new bound for the full source response or a numerical constant at t_b. C117 B007's Khat was a different finite-dual object and does not automatically satisfy this estimate.

## 3. Explicit correlated trial

For the CURRENT load (v,q) of r=Rred/t_b^2 set

    khat=Khat^-1(L T0^-1 v-q),
    hhat=T0^-1(v-V khat),
    jhat=b_R^-1 Rcoord(e^(-i chi)[E(a hhat)-r+Gamma khat]). (B3.5)

Only the old SEED infinite inverse is applied to high loads. All other columns, projection factors and outer recovery are current. B3.5 does not rename the unknown current solution of r. It is an analytic operator expression; it has not been evaluated numerically or represented by unverified coefficient arrays.

The current two low rows cancel EXACTLY:

    q-L hhat-qQ khat=0.

The COMPLETE high defect is

    eta=(T0-T)hhat
        =(T0-T)T0^-1[v-V Khat^-1(L T0^-1 v-q)].           (B3.6)

Keep the bracket correlated. Separately bounding v and V khat loses the possible source gain. The whole physical defect, with every high mode and its induced constant, is

    e=e^(i chi)zeta/c0 P_w H_Q eta.                     (B3.7)

The current weighted constant is -mu_S(H_Q eta); exact low recovery does not delete it.

## 4. Complete wall and control error, not a K-only estimate

Put tau=||T^-1||, kappa=||K^-1||, ell=||L||, nu=||V||. These are OLD actual-state norms on the specified widths. For the exact solution minus B3.5,

    dk=K^-1 L T^-1 eta,
    dh=T^-1(eta-V dk),
    dj=b_R^-1 Rcoord(e^(-i chi)[E(a dh)+Gamma dk]).       (B3.8)

Let r_h and r_k be the actual operator norms of the two summands in the outer recovery, from X_sigma and Euclidean R^2 respectively to A_H^(1/4). They retain b_R^-1, both Q columns and the complete E. Then

    |dk| <= kappa ell tau ||eta||,
    ||dh|| <= tau(1+nu kappa ell tau)||eta||,
    ||dj|| <= [r_h tau(1+nu kappa ell tau)
                                +r_k kappa ell tau]||eta||. (B3.9)

No second-order factor is claimed for these errors. In particular, B3.4's O(epsilon_b^2) finite matrix difference leaves B3.6 first order in T-T0 on a generally O(1) normalized high trial.

For zhat=(-W_A+hhat,-W_B+jhat), define Ewall as the sum of the two wall coefficients in B3.9 times ||eta||, and Ectl=kappa ell tau||eta||. The complete weak certificate is

    ||Y_full||_weak <= ||zhat_A||+||zhat_B||+|khat|
                                      +Ewall+Ectl.       (B3.10)

Cancellation is kept inside zhat. Let G_S be the exact current Laurent reconstruction of both normals, both means and modulus. Its strong estimate yields

    ||Xi(Y_full)||_(12,H-3delta)
       <= ||G_S(zhat)||_(12,H-3delta)+C_G delta^-15 Ewall,
    |k(Y_full)|<=|khat|+Ectl.                            (B3.11)

The difference pair, center and radial chart reciprocals must be treated as in B002. If only the generic bound ||eta||<=D||hhat|| is used, this remains an OLD_APPLICATION, not the useful new complete source-specific estimate requested by C118.

## 5. Actual-source calibration and a failed further shortcut

For a genuine current control load r=Gamma z, z in R^2, its reduced load is (Vz,qQ z). Equations B3.1/B3.5 give khat=z, hhat=0, jhat=0 and eta=0 EXACTLY. Thus this trial treats the two actual physical control sources exactly, including their deformed high returns. The whole-seed B002 trial need not do so. This is a concrete source-class calibration, not a claim that rbar belongs to that two-dimensional span.

The explicit Q_j part of the actual G_i/t_b^2 contains

    Z_j=E(H_A N_A Q_j)-H_B N_B Q_j,
    H_i=h_i^rho/t_b.

At the same actual state, with fixed labels and simultaneous normal graph variation H, let Gamma_j=M Q_j. The Q_j-specific A-field has inner normal N_A Q_j and outer normal N_B Q_j+Lambda_B Gamma_j, by outgoing uniqueness on B's complete exterior. Differentiating its actual two-wall trace gives

    D_H Gamma_j=-E(H_A N_A Q_j)
                        +H_B(N_B Q_j+Lambda_B Gamma_j),
    Z_j=-D_H Gamma_j+H_B Lambda_B Gamma_j.               (B3.12)

This is a normal-graph calculation; a different moving chart retains its additional tangential derivative of Gamma_j. The complete DtN and every angular mode are present. Hence the d_b.Q contribution to rbar is not automatically a scalar combination of the Gamma_j columns. Both the geometry derivative and the off-zero trace DtN term remain. The other source, commutator, imaginary-DtN, tangential, Hessian and transported-r terms in rbar remain as well. The exact-control calibration therefore does not prove a small B3.6 for the target source.

## 6. Attempt outcome and first unpaid arrow

The second trial closes its old-domain finite matrix and gives an exact full defect supported in the high equation, with its current weighted constant restored. It is more discriminating than the first trial on the actual Q source directions. However no useful upper bound for B3.6 on the actual rbar has been obtained beyond C105's generic D||hhat||, and no strict improvement of B3.11's strong full-vector budget has been established. No new state, inverse region, time interval, endpoint or CB/SC resolution follows.

First unpaid arrow: enclose the correlated full high defect in B3.6 and the actual canceled strong trial G_S(zhat) tightly enough at unchanged S_b to beat the old full-response budget and pay a complete finite nonlinear/geometry step. The failure is missing quantitative evidence, not mathematical impossibility.

Reproduction: multiply the two exact augmented matrices; use the old U1/U11 quantitative margin; apply the two resolvent identities; substitute B3.5 in every current row; apply B002's physical Green reconstruction; differentiate the actual Q forward response for B3.12. All source statements/proofs used are local and listed in the read binding. No service, reviewer, fresh search, floating solve or scan was performed.
