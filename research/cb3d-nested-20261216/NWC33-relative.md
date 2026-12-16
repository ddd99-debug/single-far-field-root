# NWC33-10. Relative characteristic capacity bound and the exact unpriced term in the general lower bound

Use NWC33-08 and 09 with fixed $M$, and the quantities $C_M,\ \mathcal L_M,\ E_*,\ c_T$ defined there. The critical cost for every geometry obeys
\[
 \frac{K_M(T)}T\ \le\ (1+o(1))\,a_T^2,\qquad
 a_T^2=\frac{C_M}{1+C_M\|c_T\|_{\mathcal L_M^*}^2}
  =\min_{\phi\in E_*}\big\{\mathcal L_M(\phi)+C_M|1-c_T(\phi)|^2\big\}.
                                                                         \tag{1}
\]
The dual norm uses the square root of $\mathcal L_M$ as the norm of a mode. The elementary minimization follows by projecting on the Riesz representative of $c_T$, also when $E_*=0$. In particular $a_T^2\log T\to\infty$ by NWC33-09. The estimate will be sharp, in relative error, under a weaker continuation property than the one used in NWC33-08. We give the lower bound without this assumption first, retaining the precise term whose elimination is missing.

## Upper bound by true auxiliary distributional solutions

Choose a minimizing mode $\phi$ in (1), depending on $T$. Thus $\|\phi\|=O(a_T)$ and $|1-c_T(\phi)|=O(a_T)$. Let $R=T+C$ contain the full propagation aperture and let $h_R$ be the capacitary potential for $M$ on that ball, as in NWC33-08. With $0<\lambda<1$ fixed, let $\xi_R=1$ up to $R$, zero past $R+\lambda T$, $|\nabla\xi_R|\le C/(\lambda T)$. Use the correction
\[
      \bar p g=(c_T(\phi)-1)h_R+
                            \xi_R(\bar p U_\phi^0-c_T(\phi)).
\]
Its total is the exact auxiliary solution throughout the control cones, hence it annihilates all controls by finite propagation. Only the originally prescribed plane is used in the pairing defining $K_M(T)$. The energy through $R$ divided by $T$ is $\mathcal L_M(\phi)+o(a_T^2)$ by NWC33-09 and finite dimensionality. On the transition annulus the gradient of the second term costs at most $O(\lambda a_T^2)+o_\lambda(a_T^2)$ in the scaled energy. Indeed the gradient of the continuation is controlled by (3) in NWC33-09, while the gradient of the cutoff costs $o_\lambda(a_T^2)$ by (4) there applied to $\phi/a_T$. Here $o_\lambda$ means convergence as $T\to\infty$ for fixed $\lambda$. The capacitary part contributes $(R/T) C_M|1-c_T(\phi)|^2$ in total and has no gradient inside the ball. Cauchy–Schwarz on the transition and then $\lambda\downarrow0$ prove (1). In particular these error estimates remain relative even when the macroscopic mean is unbounded.

## Lower bound for all pairs

Write $\delta_T=(K_M(T)/T)^{1/2}$. It is bounded above, and $\delta_T\ge c/\sqrt{\log T}$ by NWC33-07 and ellipticity. Use a minimizer $g_T$, the filtered field $U_T$ of NWC33-06, and put
\[
     q_T(y)=\frac{(\bar p g_T)(Ty)}{\delta_T},\qquad
     \varphi_T=\frac{\Pi_k((p+g_T)|_\Omega)}{\delta_T}.
\]
On every sequence of horizons there is a subsequence with
\[
 q_T\rightharpoonup q\text{ in }\dot H^1,\qquad
 \varphi_T\longrightarrow\varphi\in E_*.
\]
The first follows by the normalized energy. For the second, the bound on differentiated angular coefficients of NWC33-06 gives $D_{\lfloor a_1T\rfloor}(\varphi_T)=O(1)$: the only additive errors in that argument were superexponentially small, hence negligible also after division by $\delta_T^2$. Finite-dimensional injectivity bounds $\|\varphi_T\|$, and passage through every fixed partial sum proves the assertion on $E_*$.

Fix any complement $V$ in $E_k=E_*\oplus V$ and write
$\varphi_T=\varphi_{*,T}+v_T$ accordingly, so $v_T\to0$. Let $\mathcal U[v]$ be the formal coefficients from NWC33-06. For a sufficiently large fixed $a_2$ use the genuinely finite sum
\[
    R_T(y)=e^{-ikT d\cdot y}\,
             [P_{\le a_2 T}\mathcal U[v_T]](Ty)
\]
where $P_{\le L}$ selects the spherical harmonics of degree at most $\lfloor L\rfloor$. One has
\[
 \begin{split}
 1 &\ \ge\ \int_{\mathbb R^3}\nabla q^* M\nabla q
                          +\mathcal L_M(\varphi),\\
 d\cdot\nabla q&=0\qquad (|y|<1),\\
 c_T(\varphi_{*,T})-\delta_T^{-1}+R_T(y)&\ \longrightarrow\ q(y)
          \qquad\text{in local }L^2(0<|y|<1).                          \tag{2}
 \end{split}
\]
In the last line only the sum is asserted to converge.

For the first line use the free filtered $\widetilde q_T$ of NWC33-08 with this same extra normalization. Its local weak limit in $\dot H^1$ is $q$, and it tends strongly in local $L^2$ by compactness. On $0<a<|y|<b<1$ the two weak radiation profiles of $T D U_T(Ty)/\delta_T$ are given by
$ik(\sigma\hat y-d)b^\sigma(\varphi,\hat y)/|y|$, exactly as in NWC33-08. Here no extension property is needed: each fixed angular test uses only the finite coefficients in NWC33-05 and the limit belongs to $E_*$. After multiplication by the dephasing factor, the two phases are $kT(\sigma|y|-d\cdot y)$. They are asymptotically orthogonal both to each other and to any fixed test, by nonstationarity away from null rays, followed by density. Thus the lower bound for $\|\nabla\widetilde q_T\|_M^2$ on the annulus includes the energy of $\nabla q$ there as well as $(b-a)\mathcal L_M(\varphi)$. Apply the localized matrix bound (2) of NWC33-08 on a slightly larger annulus, and use weak lower semicontinuity for $\nabla q_T$ outside it. Collapse the margins and exhaust the unit punctured ball to obtain the first line of (2).

For the second line use the coefficients of $U_T$ on the same subannuli. The finite projection $P_{\le a_2 T}U_T(Ty)$ differs by a superexponentially small $L^2$ error from a homogeneous Helmholtz solution in scaled coordinates, by NWC33-05. After demodulating and dividing by $\delta_T$, the corresponding equation is
\[
            (2ik d\cdot\nabla+T^{-1}\Delta)w=0.
\]
The difference from $1/\delta_T+\widetilde q_T$ tends to zero in local $L^2$. To see this, approximate $\widetilde q_T$ in the angular variable by degrees at most $T$ with $O(1/T)$ error on the annulus, using its bounded gradient. The plane factor $e^{ikT d\cdot y}$ is approximated uniformly with exponentially small error at degree $C T$ by Taylor's formula. Their product is of degree at most $(C+1)T$ and $\delta_T^{-1}=O(\sqrt{\log T})$. Thus a fixed sufficiently large $a_2$ suffices. Test the displayed equation in distributions, subtracting the constant $1/\delta_T$. This proves the derivative assertion on the punctured ball and hence throughout the ball since $q\in H^1_{\rm loc}$. For the third line the same truncation estimate applies to the true continuation of $\varphi_{*,T}$ by NWC33-09: its centered fields have bounded local $H^1$ and the mean is $o(\sqrt{\log T})$. Subtract this part from the projected approximation to $U_T/\delta_T$ and use (4) of NWC33-09. The remaining truncated sum is precisely $R_T$.

## A sufficient condition for relative equality

Suppose one can choose $V$ such that **each mode of $V$ has a continuation by some finite-order angular distribution which is $L^2$ on a neighborhood of $d$ up to an atom at $d$**. There is no restriction on its other singular directions. This is a sufficient condition, not a premise of (2). It applies in particular when the continuation property of NWC33-08 holds.

Under the sufficient condition $R_T\to0$ in distributions on the punctured ball. Indeed the Taylor truncation of the plane times any fixed smooth compact test on a subannulus has angular tail $O(T^{-N})$ in $L^2$ for any fixed $N$ at a sufficiently large linear degree. This follows by first truncating the smooth test at degree $T$ and using the angular Laplacian to every order. The actual continuations in the finite-dimensional $V$ have at most polynomial growth by the finite orders of a basis of incident distributions. One can therefore remove the angular truncation in this pairing. The outgoing scatter of each basis vector tends to zero on a scaled annulus. The incident distribution is tested on the rapidly decreasing Fourier transform of the fixed test at $kT(d-\theta)$. This tends to zero with all fixed derivatives away from $d$, and has $L^2$ norm tending to zero near $d$. The contribution of an atom at $d$ is bounded on a fixed test and its coefficient tends to zero since $v_T\to0$. This proves the assertion.

It follows from (2) that $q$ is constant, say $b$, inside the ball and $c_T(\varphi_{*,T})-\delta_T^{-1}\to b$. Thus
\[
 \begin{split}
  1&\ge \mathcal L_M(\varphi)+C_M|b|^2\\
   &=\mathcal L_M(\varphi_{*,T})
           +C_M|c_T(\varphi_{*,T})-\delta_T^{-1}|^2+o(1)
       \ \ge\ a_T^2/\delta_T^2+o(1).
 \end{split}
\]
The argument applies on every subsequence, so
\[
                  K_M(T)/T=(1+o(1))\,a_T^2 .                           \tag{3}
\]
In particular in this case $(\log T)K_M(T)/T\to\infty$, a strict improvement over NWC33-07. This permits unbounded means in $E_*$ and distributions at other poles in the remaining space. It does not assert (3) when the uncontrolled sum in (2) persists. The determinant or dimension of $E_k$ alone gives no bound on that sum.
