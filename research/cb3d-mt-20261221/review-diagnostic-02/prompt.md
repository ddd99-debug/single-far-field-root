Run_id: 20261221T090559Z_49fa7dc43f96. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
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
. Proof:
# theorem thm:finite-physical-far-field-tests

## statement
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

## proof

The analytic and propagation lemmas used below are supplied first. Formula labels are scoped by chapter. The conditional full-jet accounting and the finite tests have different assumptions. In particular the latter use only the propagation steps of the preceding argument together with their own initial data. The assertions about costs or saturated families in separate physical construction chapters are not used. All that is needed for the Fourier coefficients at the center is proved here. For scaling, $X_{\rm phys}=k^{-1}P_{\rm rot}X$ with $P_{\rm rot}e_z=d$ preserves the incident coefficient and multiplies the far field by $k^{-1}$ after composition with $P_{\rm rot}^t$.

**edge-critical**

# A real projected jet at the exact sector threshold

MT author manuscript. One physical Helmholtz experiment, not a claim of general CB uniqueness or a construction of equal traces. The historical input was HT spectrum-endpoint.md II. For the first estimate I use the cap idea in HT spectrum-germ.md §§2–4, spectrum-room.md §2, with details included here. I replace the large Carleman estimate by one complex line and fixed transverse derivatives. This proof does not use the factor-of-two improvement of HT I for a room with a controlled wall.

## 1. Statement and physical role

Let $P$ be an exposed transverse intersection of two smooth sound-soft walls with local common open fluid contained in the unbounded component $E$. Translate $P$ to zero. The tangent common wedge has opening $2\delta\in(0,\pi)$ and a unit bisector $e$ in the plane orthogonal to the edge. Set $\alpha=\pi/(2\delta)$. Assume for each wall that its graph $h$ over its tangent plane in inward-to-fluid coordinates satisfies, for some fixed $C,r_0>0$,
$$
 |h(Y)-T_{N-1}h(Y)|\le C^{N+1}
       [N!\,(\log(e_0+N))^N]^{1/\alpha}|Y|^N,
 \qquad |Y|<r_0,\quad N=1,2,\ldots.                       \tag{A1}
$$
Here $e_0=\exp(1)$, $T$ denotes the Taylor polynomial at the origin, and $h(0)=0,\nabla h(0)=0$. The constants for the two walls need not agree. Let $U_A,U_B$ be the **actual** totals for the same unit incident plane, fixed real $K>0$, homogeneous Dirichlet data and Sommerfeld scattering. For a fixed $|\eta|=1$ write $V=\Re(\eta U_A)-\Re(\eta U_B)$ in $E$.

**Claim.** Complete complex far fields agree if and only if the Cartesian jet of $V$ vanishes to every order at $P$. In the forward direction no (A1) is needed.

For the mirror $M$ in the question let $B=MA$, with $M$ preserving the incident plane. In coordinates $(x,t,s)$ centered at $P$ with $x$ the mirror normal, $t$ the bisector and $s$ tangent to the seam, the same criterion is
$$
 J_{ab}=\partial_t^a\partial_s^b\partial_x\Re(\eta U_A)(0)=0
                        \quad(a,b\ge0).                   \tag{A2}
$$
Indeed covariance gives $U_B=U_A\circ M$ on its own exterior. All even-$x$ derivatives of $V$ vanish at $P$, and every odd-$x$ jet is obtained from the jet of $2\partial_x\Re(\eta U_A)$ by applying powers of $-\partial_t^2-\partial_s^2-K^2$. Boundary jets here exist by smooth Dirichlet regularity of the two individual fluids. The argument uses the open common wedge only. No identity in hidden fluid has been used. When $2\delta=\pi/2$ the exponent is $\alpha=2$.

## 2. Approximate analytic caps for the real projections

Work first on just one true own side with scalar field $u=\Re(\eta U_D)$, $D=A$ or $B$. Take $n_j=2^j$ and
$$
 r_j=\epsilon[n_j\log(e_0+n_j)]^{-1/\alpha}
$$
for a sufficiently small constant $\epsilon$. Consecutive ratios $r_{j+1}/r_j$ are bounded below by a positive constant and above by a constant smaller than one. With $h_j=T_{n_j-1}h$, one has
$$
 \sup_{|Y|\le r_j,\ Y\text{ real}}|h-h_j|\le C_1 e^{-c n_j},\qquad
 |h_j(Y)|\le C_1|Y|^2 \quad(|Y|\le 4r_j,\ Y\in\mathbb C^2).       \tag{A3}
$$
For the first inequality apply (A1) and $n_j!\le n_j^{n_j}$. For the second, the homogeneous term of degree $m$ on the real unit sphere has bound $C^{m+1}(m\log(e_0+m))^{m/\alpha}$ by (A1) at order $m$ restricted to rays and a limit at zero. Real polarization and complexification increase the bound by at most $2^m m^m/m!$. For $m\ge2$ factor out $|Y|^2$, bound the remaining powers of $|Y|(m\log(e_0+m))^{1/\alpha}$ by powers of $4\epsilon$, and sum. The polynomial losses after factoring the two powers are harmless.

Write $a$ for normal distance in these coordinates, with own fluid $a>h(Y)$. Extend $u$ smoothly through its wall on a fixed small chart. Only three bounded derivatives of this extension are needed for the cap comparison. For example in the flattened variable $a-h(Y)$ use on the negative side the Taylor polynomial through order three of $u$ in this variable. Denote this $C^3$ extension by $\tilde u$. On $D_j=B_{r_j}\cap\{a>h_j(Y)\}$, $(\Delta+K^2)\tilde u$ has supremum at most $C e^{-c n_j}$, since it vanishes in the true fluid and the discrepancy strip has that width. The same bound holds for $b_j(Y)=\tilde u(h_j(Y),Y)$.

Solve the homogeneous Helmholtz Dirichlet problem on $D_j$ with boundary value $\tilde u-b_j(Y)$ and denote its solution by $v_j$. This datum is the trace of an $H^1$ function and vanishes on the cap graph. The form with principal term $-\Delta$ is coercive on $H^1_0(D_j)$ by zero extension and the Poincaré inequality on the ball for large $j$. Comparing both signs against a sufficiently large constant times $e^{-c n_j}(2-|X|^2/r_j^2)$ gives
$$
             |v_j-\tilde u|\le C e^{-c n_j}\quad\text{on }D_j .    \tag{A4}
$$
The barrier has positive $(-\Delta-K^2)$ image at least $c' r_j^{-2}$ before multiplication, and comparison uses the same coercivity on positive parts. This argument does not differentiate small positional errors of the wall.

Here are the analytic estimates for these particular Dirichlet caps. On scaling by $r_j$ and flattening by $a/r_j=t+g(Y')$, $g(Y')=h_j(r_jY')/r_j$, the field in a fixed small half-ball $t>0$ satisfies
$$
 Lv=(1+|\nabla g|^2)v_{tt}-2\nabla g\cdot\nabla_{Y'} v_t+
        \Delta_{Y'}v-(\Delta_{Y'}g)v_t+(Kr_j)^2v=0,\qquad v|_{t=0}=0 .
$$
The principal coefficients are uniformly small perturbations of the identity and all coefficient derivatives of order $m$ are bounded by $C_2^{m+1}m!$ by (A3) and Cauchy's formula. Squares in holomorphic expressions denote sums of squares without conjugation. The real form is also in divergence form. Interior-to-the-flat-face smoothness follows by tangential difference quotients and the equation, with a uniform first-order energy estimate from the bounded field. To specify, test against a cutoff square times the field on a larger half-ball for the first estimate. Testing the tangentially differenced equation against a cutoff square times the difference bounds its gradient in $L^2$ by the upper coefficient and derivative bounds and the previous local energy. Each tangential difference has zero trace on the flat face. Iteration and recovery of normal derivatives from $Lv=0$ give all fixed orders locally.

Let $\|\cdot\|_r$ be the $L^2$ norm on the concentric half-ball. For $r$ bounded below and $r+\lambda$ in a sufficiently small fixed half-ball and smooth $w$ vanishing on the flat face, 
$$
 \|D^2w\|_r\le C\big(\|Lw\|_{r+\lambda}+\lambda^{-1}\|Dw\|_{r+\lambda}
                   +\lambda^{-2}\|w\|_{r+\lambda}\big).
$$
Indeed cut off radially, extend oddly and apply $\|D^2\cdot\|_2=\|\Delta\cdot\|_2$ by Plancherel. The odd extension belongs to $H^2$ since the traces of the first derivatives match. Absorb the principal perturbation before expanding the cutoff.

Fix a small $R_0$. For $R_0/2\le r<R_0$, order $m$, and $p$ normal differentiations, the estimates just given yield
$$
 \|\partial_t^p\partial_{Y'}^\beta v\|_r
     \le A B^m H^p m! (R_0-r)^{-m},\quad p+|\beta|=m.          \tag{A5}
$$
First choose $H$ large, then $B$ large and $A$ for the initial two orders. Induct on $m$ then $p$. For $p\le1$ use the second derivative estimate on a tangential derivative of order $m-2$ with $\lambda=(R_0-r)/m$. The gap shrink in smaller orders costs at most $(1-1/m)^{-(m-1)}\le e_0$. Dividing by the right side of (A5), the cutoff terms cost at most $C H^2(B^{-1}+B^{-2})$. The commutator terms cost at most $C H^2\sum_{l=1}^{m-2}(C_2/B)^l$, since $\binom{m-2}l l!(m-l)!\le m!$ and the derivative of the solution has at most two normal differentiations. For $p\ge2$, isolate the term with $p$ normal differentiations in the corresponding derivative of $Lv=0$ of order $m-2$ having $p-2$ normal differentiations. Its coefficient is at least one. Other top derivatives have fewer normal differentiations and so cost at most $C/H$. Coefficients are independent of $t$, so the smaller orders contribute at most $C/B+C\sum_{l\ge1}(C_2/B)^l$. This closes (A5).

Sobolev embedding on a smaller fixed half-ball gives pointwise bounds $C^{m+1}m!$ for derivatives, absorbing the fixed factorial shifts and $H^p$. Taylor expansion at zero converges to the solution on a smaller real half-ball by the remainder bound and extends holomorphically to a complex ball. Returning to ambient coordinates by the analytic change and rescaling gives $v_j$ on $|X|\le a_0 r_j$ in $\mathbb C^3$ with uniform bounds for a fixed $a_0>0$.

## 3. Coherence and the common-fluid estimate

On a complex ball of radius $a_1r_j$ with a sufficiently small constant $a_1$ one has
$$
                  |v_{j+1}-v_j|\le C e^{-c_1 n_j}.              \tag{A6}
$$
To see this, rescale by $r_j$. The difference on a fixed complex ball is uniformly bounded and on a small fixed real box $\lambda([1,2]\times[-1,1]^2)$ it is exponentially small by (A4), with the first coordinate the fluid normal. A polynomial of degree $m$ has supremum on the complex ball of radius $\lambda$ at most $C_*^{m+1}$ times its real-box supremum, with $C_*$ independent of $\lambda$. For example expand in the three rescaled Chebyshev bases. Each coefficient is bounded by eight times the supremum by cosine integration, each term on the complex ball is exponentially bounded in $m$ by the recurrence, and the number of terms is polynomial. The Taylor polynomial of the difference through degree $m$ misses the difference on both sets by at most $C(C'\lambda)^{m+1}$ by Cauchy's estimate. First arrange $C_* C'\lambda<1/2$, then choose $m$ the integer part of a small fixed multiple of $n_j$ so multiplication of the real error by $C_*^{m+1}$ still leaves exponential decay. This proves (A6).

Telescoping (A6) with Cauchy estimates gives convergence of every fixed derivative at zero and uniform bounds through any fixed order in the smaller complex balls. These limits are precisely the true one-sided jets. Indeed evaluate the Taylor expansions of $v_j$ and $u$ through each fixed order at $X=r_j V_0$ with $V_0$ in a small real box strictly on the fluid side. The fixed derivative tails in the telescoping sum are $O_m(e^{-c' n_j})$, and (A4) holds on the box. Comparing successive powers of $r_j$ identifies the homogeneous terms as polynomials on the open box.

Apply this to both scalar caps and subtract in common coordinates, taking common scale constants for the two caps. Denote the difference by $d_j$. By hypothesis all its coefficients tend to zero. On $|X|\le a_1 r_j/4$ the degree-$l$ term has modulus at most
$$
                C\sum_{m\ge j}e^{-c_1 n_m}(r_j/(2r_m))^l
$$
by telescoping from infinity with the one-variable Cauchy bound on each complex line. For $l\le\epsilon_1 n_j$ this is $O(e^{-c_1n_j/2})$ with $\epsilon_1$ small, since $\log(r_j/r_m)\le C(m-j)$ while $n_m=2^{m-j}n_j$. The tail of higher degrees in $d_j$ is exponentially small by the uniform analytic bound on its own scale. Thus $|d_j|\le C e^{-c_2 n_j}$ on a fixed shrink. At real own-fluid points in that shrink where a cap comparison falls just outside $D_j$, the strip width is $O(e^{-c n_j})$ by (A3). Both the cap and the physical field vanish on their respective graphs and have bounded first derivatives there, by (A6) on the cap side. This gives the same exponential bound for the difference at such points.

For each small $r$ choose the largest $j$ for which $r$ fits inside the final shrink of $r_j$. Then $r\asymp r_j$, $n_j\asymp r^{-\alpha}/\log(1/r)$. We have proved
$$
    \sup_{E\cap B_r}|V|\le C\exp[-c r^{-\alpha}/\log(1/r)].      \tag{A7}
$$
Only the real scalar solutions underwent the cap and subtraction steps. Their real difference need not be outgoing.

## 4. The one-line argument at the endpoint

Write $x_0=\Re z,\ y_0=\Im z$ for a scalar complex parameter $z$. Take
$$
 z=(D+w^{1/\alpha})^{-1},\qquad \Re w>0,                       \tag{A8}
$$
on the principal branch. Then $|z|<D^{-1}$. The disk of possible real singularities of the complex Helmholtz kernel on the segment from $x_0 e$ to $z e$ is
$$
 \mathcal B_z=\{x_0 e+v:v\cdot e=0,\ |v|\le |y_0|\}.
$$
This follows from simultaneous vanishing of the real and imaginary parts of the complex squared distance. Each of the two tangent planes has inward normal $n$ satisfying $n\cdot e=\sin\delta$. On all of $\mathcal B_z$ both plane heights are at least
$$
 x_0\sin\delta-|y_0|\cos\delta
   =|z|^2(\sin\delta\Re(1/z)-\cos\delta|\Im(1/z)|)
   \ \ge\ D |z|^2\sin\delta,                                   \tag{A9}
$$
since $|\arg(w^{1/\alpha})|<\delta$. The two true walls differ from their tangent planes by $O(|z|^2)$ on $B_{2|z|}$. Hence for $D$ large the entire closed tube of radius $4|z|^2$ about the disk belongs to the local common fluid. This proves clearance at the critical angle, not just in strictly smaller subsectors.

Use the Green formula for $V$ in the tube of radius $2|z|^2$ about $\mathcal B_z$, with the free kernel $\exp(iK\sqrt Q)/(4\pi\sqrt Q)$, $Q=(X-Y)\cdot(X-Y)$ without conjugation. The tube is convex and piecewise smooth, and its area is bounded independently of $z$. At a boundary point $Y=x_0 e+d e+v$, $v\perp e$, and $X=(x_0+i\sigma y_0)e$ with $0\le\sigma\le1$,
$$
 |Q|=\sqrt{d^2+(|v|-\sigma|y_0|)^2}
      \sqrt{d^2+(|v|+\sigma|y_0|)^2}\ge 4|z|^4.
$$
In fact the squared distance misses the nonpositive real axis since such a value would place $Y$ on the closed disk. Use the principal square root. The same tube and branch remain valid for a neighborhood of the segment. Real Green representation near the starting point and analytic continuation along the segment identify the germ at the endpoint. Nearby choices agree because either tube also works along sufficiently nearby segments and the real starting germs agree. Thus every ambient derivative of the resulting germ at $z e$ is a well-defined holomorphic function of $w$. No analyticity of either true wall was used here.

For each fixed multi-index $\beta$, differentiating the kernel and its source normal derivative loses only a fixed power of $|z|^{-1}$. The field on the tube boundary has bound (A7) with $r=2|z|$ and the first derivatives lose at most a further factor $C|z|^{-2}$ by the interior estimate on balls. The latter follows, for instance, by lifting $V$ to the harmonic function $e^{Kq}V$ with one extra real coordinate $q$. Therefore for the holomorphic continuation $F_\beta(w)=(\partial^\beta V)(z e)$,
$$
 |F_\beta(w)|\le C_\beta |z|^{-m_\beta}
      \exp[-c' |z|^{-\alpha}/\log(1/|z|)] .
$$
This is bounded on $\Re w>0$, and for large $|w|$ it is at most $C_\beta \exp[-c''|w|/\log|w|]$. The constants need not be uniform in $\beta$.

Such a bounded holomorphic function is zero. Indeed, otherwise take a real $w_0>1$ where it is nonzero. Map the unit disk to $\Re w>1$ by $w=1+(w_0-1)(1+\zeta)/(1-\zeta)$. For the composed function $f$ let $C_0>\sup|f|$. Circular averages of $\log(C_0/|f|)$ at radii below one are at most $\log(C_0/|f(0)|)$, by the mean inequality for $\log|f|$ (or factor out the finitely many interior zeros at radii avoiding zeros). By Fatou applied to this nonnegative integrand the same finite bound holds in the limit on the unit circle away from $\zeta=1$. But at $\zeta=e^{i\theta}$ near one the integrand is bounded below by $c/(|\theta|\log(1/|\theta|))$, a contradiction.

All derivatives of $V$ thus vanish at the same interior real point of the bisector, so analytic continuation gives $V\equiv0$ in $E$. The complex difference of the totals is outgoing because the prescribed incident terms cancel. Its fixed real projection is zero. Evaluating its FF4 expansion along $Kr=2\pi n$ and $Kr=2\pi n+\pi/2$ and multiplying by $r$ gives both quadratures of the FF4 difference zero. Conversely equal far fields imply equality on $E$ by the outgoing spherical expansion outside a large ball and continuation. Every derivative then agrees at the crossing by the smooth one-sided limits. This proves the claim.

## 5. Threshold check

The logarithm actually enters the divergent circular integral. A stronger loss cannot be justified by the local scalar equation and smallness alone. In a straight sector with complex transverse coordinate $Z=t+ix$ and edge variable $s$, take $w=Z^{-\alpha}$, $|\arg Z|\le\delta$, and
$$
          u=\cos(Ks)\Im\exp[-w(\log w)^{-\epsilon}],
          \qquad 0<\epsilon<1 .
$$
For small $|Z|$ this is a nonzero real Helmholtz solution odd in $x$. Indeed the transverse part is harmonic. For $w=T e^{i\theta}$ in the closed half-plane and $T$ large, the argument in the exponent before the minus sign is $\theta-\epsilon\arctan(\theta/\log T)$. Its cosine is at least $c_\epsilon/\log T$, the worst case being $|\theta|=\pi/2$. The modulus is bounded by $\exp[-c_\epsilon |Z|^{-\alpha}/(\log(1/|Z|))^{1+\epsilon}]$, and differentiation loses only polynomial factors. Thus the scalar solution is flat at the edge. It illustrates a limitation of the local sector proof. It is not a physical reflected scattering field and gives no counterexample with a weaker wall hypothesis.

**cost7-rate through (R8)**

# 只到有限阶的临界正则性代价

本稿允许真实壁的**全部 Taylor 系数自由变化**。不要求平面、抛物面或任何预选形式图，不假设有统一的全部阶导数界。核心是单点近似只到第 \(N\) 阶时的临界估计。它限制任何产生真实解的近似方案。至于匹配本身，结论有明确的非匹配数据前件，不能用于断言排除所有材料。

## 1. 局部输入与结论

在正交几何中令 \(a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2,\ Y=(u,s)\)，取 \(P=0\)。真实单体 \(A\) 的自身流体局部为 \(a>H(Y)\)，其中 \(H(0)=0,\ \nabla H(0)=0\)，\(\|H\|_{C^2}\le B\)，在一个固定图盒内无其他墙。固定 \(K>0\) 和相位 \(|\eta|=1\)。取真实投影 \(V=\Re(\eta U_A)\)，在同一盒的流体侧有统一 \(C^3\) 界 \(B\)，整体光滑到界。可等价地在这里给固定的 \(C^3\) 实延拓界。若用反射于图边的有限外推给延拓而要求统一控制其到三阶导数，亦可把壁界加到 \(C^3\)。下文只需一个实延拓，使 Laplace 残差在真壁附近至多常数乘至壁距离。没有图的更高阶统一界进入常数。

设以下两项只要求到整数 \(N\ge2\)：
\[
 \begin{split}
 \partial_t^i\partial_s^j \partial_x V(P)&=0
                                  &&(i+j\le N),\\
 |H(Y)-T_{n-1}H(Y)|
   &\le C_N^{n+1}[n!(\log(e+n))^n]^{1/2}|Y|^n
                                  &&(1\le n\le N).
 \end{split}                                                          \tag{R1}
\]
第二式在一个固定实盘成立，\(T_{n-1}\) 在 \(P\) 取，设 \(C_N\ge2\)。\(C_N\) 可以随 \(N\)、随材料变化。选固定足够大的 \(D_0\)，在 \(\Re w>0\) 写
\[
  \tau(w)=(D_0+\sqrt w)^{-1},\qquad
   F_j(w)=\partial_s^j\partial_x V(P+\tau(w)e_t).
\]
使用实导数的全纯延拓。任给固定 \(J_0\) 及 \(0<d_0<d_1<\infty\)，有统一常数 \(C,c>0\)，使
\[
 \max_{\substack{0\le j\le J_0\\ d_0\le w\le d_1}}
       |F_j(w)|\le
 C\exp\left[-\frac{c}{C_N^2}
                   \log\log(e^e+N)\right].                            \tag{R2}
\]
若左侧在整个族上至少 \(\delta>0\)，那么
\[
                C_N\ \ge\
        c'\sqrt{\frac{\log\log(e^e+N)}{\log(C/\delta)}} .               \tag{R3}
\]
这是无量纲图常数的一种归一化，\(C\) 可增大保证分母正。

此处只需导出 (R8)，其它分别讨论的应用不作为本章前件。


## 2. 帽的选择，特别是截断阶后的无限缩放

以下使用上文 edge-critical §§2–3 的解析帽和相邻差估计，写明本稿的新尺度和有限阶接口。实延拓可在 \(a<H\) 取
\[
       \widetilde V(a,Y)=\sum_{i=1}^3 b_i
               V(H(Y)+i(H(Y)-a),Y),\qquad
              \sum_{i=1}^3 b_i(-i)^j=1,\quad 0\le j\le2 .
\]
这里 \(i\) 是整数索引。按法向图变量 \(a-H\) 取二阶匹配，故延拓 \(C^2\)。其 Laplace 残差沿 \(a\) 的一阶导数分侧有界，因为只涉及 \(H\) 到二阶、\(V\) 到三阶，故残差有第 1 节所需的距离界。

取固定充分大的 \(B_0\)，置 \(n_0=\lceil B_0 C_N^8\rceil\)。若 \(N<2n_0\)，则 \(\log\log(e^e+N)/C_N^2\) 本来有统一上界，(R2) 由局部有界性给出。以下 \(n_l=2^l n_0,\ 0\le l\le L\)，其中 \(L\) 为使 \(n_L\le N\) 的最大整数。取
\[
 \begin{array}{ll}
   r_l=\delta_0/[C_N\sqrt{n_l\log(e+n_l)}],&
            H_l=T_{n_l-1} H,\quad A_l=n_l\qquad(0\le l\le L),\\
   r_{L+b}=2^{-b}r_L,&
           H_{L+b}=H_L,\quad A_{L+b}=(1+b)n_L\qquad(b\ge1).
 \end{array}                                                         \tag{R4}
\]
\(\delta_0>0\) 固定足够小。相邻半径比有统一正下界。所有 \(l\) 均有
\[
   \sup_{|Y|\le r_l,\ {\rm real}}|H-H_l|\le C e^{-cA_l},\qquad
   |H_l(Y)|\le C |Y|^2
             \quad(|Y|\le 4r_l,\ Y\in\mathbb C^2) .                     \tag{R5}
\]
第一项是 (R1) 与 \(n!\le n^n\)，在末阶之后还得 \(2^{-bn_L}\)。第二项将二次齐次式用实际 \(C^2\) 界控制。从 (R1) 沿实射线取极限，并由极化把 \(k\) 次齐次式扩到复单位球，得其模至多
\(C_*^k C_N^{k+1}(k\log(e+k))^{k/2}\)。
所以 \(3\le k<n_l\) 的和除以 \(|Y|^2\) 后至多
\[
   C C_N^3\sum_{k=3}^{n_l-1} k\log(e+k)
       \left(C_*\!'\delta_0
                \sqrt{\frac{k\log(e+k)}{n_l\log(e+n_l)}}\right)^{k-2}
                      \le C C_N^3 n_l^{-1/2}.
\]
提取一份 \(n_l^{-1/2}\) 后的多项式损失由几何级数吸收，最后用 \(n_l\ge B_0 C_N^8\)。\(l>L\) 的盘更小。由此常数确实与 \(C_N,N\) 无关。


在 \(D_l=B_{r_l}\cap\{a>H_l(Y)\}\) 解 Helmholtz，边值为
\(\widetilde V(a,Y)-\widetilde V(H_l(Y),Y)\)，记为 \(V_l\)。帽底为零迹。由 (R5)、小域强制性与二次障碍函数，
\[
                   \|V_l-\widetilde V\|_{L^\infty(D_l)}
                              \le C e^{-c A_l}.
\]
由 edge-critical 的 (A4)–(A6) 估计有固定 \(\rho>0\)，在以原点为心、半径 \(\rho r_l\) 的三维复球中
\[
                   |V_l|\le C,\qquad
                   |V_{l+1}-V_l|\le C e^{-c A_l}.                    \tag{R6}
\]
其中实箱外推只须相邻半径可比，以及相邻两次实误差在正侧实小箱中均为 \(O(e^{-cA_l})\)。这两项在截断阶后仍成立。复域解析估计用 (R5) 的统一解析图界，不用真实图在邻点解析。

## 3. 用有限阶信息压低每一层

对 \(k\) 次 Taylor 齐次系数，由 (R6) 在单位方向上的相邻差至多 \(C e^{-c A_l}(C'/r_l)^k\)。因 \(l=L+b\) 后 \(A_l=(1+b)n_L\) 而 \(r_l=2^{-b}r_L\)，对 \(k\le c_1 n_L\) 可取 \(c_1\) 小使这些差可和。并且极限为真实射流。事实上对每个给定的 \(N\)，先再减小 \(c_1\) 给下一阶导数留余量，在 \(\rho r_l/2\) 的复球上直至 \(k+1\) 阶导数由初值和各相邻差求和有有限上界，此时允许依赖 \(N\)。在实正侧固定开箱把 \(X=r_l X_*\) 代入 \(V_l\) 与 \(V\) 的 Taylor 式。实差 \(O(e^{-c A_l})=o(r_l^k)\)；各阶系数差与其极限之差乘 \(r_l^j,\ 0\le j\le k\) 也为 \(o(r_l^k)\)，由末层的几何级数直接可见。依次比较齐次式，在开箱上的相等即多项式相等。

对 \(j\le J_0\)，令
\(G_l(\tau)=\partial_s^j\partial_x V_l(P+\tau e_t)\)。
其 \(k\) 次系数的极限在 \(0\le k\le c_2 n_L\) 均为零，由 (R1) 及上段，取 \(c_2<c_1\) 并把 \(n_0\) 下限选得足够大。在 \(|\tau|<\rho r_l/2\) 用 Cauchy 把 (R6) 第二式换成 \(G_{l+1}-G_l\) 时，仅损失固定次幂 \(r_l^{-1-J_0}\)，减小 \(c\) 后仍为统一的 \(Ce^{-cA_l}\)。由固定起始尺度估计或只对该阶的原式用 Cauchy，另有 \(|G_l|\le C r_l^{-1-J_0}\)。


对每个 \(l\le L\)、\(|\tau|\le \rho r_l/8\)，把 \(G_l\) 的低于 \(\epsilon n_l\) 次项分别用相邻差望远镜到无穷。第 \(k\) 次项的模至多
\[
                C\sum_{b\ge0} e^{-c A_{l+b}}
                          (r_l/(2r_{l+b}))^k .
\]
这里 \(\log(r_l/r_{l+b})\le C b\)，并且
\(A_{l+b}\ge n_l(1+b)\)，即使跨过末层也成立。故取固定 \(\epsilon\le c_2\) 足够小，和至多 \(C e^{-c' n_l}\)。高于此界的项直接用 \(G_l\) 的上界及几何级数。于是
\[
                 |G_l(\tau)|\le C e^{-c' n_l}
                            \quad(|\tau|\le \rho r_l/8,\ l\le L).     \tag{R7}
\]
在这一估计中，识别真实射流时允许出现的依赖 \(N\) 的导数常数不进入最终界。

## 4. 压到临界半平面边线并积分

对 \(\Re w\ge0,\ w\ne0\)，写 \(\tau(w)=a_1+i b_1\)，则
\(a_1-|b_1|\ge D_0|\tau|^2\)。
在中心 \(P+a_1 e_t\)、垂直 \(e_t\) 的实盘上，半径 \(|b_1|\) 加 \(c|\tau|^2\) 的领仍在真实流体内。只需用流体法向投影至少
\((a_1-|b_1|)/\sqrt2\)，压过固定二次图界。取 \(D_0\) 足够大，(R5) 也保证当 \(|\tau|\le c' r_l\) 时同样的盘带领位于 \(D_l\)。

据下面直接写出的波盘论证，实解的每个固定导数可全纯评价至 \(P+\tau e_t\)，并在 \(\Re w=0,\ w\ne0\) 处局部全纯。基于上述领宽的内部导数估计只损失固定次幂 \(|\tau|^{-C_{J_0}}\)。具体地对导数取沿 \(e_t\) 的纯虚位移，相应 \(x,s\) 截面传播为 \(\partial_{b_1}^2 T=(\Delta_{x,s}+K^2)T\)，初速度为 \(i\) 乘真 \(t\) 导数。乘额外变量的 \(e^{K v}\) 用三维波球面平均，只需实盘上初值及一阶导数和初速度。用实盘内部解析性给局部复参数，或检验 \(T_{b_1}-iT_{a_1}\) 的两个数据为零，即得全纯性。故 \(F_j\) 有固定幂次增长，除以固定 \(C_3(1+w)^{p_*}\) 后得模至多一的全纯 \(B_j\)。对两个解之差应用同一估计，在 \(|\tau|\asymp r_l,\ |\tau|\le c'r_l\) 时，实域误差给的指数小量仍保留。结合 (R7)，有
\[
  -\log |B_j(i v)|\ge c n_l,\qquad
        A_* C_N^2 n_l\log(e+n_l)\le v
                      \le 2 A_* C_N^2 n_l\log(e+n_l).                  \tag{R8}
\]
这里 \(A_*\) 是充分大的固定常数，使上述所有 \(\tau\) 都在 (R7) 的盘中和所需可比尺度。各区间互不重叠。

**sp11-budget, necessary criterion**

Keep the true three-dimensional Dirichlet field \(U_A\) for the coefficient-one plane wave, the reflection \(M\) in \(x=0\) leaving the incidence invariant, and the marked exposed transverse point \(P\) with local coordinates
\[
    t=z-b,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2,
       \qquad s=y,\qquad Y=(u,s).
\]
Use model units \(k=1\) and \(p=e^{iz}\). All statements rescale to each prescribed positive frequency and incidence direction by rotation and dilation, as in the first chapter. The wall is \(a=H(Y)\) with \(H(0)=0,\ H'(0)=0\) and fluid above. On a fixed sufficiently small graph disk of radius \(d>0\), use the **least** constant through order \(N\), in the normalization of (R1) of **cost7-rate**,
\[
 C_N(A)=\max\left\{2,\
     \max_{1\le n\le N}
       \left[\sup_{0<|Y|<d}
       \frac{|H(Y)-T_{n-1}H(Y)|}
            {|Y|^n [n!\log^n(e+n)]^{1/2}}\right]^{1/(n+1)}
                  \right\}.                                      \tag{BG1}
\]
It is finite for every smooth wall, and nondecreasing. The real rows refer to the fluid-side jets
\[
        \partial_t^i\partial_s^j\partial_x
                  \Re(\eta U_A)(P)=0\quad (i,j\ge0),\qquad |\eta|=1 .
                                                                    \tag{BG2}
\]
The construction uses \(\eta=1\). Keep the complete boundary, material and own-exterior conditions of the physical problem.

**Necessary condition for every unequal pair.** If (BG2) holds and the complete complex far fields of \(A,MA\) differ, then
\[
                   \sum_{j\ge1}\frac1{j C_{2^j}(A)^2}<\infty.     \tag{BG3}
\]
Exposure here means that the small positive axial cone is in the unbounded common exterior. Consequently, under divergence in (BG3), (BG2) is equivalent to equality of the far fields. There is no assumption of a strict outer-arc reading in this implication.



## 2. One top interval per dyadic order

First consider a fixed material satisfying (BG2) and having unequal far fields. Some finite transverse derivative \(j_0\) has a nonzero reading at some point of the small axial subsegment
\[
      P+(D_0+\sqrt w)^{-1}e_t,\qquad 1<w<2 ,
\]
for \(D_0\) fixed as in §4 of **cost7-rate**. Indeed, if every such derivative vanished throughout, all mixed tangential derivatives of the real mirror-normal derivative would vanish at an interior point. By real analyticity this derivative would be zero on a mirror open piece. The real part of
\(\eta(U_A-U_A\circ M)\) would have zero Cauchy data there and thus vanish in the unbounded common exterior by the equation and continuation. This difference is outgoing, with the incident waves cancelling exactly. A purely imaginary outgoing field in the exterior has zero far field, by taking radii with phase \(1\) and \(i\) in each direction in its far-field expansion. This contradicts the assumption. Conversely, equality of the far fields gives equality of the fields on the unbounded common exterior by Rellich and continuation, hence (BG2) by interior symmetry and smooth one-sided limits in the exposed cone.

The holomorphic function \(B_{j_0}\) of §4 of **cost7-rate** is the fixed reading normalized by a fixed \(C_3(1+w)^{p_*}\), with modulus at most one in the right half-plane. Its normalization is independent of the Taylor budget and order. Fix \(w_*\in[1,2]\) where \(B_{j_0}\ne0\). For each \(N=2^j\) use (R1) at this \(N\) with \(C_N=C_N(A)\). If \(N\ge2\lceil B_0 C_N^8\rceil\), keep just the last of the intervals from (R8). With \(n_*\in(N/2,N]\) the last cap order, it gives
\[
   -\log |B_{j_0}(iv)|\ge c n_* ,
       \quad V_N\le v\le 2V_N,\qquad
       V_N=A_* C_N^2 n_*\log(e+n_*).                            \tag{BG8}
\]
All constants are the same for every such \(N\). The two parities of \(j\) give two separate collections of disjoint intervals. Indeed on increasing \(N\) by a factor at least four, the new last cap order exceeds twice the previous one, and \(C_N\) cannot decrease. The Jensen bound in §4 of that proof, applied to each collection, yields
\[
   \sum_{\text{these }j}\frac{1}{j C_{2^j}(A)^2}
                 \le C\big(-\log |B_{j_0}(w_*)|\big).
\]
Here the Poisson weight \(w_* /(w_*^2+v^2)\) integrates over the interval in (BG8) to at least \(c/V_N\). At the omitted \(N\), one has \(C_N^{-2}\le C N^{-1/4}\), a summable error on dyadic indices. This proves (BG3). The argument never asserts disjointness across two consecutive top intervals whose last cap orders may be closer than a factor two.

On the uniform family in the statement one may use \(j_0=0\) and choose \(w_*\) separately for each member with a uniform positive lower bound for \(|B_0(w_*)|\), where the subscript here refers to the reading. Otherwise take a sequence tending uniformly to zero on this axial subsegment. Interior estimates and subsequences on the common interior neighborhoods of compact axial subsegments give a real analytic limit of the real reading all the way to the arc. It is zero by one-variable continuation, contradicting the fixed arc margin. This uses the whole positive axial segment in the common visible chart, with the near end supplied by the uniform crossing graph bounds. Thus the sum in (BG3) is uniformly bounded there.

For any such member, if \(T=\sup_{2\le n\le N}C_n(A)/B_n<\infty\), monotonicity gives \(C_n(A)\le T\beta_n\). Therefore \(I_N\le C T^2\) on a uniform family. For a single material the same reasoning with its own constant proves condition 2 implies condition 1. To see (BG7), write \(c_j=C_{2^j}(A)\). In the convergent series (BG3), the sum over \(\lfloor\sqrt J\rfloor\le j\le J\) is at least \(c(\log J)/c_J^2\) and tends to zero. Taking \(2^J\le N<2^{J+1}\) proves (BG7).


**sp12-center-v2**

# Exact allocation of the central half-plane atom

Keep the local right-angle geometry and the Taylor costs of **sp11-budget**. Throughout this chapter the physical full real jet (BG2) is zero, and the complete complex far fields differ. The incidence is invariant under \(M\), with coefficient one, and the unbounded common exterior contains the small positive axial cone. We derive the boundary and zero contributions that accompany the atomic inequality proved below in (AC10). The center-value estimate is strict at each fixed finite center. The atom alone can be saturated on an actual material, as proved in **sp12-critical-v2**.

## 1. A bounded normalization with rapid decay up to the two boundary rays

Let \(V=\Re(\eta U_A)\) with the fixed projection, \(e(\theta)=\cos\theta\,e_t+\sin\theta\,e_s\), and write
\[
          f(\theta,\tau)=\partial_x V(P+\tau e(\theta)),\qquad
          \psi(\theta)=\arcsin(\cos\theta/\sqrt2),\qquad
          \alpha(\theta)=\pi/(2\psi(\theta)).
\]
Complex evaluation always means analytic continuation of this real projection. Take \(D_1\) sufficiently large for the local crossing chart. Some finite transverse derivative
\(\partial_s^p\partial_x V(P+\tau e_t)\) is nonzero as a function of small positive \(\tau\), by the Cauchy and outgoing argument of **sp11-budget** §2. Fix the least such \(p\). Near that segment the Taylor expansion in the \(s\) coordinate shows that the angular coefficients below order \(p\) are identically zero, and
\[
      h(z)=\left.\frac{1}{p!}\partial_\theta^p f(\theta,\tau)
                         \right|_{\theta=0,\ \tau=(D_1+\sqrt z)^{-1}}
           =\frac{\tau^p}{p!}\partial_s^p\partial_x V(P+\tau e_t).
                                                                    \tag{AC1}
\]
These equalities hold by continuation as well. In the presence of the strict real outer arc and visibility of the whole positive axial segment, \(p=0\) by real analyticity. We may choose \(D_1\) arbitrarily large so that \(h(0)\ne0\), since the underlying real analytic function on the positive segment is nonzero. Use such a choice. Write \(\lambda_m=\pi/[12(m+1)]\), \(\alpha_m=\alpha(\lambda_m)\) and
\[
    h_m(z)=\lambda_m^{-p} f\left(\lambda_m,
                                    (D_1+z^{1/\alpha_m})^{-1}\right)
                      \qquad (\Re z\ge0).
                                                                    \tag{AC2}
\]
All powers use the principal branch. Then, after dropping finitely many initial \(m\),
\[
 \begin{gathered}
     h_m\longrightarrow h
         \quad\text{locally uniformly on the closed right half-plane},\\
     |h_m(z)|+|h(z)|\le C_q(1+|z|)^{-q}
                      \qquad (\Re z\ge0,\quad q=0,1,2,\ldots).
                                                                    \tag{AC3}
 \end{gathered}
\]
The convergence is holomorphic on a neighborhood of each compact subset of the closed half-plane away from zero, in the sense that a common neighborhood can be used for all sufficiently large \(m\).

Here are details. For \(\tau=\tau_1+i\tau_2=(D_1+z^{1/\alpha_m})^{-1}\) one has
\[
      \tan\psi(\lambda_m)(\tau_1-D_1|\tau|^2)\ge|\tau_2| .
\]
For \(0\le\theta\le\lambda_m\), the real disk centered at \(P+\tau_1 e(\theta)\) with radius \(|\tau_2|\) perpendicular to \(e(\theta)\) has normal coordinate \(a\) at least
\[
        \sin\psi(\theta)\,\tau_1-\cos\psi(\theta)|\tau_2|
                                     \ge c D_1|\tau|^2 .
\]
The points have distance \(O(|\tau|)\) from \(P\). A sufficiently large \(D_1\) thus places the disk with a collar of size \(c'|\tau|^2\) in the actual fluid. This geometry also holds at the central direction with exponent two. The real wave-disk formula of **cost7-rate** §4 gives holomorphy in \(\tau\) locally at each such point. To justify the bounds and the angular division in (AC2), we describe its action on the data.

Write \(F=\partial_x V\), \(e^\perp(\theta)=-\sin\theta\,e_t+\cos\theta\,e_s\), and \(Y_0=P+\tau_1 e(\theta)\). For a fixed wave number \(k\) the evaluation is
\[
  \partial_{\tau_2}\!\left[\tau_2
    \operatorname{avg}_{\omega\in S^2} e^{k\tau_2\omega_3}
           F(Y_0+\tau_2(\omega_1 e_x+\omega_2 e^\perp(\theta)))\right]
  + i\tau_2\operatorname{avg}_{\omega\in S^2} e^{k\tau_2\omega_3}
        \partial_{e(\theta)}F(Y_0+\tau_2(\omega_1 e_x+\omega_2 e^\perp(\theta))).
                                                                    \tag{AC4}
\]
In the first term \(\tau_1\) is fixed. This is the three-dimensional wave formula with an extra spatial coordinate having exponential factor \(e^{kv}\), for the two transverse coordinates and the extra coordinate. The two initial data are \(F\) and \(i\partial_{e(\theta)}F\). The Helmholtz equation gives the Cauchy–Riemann identity by wave uniqueness, or equivalently by real analyticity on the disk and continuation from \(\tau_2=0\). Interior analyticity gives holomorphic dependence locally also on the angular parameter. Finite compact families of disks with positive clearance permit a common neighborhood by the same formula and interior analytic estimates. For a compact set of \(z\)'s away from zero and infinity the formula therefore continues locally through the finite boundary, uniformly for small real \(\theta\) and exponents near two.

Every Taylor polynomial of \(F\) at \(P\) is odd in \(x\). Indeed (BG2) kills its \(x^0\) coefficients, and successive even derivatives in \(x\) follow by applying \(-(\partial_t^2+\partial_s^2+k^2)\) to the preceding ones. Replacing \(F\) by such a polynomial gives zero in (AC4) by symmetry of \(\omega_1\), including in the derivative term since \(e(\theta)\) has zero \(x\)-component. The identity holds throughout the angle range, so it also holds after any fixed number of angular derivatives with \(\tau\) fixed. For a prescribed power \(|\tau|^b\), subtract a Taylor polynomial of sufficiently high fixed order. The remaining real values and their finitely many differentiated data in (AC4) are \(O_b(|\tau|^b)\), using smoothness to the boundary and a smooth extension for Taylor remainder estimates. Angular derivatives of the moving points and unit vectors are bounded, and (AC4) has no inverse powers of the collar width. This proves the same rapid decay for each fixed angular derivative, uniformly for \(0\le\theta\le\lambda_m\).

Apply Taylor's formula in \(\theta\) at each fixed \(\tau\) of (AC2). Lower angular data vanish by continuation of their axial identities. The estimates through order \(p\) supply the uniform bound after division by \(\lambda_m^p\), with \(\alpha_m\le\alpha_0<3\). The next derivative gives local convergence to (AC1) as \(\tau\to(D_1+\sqrt z)^{-1}\) at each fixed \(z\), uniformly on compacta. Near \(z=0\) use interior analyticity at the real point \(\tau=1/D_1\) and the uniform continuity of the principal powers on the closed half-disk. This proves (AC3). In particular the \(h_m\) are nonzero functions for all sufficiently large \(m\) and uniformly bounded away from zero near \(z=0\).

## 2. A center identity and the exact amount available to the escaping zeros

For \(g=h\) or \(h_m\), choose \(M\ge\|g\|_\infty>0\) on the right half-plane. Write \(\mathcal Z_g\) for its interior zeros with multiplicities,
\[
  L_g(v)=-\log|g(iv)/M|,\qquad
  G(q,\zeta)=\log\left|\frac{q+\bar\zeta}{q-\zeta}\right|
                    \qquad(q>0).
\]
Let \(b(g)\) be its singular inner coefficient at infinity in the right half-plane, defined precisely below. Thus \(b(h)=b_p\) refers to the central angular coefficient of order \(p\), and \(b(h_m)\) refers to the **individual oblique function** (AC2). This distinction matters. For every \(q>0\) with \(g(q)\ne0\) we have the exact formula
\[
  -\log|g(q)/M|
     = q b(g)
       +\sum_{\zeta\in\mathcal Z_g}G(q,\zeta)
       +\frac1\pi\int_{\mathbb R}\frac{q L_g(v)}{q^2+v^2}\,dv .
                                                                    \tag{AC5}
\]
Here is a proof and the precise normalization. Map the half-plane to the disk by \(\xi=(z-q)/(z+q)\). In these coordinates the zeros \(\xi_j\) are nonzero and Jensen's formula at radius \(r<1\) gives
\(\sum_{|\xi_j|<r}\log(r/|\xi_j|)\le-\log|g(q)/M|\).
Equivalently, factor out the zeros inside that circle and apply the mean value identity for the remaining harmonic logarithm. Let \(r\uparrow1\), obtaining \(\sum_j(1-|\xi_j|)<\infty\), or \(\sum_{\zeta\in\mathcal Z_g}\Re\zeta/(1+|\zeta|^2)<\infty\) by the disk map. Divide \(g/M\) by any finite product of the factors \((\xi-\xi_j)/(1-\overline{\xi_j}\xi)\). The quotient is bounded by one by applying the maximum principle at circles tending to the boundary where the product modulus tends uniformly to one. Thus the finite sums of the Green terms are dominated by \(-\log|g/M|\). Their limit is locally normally convergent away from the zeros by Blaschke summability and the Green formula, since for large \(|\zeta|\) on compact sets the summand is \(O(\Re\zeta/|\zeta|^2)\), and the zeros here are locally finite up to the finite boundary. The latter follows from continuation and nonvanishing near zero. The singularity at each interior zero cancels after subtraction. The remainder is nonnegative harmonic on the whole disk.

For that remainder take the boundary densities equal to its values on circles of radii tending to one, against normalized angular measure. The total mass is the value at the center. A weakly convergent subsequence of these finite measures yields its Poisson representation by the ordinary circle formula and uniform kernel convergence at each interior point. The atom at \(\xi=1\) contributes \(b(g)\Re z\), with \(b(g)\) equal to that mass divided by \(q\), since \((1-|\xi|^2)/|1-\xi|^2=\Re z/q\). At other boundary points the disk Poisson kernel times normalized angular measure in the parameter \(iv\) equals \(\Re z\,dv/(\pi|z-iv|^2)\), directly by the disk map.

On each compact boundary interval where \(g\) has no zeros, the remainder is bounded near the interval by \(-\log|g/M|\). It has boundary values \(L_g\) there, since the Green sum tends to zero locally uniformly. Indeed the zeros avoid a neighborhood of such an interval, and the terms for large \(|\zeta|\) are bounded there by \(C\Re z\, \Re\zeta/|\zeta|^2\) for the interior argument \(z\) approaching the interval. Use Blaschke summability and the finitely many remaining terms. At zero the same proof applies by continuity and nonvanishing. Thus the representing measure on these intervals has precisely the indicated density, by taking the weak limit of the positive harmonic boundary values on smaller concentric disks in the disk model. The remaining finite boundary points are isolated zeros, at most countably many, admitting a local logarithmic bound on the radial growth of the positive harmonic remainder by (AC3) and local factorization. No such point can carry an atom, which would give inverse-distance growth. This proves (AC5), including integrability of \(L_g/(1+v^2)\). There is no unaccounted finite-boundary singular measure.

The coefficient is intrinsic. For \(S\to\infty\),
\[
   \int_1^2\left|-\frac{\log|g(Su)|}{S}-b(g)u\right|\,du
                                            \longrightarrow0 .   \tag{AC5a}
\]
Indeed the uniform bound
\[
       S^{-1}\int_1^2 G(Su,\zeta)\,du
                  \le C\frac{\Re\zeta}{S^2+|\zeta|^2}
\]
follows by scaling to \(\zeta/S=\sigma\). The kernel is \(\frac12\log(1+4u\Re\sigma/|u-\sigma|^2)\). Outside a fixed neighborhood of \([1,2]\) bound the logarithm by its increment. Near the interval use uniform integrability of translated real logarithmic singularities, since \(\Re\sigma/(1+|\sigma|^2)\) is bounded below there. The scaled boundary integral in (AC5) costs at most \(C\int L_g(v)/(S^2+v^2)\,dv\). Both bounds tend to zero after summation or integration by dominated convergence, proving (AC5a). This characterization is invariant under nonzero constant factors and multiplication or division by a fixed power of \(1+z\) when using a bounded normalization. Changing \(D_1\) in an angular coefficient also preserves its atom. At positive large \(Su\) the two arguments correspond by \(Su\mapsto(\sqrt{Su}+\Delta)^2\), with \(\Delta\) the fixed difference of shifts. After dividing by \(S\) this real change tends in \(C^1([1,2])\) to the identity. Apply (AC5a) also on \([1/2,1]\) and \([2,4]\) by fixed rescalings. The same statement for (AC2) at a fixed \(m\) uses \(Su\mapsto((Su)^{1/\alpha_m}+\Delta)^{\alpha_m}\). All assertions remain valid for a zero of finite order at \(z=0\) in the local power variable \(z^{1/\alpha_m}\) or \(\sqrt z\), in which case its growth in the logarithmic representation excludes a boundary atom there.

Fix \(q>0\) with \(h(q)\ne0\), so \(h_m(q)\ne0\) eventually. Use a common \(M\) for (AC5) given by (AC3). Then
\[
 \lim_{R\to\infty}\limsup_{m\to\infty}
 \left|\,b(h)-b(h_m)
       -2\!\!\sum_{\zeta\in\mathcal Z_{h_m},\ |\zeta|>R}
                                     \Re(1/\zeta)
       -\frac1\pi\int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv\,\right|=0.
                                                                    \tag{AC6}
\]
One may first take \(R\) avoiding the moduli of zeros of \(h\) on the closed half-plane. On each such compact half-disk the sum of the Green terms for \(h_m\) converges to the central sum there. In fact (AC3) and local factorization or Rouché's theorem give convergence of zeros about each interior zero, and zeros converging to boundary zeros contribute vanishing Green terms with bounded multiplicity. There are no additional zeros on the remaining compact set. Also \(L_{h_m}\to L_h\) in \(L^1([-R,R])\). Near a boundary zero factor off all the finitely many approaching complex zeros, including those just outside the half-plane, using the common continuation in (AC3). The remaining analytic factors converge and stay bounded away from zero on a smaller disk. For an approaching zero \(\zeta_m\), the positive logarithmic singularity in \(-\log|iv-\zeta_m|\) is bounded above by \(\log^+(1/|v-\Im\zeta_m|)\), whose integral on any interval of length \(\epsilon\) is \(O(\epsilon(1+|\log\epsilon|))\) uniformly. This proves the asserted convergence, including the integrals with the Poisson kernel.

For \(|\zeta|>R>2q\),
\[
       q^{-1}G(q,\zeta)
             =2\Re(1/\zeta)\big(1+O(q^2/R^2)\big).
\]
This follows from the real inverse hyperbolic tangent at \(2q\Re\zeta/(|\zeta|^2+q^2)\). Likewise \(1/(q^2+v^2)=v^{-2}(1+O(q^2/R^2))\) for \(|v|>R\). The left side of (AC5) stays bounded for \(g=h_m\). Thus after division by \(q\) both approximations introduce \(O_q(R^{-2})\) absolute error in the sum. Pass first in \(m\) on the compact parts of (AC5) and then in \(R\), using (AC5) for \(h\). This proves (AC6). Monotonicity of the tail sums in \(R\) fills the excluded radii by squeezing.

Let a collection of real zeros with multiplicity be chosen in the scheduled intervals \(\tau=(D+(2j+v)^{1/3})^{-1},\ 0\le v\le1\) of the true real reading \(f(\lambda_m,\tau)\), and let
\[
             W_m^\#=\sum_j k_{mj} j^{-\alpha_m/3}
\]
with one count per chosen zero, repetitions allowed only up to multiplicity. In particular two distinct vanishing endpoints count twice. For those zeros the transformed argument is
\[
     \zeta=(D-D_1+(2j+v)^{1/3})^{\alpha_m},\quad 0\le v\le1,
       \qquad j=2^m(2l-1),\quad l\ge1 .
\]
They all go to infinity uniformly as \(m\to\infty\), and
\[
     2/\zeta
       =2^{1-\alpha_m/3}\big(1+O(2^{-m/3})\big)j^{-\alpha_m/3}.
\]
By (AC5) their total reciprocal sum is uniformly bounded, so \(W_m^\#\) is bounded as well for all large \(m\). Denote the remaining multiset of interior zeros by \(\mathcal Z_m^{\rm rem}\). We obtain
\[
 \begin{split}
  b(h)={}& 2^{1/3} W_m^\# + b(h_m)
            +2\!\!\sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>R}
                                                \Re(1/\zeta)\\
         &\hspace{14mm}+\frac1\pi\int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv
                         +o_{R,m}(1),                            \tag{AC7}
 \end{split}
\]
where the absolute error tends to zero in the order of limits in (AC6). In particular
\[
       \limsup_{m\to\infty}\big(2^{1/3}W_m^\#+ b(h_m)\big)\le b(h).
                                                                    \tag{AC8}
\]
This refines the estimate by the first nonzero coefficient. For the bound by the infimum over **all** angular coefficients see (AC10) below. In (AC7) every remaining term after the selected mass is nonnegative up to the specified vanishing error. It follows that if \(2^{1/3}W_m^\#\to b(h)\), then
\[
 \begin{split}
      b(h_m)&\to0,\\
      \lim_{R\to\infty}\limsup_m
          \sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>R}
                                           \Re(1/\zeta)&=0,\\
      \lim_{R\to\infty}\limsup_m
              \int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv&=0 .
 \end{split}                                                       \tag{AC9}
\]
Conversely these three conditions imply that saturation. A subsequential saturation has the same consequences along the subsequence. The last condition and the compact \(L^1\) convergence prove convergence in \(L^1(dv/(1+v^2))\) of the logarithmic boundary costs. The second condition controls all extra interior zeros, real or complex, with the indicated Green weight. In particular no other disjoint escaping real list can have positive limiting reciprocal mass on a saturated subsequence.

## 3. The exact amount available beyond the logarithmic scale

The infimum over all angular coefficients has a corresponding exact accounting. Use
\[
  h^{[k]}(w)=
     \left.\frac1{k!}\partial_\theta^k
             f(\theta,(D_1+\sqrt w)^{-1})\right|_{\theta=0},
 \quad b_k=b(h^{[k]}),\quad b_*=\inf_k b_k,\quad S_m=\log(m+1),
\]
where an identically zero function has coefficient \(+\infty\). Thus \(h^{[p]}=h\), and \(0\le b_*\le b_p<\infty\). The superscript here is an angular Taylor index. We will show
\[
 \begin{split}
 b_*={}& 2^{1/3}W_m^\# + b(h_m)
       +2\!\!\sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>L S_m}
                                    \Re(1/\zeta)\\
       &+\frac1\pi\int_{|v|>L S_m}\frac{L_{h_m}(v)}{v^2}\,dv
                              +o_{L,m}(1),                         \tag{AC10}
 \end{split}
\]
where \(\lim_{L\to\infty}\limsup_{m\to\infty}|o_{L,m}(1)|=0\). This strengthens (AC8). It allows all the individual oblique atoms, and the additional escaping complex zeros and boundary costs, to be charged against the same infimum.

### 3.1. Logarithmic limit in the half-plane

For \(z\) in the open right half-plane put
\[
       \Theta_m(z)=-S_m^{-1}\log |h_m(S_m z)/M|,
 \qquad
       \Theta(z)=\min_{k\ge p}\{k-p+b_k\Re z\}.
\]
Ignore identically zero coefficients in taking the minimum. We claim
\[
                   \Theta_m\longrightarrow\Theta
                         \quad\text{in }L^1_{\rm loc}.             \tag{AC11}
\]

First, on each compact subregion \(K\) of the open right half-plane the \(\Theta_m\) have uniformly bounded \(L^2\) norms. For complex \(z\) use (AC5) with \(G(z,\zeta)=\log|(z+\bar\zeta)/(z-\zeta)|\), atomic part \(b(g)\Re z\) and kernel \(\Re z/|z-iv|^2\). This is the same harmonic representation. For any \(S\ge1\),
\[
 \begin{split}
  \|S^{-1}G(Sz,\zeta)\|_{L^2(K)}
      &\le C_K\frac{\Re\zeta}{S^2+|\zeta|^2},\\
  \left\|S^{-1}\frac{\Re(Sz)}{|Sz-iv|^2}\right\|_{L^2(K)}
      &\le \frac{C_K}{S^2+v^2}.
 \end{split}                                                       \tag{AC12}
\]
For the first bound scale to \(\sigma=\zeta/S\) and use \(G(z,\sigma)=\frac12\log(1+4\Re z\Re\sigma/|z-\sigma|^2)\). Away from a fixed neighborhood of \(K\) the direct upper bound by the fraction suffices. Near \(K\), \(\Re\sigma/(1+|\sigma|^2)\) is bounded below and the logarithmic singularities have uniformly bounded \(L^2\) integrals by translation. The second bound is immediate from the positive distance of \(K\) from the boundary. At the fixed center \(q\) in §2, (AC5) bounds all the atoms and the total masses
\[
       \sum_{\zeta\in\mathcal Z_{h_m}}\frac{\Re\zeta}{1+|\zeta|^2}
                   +\int_{\mathbb R}\frac{L_{h_m}(v)}{1+v^2}\,dv
                          \le C .
\]
For the zero sum use \(G(q,\zeta)\ge 2q\Re\zeta/(q^2+|\zeta|^2)\). Applying (AC12) proves the uniform \(L^2\) bound.

For each **fixed** nonzero \(h^{[k]}\), the same estimates and dominated convergence give
\[
        -S^{-1}\log|h^{[k]}(Sz)|\ \longrightarrow\
                              b_k\Re z \quad\text{in }L^2(K).    \tag{AC13}
\]
These fixed angular derivatives are bounded by (AC4) at \(\theta=0\), and have analytic continuation across every finite nonzero boundary point. At zero each is analytic in \(\sqrt z\) and a possible zero there has only finite order in that variable. Its logarithmic growth in the representation cannot support a boundary atom. Thus the proof of (AC5) and (AC12) applies. The constants for (AC13) may depend on \(k\).

To link (AC13) to (AC2), put \(w=(S_m z)^{2/\alpha_m}\). The map \(z\mapsto w/S_m\) tends to the identity with its first derivatives on \(K\), since \(\alpha_m-2=O((m+1)^{-2})\). It is univalent with Jacobian bounded below there for large \(m\) and has image in a fixed compact subregion of the right half-plane. Thus (AC13) holds for these substituted arguments in \(L^2(K)\). Taylor expansion in the real angle at fixed \(\tau=(D_1+\sqrt w)^{-1}\), using (AC4) to bound every fixed angular derivative uniformly as in (AC3), gives for each fixed integer \(P>p\)
\[
        h_m(S_m z)
          =\sum_{p\le k<P}\lambda_m^{k-p}h^{[k]}(w)
                         +O_{P,K}(\lambda_m^{P-p}).
\]
The negative logarithm of the modulus of each nonzero summand divided by \(S_m\) tends in measure to \(k-p+b_k\Re z\), since \(-\log\lambda_m=S_m+O(1)\). Take \(P-p>1+\sup_K b_p\Re z\). For all points other than finitely many vertical lines of equality between distinct affine expressions, the limiting minimum is unique. On any subsequence pass to a further subsequence with pointwise almost everywhere convergence for all these finitely many terms. At every point of unique minimum with this convergence the largest term in modulus dominates the others and the remainder exponentially. Thus \(\Theta_m\to\Theta\) in measure. The uniform \(L^2\) bounds prove (AC11).

### 3.2. Identifying the mass at infinity

On the one-point compactification of the closed right half-plane form the bounded positive measures \(\mu_m\) as follows. Give infinity mass \(b(h_m)\), each zero \(|\zeta|>1\) at its scaled location \(\zeta/S_m\) mass \(2\Re(1/\zeta)\), and push the measure \(L_{h_m}(v)\,dv/(\pi v^2)\) on \(|v|>1\) to \(iv/S_m\). Boundedness is from (AC5). For the interior variable \(z\) set
\[
  \mathcal K(z,\sigma)=
    \begin{cases}
      G(z,\sigma)/(2\Re(1/\sigma)),&\Re\sigma>0,\\
      |\sigma|^2\Re z/|z-\sigma|^2,&\Re\sigma=0,\ \sigma\ne0,\\
      0,&\sigma=0,\\
      \Re z,&\sigma=\infty .
    \end{cases}                                                    \tag{AC14}
\]
As a function of \(\sigma\) integrated against any compactly supported smooth test in \(z\), this is continuous on the compactification. For interior \(\sigma\) use the integrable logarithmic singularity, for finite nonzero imaginary \(\sigma\) the explicit logarithm in (AC12), and for the two ends its expansion or (AC12). The \(L^2(K)\) norm of the kernel is uniformly bounded in \(\sigma\). By (AC5) the functions \(\Theta_m\) agree with \(\int\mathcal K(z,\sigma)d\mu_m(\sigma)\) up to a term tending to zero locally in \(L^2\), since the contributions of unscaled \(|\zeta|\le1,\ |v|\le1\) are \(O_K(S_m^{-2})\) by (AC12).

For any subsequential weak limit \(\mu\), (AC11) gives
\[
                   \Theta(z)=\int\mathcal K(z,\sigma)d\mu(\sigma)
                                \qquad\text{in distributions}.
\]
To find the mass at infinity, average \(\Theta(qz)/q\) against a nonnegative smooth test in a fixed compact interior region, normalized by the integral of \(\Re z\) being one. Use \(\mathcal K(qz,\sigma)/q=\mathcal K(z,\sigma/q)\) for \(q>0\). As \(q\to\infty\) the kernel averages tend to zero for every finite \(\sigma\), and are one for infinity. They are uniformly bounded by (AC12). On the other hand \(\Theta(qz)/q\to b_*\Re z\), bounded above by \(b_p\Re z\), by its defining minimum. Hence every such weak limit has
\[
                  \mu(\{\infty\})=b_* .                           \tag{AC15}
\]
For completeness this implies
\(\lim_{L\to\infty}\limsup_m|\mu_m(\{|\sigma|>L\})-b_*|=0\), with infinity included. For the lower bound take a subsequence minimizing the tail at fixed \(L\) and pass to a weak limit, using the open set \(|\sigma|>L\). For an upper-bound violation take \(L_i\to\infty\) and \(m_i\to\infty\) with tail mass at least \(b_*+\epsilon\). A weak limit then has at least this mass on every fixed closed tail, hence at infinity, a contradiction. Every selected scheduled zero lies on the large tail for each fixed \(L\) and sufficiently large \(m\), since \(j\ge2^m\). Its contribution is exactly the one computed in §2. This proves (AC10).

### 3.3. The zeros forced at the intermediate scale

The concave function \(\Theta\) of \(\Re z\) is piecewise affine, with only finitely many breakpoints on each bounded interval, since the intercepts are distinct nonnegative integers. At every positive breakpoint \(q_l\) let \(\Delta_l>0\) be the drop of its slope. The initial slope is \(b_p\) and the limiting slope is \(b_*\) since \(\Theta(t)/t\to b_*\). In particular \(\sum_l\Delta_l=b_p-b_*\). From (AC11), using \(\Delta\log|z-\zeta|=2\pi\delta_\zeta\), the zero measures satisfy
\[
       \frac1{S_m}\sum_{\zeta\in\mathcal Z_{h_m}}\delta_{\zeta/S_m}
          \ \longrightarrow\
                \frac1{2\pi}\sum_l\Delta_l\,\delta_{\Re z=q_l}\,
                                                    d(\Im z)       \tag{AC16}
\]
on compact subsets of the open right half-plane. Indeed these are \(-\Delta\Theta_m/(2\pi)\) and their distributional limit. Positivity gives local boundedness of the masses by testing with smooth cutoffs, hence convergence also against continuous compactly supported tests. The contribution to the limiting weighted zero mass \(2\Re(1/\zeta)\) from the full line at \(q_l\) is
\[
            \frac{\Delta_l}{2\pi}
                \int_\mathbb R\frac{2q_l}{q_l^2+v^2}\,dv
                    =\Delta_l.
\]
This computation can be used for lower bounds by taking compactly supported tests and then increasing their supports. It still gives the same bound if the real axis is excluded, since the limiting line measures have no atom there. Thus for every fixed \(R>0\),
\[
  \liminf_{m\to\infty}2\!\!\!
       \sum_{\substack{\zeta\in\mathcal Z_{h_m},\ |\zeta|>R\\
                                      \Im\zeta\ne0}}
                                   \Re(1/\zeta)\ge b_p-b_* .       \tag{AC17}
\]
In particular any drop in the minimum costs actual nonreal complex zeros. The proof uses only true continuation inside the half-plane, with no extension of a physical field through its obstacle.

If \(2^{1/3}W_m^\#\to b_*\), use (AC17) to subtract this compulsory cost from (AC7). This gives
\[
   b(h_m)\to0,\qquad
   \lim_{R\to\infty}\limsup_m
       \left(\sum_{\substack{\zeta\in\mathcal Z_m^{\rm rem}\\
                                           \zeta>R\ \mathrm{real}}}
                               \frac1\zeta
              + \int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv\right)=0 .  \tag{AC18}
\]
All terms are nonnegative, and the escaping nonreal mass is exactly \(b_p-b_*\) in the corresponding iterated limits. There can be no additional positive real escaping mass, even on unscheduled intervals. Equation (AC10) gives the more precise statement for all zeros beyond \(L\log(m+1)\). For \(b_p=b_*\) these conclusions reduce to (AC9). They hold along any saturating subsequence as well. In particular, a uniform positive lower bound on the individual oblique singular coefficients, or an extra positive escaped real mass, yields a strict improvement over the selected-weight bound alone.

## 4. Adding the one-point Taylor cost at a fixed center

Take now \(M=\|h\|_\infty\) for (AC5) applied to \(h\). The uniform normalization for the \(h_m\) may be larger. The change of \(M\) is immaterial to all escaping costs, since it adds a constant to a logarithm integrated against \(v^{-2}\) at infinity. For \(C_N=C_N(A)\) as in (BG1), take the good indices
\[
        \mathcal I=\{j\ge j_*:2^j\ge
                              2\lceil B_0 C_{2^j}^{\,8}\rceil\}.
\]
Here \(B_0\) is the cap constant in **cost7-rate** and \(j_*\) can be chosen sufficiently large for the fixed material and \(p\). Write \(V_N\) for the left endpoint of (BG8). The estimate there with transverse derivative \(p\) gives
\[
             L_h(v)\ge c\,2^j\qquad
                   (V_{2^j}\le v\le2V_{2^j},\ j\in\mathcal I).   \tag{AC19}
\]
To see this for the exact supremum normalization, remove the fixed polynomial normalization from (BG8) and insert \(\tau^p/p!\) by (AC1). This costs at most \(C+C\log(1+|v|)\), bounded by \(C'(1+j)\) since \(C_{2^j}\le C 2^{j/8}\) at good indices. It is absorbed by increasing \(j_*\). In a family with common local bounds and strict arc as in (BG6), \(p=0\), the uniform positive lower bound on a compact center segment supplies a uniform lower bound for \(M\), and \(j_*\) is common.

The two parities in (BG8) cover each positive \(v\) at most twice. Thus for \(q\in[1,2]\) with \(h(q)\ne0\), (AC5), (AC10) and (AC19) give the additive bound
\[
 \begin{split}
     &q\,\limsup_m\big[2^{1/3}W_m^\#+b(h_m)\big]
       + q(b_p-b_*)+
          \sum_{\zeta\in\mathcal Z_h}G(q,\zeta)
       +c\,q\sum_{j\in\mathcal I}\frac1{j C_{2^j}^2}\\
     &\hspace{30mm}<-\log\frac{|h(q)|}{\|h\|_\infty}.              \tag{AC20}
 \end{split}
\]
One can replace the limsup by the full quantity \(b_*\) in (AC10) with all remaining tail costs. The constant in (AC20) comes from integrating (AC19) on the positive half of the boundary. On the negative half there is strictly positive unspent boundary integral, because (AC3) makes \(L_h(v)\to+\infty\) as \(v\to-\infty\). This proves strictness independently of the choice of a polynomial denominator. On a family as in (BG6) with uniform fixed-order bounds at the point the strict gap is uniform on \([1,2]\): one finite order in the proof of (AC3) and the common lower bound for \(M\) give \(L_h\ge1\) on a fixed negative interval of positive length. For other fixed \(q>0\), the same argument works with \(q\)-dependent constants or simply with the exact boundary integral (AC5).

In particular a genuine nonzero physical reading cannot spend its whole finite-center value on the atom. The exact scalar optimum over all centers is nevertheless
\[
             \inf_{\substack{q>0\\ h(q)\ne0}}
                     \frac{-\log(|h(q)|/\|h\|_\infty)}{q}
                           = b_p .                               \tag{AC21}
\]
Every finite center gives a strict upper bound for \(b_p\) by (AC5) and the positive boundary term. The reverse approximation follows from (AC5a) on real intervals tending to infinity, choosing a nonzero point with error tending to zero in the normalized logarithm. Formula (AC21) is an infimum for a fixed reading of one material. It must be distinguished from saturation of the atomic bound in (AC10) by actual zeros on different oblique directions. The latter equality is realized in **sp12-critical-v2**.

**sp12-farfield**

# An outgoing far-field bound on the common angular atom and the Taylor costs

Use model units \(k=1,\ p=e^{iz}\) and the coefficients (AC1)–(AC21) of **sp12-center-v2**. In particular all real mirror rows (BG2) vanish with one fixed unit phase \(\eta\). Put
\[
    \mathcal W=\eta(U_A-U_A\circ M),\qquad
    V_\Delta=\Re\mathcal W,\quad J_\Delta=\Im\mathcal W,\qquad
    \mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)} .
\]
The complex far-field convention is \(e^{iR}/(4\pi R)\). The reflection preserves the coefficient-one incidence, so \(\mathcal W\) is exactly outgoing. Write \(\mathcal O\) for the unbounded common exterior. Assume \(\mathcal E>0\), as is forced by the reflected-wall test below. The result concerns
\[
                  b_*=\inf_{k\ge0} b_k ,
\]
where the index \(k\) here denotes angular order. In the saturated examples of **sp12-critical-v2** this is \(2\pi\kappa^2\). The following estimate uses only a far-field difference norm and explicit geometric and field priors. The constants are deliberately elementary.

## 1. An explicit upper bound

Choose the following data.

* In \(|X-P|<r_0\) the own fluid is given by \(a>H(u,s)\) with \(|H(Y)|\le B_H |Y|^2\). In this fluid let \(|\partial_x V|, |\nabla\partial_x V|\le B\), with \(B\ge1,\ V=\Re(\eta U_A)\).
* Choose \(D_1\ge\max(100,16/r_0,100(1+B_H))\), so \(t_*=1/(D_1+1)\) and \(Y_0=P+t_* e_t\) lie in the small exposed chart. Let \(0<r\le t_*^2/4096\). In this chapter \(r\) is a path clearance parameter, independent of the scale denoted by the same letter in (AT1).
* Choose a sphere of radius \(R\) centered at the physical origin and enclosing both materials. For each point of the sphere suppose there is a chain \(Y_0,Y_1,\ldots,Y_j\), \(j\le J\), with steps at most \(r/2\), ending within \(r/2\) of that point and with each ball of radius \(4r\) about the chain centers contained in \(\mathcal O\). Take \(M_{\rm path}\ge40B\) bounding \(|\mathcal W|\) on these balls.

Such data exist for every fixed legal exposed configuration by local smoothness, open connectedness, finite paths, and compactness of the sphere, reducing \(r\) as necessary. Define
\[
   C_r=16e^{5r/2},\qquad
   \mathcal C=\frac{1024\pi^3 R^2 e^{r/2}}{r}\,
                                      C_r^2 M_{\rm path}^2 .
\]
Then
\[
    2^{1/3}\limsup_m W_m^\#
       \ \le\ b_*
       \ \le\ \frac43\,2^J\log\frac{\mathcal C}{\mathcal E^2} .   \tag{AF1}
\]
The first left-hand expression can be enlarged to include the other contributions in (AC10). In the family (AT1), the middle quantity is **exactly** the scheduled mass with multiplicity and the displayed prefactor. In particular \(\kappa^2\le(2^{J+1}/(3\pi))\log(\mathcal C/\mathcal E^2)\). If the full norm is unavailable, any certified positive lower bound on it, for example the modulus of a single difference coefficient in an orthonormal spherical harmonic basis, can replace it. The estimate involves no angular cutoff in its use of the measured norm. It is conditional on the stated priors and does not provide them from noisy data.

## 2. A fixed ball, independent of the atomic coefficient

For \(\Re w>0,\ \tau=(D_1+\sqrt w)^{-1}\), the complex observation \(\tau e(\theta)\) is valid for
\[
           |\theta|\le|\tau|/4,
       \qquad |f(\theta,\tau)|\le 10 B.                           \tag{AF2}
\]
To prove this write \(\tau=\tau_1+i\tau_2\) and \(\tau e(\theta)=U+iY\) with real vectors in the mirror plane. Then \(\tau_1-|\tau_2|\ge D_1|\tau|^2\) and \(|\tau|\le1/D_1\). The two perturbations from \(\tau_1 e_t,\tau_2 e_t\) have sum of norms at most \(2|\tau|^2\) by the sine and cosine series. For a real unit fluid normal \(\nu=(e_t-e_x)/\sqrt2\) at the marked point,
\[
       \nu\cdot U-|\nu\times Y|
          \ \ge\ (D_1/\sqrt2-2)|\tau|^2 .
\]
The real disk centered at \(P+U\), perpendicular to \(Y\), with radius \(|Y|\), therefore lies in the own fluid with a collar of width at least \(cD_1|\tau|^2\), since all its points are within \(4|\tau|\) of \(P\). The inequality also covers \(Y=0\) by taking a single point.

Use (AC4) with the real center \(P+U\), imaginary length \(|Y|\) and direction \(Y/|Y|\) if nonzero. This defines the holomorphic continuation jointly in the complex coordinates. For clarity, where \(Y\ne0\), choose a local real analytic frame perpendicular to \(Y\). The wave expression is real analytic in \(U,Y\) on open neighborhoods of the disks with clearance. Near \(Y=0\) it equals the ordinary holomorphic Taylor extension by the wave series. Every disk along \(U+i vY\), \(0\le v\le1\), is a subdisk of the original, so the Cauchy–Riemann identities propagate along this path by real analyticity. Orthogonal invariance makes the definition independent of the chosen frame. In the wave expression the initial data are \(\partial_x V\) and \(i\partial_{Y/|Y|}\partial_x V\). The absolute bound is \(e^{|Y|} B(1+3|Y|)\le10B\), proving (AF2) also up to the finite boundary in \(w\).

Cauchy in \(\theta\) and \(|D_1+\sqrt w|\le(D_1+1)|1+w|^{1/2}\) give for every angular coefficient in **sp12-center-v2**
\[
       |h^{[k]}(w)|\le 10B\,[4(D_1+1)]^k
                                         |1+w|^{k/2}.
\]
After division by the corresponding holomorphic factor using the principal power of \(1+w\), the bounded function has unchanged singular coefficient \(b_k\), by (AC5a). Consequently
\[
       |h^{[k]}(w)|\le 10B\,[4(D_1+1)]^k
                        |1+w|^{k/2} e^{-b_*\Re w}.               \tag{AF3}
\]
The zero coefficients satisfy this automatically. This argument uses no uniform lower bound for the first nonzero angular coefficient. On \(|w-1|\le1/4,\ |\theta|\le1/(16(D_1+1))\) the angular series has ratio in the bounds at most \(3/8\), within the disk of (AF2). Therefore the real normal derivative continued to this patch has modulus at most \(20B e^{-3 b_*/4}\).

In complex tangential coordinates \((T,S)\), take \(|T-t_*|, |S|\le t_*^2/1024\). This polydisk lies in the preceding patch by
\[
      \tau=(T^2+S^2)^{1/2},\qquad
      \theta=\arctan(S/T),\qquad w=(1/\tau-D_1)^2
\]
with the near-positive branches. Indeed \(|\tau-t_*|\le2t_*^2/1024\), \(|\theta|\le4t_*/1024\) and \(|1/\tau-D_1-1|\le4/1024\). Denote the derivative in these variables by \(F(T,S)\). The odd real difference \(V_\Delta\) has Cauchy data \(0,2F\) at \(x=0\). Its value on the real ball about \(Y_0\) of radius \(r\) is
\[
             2x\operatorname{avg}_{\omega\in S^2}
                 F(t+i x\omega_1,s+i x\omega_2)\cos(x\omega_3).
\]
In fact the coefficient of \(2x^{2j+1}\) in this expression is
\((-1)^j(\partial_t^2+\partial_s^2+1)^j F/(2j+1)!\) by spherical averaging of the power of a linear form, matching the analytic Cauchy recursion. The indicated arguments stay in the polydisk. This proves
\[
            \sup_{B_r(Y_0)} |V_\Delta|
                        \le M_{\rm path}e^{-3 b_*/4}.              \tag{AF4}
\]
A fixed ball here is essential. Factoring a different shrinking angular cone for each atomic coefficient would not yield (AF1).

## 3. Propagation and the true outgoing flux

For any real or complex solution \(T\) of \((\Delta+1)T=0\) in \(B_{4r}(Y)\), the lift \(e^v T(X)\) is harmonic in the corresponding four-dimensional ball. Its spherical root mean square is nondecreasing and logarithmically convex as a function of the logarithm of the radius, by the orthogonal expansion into homogeneous harmonics and Cauchy–Schwarz, using absolute squares also for complex data. If \(|T|\le M_{\rm path}\) on the large ball and \(|T|\le d\) on \(B_r(Y)\), the spherical root mean square at radius \(2r\) is at most \(e^{5r/2}\sqrt{M_{\rm path}d}\), by passage to the limit at \(4r\) if necessary. The volume root mean square there is no larger. At a point within \(3r/2\) use a ball of radius \(r/2\) in the mean value formula. The square root volume ratio is \(16\), giving
\[
               \sup_{B_{3r/2}(Y)}|T|
                           \le C_r\sqrt{M_{\rm path} d}.
\]
After at most \(J\) steps starting with (AF4), the supremum on the last ball of radius \(r\) is at most
\[
             C_r^2 M_{\rm path}
                       \exp[-\tfrac34\, 2^{-J} b_*] .
\]
At each point of the sphere of radius \(R\), the normal derivative is bounded by this last bound times \(8 e^{r/2}/r\), by differentiating the four-dimensional mean over a ball of radius \(r/2\) and estimating the boundary integral. For \(J_\Delta\) use \(M_{\rm path}\) and \(8 e^{r/2}M_{\rm path}/r\) there.

The outgoing current identity gives
\[
     \frac{\mathcal E^2}{16\pi^2}
       =\Im\int_{|X|=R}\overline{\mathcal W}\,
                                  \partial_\nu\mathcal W\,dS
       =\int_{|X|=R}
          (V_\Delta\partial_\nu J_\Delta-
                                J_\Delta\partial_\nu V_\Delta)\,dS .
\]
Indeed the imaginary part of the Green flux on spheres is constant through the free annulus to infinity. Substitution of the given outgoing expansion and its radial derivative gives the first expression. The two terms on the right are bounded in total by
\[
      \frac{64\pi R^2 e^{r/2}}r\, C_r^2 M_{\rm path}^2
                     \exp[-\tfrac34\, 2^{-J} b_*] .
\]
This proves (AF1). In particular it is unnecessary to infer a lower bound for a real component of an individual high spherical mode from its complex magnitude.

## 4. The same bound with the Taylor cost added

With the graph and field hypotheses of **cost7-rate** in addition, there are constants \(C,c>0\) controlled by the local bounds and paths, for which
\[
            \mathcal E^2\le C\exp\left[-c
                    \left(b_*+\sum_{j\ge1}\frac1{j C_{2^j}(A)^2}\right)
                                      \right].                   \tag{AF5}
\]
The quantitative claim is uniform for a family with common local chart and field bounds and the above chain data. For one material this estimate is consistent with (AC20). It also uses all the central angular coefficients, so no prescribed nonzero central order or arc reading enters its constants.

To prove it, increase \(D_1\) and the local cap constants if necessary, fixing the chain data for this choice. The shift leaves the \(b_k\) unchanged by (AC5a). Retain the good orders and last windows of (BG8), allowing a fixed additional cutoff in \(j\). In the proof of (R7), replace the axial restriction of \(\partial_x V_l\) by its restriction to **any complex unit line in the two-dimensional mirror plane** through \(P\). The ball Cauchy estimates in (R6) are uniform on those lines. The limit coefficients are zero through the same fraction of the cap order since the limiting homogeneous polynomials are precisely the real jets, which vanish on the mirror plane by (BG2), hence also on its complexification. For detail, the proof of the coefficient identification after (R6) compares homogeneous polynomials on a real open box, so equality also holds in complex directions. For the first derivative \(\partial_x\), Cauchy consumes a factor \(C/r_l\) in the neighboring difference estimates, absorbed into \(e^{-c A_l}\) as in §3 of **cost7-rate**. Telescoping the coefficients of degrees below \(\epsilon n_l\) on a smaller fixed fraction of the complex radius costs
\[
                C\sum_{b\ge0} e^{-c A_{l+b}}
                             (r_l/(2r_{l+b}))^k
\]
in degree \(k\), where \(A_{l+b}\ge(1+b)n_l\) and \(\log(r_l/r_{l+b})\le C b\). The sum over \(k<\epsilon n_l\) is exponentially small for a common \(\epsilon>0\), and higher terms are handled by the same geometric remainder. Thus (R7) holds on that whole mirror polydisk with a uniform reduction in radius.

On the positive boundary window in (BG8) take \(w=iv\), \(|\theta|\le|\tau|/4\), \(\tau=(D_1+\sqrt w)^{-1}\). By increasing the fixed window coefficient the complex tangential point lies inside the preceding polydisk at the last cap \(l\), with \(|\tau|\asymp r_l\). The disk argument of §2 applies simultaneously to the actual fluid and the polynomial cap: (R5) gives a common quadratic graph bound on the real patch, and choosing the window coefficient large keeps the disk away from the outer rim of the cap. A collar of size \(c'|\tau|^2\) lies in both domains. On it \(V_l-V\) has real supremum at most \(C e^{-c n_l}\) by the cap approximation. Interior estimates for the two derivatives required in (AC4) lose only a fixed power of \(1/|\tau|\), absorbed by \(e^{-c n_l}\), since \(2^j\ge2\lceil B_0 C_{2^j}^8\rceil\) at good orders, and \(n_l\in(2^{j-1},2^j]\). The holomorphic cap value obtained by (AC4) equals that in (R7) by the same continuation from the real disk, which here lies in the cap ball of analyticity. Consequently
\[
           |f(\theta,\tau)|\le C e^{-c 2^j}
                       \qquad(|\theta|\le|\tau|/4)
\]
on each such window. By Cauchy with **the same angular radius as in (AF2)**, every nonzero coefficient after the normalization of (AF3) is bounded there by \(C e^{-c 2^j}\), uniformly in the coefficient index. This equality of the two radius choices prevents an extra exponential loss in angular order.

Apply (AC5) in the complex interior at \(|w-1|\le1/4\) to every normalized coefficient. The atomic term is \(b_k\Re w\), and the boundary contributions from the good intervals are at least a common positive multiple of \(\sum_{j\in\mathcal I}1/(j C_{2^j}^2)\), as in (AC19)–(AC20). The omitted terms have uniformly bounded sum by the bad-order estimate of **sp11-budget** §2 and the fixed cutoff. Hence the bound used in (AF4) gains the factor
\(C'\exp[-c'\sum_{j\ge1}1/(j C_{2^j}^2)]\) with uniform constants. The proof in §3 now gives (AF5).

## 5. What the reflected-wall failure supplies

If \(X_\dagger\) lies on the reflected wall in the own exterior of \(A\), is exposed to \(\mathcal O\), and \(|U_A(X_\dagger)|>1/2\), then \(|\mathcal W(X_\dagger)|>1/2\) by the wall trace. Thus \(\mathcal E>0\) by Rellich and continuation from infinity. The pointwise failure alone does not specify the constants in (AF1). With geometric clearance and field bounds one can certify an explicit positive lower bound for \(\mathcal E\), even if the arc reading is omitted.

For this purpose take \(Y_\dagger\in\mathcal O\) near that point with \(|\mathcal W(Y_\dagger)|\ge1/4\), by continuity. Use a chain of at most \(J'\) steps as in §1, now starting at a center on the sphere of radius \(R\) and ending at \(Y_\dagger\). Reduce \(r\) and enlarge the field bound if needed, taking \(M_{\rm path}\) also on this chain and throughout \(R-2r\le |X|\le R+2r\), which we assume is in the free exterior. Require \(R>4r\). Applying §3 to the whole complex \(\mathcal W\) in this direction shows that its supremum in the first ball of radius \(r\) satisfies
\[
       \sup|\mathcal W|\ge
          s_*:=M_{\rm path}
                    (1/(4C_r^2 M_{\rm path}))^{2^{J'}} .
\]
Indeed the last bound is \(C_r^2 M_{\rm path}\) times the first normalized supremum raised to the power \(2^{-j}\) after \(j\le J'\) steps. The first normalized supremum is at most one. There is therefore a point on some sphere of radius \(R'\in[R-r,R+r]\) with \(|\mathcal W|\ge s_*/2\). By interior differentiation of the lifted mean we may use \(B_1=32 e^{r/2} M_{\rm path}/r\) as a bound on the full gradient on this band, also on chords of length at most \(r/2\) from that point using the larger free band. On the cap of chord radius \(d_*=\min(r/2,s_* /(4B_1))\) the magnitude is at least \(s_*/4\). Since its area is \(\pi d_*^2\),
\[
     \|\mathcal W(R'\cdot)\|_{L^2(S^2)}\ge
             c_*:=\frac{\sqrt\pi d_*s_*}{4(R+r)} .
\]
Take an integer \(L\) so large that
\[
          \frac{4\pi(R+r)^2 B_1^2}{(L+1)(L+2)}<c_*^2/2 .
\]
The left side bounds the squared norm of modes of degree above \(L\) by integration of the squared angular gradient. Thus the first \(L+1\) levels carry at least \(c_*^2/2\).

For clarity, the degree-\(l\) outgoing radial multiplier of each orthonormal far-field coefficient is the solution of
\[
       T''+\frac2u T'+\left(1-\frac{l(l+1)}{u^2}\right)T=0,
       \qquad T\sim e^{iu}/(4\pi u).
\]
It equals \(e^{iu}/(4\pi u)\) times the polynomial in \(1/u\) with coefficients \(i^j(l+j)!/[2^j j!(l-j)!]\), \(0\le j\le l\), by direct substitution and the outgoing condition. The conjugate solution has incoming behavior and is independent. Consequently the low multipliers on the band have absolute values at most \(H_L/(4\pi)\), with the explicit finite number
\[
             H_L=\max_{0\le l\le L}
                  \frac1{R-r}\sum_{j=0}^l
                 \frac{(l+j)!}{2^j j!(l-j)!(R-r)^j}.
\]
The lower bound
\[
                       \mathcal E\ge
                           \frac{4\pi c_*}{\sqrt2 H_L}            \tag{AF6}
\]
now follows by orthogonality. This argument avoids assuming that analytic continuation from infinity is uniformly stable. The lower bound may be very small. It is uniform when the extra path and field priors and the witness margin are uniform, for example within a fixed finite-chart realization with the clearances retained and the deformations uniformly small.

The use of the far field in (AF1) is direct. Given the full complex far field one computes the norm of its reflected difference, with the normalizing factor \(4\pi\) as above. If only a finite part has a certified nonzero difference, that partial norm suffices for the indicated upper bound. The result separates a bound using specified priors from a uniqueness or stability theorem without them. Under the rescaling of **sharp-close** the calculations are applied in model coordinates after multiplying measured physical far-field amplitudes by the fixed wave number and rotating the angular variable.

**sp13-finite-signs**

# Finite sign tests giving a quantitative far-field bound without any prescribed jet

Use the model coordinates and full three-dimensional physical experiment of **sp12-farfield**. Thus \(M\) is reflection across \(x=0\), the incident field is the coefficient-one plane wave \(e^{iz}\), and \(P\) is an exposed smooth right-angle crossing of \(A,MA\). Put
\[
   V=\Re(\eta U_A),\qquad \mathcal W=\eta(U_A-U_A\circ M),
       \qquad \mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)},
       \qquad |\eta|=1 .
\]
The far-field normalization is \(e^{iR}/(4\pi R)\), and \(\eta\) is a single fixed phase throughout the observations of a material. **No Taylor rows, bound on high-order graph remainders, known nonzero arc, or lower bound for \(\mathcal E\) is required.** We use a local quadratic graph bound, fixed-order local field bounds, and access from a fixed interior ball to the outer sphere in the unbounded common exterior. All details of the needed priors are given below.

The mechanism is to take divided differences in descending index order on nested half-disks. The radial zeros give an exponential bound there. A harmonic measure estimate on the curved boundary recovers the cost of division even if the largest index grows arbitrarily rapidly compared with the others.

## 1. Priors and the finite quantitative statement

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

## 2. Uniform radial control on the nested half-disks

Let
\[
       f(\theta,\tau)=\partial_x V(P+\tau e(\theta)),\qquad
       F(\theta,w)=f(\theta,(D_1+\sqrt w)^{-1}).
\]
For complex variables use the holomorphic continuation of this real projection. Two bounds are needed:
\[
 \begin{split}
       |g_m(z)|&\le M_0,\quad
       g_m(z)=f(\lambda_m,(D_0+z^{1/\alpha_m})^{-1})
                                                    &&(\Re z\ge0),\\
       |F(\theta,w)|&\le M_0
                 &&\left(\Re w\ge0,\quad
                 |\theta|\le\frac1{4|D_1+\sqrt w|}\right).
 \end{split}                                                       \tag{FS7}
\]
Both are holomorphic on the indicated interiors and continuous on the finite boundaries. These are the disk arguments of (AC3) and (AF2) before any Taylor cancellation. For the first bound, writing \(\tau=\tau_1+i\tau_2\) and \(\psi_m=\pi/(2\alpha_m)\), one has
\(\tan\psi_m(\tau_1-D_0|\tau|^2)\ge|\tau_2|\). The real disk of radius \(|\tau_2|\) perpendicular to \(e(\lambda_m)\) at its real center has normal coordinate at least
\(\sin\psi_m\,\tau_1-\cos\psi_m|\tau_2|\ge D_0\sin\psi_m|\tau|^2\), with \(\sin\psi_m\ge1/2\). For the second bound use \(\tau_1-|\tau_2|\ge D_1|\tau|^2\). The total perturbation of the real and imaginary parts by the complex angle is at most \(2|\tau|^2\), leaving normal clearance at least \((D_1/\sqrt2-2)|\tau|^2\) from the tangent plane on the new perpendicular disk. All points are within \(4|\tau|\) of \(P\), so the quadratic graph bound leaves a positive fluid collar in both cases. The real wave continuation (AC4) uses only the value and first derivatives of \(\partial_x V\) on these disks and is bounded by \(10B\). The local holomorphy for the moving complex angle is proved by the shrinking-disk argument of (AF2). Neither this argument nor propagation of a real interior bound by §3 of **sp12-farfield** uses (BG2).

Under the map for \(g_m\), the two actual endpoints and the connecting real interval correspond to
\[
        x_{jv}=(D-D_0+(2j+v)^{1/3})^{\alpha_m},
         \qquad 0\le v\le1,\qquad I_j=[x_{j0},x_{j1}].
\]
By (FS1) these disjoint intervals are positive and
\[
               \tfrac18 j^{\alpha_m/3}\le x_{jv}
                                     \le8j^{\alpha_m/3}.         \tag{FS8}
\]
Here \(2<\alpha_m<3\) and the base in the power is between \(j^{1/3}/2\) and \(2j^{1/3}\). The sign condition gives a real zero in each chosen interval. More generally, if the product in (FS2) is at most \(\delta_j^2\), \(\delta_j\ge0\), there is a point \(x_j\in I_j\) with \(|g_m(x_j)|\le\delta_j\). For matching signs take the smaller endpoint magnitude. For opposite signs take a zero. One may also use any certified such pointwise residual on the interval.

Define the separation and cost numbers
\[
 \begin{split}
    \Delta_{mj}&=\prod_{l\in\mathcal J_m,\ l\ne j}
          \min_{x\in I_j,\ y\in I_l}\frac{|x-y|}{x+y},\\
    \eta_m&=\sum_{j\in\mathcal J_m}
                       \frac{\delta_j}{M_0\Delta_{mj}},\qquad
     R_m=\frac{(m+1)^2}{256},\\
    S_m^{\rm eff}
       &=\min\left\{\sum_{j\in\mathcal J_m}j^{-\alpha_m/3},
                 \frac8{R_m}\log^+\frac1{4\eta_m}\right\}.
 \end{split}                                                       \tag{FS9}
\]
Here \(\log^+a=\max(0,\log a)\), the second entry is infinite for \(\eta_m=0\), and an empty product is one. Each separation is positive and given by the two closest endpoints in the two intervals. One can discard a poorly measured pair before taking the products.

For \(B_m(z)=\prod_{j\in\mathcal J_m}(z-x_j)/(z+x_j)\) we have
\[
                  |g_m(z)|/M_0\le
                        (1+\eta_m)|B_m(z)|+\eta_m .              \tag{FS10}
\]
Indeed sum the cardinal functions obtained by deleting factor \(j\) from \(B_m\), dividing by the remaining product at \(x_j\), and multiplying by \(g_m(x_j)/M_0\). This interpolant has norm at most \(\eta_m\) on the half-plane. Subtract it from \(g_m/M_0\), divide by the finite product and use the maximum principle in disk coordinates, as in (AC5). No smoothness of \(g_m\) at infinity or full vanishing of a jet is needed.

Pass to the common radial variable by
\[
           z=(1+\sqrt w)^{\alpha_m},\qquad
                     \Re w\ge0,\quad |w|\le R_m .
\]
In this half-disk we have \(\Re z\ge\Re w\), and \(|z|\le2(1+(m+1)/16)^2\le x_j/2\) for every selected \(j\). Indeed
\(\alpha_m-2=2\arcsin(\sin^2\lambda_m)/(\pi/2-\arcsin(\sin^2\lambda_m))\le4\lambda_m^2\le(m+1)^{-2}\).
With \(u=1+\sqrt w\) the extra rotation of \(u^2\) has size at most \(\pi/(4(m+1)^2)\), and the corresponding loss in real part before multiplication by \(|u|^{\alpha_m-2}\ge1\) is at most
\(\pi(1+(m+1)/16)^2/(4(m+1)^2)<1\).
Use \(\Re u^2=1+2\Re\sqrt w+\Re w\). The upper bound follows by \(|u|^{\alpha_m-2}\le2\) and (FS1), (FS8). All powers are principal, so \(g_m(z)=F(\lambda_m,w)\). For the Blaschke factors
\[
       \log\left|\frac{z+x_j}{z-x_j}\right|
         \ge\frac{2x_j\Re z}{x_j^2+|z|^2}
         \ge\frac{\Re w}8\,j^{-\alpha_m/3}.
\]
If \(0<s\le S_m^{\rm eff}\), (FS9) ensures \(\eta_m\le\frac14 e^{-s R_m/8}\). Together with (FS10) this proves
\[
          |F(\lambda_m,w)|\le 2 M_0 e^{-(s/8)\Re w}
                          \qquad (\Re w\ge0,\ |w|\le R_m).       \tag{FS11}
\]

## 3. Recovering angular information without a minimum gap assumption on the selected set

Let \(A=8(D_1+1)\) in this section only. For the \(K\) chosen directions write \(\theta_j=\lambda_{m_j}\). At step \(0\le l<K\), for each remaining index \(i\in\{m_{l+1},\ldots,m_K\}\) use the normalized divided difference
\[
   G_{l,i}(w)=
    \frac{F[\theta_1,\ldots,\theta_l,\lambda_i\mid w]}
               {2M_0\,[A(1+w)^{1/2}]^l}.
                                                                    \tag{FS12}
\]
The brackets mean the ordinary order-\(l\) Newton divided difference in \(\theta\), with \(w\) held fixed. The symbol \(i\) here is the direction number itself. Every angle inside the brackets is at most \(\lambda_i\). On the half-disk \(|w|\le R_i\), (FS1) gives
\[
        D_1+\sqrt{R_i}\le(i+1)/8,\qquad
        \lambda_i\le \tfrac12 \rho(w),\qquad
                  \rho(w)=1/(4|D_1+\sqrt w|).
\]
The contour integral on \(|\theta|=\rho(w)\) with denominator the product of the \(l+1\) linear factors therefore bounds the numerator by
\(2M_0(2/\rho(w))^l\). Since \(2/\rho(w)\le A |1+w|^{1/2}\), we have \(|G_{l,i}|\le1\). This bound is uniform in \(l\) even for a list with arbitrarily small angular gaps. The divided difference is holomorphic in \(w\) inside the half-disk, continuous up to its finite boundary.

For the induction put
\[
         R_i^{(l)}=(1-l/(2K))R_i,\qquad
         a_0=s/8,\quad
         a_{l+1}=a_l-\frac{2048 K}{\pi}
                 \frac{\log(16(m_{\min}+1)^2)}{(m_{\min}+1)^2}.
\]
We prove
\[
             |G_{l,i}(w)|\le e^{-a_l\Re w}
                          \qquad(|w|\le R_i^{(l)},\ \Re w\ge0).
                                                                    \tag{FS13}
\]
It suffices to consider \(a_l>0\), since the unconditional unit bound handles nonpositive exponents. The initial step is (FS11). With \(p=m_{l+1}>i\) for any remaining \(i\) after the next step, the divided difference identity gives
\[
       G_{l+1,i}
          =\frac{G_{l,i}-G_{l,p}}
              {(\lambda_i-\lambda_p)A(1+w)^{1/2}}.
\]
The two old bounds hold on the same half-disk \(|w|\le R_i^{(l)}\) since \(R_p\ge R_i\). We have \(\lambda_i-\lambda_p\ge\pi/[12(i+1)(i+2)]\ge1/[8(i+1)^2]\). Thus
\[
           |G_{l+1,i}|\le
             \min(1,\ 16(i+1)^2 e^{-a_l\Re w})
                              \quad(|w|\le R_i^{(l)}).
\]

For \(R=R_i^{(l)}\) the function
\[
               \omega_R(w)=\frac4\pi\Re\arctan(w/R)
\]
is harmonic on the half-disk, has values zero on its open diameter and one on the open circular arc. Use the analytic branch at zero. This follows, for example, by the formula for the real part of the arctangent with positive denominator \(1-|w/R|^2\). It takes values between zero and one and satisfies
\[
                \omega_R(w)\le\frac4\pi\frac{\Re w}{R-|w|}
                              \qquad(|w|<R).
\]
For the last inequality integrate the derivative of the arctangent along the horizontal segment from \(i\Im w\) to \(w\), where the derivative modulus is at most \(1/(R-|w|)\). Applying the subharmonic maximum principle gives
\[
        \log|G_{l+1,i}(w)|+a_l\Re w
                        \le\log(16(i+1)^2)\,\omega_R(w).
\]
The two corner limits cause no problem because the left side has upper limit at most zero there by the unit bound and \(\Re w\to0\). On \(|w|\le R_i^{(l+1)}\) we have \(R-|w|\ge R_i/(2K)\). Use monotonicity of \(\log(16x^2)/x^2\) for \(x\ge1\). This gives exactly the stated subtraction in \(a_{l+1}\), proving (FS13). The angular division loss depends on the smaller remaining direction number, which has its own sufficiently large half-disk even if the other number is arbitrarily larger.

Now fix \(|w-1|\le1/4\). This disk fits in all \(R_i^{(l)}\) by (FS1). Every Newton coefficient through order \(K-1\), taken at the corresponding \(i=m_{l+1}\), is bounded in modulus by
\[
                 2M_0 [A|1+w|^{1/2}]^l e^{-3\sigma/4}.
\]
If \(a_K\le0\) use the unit bound, and otherwise all \(a_l\ge a_K=\sigma\). For \(|\theta|\le t_*/64\), both \(|\theta|\) and all the chosen \(\lambda_i\) are at most \(t_*/64\). Therefore
\[
         A|1+w|^{1/2}|\theta-\lambda_i|
                              \le 12(D_1+1)t_*/32=3/8 .
\]
The Newton remainder of order \(K\) has the same product bound without the exponential by the divided difference contour at the additional angle \(\theta\), using continuity when angles coincide. The finite geometric sum and the remainder give
\[
                 |F(\theta,w)|\le
                   4M_0\left(e^{-3\sigma/4}+(3/8)^K\right).
                                                                    \tag{FS14}
\]
The complex polydisk \(|T-t_*|,|S|\le t_*^2/1024\) maps into this patch by
\(\tau=(T^2+S^2)^{1/2},\ \theta=\arctan(S/T),\ w=(1/\tau-D_1)^2\), using the bounds after (AF3), in particular \(|\theta|\le4t_*/1024\). Thus (FS14) holds for the analytically continued normal derivative there. The real mirror difference has zero Cauchy value and twice that derivative on the plane. Its spherical Cauchy formula in §2 of **sp12-farfield** gives
\[
                 \sup_{B_r(Y_0)}|\Re\mathcal W|
                                   \le M_{\rm path}d_*.
\]
Indeed the formula costs \(2r\) times the bound (FS14), and \(M_{\rm path}\) itself is already an upper bound. The lifted harmonic ball argument of §3 of that chapter gives \(C_r^2 M_{\rm path}d_*^{\,2^{-J}}\) on the last balls and its multiple \(8e^{r/2}/r\) for the radial derivative on the sphere. The outgoing identity
\[
   \frac{\mathcal E^2}{16\pi^2}
        =\int_{|X|=R}
              \big(\Re\mathcal W\,\partial_\nu\Im\mathcal W
                   -\Im\mathcal W\,\partial_\nu\Re\mathcal W\big)\,dS
\]
then proves (FS4). This propagation uses only the one real projection and the bound for the full complex wave, with the actual common incident plane cancelling from \(\mathcal W\).

## 4. A prefix with exact or noisy endpoint products

Suppose all the pairs \(1\le j\le n\) of the original schedule are physically observed, and that
\[
              \partial_x V(X_j^0)\partial_x V(X_j^1)\le\epsilon^2
                                \qquad(1\le j\le n)
\]
for \(\epsilon\ge0\). Only the high-index part of that prefix will be used. Define
\[
      T=\min\{n,\log^+(1/\epsilon)\},
      \quad T=n\text{ for }\epsilon=0.
\]
There are \(C,c>0\), depending only on the stated priors and fixed schedule shift, for which
\[
                          \mathcal E\le C(1+T)^{-c}.               \tag{FS15}
\]
In particular the exact prefix gives an algebraic rate in \(n\) without any Taylor assumption.

For the proof let \(T\) be sufficiently large and use integer \(m\) with
\[
               (\log T)/12\le m\le(\log T)/6 .
\]
These are eventually above \(m_0\). Use just the indices of that progression in \([T/2,T]\). Their count is between \(cT/2^m\) and \(CT/2^m\) by its spacing \(2^{m+1}\). Since \(\alpha_m\le\alpha_0<9/4\), their mass is at least
\[
                 c T^{1/4}/2^m
                           \ge c T^{1/4-(\log2)/6}.
\]
For two distinct indices the intervals \(I_j\) are separated in the relative metric of (FS9) by at least \(c/T\). Indeed on this range the derivative of
\(u\mapsto(D-D_0+u^{1/3})^{\alpha_m}\) is bounded below by \(cT^{\alpha_m/3-1}\), the two \(u\)-intervals have gap at least one, and the transformed coordinates are bounded above by \(C T^{\alpha_m/3}\). Thus, taking \(\delta_j=\epsilon\),
\[
     \eta_m\le C T\epsilon\,(CT)^{C T/2^m}\le e^{-T/2}
\]
for large \(T\), since \(2^m\ge T^{(\log2)/12}\). The effective masses therefore all exceed \(\lfloor(\log T)/20\rfloor\) for sufficiently large \(T\), using \(R_m=O(\log^2 T)\). There are at least that many distinct usable directions. Equation (FS5) proves (FS15), for instance with \(c=(3/2560)2^{-J}\), enlarging \(C\) on the bounded initial range using the same wave bound and flux. The explicit test (FS4) or (FS6) does not require waiting for this asymptotic regime.

## 5. Scope of the finite test

On any fixed compact family of smooth legal crossings with the prescribed tangent and exposure at the limit, the chart, exterior paths, radius choices and local field bounds can be made uniform by local compactness and finite covers as in the proof of (AF1). Equivalently one can impose the displayed priors directly. If, on a sequence in such a family, for every fixed integer \(H\) there are eventually \(H\) directions each with effective mass at least \(H\), the complete complex far-field differences tend to zero. The chosen directions may change arbitrarily with the material and with \(H\). There is no requirement that a fixed angle survive in a limiting list.

In particular near-divergence of the weights on increasingly many distinct directions cannot be attained within these common priors while retaining any fixed positive far-field discrepancy. If a material limit remains admissible and a positive volume difference is preserved, exact equality in the limit would follow by continuity of the true far fields. The estimate supplies no such sequence or positive-volume compactness. On a single direction a nonzero analytic function of both mirror variables can vanish on the whole ray. The count over distinct angles is essential to this argument. The exact attainment with bounded limiting angular mass in (AT1) is consistent with the finite test. Finally, even a large block of consecutive late rows need not have the required effective mass. The sufficient condition is measured by (FS9), which also records the cost of replacing exact signs by small residuals.

**sp13-finite-jets**

# A finite Taylor test for the complete complex far field

Adopt the configuration, phase and priors of **sp13-finite-signs** §1, including the choice of \(D_1\) and the chain parameters for this choice. No sign conditions are needed. No real jet is assumed to vanish and no nonzero arc or positive far-field lower bound is assumed. Let
\[
       T(X)=\partial_x\Re(\eta U_A)(X),\qquad
       J_{ij}=\partial_t^i\partial_s^j T(P) .
\]
We give two certificates. The first uses a finite list of true fluid derivative bounds and has fully displayed constants. The second uses only low-order bounds on the field, with variable finite-order geometric remainders at \(P\), and gives the cumulative critical rate. In both, the real measured rows may have errors.

## 1. Explicit bound with finite physical derivative data

Take a positive integer \(N\). For each \(1\le n\le N\) let \(M_n\) bound the operator norm of the real tensor \(D^n T\) in the own fluid in the chart ball of radius \(r_0\). One can use a smaller ball of radius \(8/D_1\), and can omit any orders for which the bounds are unavailable. For \(0\le l<N\) put
\[
   A_l=
       \sum_{2h+i+j=l}
       \frac1{(2h)!\,i!\,j!}
       \sum_{\alpha+\beta+\gamma=h}
        \frac{h!}{\alpha!\beta!\gamma!}
          |J_{i+2\alpha,j+2\beta}| .                              \tag{FJ1}
\]
Any certified upper bounds on the absolute readings can replace them. For real \(v\) define
\[
 \begin{split}
    p(v)&=(D_1^2+|v|)^{-1/2},\\
    L_n(v)&=10\left[
       \sum_{l<n}(1+l) A_l(4p(v))^l
               +(1+n) M_n\,\frac{(16p(v))^n}{n!}\right],\\
    I_{\rm phys}
      &=\frac1{8\pi}\int_{\mathbb R}
         \log^+\frac{10B}{\min_{1\le n\le N}L_n(v)}\,
                                        \frac{dv}{1+v^2}.
 \end{split}                                                        \tag{FJ2}
\]
Use the available orders in the minimum and the usual convention of \(+\infty\) at a zero denominator. Any lower bound for the integral, for instance from finitely many disjoint intervals and the monotonicity of each \(L_n\) in \(|v|\), suffices. Then
\[
                  \mathcal E^2\le
                       \mathcal C\exp[-2^{-J} I_{\rm phys}] .      \tag{FJ3}
\]
In particular one may aim directly at
\(I_{\rm phys}\ge 2^J\log(\mathcal C/\varepsilon^2)\)
for a given tolerance \(\varepsilon\). If there is an independent test (FS4), the stronger of its exponent and \(I_{\rm phys}\) is valid.

### Proof of the disk bound

Use \(F(\theta,w)\), \(\tau=(D_1+\sqrt w)^{-1}\) as in (FS7), with \(|\theta|\le|\tau|/4\). In particular \(|\tau|\le p(v)\) at \(w=iv\), and (FS7) gives the a priori bound \(10B\) in the entire half-plane on these angular disks. Write \(\tau e(\theta)=U+iY\) with \(U,Y\) real vectors in the mirror plane. In the formula (AC4) center the real disk at \(P+U\), take time \(|Y|\le2|\tau|\), and take initial velocity \(i\partial_{Y/|Y|}\) applied to the initial value. The case \(Y=0\) is direct evaluation. For any smooth data \(Q\) substituted in place of \(T\), this linear functional has modulus at most
\[
 e^{|Y|}
   \big[(1+|Y|)\sup |Q|+2|Y|\sup|\nabla Q|\big]                    \tag{FJ4}
\]
over the real disk. The real points used have distance at most \(4|\tau|\) from \(P\), and belong to the true own fluid by (FS7).

Consider the Taylor polynomial of \(T\) through degree \(n-1\) at \(P\). All of its terms odd in \(x\) contribute zero to the functional by reflection of the real disk and the tangential velocity direction. In detail the averages for the initial data vanish for all nearby times before differentiation, since the disk center is in \(x=0\) and its transverse directions include \(e_x\). The data on a point at time zero satisfy the same cancellation. For an even power \(x^{2h}\) the equation up to the wall gives
\[
       \partial_x^{2h}\partial_t^i\partial_s^j T(P)
           =(-1)^h\partial_t^i\partial_s^j
                     (1+\partial_t^2+\partial_s^2)^h T(P).
\]
Thus the sum of absolute coefficients at degree \(l\) of the even polynomial is bounded by (FJ1). Its value is bounded on the disk by \(A_l(4|\tau|)^l\), its gradient by \(l A_l(4|\tau|)^{l-1}\), with the latter taken as zero at \(l=0\).

The Taylor remainder estimate does not presume a convex chart or high-order extension. For a disk point \(P+X\), write \(X=a e_a+Z\), \(Z\) tangential to the wall at \(P\), \(d=|X|\le4/D_1\). From \(P\) go first to \(P+d e_a\), then to \(P+d e_a+Z\), then to \(P+X\). The graph bound \(B_H d^2<d\) for \(d>0\) places this path in the own fluid apart from \(P\). The last segment uses \(a>H(Z)\). Its total length is at most \(4d\), and every point has distance at most \(2d\le8/D_1\) from \(P\). With \(Q\) the Taylor remainder, \(D^jQ(P)=0\) for \(0\le j<n\). Repeated integration along this same path, in arclength, bounds \(Q\) and its gradient at the endpoint by
\[
          M_n(16|\tau|)^n/n!,\qquad
          M_n(16|\tau|)^{n-1}/(n-1)! .
\]
For \(n=1\) the gradient bound is just \(M_1\). Combining these bounds with (FJ4) gives
\[
          |F(\theta,iv)|\le \min(10B,L_n(v))
                     \quad\text{on }|\theta|\le|\tau|/4 .          \tag{FJ5}
\]

## 2. Propagation of a general boundary estimate

More generally assume a measurable \(L(v)\) is an upper bound in (FJ5) on that same angular disk, replacing \(L_n\). For every \(k\ge0\) define
\[
     g_k(w)=
       \frac{\partial_\theta^k F(0,w)/k!}
       {10B\,[4(D_1+1)]^k(1+w)^{k/2}}
\]
using the principal power. Cauchy on the angular circle, (FS7), and
\(|D_1+\sqrt w|\le(D_1+1)|1+w|^{1/2}\)
show that \(|g_k|\le1\) on the right half-plane and
\(|g_k(iv)|\le\min(1,L(v)/(10B))\). The angular normalization costs nothing on this boundary estimate at any order. For \(|w-1|\le1/4\), Poisson's inequality gives
\[
  -\log|g_k(w)|\ge
     \frac1\pi\int_{\mathbb R}\log^+\frac{10B}{L(v)}
                          \frac{\Re w}{|w-iv|^2}\,dv
      \ge \frac1{8\pi}\int_{\mathbb R}\log^+\frac{10B}{L(v)}
                                          \frac{dv}{1+v^2}
      =: I(L).                                                     \tag{FJ6}
\]
Indeed map the unit disk to the half-plane taking zero to \(w\), then use the submean inequality for \(\log|g_k|\) and Fatou on its nonnegative negative. The finite boundary values are continuous and the point at infinity has measure zero. The inequality also holds at zeros. For the last estimate use \(\Re w\ge3/4\), \(|w-iv|^2\le 2(25/16+v^2)\). This argument needs no singular factorization and no nonzero coefficient.

Summing the angular series on \(|\theta|\le t_*/16\) gives
\(|F|\le 20B e^{-I(L)}\), since the ratio in the bounds is at most \(3/8\). The mirror-plane polydisk, spherical Cauchy reconstruction and outgoing flux proof in §§2–3 of **sp12-farfield** now apply with \(e^{-I(L)}\) in place of \(e^{-3b_*/4}\). These steps use only the bound on this patch. In particular the actual difference satisfies
\(\sup_{B_r(Y_0)}|\Re\mathcal W|\le M_{\rm path} e^{-I(L)}\).
Hence \(\mathcal E^2\le\mathcal C e^{-2^{-J} I(L)}\), proving (FJ3) with \(L=\min_n L_n\). If the integral is infinite, every normalized coefficient vanishes on the patch and the same conclusion holds with right side zero.

## 3. A cumulative inequality using finite geometric remainders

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

### A single polynomial cap at each good dyadic order

Here are details relating the finite residuals to the cap argument of **cost7-rate** (R4)–(R6). Its needed analytic cap bounds are proved in **A real projected jet at the exact sector threshold**, §§2–3, equations (A3)–(A6) in the assembled **review-budget** text. Neither the construction of the caps nor the comparison on a positive real box uses vanishing of the mirror rows. Only the fixed final polynomial and its shrinking disks are needed here.

Take a good order \(n=2^j\ge B_0 C_n^8\), with \(B_0\) a sufficiently large fixed constant. Let \(H_*=T_{n-1}H\), \(r_*=\delta_0/Q_n\) with fixed small \(\delta_0>0\), and \(\ell_b=2^{-b}r_*\), \(b\ge0\). On real \(|Y|\le\ell_b\), (FJ7) bounds
\[
             |H-H_*|\le C_n\delta_0^n 2^{-bn}
                         \le C e^{-c(1+b)n}.
\]
On complex \(|Y|\le4r_*\) one has the uniform estimate \(|H_*(Y)|\le C|Y|^2\). Indeed the quadratic term uses the fixed \(C^2\) bound. From (FJ7) by real ray limits and polarization the degree-\(k\) term, \(3\le k<n\), has unit complex ball norm at most
\(C_*^k C_n^{k+1}(k\log(e+k))^{k/2}\). After extracting two powers of \(|Y|\), the sum of these bounds on the indicated ball is at most
\[
    C C_n^3\sum_{k=3}^{n-1} k\log(e+k)
        \left(C_*'\delta_0
           \sqrt{\frac{k\log(e+k)}{n\log(e+n)}}\right)^{k-2}
                  \le C' C_n^3/\sqrt n .
\]
For the last bound take out one factor \(n^{-1/2}\) and sum polynomial losses against a geometric series. The good-order condition makes the result uniform.

In \(B_{\ell_b}(P)\cap\{a>H_*(Y)\}\) take the Dirichlet cap solution \(V_b\) with boundary data \(\widetilde V(a,Y)-\widetilde V(H_*(Y),Y)\), where \(\widetilde V\) is the finite reflection extension of **cost7-rate** §2. To recall why only the stated low-order bounds enter, on \(a<H(Y)\) take the three values at \(H+i(H-a)\), \(i=1,2,3\), with coefficients \(b_i\) solving \(\sum_i b_i(-i)^j=1\) for \(0\le j\le2\). This gives matching second jets in flattened coordinates, and the \(a\)-derivative of its Helmholtz residual on the lower side is bounded using only two derivatives of \(H\) and three of \(V\). The residual vanishes on the wall. The boundary data for \(V_b-\widetilde V\) and its equation right-hand side are therefore \(O(e^{-c(1+b)n})\). Small-ball coercivity and the barrier \(2-|X-P|^2/\ell_b^2\) give the same real supremum error on the cap.

After scaling by \(\ell_b\), the analytic graphs \(H_*(\ell_b Y')/\ell_b\) are uniformly small on a fixed complex ball, with Cauchy derivative bounds independent of \(b,n,C_n\). Thus the flat-face analytic estimate (A5) and the real-box interpolation in (A6) give for fixed \(c_0>0\) on \(|X-P|\le c_0\ell_b\) in \(\mathbb C^3\)
\[
         |V_b|\le C,\qquad |V_{b+1}-V_b|\le C e^{-c(1+b)n}.      \tag{FJ11}
\]
In the interpolation, the real box is fixed in the rescaled coordinates and strictly on the positive side of the common analytic graph, inside both real cap domains. The exponentially small real errors there and the bounded analytic extensions on the two comparable balls are exactly the hypotheses for (A6). No bound on the derivatives of the true graph at orders above \(n\) enters.

For completeness, the homogeneous coefficients of \(V_b\) through degree \(c_1 n\) converge as \(b\to\infty\) to the true jet at \(P\) for sufficiently small fixed \(c_1>0\). By Cauchy an order \(k\) difference on unit directions is at most \(C e^{-c(1+b)n}(C'/\ell_b)^k\). Choose \(c_1\) with \((c_1 n+2)\log 2\le c n/2\), increasing \(B_0\) first. For each fixed \(n\), all derivative differences through \(k+1\) for \(k\le c_1n\) are summable on the corresponding successively smaller balls, hence the derivatives of \(V_b\) through \(k+1\) are bounded there independently of \(b\), with constants allowed to depend on \(n\). Test the real Taylor polynomials of \(V_b,V\) at \(P+\ell_b X_*\) on a small fixed open box on the strictly positive side. The radial segments to this box are in the true fluid except at \(P\) by quadratic graph control. The real difference and the coefficient tails of degrees \(j\le k\) multiplied by \(\ell_b^j\) are \(o(\ell_b^k)\), by the chosen summability margin. Taylor remainders are also \(o(\ell_b^k)\). Comparing degrees successively gives equality on that open box, hence equality of homogeneous polynomials in all complex directions.

### Residuals and the boundary windows

Restrict \(\partial_x V_b\) to the complex mirror plane through \(P\). On a unit complex direction and a radius \(|z|\le c_2 r_*\), with \(c_2\) small, compare the Taylor coefficients of \(\partial_x V_0\) through degrees \(k<c_3 n\) with the true limiting ones, \(0<c_3<c_1/2\). The sum of absolute differences evaluated there is at most
\[
       C\sum_{k<c_3 n}\sum_{b\ge0}e^{-c'(1+b)n}
                                    (C''c_2 2^b)^k
                         \le C e^{-c'' n}.
\]
Indeed the extra Cauchy factor \(C/\ell_b\) from \(\partial_x\) is absorbed by reducing \(c\), since \(C_n\le (n/B_0)^{1/8}\). Take \(c_3\) small and then \(c_2\) small. The remaining high degrees of \(\partial_x V_0\) are bounded by the geometric tail using (FJ11) and \(C/r_*\). For a unit complex direction \((v_t,v_s)\) in the plane the true degree-\(k\) contribution is bounded by
\[
          \epsilon_n Q_n^k |z|^k
              (|v_t|+|v_s|)^k
                   \le\epsilon_n(\sqrt2\,c_2\delta_0)^k .
\]
Thus the bound on the entire indicated complex mirror disk is \(C(\epsilon_n+e^{-c n})\).

Take the positive boundary intervals
\[
           v\in [V_n,2 V_n],\qquad V_n=A_* Q_n^2,                 \tag{FJ12}
\]
with \(A_*\) a fixed sufficiently large constant. On them \(|\tau|\asymp r_*\) and \(|\tau|\le 1/(\sqrt{A_*}Q_n)\). Thus \(\tau e(\theta)\) lies in the last complex mirror disk for all \(|\theta|\le|\tau|/4\). By increasing \(D_1\) once for the quadratic bound on \(H_*\), the real wave disk with collar of width \(c'|\tau|^2\) is in the common fluid of the true chart and the cap, using (FS7). Choose \(A_*\) also to keep it inside the analytic ball and away from the outer rim. The real cap error in the collar is \(O(e^{-c n})\), since the extension equals the true solution there. Interior derivative estimates through order two lose only a fixed power of \(1/|\tau|\), absorbed by reducing \(c\) at good orders. The wave formula (FJ4) thus compares the actual continuation to that of the cap with exponentially small error. For the cap the analytic value in its complex ball agrees with the wave formula by continuation along the segment in the imaginary direction within that ball. Consequently
\[
           |F(\theta,iv)|\le C(\epsilon_n+e^{-c n})
                                 \qquad(|\theta|\le|\tau|/4).     \tag{FJ13}
\]
All estimates are uniform in angular order because the radius here is exactly that used in (FJ6).

Use the least of the available bounds in (FJ13) and \(10B\) as \(L(v)\) in (FJ6). On the \(n\)-th interval,
\[
              \log^+(10B/L(v))\ge
               c'\min(n,\log^+(1/\epsilon_n))-C' .
\]
Within each parity of the dyadic index \(j\) the intervals are disjoint by monotonicity of \(C_n\). Summing separately and taking half the sum gives
\[
            I(L)\ge c'' \mathcal J_N-C'' .
\]
Indeed the measure \(dv/(1+v^2)\) of a window is comparable to \(1/V_n\), \(\sum_j 1/V_{2^j}<\infty\) uniformly, and the bad orders omitted from (FJ8) cost at most
\(\sum_j B_0^{1/4}2^{-j/4}/j\) by \(2^j<B_0 C_{2^j}^8\). Applying §2 proves (FJ9).

## 4. Consequences and limits

If all prescribed rows vanish through order \(N-1\), the cost in (FJ8) is the full sum through \(\lfloor\log_2N\rfloor\). If \(\epsilon_{2^j}\le e^{-H}\) for all those orders with \(H\ge2\), it is at least the full sum through \(\lfloor\log_2\min(H,N)\rfloor\). In particular, with \(N'=\min(H,N)\), taking \(H=\infty\) for exact rows,
\[
           \mathcal E^2
              \le C'\exp\left[-\frac{c'}{C_N^2}
                                    \log\log(e^e+N')\right].       \tag{FJ14}
\]
Conversely a uniform positive discrepancy \(\mathcal E\ge e_*>0\) forces
\[
       \mathcal J_N\le c^{-1}\log(C/e_*^2),\qquad
       C_N\ge
        \sqrt{\frac{c'\log\log(e^e+N')}{\log(C'/e_*^2)}} .
\]
Increase \(C,C'\) for harmless bounded ranges. The entire sequence constraint can be substantially stronger. For instance a common upper envelope
\(C_n^2\le C_0 y(n)\log(e+y(n))\) with \(y(n)=\log\log(e^e+n)\) still forces \(\mathcal E\to0\) for \(N'\to\infty\), since the sum is bounded below, up to constants and an additive constant, by \(\sum_{j=3}^{\lfloor\log_2 N'\rfloor}1/(j\log j\log\log j)\), which diverges.

These conclusions allow the entire jet of the graph to vary. If both sign and Taylor tests are given, the larger of the two exponents can be retained, or their half sum as in (FJ10). A reflected-wall witness with the extra clearance and field data of (AF6) supplies a uniform lower discrepancy. Without that witness or any other lower bound one still obtains the stated upper estimates. A sequence with vanishing discrepancy need not be compact with any prescribed positive difference in materials. None of these bounds by themselves exclude a genuine exact match.


Use AGENTS.md to verify the above proof for the statement.