# N94. The actual frequency family, the whole outer trace and the shell

Work with N92 and scalar product conjugate-linear first. Use the complex frequency $s$ in either open half-plane, choosing the outgoing fundamental solution above and incoming below, and write
\[
  w_D(s)=1-p_s^{-1}U_D(s),\qquad h_D(s)=e^{-isz}q_D(s)\,dS_D,\quad
  C_D(s)=\int h_D(s).
\]
Here $U_D(s)$ is the *actual* exterior Dirichlet solution with the full unit plane, extended by zero. In particular $w_D(s)=1$ in $D$ and $L_s w_D(s)=h_D(s)$ globally. The full real three-dimensional energy norm of $w_D(s)$ is finite off the real line as in N92. For the lower case one uses $r+z$ at infinity instead of $r-z$. A superscript $+$ or $-$ denotes the respective real-axis limits.

### The Hilbert space of the active unit plane

Let $\mathcal C_D$ be the closed complex linear span of $\nabla w_D(s)/s$ over **both** half-planes in $L^2(\mathbb R^3)^3$. Then these vectors have Gram kernel
\[
  \frac{m_D(s)-\overline{m_D(t)}}{s-\bar t},\qquad
  m_D(s)=-C_D(s)/s .
\]
Indeed test the two equations against each other and eliminate the common drift form. The cross terms integrate as in N92, with additional exponential decay for opposite ends. For opposite choices and $s=\bar t$ the formula is read by continuity. In particular it gives the Schwarz symmetry across the cuts and $m_D$ is Herglotz on the upper half-plane. This works because the trace is exactly one for each frequency, and because $L_s$ has no drift-independent mass perturbation.

The correspondence to $g_s(t)=1/(t-s)$ is unitary onto $L^2(d\mu_D)$, with
\[
       d\mu_D(t)=\operatorname{cap}(D)\,\delta_0+
                   \|F_D(t)\|^2\,dt/(16\pi^3).
\]
Here capacity is the Dirichlet energy of the exterior harmonic equilibrium potential (Newton kernel $1/(4\pi r)$). The density follows by the flux identity of N92 applied to $w_D$, or the optical identity and $C_D^+(t)=-F_D(t;d)$. The residue at zero follows from the exterior Laplace problem and analyticity there on each determination; there is no other singular mass. To see that the linear coefficient vanishes, take $s=iY$, $Y>0$. Then $w_D$ is real and between zero and one by the maximum principle and decay at infinity. Its gradient energy equals $C_D(iY)$, by the real drift equation and vanishing remote flux of $w_D^2$. Testing the same equation with a compact smooth cutoff equal to one near $D$, and moving the derivatives to that cutoff, gives $C_D(iY)=O(1+Y)$. Thus $\Im m_D(iY)/Y\to0$. This proves the Gram formula for $g_s$ by Herglotz representation. They span densely since vanishing of both Cauchy transforms implies vanishing of the measure: take their difference to obtain the Poisson convolution and pass to the boundary against compact smooth tests. Integrability with weight $(1+|t|)^{-1}$ follows from Cauchy–Schwarz for a vector times $d\mu_D$.

### Projection of all shell states

With $W,h$ as in N92 set
\[
      b(s)=\langle h,1-w_A(s)\rangle .
\]
Testing the two equations in the exterior of A and using the zero trace of $W$ gives
\[
      \left\langle\nabla W,\frac{\nabla w_A(s)}s\right\rangle
                        =\frac{b(s)}{k-s}.
\]
In particular $b^\pm(k)=0$ for **all** shell states. If $f$ corresponds to the projection of $\nabla W$ onto $\mathcal C_A$, the jump of this Cauchy transform is $2\pi i\bar f\,d\mu_A$ as a distribution. There is no mass at zero since $b$ is regular there. At real $t\ne0$,
\[
 b^+(t)-b^-(t)
    =\frac{it}{8\pi^2}\langle E_h(t),F_A(t)\rangle .
\]
To verify this, apply Green's formula to $p_tT_t h$ and $U_A^+(t)-U_A^-(t)$, conjugating the former. Both vanish on A. The plane cancels, and only the outgoing coefficient $F_A(t)$ of the second factor contributes to the flux against the conjugated outgoing field. This proves the identity with the indicated sign. It follows that
\[
 \|\operatorname{proj}_{\mathcal C_A}\nabla W\|^2
   =\int_{\mathbb R}
       \frac{t^2\|\Pi(t)E_h(t)\|^2}{16\pi^3(t-k)^2}\,dt .
\]
Thus the strict loss in N92 measures the component outside this entire frequency family. Meanwhile $\nabla W\perp\mathcal C_B$ since each generator vanishes in $B$.

### What matching forces at the designated frequency

If the match is real, take $\phi=U_A^+(k)|_\Omega$. Then $W=w_B^+(k)-w_A^+(k)$ and
\[
 \nabla W=\lim_{\eta\downarrow0}
       (\nabla w_B(k+i\eta)-\nabla w_A(k+i\eta))
       \quad\text{strongly in }L^2 .
\]
Local convergence is analytic. Outside a fixed ball the difference has the form $e^{is(r-z)}a_s(\hat x,1/r)/r$, where $a_k=0$ and $a_s$ and its first angular and reciprocal-radius derivatives are $O(\eta)$ uniformly by compact layer expansion. The symbol derivative terms are square integrable with squared norm $O(\eta^2)$. For the phase derivative use $|\hat x-d|^2=2(1-\hat x\cdot d)$ and integrate first in $r$ against $e^{-2\eta r(1-\hat x\cdot d)}$ to get $O(\eta)$. Consequently $\nabla W$ is in the closed span of **both** spaces, orthogonal to $\mathcal C_B$, but not in $\mathcal C_A$ by N92.

For this state $b^{+\prime}(k)=\|\nabla W\|^2/k=2k\|\phi\|^2$, since $\nabla w_A^+(k)=-\nabla W$ in the shell interior. Equivalently if $v=\partial_t(F_A-F_B)|_k$ is the derivative of the full scattered coefficients with the specified plane varying only by frequency and $F=F_A(k)$, then
\[
             v(d)-\frac{ik}{8\pi^2}\langle F,v\rangle
                     =2k\|\phi\|^2>0 .
\]
Indeed $b^{+\prime}(k)$ is the boundary pairing of $\bar q_B(k)$ with the exterior derivative of $U_A-U_B$. This derivative is a homogeneous outgoing solution with coefficient $v$, since the difference vanishes in the exterior at $k$ (or differentiate a compact-source representation there). Green pairing with $\overline{U_B}$ gives the displayed formula: the incident contribution at infinity is $-v(d)$ by the outgoing representation, while the two scattered terms give $ik\langle F,v\rangle/(8\pi^2)$. Thus a pure matched zero of the whole column must be simple. This last local derivative computation can also be done directly on the two domains.

The strict loss and the strong difference limit are not contradictory. Orthogonal projection off $\mathcal C_B$ need not carry $\mathcal C_A$ into itself. Nor do the two generators have finite individual boundary norms. A smooth extra illumination is invisible to the compact difference limit if one also varies both inputs together with it where such analytic variation is legitimate. The **individual** Gram kernel here uses the actual pure plane. Replacing only its label while retaining the kernel is invalid. For example, in the mixed R998 problem, demodulating the total after adding a compact-belt smooth correction and analytically varying the frequency of the added waves gives growth along forward rays at $s=iY$ for a nontrivial band in general, not the assumed pure outgoing representation.
