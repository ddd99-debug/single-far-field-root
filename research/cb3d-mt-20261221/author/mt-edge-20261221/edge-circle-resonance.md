# The scalar missing row closes four degrees later

This calculation uses (AR3a),(AR4) of **../mt-20261221/airy-collar.md** and (B1)–(B5) of **arc-design.md**. The degree labels below are transverse polynomial degrees of the *field*, not orders of pressure derivatives. We use Taylor coefficients throughout. The actual physical interpretation of the local controls requires the remaining induction and profile estimates. The resonance calculation itself is finite linear algebra on jets of the specified analytic reference.

## 1. Scalar jet space and the reference graph

Keep the center, radius $b>0$, frequency one, $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$ and $M(a,u)=(u,a)$ used in (B1). Set
$$
                 z_0=u+ia,\qquad
 \lambda(a+u)=1-\frac{3}{4(b+(a+u)/\sqrt2)^2}
               =\sum_{v\ge0}\lambda_v(a+u)^v,\qquad
                    \lambda_2=-\frac{9}{8b^4}.                    \tag{C1}
$$
The reference has $e^{-i\theta}\sqrt\rho\,\mathcal T=V$ real. The average of the imaginary part after this same dephasing satisfies
$$
                        (\Delta_{a,u}+\lambda)Z=0                \tag{C2}
$$
when computed on a common reference domain. For a single smooth graph meeting the reference along the seam, the same identity holds on the formal physical jets before any material pullback. This follows by integration of (B1) on the periodic coefficient functions. It is not an assertion of common physical angular slices through the variable boundary. In the calculations below **zero trace of $Z$ on the reference sheet** is used for a reference solution, for an auxiliary linearized solution on the undeformed reference, or for the indicated mean of an additive pulse. It need not hold identically for the actual accumulated nonlinear field.

The reference wall has a meridian expansion
$$
              a=H_0(u)=h_3u^3+h_4u^4+h_5u^5+O(u^6).            \tag{C3}
$$
Indeed $V_2=\sqrt b\,au$, $V_3=0$ by the Cauchy data of (AR3a) and the equation. Put $R^2=u^2+a^2$ and define $P_j=\Im z_0^j,\ Q_j=\Re z_0^j$. Solving $\Delta V_4=-\lambda_0 V_2$, including the prescribed zero coefficient of $t^4$ at $x=0$, gives
$$
 V_4=-\frac{\lambda_0}{12}R^2 V_2
                 -\frac{\sqrt b\,\lambda_0}{24}Q_4,\qquad
                          h_3=\lambda_0/24 .                     \tag{C4}
$$
For the check, $Q_4=-t^4$ on $x=0$, $Q_4=u^4$ on $a=0$, and the added harmonic is symmetric. The second identity follows by the trace on $a=H_0(u)$. It is important to retain this cubic graph coefficient even though the curvature at the seam vanishes.

Take the rectangular pressure coordinates
$$
       i_k=[U^{k-1}]\partial_A Z(0,U),\quad k\ge1,
                        \qquad l_k=[t^{k-1}]\partial_x Z(0,t) .   \tag{C5}
$$
The first coordinates use (AR4), the second the physical frame. Let $Z$ be any scalar formal solution of (C2) vanishing on the reference wall. The $i_k$ are free formal Cauchy coefficients. Indeed after an analytic coordinate change the coefficient of the second normal derivative is nonzero, so the field through degree $k$ is determined by $i_1,\ldots,i_k$ by normal recursion, with no condition on these data. For actual auxiliary fields every finite list is realizable locally using an analytic polynomial choice of pressure and analytic Cauchy existence. In particular the result pertains to the unshifted reference in the initial linearized controllability step.

A change in $i_k$ with all lower $i$ fixed changes $Z_k$ by $b^{-k} P_k/k$ per unit. Here (AR4) gives $a=bA+O_2,\ u=bU+O_2$, and the leading changed homogeneous term is harmonic with zero trace on $a=0$. Since
$$
     l_k(P_k)=-k\cos(k\pi/4),\qquad l_k(Q_k)=k\sin(k\pi/4),
$$
we obtain
$$
           \frac{\partial l_k}{\partial i_k}
                      =-b^{-k}\cos(k\pi/4).                      \tag{C6}
$$
In particular a zero diagonal occurs exactly at $k\equiv2\bmod 4$.

## 2. Delayed coefficient at a zero diagonal

Take $j>0$, $j\equiv2\bmod 4$. Hold all data below $j$ fixed, vary $i_j$, and choose $i_{j+1},i_{j+2},i_{j+3}$ to keep $l_{j+1},l_{j+2},l_{j+3}$ fixed, using the nonzero diagonals. The change in $l_j$ is zero. Compute $l_{j+4}$ on this constrained line. We claim
$$
 \left.\frac{d l_{j+4}}{d i_j}\right|_{l_{j+1},l_{j+2},l_{j+3}}
  =-(j+4)\sin((j+4)\pi/4)b^{-j}\Lambda
         \left\{\frac1{12(j+1)(j+3)}-\frac1{180}\right\},
 \quad
       \Lambda=\lambda_2-6\lambda_0 h_3
               =-\frac9{8 b^4}-\frac{\lambda_0^2}{4}.            \tag{C7}
$$
The coefficient is nonzero for every $j>2$ under consideration and every $b>0$. No high-mode or large-radius approximation is used.

Normalize the change so $Z_j=P_j$. Notice $P_j$ is symmetric, and the change through degree $j+3$ must be symmetric. To see this, the right side of each homogeneous equation is symmetric by the preceding degrees and (C1). The odd part is harmonic and is killed by the zero diagonal-normal derivative imposed for the change. In particular $Z_{j+1}=0$ since this term is harmonic with zero trace on $a=0$ by (C3), and has zero $l_{j+1}$. The next term is
$$
      Z_{j+2}=-\frac{\lambda_0}{4(j+1)}R^2 P_j
                                -j h_3 Q_{j+2}.                  \tag{C8}
$$
Both terms are symmetric, and the second gives exactly the trace required by $H_0$. At degree $j+3$, the terms involving $h_4$ and $\lambda_1$ may be nonzero but do not enter the following degree, since $h_2=0$ and the potential starts at degree zero.

The equation at degree $j+4$ is
$$
          \Delta Z_{j+4}
                  =-\lambda_0 Z_{j+2}-\lambda_2(a+u)^2 P_j .
$$
Let $\phi=\arg z_0$. Use $\Delta R^p e^{i q\phi}=(p^2-q^2)R^{p-2}e^{i q\phi}$ to choose a symmetric particular solution. The radial multiples of $P_j$ make no contribution on $a=0$. The term from $Q_{j+2}$ in (C8) gives trace coefficient $\lambda_0 j h_3/(4(j+3))$. For the other term use
$$
 (a+u)^2P_j=R^{j+2}\left(\sin(j\phi)+
            \frac{\cos((j-2)\phi)-\cos((j+2)\phi)}{2}\right).
$$
Its contribution to the particular trace coefficient is
$$
  -\frac{\lambda_2}{2}
       \left(\frac1{12(j+1)}-\frac1{4(j+3)}\right)
                    =\frac{\lambda_2 j}{12(j+1)(j+3)} .
$$
The remaining contributions of the lower terms to the actual trace on $a=H_0(u)$ are $j h_5$ from $P_j$ and $-\lambda_0 j h_3/(4(j+1))$ from (C8). There is no second normal Taylor term from $P_j$ since it is odd in $a$. Adding gives the total trace error of the symmetric prolongation
$$
                     j\left(h_5+\frac{\Lambda}{12(j+1)(j+3)}\right).
                                                                    \tag{C9}
$$
At $j=2$ the reference itself, normalized by its nonzero coefficient of $P_2$, is a symmetric continuation with zero wall trace. Thus $h_5=-\Lambda/180$. At every $j$ in question the error must be removed by the negative of (C9) times $Q_{j+4}$, since $P_{j+4}$ has zero trace and the remaining harmonic is the only other choice. All terms except this multiple of $Q_{j+4}$ are symmetric, and the coefficient of $P_{j+4}$ makes no change to $l_{j+4}$. Multiply by $l_{j+4}(Q_{j+4})$ and the factor $b^{-j}/j$ for unit $i_j$ to obtain (C7).

## 3. Exact blocks for the initial and subsequent systems

For $j=26,30,34,\ldots$ the four consecutive rows
$$
   (l_{j+1},l_{j+2},l_{j+3},l_{j+4})
          \quad\text{on}\quad (i_j,i_{j+1},i_{j+2},i_{j+3})     \tag{C10}
$$
give an invertible matrix at prescribed lower data, entirely independent of $i_{j+4}$ and all higher data. To check this, solve the first three rows for the last three entries at any value of $i_j$ by (C6), then use (C7). At $j=26$, the first delayed coefficient uses $i_{26}$, which is a pressure coefficient of order $25$ in (C5), **above** the last imaginary pressure row of (B9). It is not frozen by the low equations. The formula differs by the Taylor factorial if the raw derivative is used.

At a physical solution with $W=O_{26}$ in (B1), the first average $\langle l_{26}(W)\rangle$ vanishes automatically. The averaged equation is (C2) on formal jets. The first possible homogeneous mean is harmonic with zero trace on the tangent plane by the actual zero wall and $W=O_{26}$. It is a multiple of $P_{26}$, which is symmetric. Thus the mean at $m=24$ in (B3) need not be added as an equation. This automatic assertion only concerns the indicated first mean at the physical zero.

For the initial system take the pressure rows (B9) with $L=24$, the two projected rows with the true constant mean removed from the second for $24\le m\le128$, and all means $\langle l_{m+2}(W)\rangle$ for $25\le m\le128$. At the unshifted algebraic center of **arc-low** §4 one can vary these $104$ means independently without changing the other physical linearized targets. Indeed prescribe $i_1=\cdots=i_{25}=0$ and use (C10) successively at $j=26,30,\ldots,126$ to choose $i_{26},\ldots,i_{129}$. Choose an analytic pressure polynomial extending this finite list and solve (C2) locally with zero trace on the reference sheet. Then
$$
              \delta\mathcal U=
                       i\, e^{i\theta} Z/\sqrt\rho
$$
is a genuine local Helmholtz solution with that Dirichlet trace. It has zero real dephased component and angularly constant imaginary dephased component. Hence all projected rows and the low pressure data are unchanged. It obeys the required zero low jets for a field increment in (B17), so the trial regular increment can be taken equal to this dephased field in the working tube for the ideal column. No displacement is required in this argument. There are only finitely many target polynomials, so one small tube of analytic existence suffices. Use zero target variations at the finite separated observations and the other working patches. In the finite-codimension argument of **arc-low** §4 the ideal columns are limits of the allowed auxiliary columns, by the same local density input and finite derivative accuracy, so a functional killing those columns also kills these mean directions. This calculation asserts the missing rank in that argument, not that an independent incident term may be kept in the physical material.

For a later block let $r=128,132,\ldots$ be the last already imposed degree $m$, and put $j=r+2$. A new scalar reference increment satisfying (C2) with exact zero trace on the reference can target $\langle l_{r+3}\rangle,\ldots,\langle l_{r+6}\rangle$ by (C10). If $i_1,\ldots,i_{r+1}$ of the increment merely tend to zero, they affect these four rows by $o(1)$, with the same statement on first parameter derivatives when those derivatives also tend to zero. The next coefficient $i_{r+6}$ can be unbounded with no effect on this last row. The increment of the already imposed row $\langle l_{r+2}\rangle$ is also $o(1)$ by (C6). This only describes the scalar increment, and does not constrain the pre-existing mean of the accumulated physical solution, which has a variable wall. All the previously imposed means must stay in the actual induction.
