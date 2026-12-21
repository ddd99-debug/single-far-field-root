Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$


Take a true physical material as above, $A$ and its mirror with an exposed right-angle crossing at $P$, local fluid on the side $a>H(u,s)$, $H(0)=0$, $DH(0)=0$, fixed $|\eta|=1$, and let $\mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)}$. Verify the following quantitative estimates with their stated local control and exterior path hypotheses. The finite tests do **not** require all-order mirror vanishing, a prescribed nonzero reading, or a known far-field discrepancy.

1. Under the additional hypothesis of the full real mirror jet (BG2) and unequal far fields, prove the accounting (AC10), in particular $2^{1/3}\limsup_m W_m^\#\le b_*$, and the outgoing far-field bounds (AF1),(AF5). In these formulas $W_m^\#$ counts the selected true zeros up to multiplicity in the scheduled intervals with weight $j^{-\alpha_m/3}$, $\alpha_m=\pi/(2\arcsin(\cos\lambda_m/\sqrt2))$, and $b_*$ is the infimum of the half-plane singular coefficients of the angular Taylor coefficients, as specified in (AC5),(AC10). Also prove the reflected-point lower estimate (AF6) under its additional clearance and field hypotheses. No construction of a material saturating any inequality is asserted here.
2. With the assumptions of sp13-finite-signs §1, prove the finite weak-sign inequalities including their effective-mass and approximate versions. Here is the precise normalization for the exact test.
Keep the data \(r_0,B_H,B\) of §1 of **sp12-farfield**. In the graph box the own fluid is \(a>H(u,s)\), with \(|H(Y)|\le B_H|Y|^2\), and
\(|\partial_x V|,|\nabla\partial_x V|\le B\), \(B\ge1\). Set
\[
 D_0\ge\max(100,16/r_0,100(1+B_H)),\qquad
 D_1=D_0+1,\qquad t_*=(D_1+1)^{-1},\qquad M_0=10B.
\]
Choose \(r\le t_*^2/4096\), \(R\), \(J\), \(M_{\rm path}\ge40B\) as in that chapter. Explicitly, assume each point on the sphere of radius \(R\) enclosing the materials can be reached from \(Y_0=P+t_*e_t\) by at most \(J\) steps of size at most \(r/2\), ending within \(r/2\) of the sphere point. The balls of radius \(4r\) at the chain centers must be in the unbounded common exterior, with \(|\mathcal W|\le M_{\rm path}\). Write
\[
        C_r=16e^{5r/2},\qquad
        \mathcal C=\frac{1024\pi^3 R^2 e^{r/2}}{r}
                                      C_r^2 M_{\rm path}^2 .
\]

Use the prescribed schedule
\[
 \begin{split}
  \lambda_m&=\frac{\pi}{12(m+1)},\qquad
  e(\theta)=\cos\theta\,e_t+\sin\theta\,e_s,\qquad
  \alpha_m=\frac{\pi}{2\arcsin(\cos\lambda_m/\sqrt2)},\\
  j&=2^m(2l-1),\quad l\ge1,\qquad
   X_j^v=P+(D+(2j+v)^{1/3})^{-1} e(\lambda_m),\qquad v=0,1 ,
 \end{split}
\]
with \(D>0\) the actual schedule shift, unchanged by \(D_0,D_1\). Fix \(m_0\) sufficiently large that, for every \(m\ge m_0\),
\[
     m+1\ge 64(D_1+1),\qquad
     2^{m/3}\ge 2(D+D_0+1),\qquad
     2^{2m/3}/8\ge 4(1+(m+1)/16)^2.                              \tag{FS1}
\]
These elementary inequalities can be tested at \(m_0\) beyond the point where exponential growth dominates the polynomial ratios. All intervals of such directions are in the actual chart, as is seen in §2.

In each direction \(m\ge m_0\), take any finite selection \(\mathcal J_m\) of distinct indices in its progression. A true weak sign test on an index means
\[
                 \partial_x V(X_j^0)\,\partial_x V(X_j^1)\le0.
                                                                    \tag{FS2}
\]
For exact tests define the finite mass
\[
                   S_m=\sum_{j\in\mathcal J_m} j^{-\alpha_m/3}
                                                                    \tag{FS3}
\]
on the indices where (FS2) holds. For tests with errors, §2 gives a computable replacement \(S_m^{\rm eff}\). Use \(S_m^{\rm eff}=S_m\) for exact data.

Choose any \(K\ge1\) distinct selected directions \(m_1>m_2>\cdots>m_K\ge m_0\) whose effective masses are all at least \(s>0\). Write \(m_{\min}=m_K\) and
\[
 \begin{split}
     \sigma&=\left(\frac{s}{8}-
         \frac{2048 K^2}{\pi(m_{\min}+1)^2}
                           \log(16(m_{\min}+1)^2)\right)_+,\\
     d_*&=\min\big(1,\ e^{-3\sigma/4}+(3/8)^K\big).
 \end{split}
\]
Then the true far fields satisfy
\[
                           \mathcal E^2\le\mathcal C\,d_*^{\,2^{-J}} .
                                                                    \tag{FS4}
\]
There is no dependence on \(m_1\), on the gaps between the chosen directions, or on the number of sample points in the lists except through the given masses.

Here is a useful consequence with no optimization of the list. If \(H\) is an integer at least \(10^6\) and **at least \(H\) distinct directions \(m\ge m_0\) each have effective mass at least \(H\)**, then
\[
                 \mathcal E^2\le
                     2\mathcal C\exp[-(3/64)2^{-J}H] .           \tag{FS5}
\]
Take \(K=\lfloor H/2\rfloor\) of the largest indices among a choice of \(H\) such directions. Then \(m_{\min}+1\ge H/2\), and \(\log(16x^2)/x^2\) decreases for \(x\ge1\). The subtracted term is at most \((2048/\pi)\log(16(H+1)^2)\le H/16\) for \(H\ge10^6\). Hence \(\sigma\ge H/16\), yielding (FS5). The large integer is just a convenient explicit cutoff. For smaller tests (FS4) is preferable.

Thus a sufficient finite condition for \(\mathcal E\le\varepsilon\) is the count condition in (FS5) with
\[
     H\ \ge\ \max\left(10^6,\
             \frac{64}{3}\,2^J\log\frac{2\mathcal C}{\varepsilon^2}\right).
                                                                    \tag{FS6}
\]
Conversely if \(\mathcal E\ge\varepsilon_0>0\), such a count forces \(H\le(64/3)2^J\log(2\mathcal C/\varepsilon_0^2)\). This is a geometry and field cost on the actual finite experiment. A fixed discrepancy and unbounded counts cannot coexist with all the displayed priors uniform. A nonzero reflected-wall reading with uniform additional clearances and bounds as in (AF6) gives one way of certifying \(\varepsilon_0\). It is not assumed for the estimate.

In particular check the far-field decay under a prefix of $n$ successful tests and its version when each product is only bounded above by $\epsilon^2$, namely the bound by a constant times $[1+\min(n,\log^+(1/\epsilon))]^{-c}$ with some $c>0$ for fixed priors.
3. In place of or together with the finite sign data, prove the explicit finite derivative estimate (FJ3) and the cumulative pointwise Taylor estimates under their respective hypotheses. 
For this variant no \(M_n\) with \(n\ge2\) is needed. Use a fixed \(C^2\) bound on the wall graph in the local box, and a fixed \(C^3\) bound on \(V=\Re(\eta U_A)\) there on the true side. All objects are smooth to the wall. For an integer \(N\ge2\), prescribe nondecreasing numbers \(C_n\ge2\) through \(N\), so that on a fixed real disk
\[
    |H(Y)-T_{l-1}H(Y)|
      \le C_n^{\,l+1}[l!\log^l(e+l)]^{1/2}|Y|^l
                  \quad(1\le l\le n\le N).                        \tag{FJ7}
\]
Here \(T_{l-1}\) takes the Taylor polynomial at zero. One may use the least possible running constants. Only the dyadic budgets through \(N\) will be used. Set
\[
 \begin{split}
   Q_n&=C_n\sqrt{n\log(e+n)},\qquad
   \epsilon_n=\max_{i+j<n}
           \frac{|J_{ij}|}{(i+j)!\,Q_n^{i+j}},\\
   \mathcal J_N&=
        \sum_{1\le j\le\lfloor\log_2 N\rfloor}
        \frac{\min(1,\ 2^{-j}\log^+(1/\epsilon_{2^j}))}
             {j C_{2^j}^{\,2}} .
 \end{split}                                                        \tag{FJ8}
\]
The convention at zero is as in (FJ2). A certified upper bound on the normalized error may again be used. Choose \(D_1\) sufficiently large once for the enlarged low-order chart bounds and take the chain priors for that choice. There exist positive \(c,C\) uniform in \(N\), in the running budgets, and in the row errors, with
\[
                       \mathcal E^2\le C e^{-c\mathcal J_N}.       \tag{FJ9}
\]
The constants depend on the stated low-order bounds, the chart radii, and the choices of \(D_1\) and chain data. If finite sign observations are also available, then
\[
         \mathcal E^2\le C'
             \exp[-(c/2)\mathcal J_N-
                      2^{-J-1}\log(1/d_*)]                        \tag{FJ10}
\]
by taking the geometric mean with (FS4). The geometric mean avoids any assumption of independence between the two estimates.

These are diagnostics. They do not decide whether a nontrivial matching pair exists.
