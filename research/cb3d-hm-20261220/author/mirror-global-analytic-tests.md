# Explicit full-face tests from complex continuation at a real analytic cap

HM author companion to mirror-global-analytic-body.md. On the **same** globally real analytic finite bodies (G1), we prove the failure of (5) on an open patch of $\Sigma$ at fixed positive distance from both crossing curves. We use Taylor coefficients of a free-space kernel at a fixed point of the unbounded component. Unlike a spectral cutoff of the disk problem, every coefficient controls the whole input space. The separating orders may have gaps.

## 1. Physical transposition on the negative side

Use the dimensionless notation of (G1)–(G4). To avoid confusion write $\mathcal T$ for the port operator $T$ of (3), since $T>0$ denotes a small geometric parameter here. At $K=kb$ one can use impedance $iK$ after scaling from physical impedance $ik$, or any fixed $i\gamma$ with $\gamma>0$ consistently on both sides. The argument applies to each of these choices.

The negative chamber has the fibers
$$
                   -g<x<
               \begin{cases}
                    0,&S<a_i^2,\\
                    f,&a_i^2\le S<a^2,\\
                   -f,&a^2\le S<1 .
               \end{cases}
$$
The lower endpoint $-g$ and the part $-f$ with $S>a^2$ make up $\Sigma$ with their common smooth fold and with the outer edge omitted. The middle part of the right endpoint is on $\partial A_T$, and the part at zero is the disk $I$. The positive chamber has $0<x<f$, $S<a_i^2$. These follow from the fiber descriptions in §2 of the body file, filling the inner gap only. In particular $Q_-$ is connected, bounded and Lipschitz, since the simple roots produce transverse graph joins and the fold is smooth. The same applies to the filled obstacle at its exposed faces. The area of $I$ and the hidden volume are positive. The patch to be used is the reflection of §5 of that file on $-g$, strictly separated from $I$.

For $a\in L^2(I)$ let $w_-$ have zero Dirichlet trace off $I$, impedance input $a$ at $I$ in the indicated convention, and $\mathcal T a=\partial_n w_-|_\Sigma$ with $n$ pointing from $Q_-$ to the unbounded component $E$. The solution obeys
$$
                           \|w_-\|_{H^1(Q_-)}\le C\|a\|_{L^2(I)} .
$$
Indeed the weak form has the positive principal Dirichlet integral, with mass and boundary terms compact relative to the coercive form by the compact embedding and trace on this Lipschitz chamber. For zero input the imaginary part gives zero trace on $I$, hence also zero normal data there. Cauchy uniqueness and connectedness give zero solution, proving the estimate by the Fredholm alternative. The same Cauchy argument from any open smooth face on $\Sigma$ proves injectivity of $\mathcal T$. The weak normal trace on $\Sigma$ is bounded into $\mathcal Y=(\widetilde H^{1/2}(\Sigma))^*$, using traces whose zero extensions to the chamber wall belong to $H^{1/2}$. Only compactly supported smooth tests on one smooth face will occur.

Let $Z$ be the filled exterior total field of the prescribed single plane, with actual $\beta=\partial_n Z$ on $\Sigma$ using the same normal. It is nonzero in $E$ by the incident term at infinity. Choose $P$ at the middle of the reflected upper arc of (G1). This point is independent of $T$. There is a real ball $B(P,8R)$ meeting only the two sides $E,Q_-$ and their smooth interface $\Sigma$, with $R>0$ independent of small $T$ by the geometry and smooth convergence above. Pick a real cutoff $\zeta=1$ on $B(P,6R)$ supported in $B(P,7R)$. Let $C=P+\rho_0 n(P)$ where $0<\rho_0<R$ will be fixed small. It belongs to $E$ and has positive clearance of order $\rho_0$ by the smooth uniform tube.

Define
$$
           \Phi(X-Y)=\frac{e^{iK|X-Y|}}{4\pi |X-Y|},\qquad
   \psi_\alpha(Y)=\zeta(Y)\left.
             \frac{\partial_X^\alpha\Phi(X-Y)}{\alpha!}\right|_{X=C},
                       \qquad Y\in\Sigma .                         \tag{G19}
$$
We use bilinear pairings. Equivalently use conjugate tests for a convention linear in the data and conjugate-linear in the test. For a multi-index $\alpha$ write $j=|\alpha|$. There are constants $R_0>0$ independent of small $T,\rho_0$, and $r_0>0$ of order $\rho_0$ such that
$$
 \begin{aligned}
       \|\psi_\alpha\|_{\mathcal Y^*}&\le C_1 r_0^{-j},\\
       \|\mathcal T^*\psi_\alpha\|_{L^2(I)}&\le C_2 R_0^{-j},\\
       \left|\,\langle\beta,\psi_\alpha\rangle+
                       \partial^\alpha Z(C)/\alpha!\,\right|&\le C_3 R_0^{-j}.
 \end{aligned}                                                       \tag{G20}
$$
Here the norm of the transpose is the supremum of the bilinear pairing over the unit input ball. Constants $C_i$ can depend on the selected body and point. The first estimate follows by Cauchy bounds on the kernel and its first $Y$ derivatives in a complex polydisk of radius $r_0$ about $C$, then a smooth chart estimate of the trace norm. The kernel uses the branch of the complex square root positive at the real center.

For the other two estimates extend $w_-$ and $Z$ separately by zero across the face inside the ball, indicated by tildes. Their distributional equations there have right sides $-(\mathcal T a)\delta_\Sigma$ and $+\beta\delta_\Sigma$ respectively. Indeed integration by parts yields minus the outward normal derivative on each side because the Dirichlet traces vanish. Multiplying by the cutoff adds
$$
              D_\zeta v=2\nabla\zeta\cdot\nabla v+(\Delta\zeta)v
$$
supported in the annulus. This is integrable with norm bounded by $C\|a\|_2$ for the chamber, and by a fixed constant for the exterior. Convolve with $-\Phi$, using $(\Delta+K^2)\Phi=-\delta_0$ and compact support of the cutoff fields. Near $C$ the extended chamber vanishes and the extended exterior is $Z$. Therefore their kernels with the data on $\Sigma$ satisfy
$$
 \int_\Sigma\Phi(X-Y)\zeta(Y)\mathcal T a(Y)\,dS_Y
                       =(\Phi*D_\zeta\widetilde w_-)(X),\qquad
 \int_\Sigma\Phi(X-Y)\zeta(Y)\beta(Y)\,dS_Y
                       =-Z(X)-(\Phi*D_\zeta\widetilde Z)(X).
$$
The annular kernels are analytic and bounded in $X$ on a common polydisk about $C$ of radius $R_0=c_1 R$ for a small absolute $c_1>0$, by separation from that annulus. Taylor coefficients prove (G20).


## 2. Nontrivial Taylor tail of the genuine exterior solution

Fix $r=R_0/2$, then $\rho_0<r/8$ sufficiently small and $r_0<\rho_0$ as above. Use a short fixed arc about $P$ and choose $T$ sufficiently small. By (G2)–(G3) the reflected central arc and its whole complex wall path including its terminal point then lie strictly inside the polydisk $|X-C|_\infty<r$, with a neighborhood in the independent coordinates $s,q,\phi$. We claim there are infinitely many $\alpha$ with
$$
                      |\partial^\alpha Z(C)/\alpha!|> r^{-|\alpha|}.        \tag{G21}
$$
Otherwise the Taylor series at $C$ is absolutely convergent on that entire open polydisk. Its holomorphic sum agrees with the nonzero exterior solution on the nearby real exterior side by interior analytic identity, continuing to the face with trace zero there. For clarity, the segment from $C$ towards $P$ lies in $E$ until $P$ by the smooth real tube, and the short arc and face patch may be shrunk to have their exterior sides in this same connected part of the polydisk.

Reflect this continuation to the upper face of $A_T$ and write it as $\mathcal A(s,q,\phi)$ as in §3 of mirror-global-analytic-law.md, now as one complex-valued function. The analytic Dirichlet identity gives
$$
                      \mathcal A(m(q,\phi),q,\phi)=0,\qquad 0<q<T
$$
on the arc. This follows first near the central real section by analytic continuation of the zero trace, and then along the path by (G3). At the endpoint expand $\mathcal A$ in powers of $s-m_0(q,\phi)$. The first coefficient not identically zero in $q,\phi$ exists by nontriviality, invertible local coordinates and analytic uniqueness in the polydisk. Divide out that common initial power on a smaller arc where $A(\phi)\ne0$, possible along the path near its terminal point by (G4). This coefficient, analytic in $q$ through $T$, is then $O(\exp(-c_*(T-q)^{-1/3}))$. It vanishes identically by analytic uniqueness, a contradiction. This proves (G21) without any prior radius estimate for the true exterior pressure or any chamber assumption.

For every order $j$ take a maximizer of $|\langle\beta,\psi_\alpha\rangle|$ over $|\alpha|=j$, breaking ties lexicographically. Keep the orders where this maximum exceeds $r^{-j}/2$. This explicit sequence uses only the genuine exterior data, and the orders are unbounded by (G20)–(G21). With the retained tests $\Psi_j=r_0^j\psi_\alpha$ we have
$$
 \|\Psi_j\|_{\mathcal Y^*}\le C_1,\qquad
 |\langle\beta,\Psi_j\rangle|\ge \tfrac12(r_0/r)^j,\qquad
 \|\mathcal T^*\Psi_j\|_2\le C_2(r_0/R_0)^j .                         \tag{G22}
$$
In particular (5) fails for every finite constant. For each input budget $M_0$, choosing any retained order with $C_2 M_0(r/R_0)^j<1/4$ gives
$$
             \inf_{\|a\|_2\le M_0}\|\mathcal T a-\beta\|_{\mathcal Y}
                          \ \ge\ (r_0/r)^j/(4C_1)>0 .
$$
There is no assertion of uniformly bounded gaps in the selected orders. These tests are local to the specified patch of the full exposed face and independent of any leading-order pressure calculation on either rim. The same reasoning applies whenever the geometry and a true Dirichlet solution yield a prohibited Taylor extension on a fixed scale with a larger annular scale available on both sides. No return from a real hidden wall can repair this first equation at these fixed exposed patches.

