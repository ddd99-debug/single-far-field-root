Run_id: 20261219T134140Z_0dc309028ece. Statement: Assume precisely the corrected central inputs stated in Lemma 1. The conclusions of Lemmas 1–3 are part of this result, with the finite tests in Lemma 2 taken only in the continuous real-linear dual of the real trace space. Fix the two bands of Lemma 2, any prescribed $k>0$ and real unit d. For every sufficiently small fixed neighborhood of the seed spheres, any fixed nonnegative integer m and any motion budget $\varepsilon>0$, there are constants $c_*,C_*>0$ such that **for each finite $S>0$** one can choose a smooth initial density $f_0=m_1P+i m_2 Q$ with both real polynomials nonzero, a real polynomial phase in $\mu$ with $C^1$ coefficients in s and $\phi_0=0$, and a $C^1$ family of two strictly nested real analytic axial walls in that neighborhood for $0\le s\le S$. Both materials are bounded nonempty path-connected open sets, each with compact connected embedded one-sided complete smooth wall and connected own exterior. For
\[
 I_s=p+e^{-s}\mathcal H(e^{i\phi_s}f_0),\qquad
 p=e^{ikd\cdot x},\qquad
 V_\mu=e^{ik\mu z}J_0(k\rho\sqrt{1-\mu^2}),\quad z=d\cdot x ,
\]
the two exterior Helmholtz totals have zero traces on their respective complete walls and Sommerfeld outgoing scattered fields with identical complex far coefficients in $e^{ikr}/(4\pi r)$ convention on all of $S^2$. Equivalently the inner total vanishes on the entire outer wall. The sum of the integrated $C^m$ speeds of the two parametrized walls can be made less than $\varepsilon$. Moreover
\[
                       c_* e^S\le\|f_0\|_1\le C_* e^S.               \tag{20}
\]
The normalization of k in (17) before scaling is the unit-frequency one. The lower bound applies to any exact endpoint inside the chosen neighborhood with the displayed form of incidence. The constructed terminal diffuse fields do not tend locally to zero as S increases. These are finite-time paths with data allowed to depend on S, not one infinite path. There is no conclusion resolving CB for pure incidence.. Proof:
# A two-band phase path for any prescribed finite time, conditional on the corrected central estimates

This is a local result for mixed incident waves. Its hypotheses include the historical C095 estimates specified below. No assertion of pure-plane nonuniqueness is made.

# Lemma 1. Differentiating the actual section with a fixed loss of width

## statement
Use the following historical inputs as hypotheses throughout this manuscript. In the repository ddd99-debug/single-far-field-root at commit 1373d06f57b2c1befb27d01acbba505819c1a408 the corrected source is research/cb3d-nested-20261216/baseline/refs/C095-blob.txt, Git blob aad2488611d5e0b451474284eecbd49bc3db2687. D0949 is research/cb3d-20261213/workspace/resume-forward-aperture-07.md. We specify the estimates used, including the estimates behind the continuous section. The statement is conditional on these analytic and numerical inputs, not on differentiability of that section.

Normalize $k=1$, $d=e_3$, $p=e^{ix_3}$. Use $r=|x|$, $z=x_3$, $\rho=(x_1^2+x_2^2)^{1/2}$, Legendre polynomials $P_l$, spherical Bessel and Neumann functions $j_l,y_l$, $H_l=j_l+i y_l$.
The concentric radii are
\[
 T=(-15+\sqrt{160\pi^2-375})/4,\quad a=-\pi+\sqrt{\pi^2+T},
 \quad b=a+2\pi .
\]
The parameter $\lambda=(u,\chi)$ runs on $[.08,.09]\times(\mathbb R/2\pi\mathbb Z)$, $\zeta=u+i/10$ and
\[
 q_0(\lambda)=e^{i\chi}\big[-iH_0(a)j_0(r)-i\zeta H_3(a)j_3(r)P_3(z/r)\big].
\]
Use the real Banach space of complex incident fields
\[
 X_L=\left\{g=\sum g_l(2l+1)!!\,j_l(r)P_l(z/r):\ \sum |g_l|L^l<\infty\right\}
\]
with this last sum as norm. Choose the meridian widths first and then L sufficiently large, as in Module II (larger than three times the required complex spatial bound with margin). All restrictions below are on the resulting fixed spatial compact sets. Use the weighted axial trace space $\mathcal A_h$ with squared norm $\sum_l e^{2hl}(1+l)^{1/2}|(f,Y_{l0})|^2$, $Y_{l0}=\sqrt{(2l+1)/(4\pi)}P_l$. Regard complex traces as real spaces.

* **Continuous section and winding.** Modules I.K and II §§1–5, in particular lines 1631–1648 of the corrected source, give a continuous choice $x(g,\lambda)=(\Phi,Q,c)$ for $\|g-q_0(\lambda)\|_{X_L}<r_0$ with a uniform radius. The two complete walls are the revolutions of the images under the same holomorphic meridian map $\Phi$ of the circles of radii Q and 1. The real axis of the meridian is the propagation axis, $\Phi$ respects complex conjugation, Q is real near $a/b$, and $c\in\mathbb R^2$. Write $D_\lambda c=c_1 D_1(\lambda)+c_2 D_2(\lambda)$ for the two regular incidence controls of degrees one and two, continuous in a fixed finite-dimensional space. Explicitly $D_j=e^{i\chi}\gamma\zeta j_j(r)P_j(z/r)/[\alpha v(j_j(b)-E_j j_j(a))]$ for $j=1,2$, with $E_j=H_j(b)/H_j(a)$ and $\gamma,\alpha,v$ as below. The physical residual is
\[
 {\cal F}_\lambda(x,g)=e^{-i\chi}\{(g+D_\lambda c)|_B-E[(g+D_\lambda c)|_A]\}
\]
in the circle coordinates, where E is the genuine outgoing inner-exterior Dirichlet propagation to the outer wall. It vanishes identically at the selection. For a local g the expression uses its restrictions and the associated outgoing solution in the full exterior. For entire g it is the actual outer total trace up to the phase. The selection is uniformly near $(bw,a/b,0)$, equal to it at $q_0$, and can be taken as close as desired by shrinking the input neighborhood. The walls are strictly nested embedded analytic spheres of revolution bounding ball-like materials. The map norm on $e^{-h}<|w|<e^h$ is the maximum sup norm of $(w\partial_w)^j\Phi$, $0\le j\le12$. Add $|Q|+|c|$ to form the product norm $|\cdot|_h$. The selection is bounded with positive width margin and continuous at every slightly smaller width. The available widths exceed $\max_Q\log(1/Q)+\sigma_*$ for a fixed $\sigma_*>0$. For $g_\lambda=(1-t)q_0(\lambda)+tp$, the two real controls satisfy $c(g_\lambda,\lambda)=t C(u)(\cos\chi,\sin\chi)^t+O(t^2)$ uniformly, with $\det C(.08)>0>\det C(.09)$. The historical solution uses the actual shell flux to kill the remaining real constant after projection.
* **Width loss for the residual.** By the geometric Taylor bound of Module I.J §3 and Module II §§2–5, at fixed interior widths h and small fixed $\delta>0$ the residual has bounded first derivatives and a uniform quadratic Taylor remainder from the h norm and $X_L$ to $\mathcal A_{h-\delta}$. Here and throughout take widths in the safe interval and real parameters sufficiently close. This uses local bounded holomorphic dependence at reduced width for the geometry, with modulus variation in a disk of size proportional to the loss, and bounded linear dependence on the local incident field. The fixed spatial margin in Module II supplies the same bounds for general $X_L$ inputs.
* **All-mode inverse at the selected solutions.** Use R1–R9 and J3–J5 of Module I with the J1 correction and the full-input extension of Module II. At width $h'=h-\delta$ put $\sigma=h'-\log(1/Q)$. Write $c_A,c_B$ for the material-outward pressures of the total for $g+D_\lambda c$ multiplied by $e^{-i\chi}$, and $F_j$ for the phase-normalized residual response to $D_j$. In R2 write $f=R f+\zeta S f$ with both coordinates real, and put $J_B f=S f-(S c_B/R c_B)R f$. The multiplication and division here are bounded in the indicated widths. The map
\[
 (v_A,\xi)\mapsto P_{\ge1}\,m J_B[E(c_A v_A)-\textstyle\sum F_j\xi_j]
\]
is a bounded real isomorphism from real $\mathcal A_\sigma\times\mathbb R^2$ to the real nonconstant part of $\mathcal A_{h'}$ with uniform inverse, where m is the nonzero scalar $v\alpha/\gamma$ of R7 with $v=1/10$, $\alpha=-1/(ab)$ and $\gamma=-1/a^2$. The corresponding full R9 recovery of the outer normal component is bounded in real $\mathcal A_{h'}$. This is the deformed propagation with the variable modulus weights, not a fixed truncation. The corrected J3–J5 normal-to-chart reconstruction has product norm at $h'-3\delta$ bounded by $C_\delta$ times the two normal norms. All statements concern axes included.

Then, at fixed $\lambda$, the actual selection is continuously Fréchet differentiable in the real variable g at sufficiently reduced fixed width, locally uniformly on the compact seed family. In particular
\[
                    D_g c(g,\lambda) D_\lambda=-I_2.                \tag{15}
\]

## proof
First verify the left estimate that will be used, since a right inverse for an iteration alone would not give it. At an exact zero the derivative in chart and control variables, applied to an increment with normal displacements $v_A,v_B$ and control increment $\xi$, is
\[
 r'=-E(c_Av_A)+c_Bv_B+\sum F_j\xi_j .
\]
Indeed differentiating the inner trace gives minus pressure times displacement for the outgoing shape variation. The inner tangential derivative of the total is zero. Evaluating at the moving outer points gives the second term, and the tangential term there vanishes precisely because the full residual is zero. This calculation follows by pullback under smooth compactly supported wall motions and differentiability of the inverse exterior variational problem, as in R10. All controls of the chart are real. Apply the R8 inverse to $-P_{\ge1}mJ_B r'$ to recover $(v_A,\xi)$, then use
$ v_B=R[r'+E(c_Av_A)-\sum F_j\xi_j]/R c_B$.
It is crucial to use the negative of the correction right side when recovering the derivative.

The chart increment is unique from the two normal components. For an increment $\Xi$ put $f(w)=\Xi(w)/(w\Phi'(w))$ on a safe smaller annulus, where closeness to $bw$ bounds the derivative away from zero. With $B_n,A_n$ the real even Fourier coefficients of $v_B/|\Phi'|$ at 1 and $v_A/(Q|\Phi'|)$ at Q, the real part of f on the two circles has these respective data with $\dot Q/Q$ subtracted on the inner circle. Thus $f_0=B_0$, $\dot Q=Q(A_0-B_0)$, and for $n\ge1$
\[
 f_n=2(B_n-Q^n A_n)/(1-Q^{2n}),\qquad
 f_{-n}=2(Q^n A_n-Q^{2n}B_n)/(1-Q^{2n}).
\]
The coefficients are real by conjugation symmetry, so there is no free imaginary constant. The J5 estimate uses the reduced width including the extra loss for the twelfth derivative. Consequently there is a bounded reconstruction $P_x$ on residuals at $h-\delta$, into product width $l=h-4\delta$, satisfying $P_x{\cal F}_x\Delta x=\Delta x$ at the lower width for chart increments at width h. No surjectivity of the unprojected derivative has been assumed.

Take a still available width $h+\rho_0$ with $\rho_0>4\delta$. For two selected solutions at the same $\lambda$, put $d_x=|\Delta x|_l$, $d_g=\|\Delta g\|_{X_L}$. Hadamard three-lines on the logarithmic strip applied to each derivative of the map difference gives
\[
 |\Delta x|_h\le C d_x^\alpha,\qquad
       \alpha=\rho_0/(\rho_0+4\delta)>1/2
\]
using the bounded wider norm and also bounding scalar increments. Subtract the two exact residuals and apply the reconstruction at the first point. We get
\[
 |\Delta x+P_x{\cal F}_g\Delta g|_l\le C(d_g^2+d_x^{2\alpha}).
\]
Continuity at width l allows absorption, giving $d_x\le C' d_g$, and hence a remainder $O(d_g^{2\alpha})$. All constants can be uniform on a neighborhood of any compact set of interior inputs and parameters by the stated uniform bounds and continuity at the compact set. In particular there are uniform radii for a finite cover of the seed cylinder. The derivative is continuous in operator norm in g: unit-direction difference quotients at step r have error $O(r^{2\alpha-1})$ uniformly and vary with g at most by $2C'd_g/r$ for fixed r. This also supplies uniform continuity in g in these neighborhoods, with $\lambda$ held fixed. We do not differentiate in $\lambda$. Finally changing g by $D_\lambda\xi$ has the same first residual effect as changing c by $\xi$. The left inverse just proved gives (15).

# Lemma 2. Phase control of the full trace and its failure with frozen walls

## statement
Keep the hypotheses of Lemma 1. Fix two nonempty open intervals $J_1,J_2$ with disjoint closures compactly in $(0,1)$. With $V_\mu=e^{i\mu z}J_0(\rho\sqrt{1-\mu^2})$, use $\mathcal H f=\int_{-1}^1 f(\mu)V_\mu\,d\mu$. This is spherical density $f(\omega_3)/(2\pi)$ for surface area measure. Take $m_j$ positive real analytic inside its interval and smoothly flat at the endpoints, extended by zero outside, for example $\exp[-1/((\mu-l_j)(r_j-\mu))]$ inside $(l_j,r_j)$.
Then the real space of fields $\mathcal H(m_1 P+i m_2 Q)$ with P and Q real polynomials is dense in $X_L$. For any such density $f_0$ nonzero on both bands, and any phase $\phi$ real analytic on a common connected open interval containing their closures, the real directions $i\mathcal H(\psi e^{i\phi}f_0)$ with real polynomial $\psi$ are also dense.

There are actual zero-control roots of the section for $t(p+\mathcal H f_0)$ with $0<t<1$ fixed and such a density. Every such root sufficiently close to the seed family initiates a genuine positive-length $C^1$ path with incidence $p+e^{-s}\mathcal H(e^{i\phi_s}f_0)$, $\phi_0=0$, polynomial real phases, and two moving complete zero walls. With those walls fixed instead, every finite family of continuous real-linear trace functionals $\ell_1,\ldots,\ell_N\in Y^*$ can be matched in the differentiated equation using a real polynomial phase velocity, but no bounded real phase velocity solves its full trace. Here $Y=L^2_{\rm ax}(\partial B;\mathbb C)$ is regarded as a real space and $Y^*$ denotes its continuous real-linear dual. Specifically, there exists a single real polynomial $\psi$ with $\ell_j(i\mathcal B(\psi f_0))=\ell_j(\mathcal B(f_0))$ for each of the N prescribed functionals.

## proof
The latitude average of the plane-wave expansion and the addition theorem give
\[
 V_\mu=\sum_{l\ge0}\frac{(2l+1)i^l P_l(\mu)}{(2l+1)!!}
                   \big((2l+1)!!j_l(r)P_l(z/r)\big)
\]
(see DLMF 10.60.7). On compact complex parameter sets the Legendre recurrence bounds the polynomials by $C^{l+1}$. Thus this is an entire $X_L$-valued map for each previously fixed L. For any real continuous functional m on $X_L$, put $Z(\mu)=m(V_\mu)-i m(i V_\mu)$ on real arguments. This is the restriction of an entire function since $m(\cdot)-i m(i\,\cdot)$ is complex linear. Annihilation of the first space forces $\Re Z=0$ on $J_1$ and $\Im Z=0$ on $J_2$ by polynomial density. Hence both vanish identically by real analyticity. Legendre orthogonality recovers each complex basis coordinate under the complex linear functional, so m vanishes. For the tangent space, annihilation gives
$\Im(e^{i\phi} f_0 Z)=0$ on both intervals. Apply the same argument to the imaginary and real parts respectively of $e^{i\phi}Z$ on nonempty subintervals avoiding zeros. Real analyticity on the common interval is essential. Hahn–Banach proves both claims.

Fix t small. The endpoint control loops at $g_\lambda$ in Lemma 1 have windings $+1,-1$, with a uniform nonzero boundary margin for this t. There exists $\eta_t>0$ such that any continuous $X_L$ perturbation of the whole cylinder of sup norm below $\eta_t$ stays inside the section and preserves these windings, by compactness and straight interpolation. Approximate a real basis of the finite-dimensional span of the seed fields by the first space above. Using the same continuous real coefficients with factor $1-t$ gives a density $P_\lambda^0$ of the required type approximating $(1-t)q_0(\lambda)$ after applying $\mathcal H$. Ensure neither band's polynomial vanishes identically by adding a fixed small nonzero higher degree term to each unused top degree. Take the total perturbation below $\eta_t$. The control at $tp+\mathcal H P_\lambda^0$ must be zero somewhere, as a nonvanishing cylinder would identify the windings. Divide the entire zero-wall solution by t at this root, obtaining $f_0=P_\lambda^0/t$. The scattered field remains outgoing. Exterior uniqueness for the outer obstacle identifies the scattered fields outside it. All observation directions are included.

At such a root (15) and tangent density give two polynomial phase velocities whose incidence columns under $D_gc$ form a real basis of $\mathbb R^2$. At fixed $\lambda$ solve
\[
 c\left(tp+t e^{-s}\mathcal H\left(f_0\exp(i(\theta_1\psi_1+\theta_2\psi_2))\right),\lambda\right)=0
\]
by the ordinary real implicit function theorem near $(s,\theta)=(0,0)$. The physical walls are supplied by the selected solution for the actual incident input, not evolved from only a formal velocity. Analytic widths of the chart after the loss ensure $C^1$ dependence in every fixed real smooth norm.

For the frozen-wall assertion the seed order-zero shell spectrum at 1 is a doublet. Indeed the radial reduction is $-\partial_r^2+l(l+1)/r^2$ on $(a,b)$ with Dirichlet endpoints. In degree zero the second eigenvalue is 1, and in every positive degree the second is strictly higher. In degree three the solution $j_3(r)y_3(a)-y_3(r)j_3(a)$ vanishes at b, by the spherical Bessel recurrence with $b-a=2\pi$, $ab=T$ and $2T^2+15T+75-20\pi^2=0$. Hence it is the first. The first eigenvalue increases strictly in degree by potential comparison. This leaves exactly three lower axial values and two at 1. These facts on the seed also appear in R315. By min–max after a small axial diffeomorphism a fixed isolating cluster still has rank two. The matched total has independent real and imaginary parts on the shell, since on the positive axis at infinity it is $e^{iz}+o(1)$ by Riemann–Lebesgue and outgoing decay. Any real dependence there or decaying real combination would contradict this sinusoid, by analytic continuation from the shell. Thus the real and imaginary quadratures exhaust the cluster. This argument also works for integrable zonal densities.

Write $\mathcal B(g)=U_A[\mathcal H g]|_{\partial B}$, with $U_A[I]$ the physical total for the indicated entire incident field. If $\mathcal B(g)=0$ and $g\in L^1$, both quadratures restrict to the same shell eigenspace and decay on the positive ray. They must be zero by the preceding argument and continuation. The entire incident wave is therefore outgoing outside a ball and hence zero by entire outgoing uniqueness. Injectivity of Fourier transform on finite measures gives $g=0$. The linear trace response to a local input is continuous from $X_L$ by restriction and exterior Dirichlet propagation. Put $y=\mathcal B(f_0)$ and $T\psi=i\mathcal B(\psi f_0)$. For $\Lambda z=(\ell_1(z),\ldots,\ell_N(z))$, the values $\Lambda T\psi$ over real polynomials form a real linear subspace of $\mathbb R^N$, hence a closed set. The previously proved density of the incident phase directions with $\phi=0$ and continuity of the trace response imply $\Lambda y$ lies in this subspace. This proves simultaneous exact equality for these finitely many real-linear functionals. But an exact full-trace solution with fixed walls would give $\mathcal B((1-i\psi) f_0)=0$ with $|1-i\psi|\ge1$ for real $\psi$. This is impossible even for bounded measurable velocities. In particular the single nonlinear observation $z\mapsto\|z-y\|_Y^2$ cannot be matched. The same reasoning applies at any point of a path in that window, with $f_0$ in the test replaced by the current phased density and with the corresponding phase-direction density theorem.

In particular for fixed walls the full dual estimate with a finite phase bound and no shape term fails. Indeed the image of the real $L^\infty$ ball by $\psi\mapsto i\mathcal B(\psi f_0)$ is weakly compact in the real trace space by weak-star compactness and the integrable kernel pairings. Separation from $\mathcal B(f_0)$ supplies real rows violating the proposed bound for every finite radius. Taking a sequence with radii tending to infinity and normalizing the target pairing to one gives phase tests tending to zero. This frozen-wall countertest is not an obstruction after allowing real shape motion.

# Lemma 3. What changes in the full moving-wall test

## statement
At a zero-control point in this section with raw input $g=t(p+e^{-s}\mathcal H f_s)$, $f_s=e^{i\phi_s} f_0$, take a phase real analytic across the two bands as in Lemma 2. Use the pressures $q_A,q_B$ of the actual total after division by t, material normals, $Y=L^2_{\rm ax}(\partial B;\mathbb C)$ as a real space, and $X$ the product of the two real axial $H^m$ velocity spaces on the walls for any fixed nonnegative integer m. Write
\[
 L(v,w)=-E(q_Av)+q_Bw,\qquad {\cal B}_\mu=U_A[V_\mu]|_{\partial B}.
\]
Here L denotes a shape map, separate from the input radius in $X_L$. For a differentiable exact path with physical normal velocity $e^{-s}(v,w)$ and $\psi=\partial_s\phi_s$ the equation is
\[
 L(v,w)+i{\cal B}(\psi f_s)={\cal B}(f_s).                          \tag{16}
\]
Also, with $T_d=(\nu_A\cdot d,\nu_B\cdot d)$,
\[
              LT_d=ik e^{-s}{\cal B}((\mu-1) f_s),                  \tag{17}
\]
where $k=1$ in normalized coordinates. For any real row $\ell\in Y^*$ set $Z_\ell=\ell({\cal B}_\mu)-i\ell(i{\cal B}_\mu)$, $W_\ell=e^{i\phi_s}Z_\ell$, $D_\ell=\int|\Im(f_0 W_\ell)|$, $N_\ell=\int|f_0 W_\ell|$.

At each such point there are finite constants depending on the point, m and a fixed sufficiently small common symmetric complex neighborhood $\Omega$ of the interval spanning the bands, with
\[
  \sup_\Omega |W_\ell|\le C(\|L^*\ell\|+D_\ell),\qquad
  |\ell({\cal B}(f_s))|\le C'(\|L^*\ell\|+D_\ell).                  \tag{18}
\]
The shape term can be restricted to velocities fixing the inner axial centroid if the phase is free. These are actual estimates for all rows, not uniform estimates towards a pure endpoint.

## proof
The real shape derivative follows as in Lemma 1, with vanishing tangential terms on the exact walls. The incident derivative is $e^{-s}\mathcal H((i\psi-1)f_s)$, giving (16). The trace operator E between separated smooth walls is smoothing on real spatial Sobolev scales by the exterior Dirichlet solution operator and interior regularity. In particular its $L^2$ boundedness onto the separated wall follows also by pairing with exterior Dirichlet Green kernels whose source points stay on that compact wall: their wall normal derivatives are uniformly smooth by smooth dependence of the free sources away from the inner wall and smooth boundary estimates. No bounded inverse of that smoothing map in identical Sobolev spaces is used. The field $(\partial_d-ik)U$ has incident term $ik e^{-s}\mathcal H((\mu-1)f_s)$, outgoing remainder, and inner and outer traces $q_D\nu_D\cdot d$. Subtracting the propagated inner value proves (17). Pure incidence leaves the simultaneous translation kernel. In unrestricted geometry all simultaneous translations have zero derivative at pure data (replace k in the subtraction by $k d\cdot a$ for direction a), as does simultaneous rotation about d by covariance. In the axial class rotation about the axis has identically zero normal velocity.

For a row annihilating L the scalar equation is $\int\psi\Im(f_s Z_\ell)=-\int\Re(f_s Z_\ell)$. Vanishing of its phase coefficient for every polynomial implies $Z_\ell=0$ by Lemma 2 applied to the response. To obtain (18) instead of only this qualitative implication use the differentiable full section. Write $\mathcal R$ for the trace response of a local incident field. At fixed $\lambda$ let $V h$ denote the two actual normal velocities given by the section derivative in input direction h. Then for all $h\in X_L$,
\[
 \mathcal R h=-t L(Vh)-\mathcal R(D_\lambda D_gc[h]),\qquad
                     \|Vh\|_X\le C_m\|h\|_{X_L}.                   \tag{19}
\]
The factor t converts the normalized pressure back to the raw one. This identity differentiates a family of genuine **augmented** exact solutions. It includes the flux compatibility row and all tail modes. By Lemma 2 and (15) choose two fixed polynomial directions $h_j=i\mathcal H(\psi_j f_s)$ for which the columns $D_gc[h_j]$ are invertible as a two by two real matrix. Pairing (19) at these inputs bounds the two numbers $\ell(\mathcal R D_j)$ by $C(\|L^*\ell\|+D_\ell)$ because $|\ell(\mathcal R h_j)|\le\|\psi_j\|_\infty D_\ell$. Inserting back into (19) bounds $\ell(\mathcal R h)$ for every h by this same expression times $C\|h\|_{X_L}$. Use $h=V_\mu,iV_\mu$ including complex parameters via the complex linear functional associated with $\ell\circ\mathcal R$. The norm of $V_\mu$ on the closure of a bounded complex neighborhood is finite, as is the growth of the extended phase after taking the closure inside its holomorphy domain. This proves (18), and in particular its version replacing $D_\ell$ on the right of the first estimate by $N_\ell$. The bound depends on the phase matrix inverse and has no uniform assertion as the data change.

The differential of the inner axial centroid is the bounded functional
$J(v)=|A|^{-1}\int_{\partial A}(z-z_{\rm cent})v\,dS$, with $J(T_{d,A})=1$ by translation. Replace Vh by $Vh-J((Vh)_A)T_d$ in (19) and use (17) for the removed term. Its pairing is bounded by $k e^{-s}\sup|\mu-1|D_\ell$ times the corresponding scalar factor. This proves the centered claim. Translating an actual pair by $\ell_0 d$ while keeping the plane coefficient one replaces the density by $\exp(ik\ell_0(1-\mu)) f_s$ by evaluating the old field at $x-\ell_0 d$ and multiplying by $e^{ik\ell_0}$. Thus maintaining the initial centroid along a path changes the phase by the same real linear polynomial and preserves the initial condition if the initial translation is zero.

For comparison, at fixed s the exact dual inequality with coefficients $C_s,M_s$ for the two terms in the second part of (18) is necessary and sufficient for a solution of (16) in the corresponding closed balls of X and real $L^\infty$, also with the closed centering condition when used. Indeed X is reflexive, the other ball weak-star compact, and the linear sum maps these balls to a weakly compact convex set in Y by the integrable kernel pairings. Its support function is precisely that right side, so separation proves the claim. A bounded measurable phase velocity alone has no analytic persistence implication. The construction below instead uses a prescribed finite collection of analytic phase profiles controlling a nonlinear section.

# Theorem. Arbitrary finite decay with a common initial density for the whole interval

## statement
Assume precisely the corrected central inputs stated in Lemma 1. The conclusions of Lemmas 1–3 are part of this result, with the finite tests in Lemma 2 taken only in the continuous real-linear dual of the real trace space. Fix the two bands of Lemma 2, any prescribed $k>0$ and real unit d. For every sufficiently small fixed neighborhood of the seed spheres, any fixed nonnegative integer m and any motion budget $\varepsilon>0$, there are constants $c_*,C_*>0$ such that **for each finite $S>0$** one can choose a smooth initial density $f_0=m_1P+i m_2 Q$ with both real polynomials nonzero, a real polynomial phase in $\mu$ with $C^1$ coefficients in s and $\phi_0=0$, and a $C^1$ family of two strictly nested real analytic axial walls in that neighborhood for $0\le s\le S$. Both materials are bounded nonempty path-connected open sets, each with compact connected embedded one-sided complete smooth wall and connected own exterior. For
\[
 I_s=p+e^{-s}\mathcal H(e^{i\phi_s}f_0),\qquad
 p=e^{ikd\cdot x},\qquad
 V_\mu=e^{ik\mu z}J_0(k\rho\sqrt{1-\mu^2}),\quad z=d\cdot x ,
\]
the two exterior Helmholtz totals have zero traces on their respective complete walls and Sommerfeld outgoing scattered fields with identical complex far coefficients in $e^{ikr}/(4\pi r)$ convention on all of $S^2$. Equivalently the inner total vanishes on the entire outer wall. The sum of the integrated $C^m$ speeds of the two parametrized walls can be made less than $\varepsilon$. Moreover
\[
                       c_* e^S\le\|f_0\|_1\le C_* e^S.               \tag{20}
\]
The normalization of k in (17) before scaling is the unit-frequency one. The lower bound applies to any exact endpoint inside the chosen neighborhood with the displayed form of incidence. The constructed terminal diffuse fields do not tend locally to zero as S increases. These are finite-time paths with data allowed to depend on S, not one infinite path. There is no conclusion resolving CB for pure incidence.

## proof
Work first at unit frequency in the preceding coordinates.

**Cost of staying near the seed.** Write $\Delta_{A,B}$ for the difference of the two scattered FF4 far fields, as a linear map on incident fields. The two distinct spheres distinguish p. For a sphere of radius R the outgoing coefficient of the l-th Legendre mode of p is $-(2l+1)i^l j_l(R)/H_l(R)$ by the boundary condition. Equality of the far fields would force equality of these ratios at $a,b$ for all l. For large l the ratios are nonzero and their quotient in the order a over b has modulus asymptotic to $(a/b)^{2l+1}$, by the fixed-argument large-order formulas for spherical Bessel functions (DLMF 10.19 and 10.47). Therefore on a sufficiently small fixed smooth neighborhood there are constants $c,C>0$ with
\[
 \|\Delta_{A,B}[p]\|_{L^2(S^2)}\ge c,\qquad
 \sup_{\mu\in\bar J_1\cup\bar J_2}
                  \|\Delta_{A,B}[V_\mu]\|_{L^2(S^2)}\le C.         \tag{21}
\]
Here one uses the classical smooth-obstacle exterior Dirichlet theorem (unique outgoing solution for smooth trace on a smooth obstacle with connected exterior, with the usual locally bounded solution operator, e.g. Colton–Kress, *Inverse Acoustic and Electromagnetic Scattering Theory*, chapters 2–3). To see uniformity, truncate at a fixed exterior sphere with the exact outgoing Dirichlet-to-Neumann map and pull nearby radial graphs back by diffeomorphisms supported away from that sphere. The variational operators on the space with zero inner trace converge in operator norm as the coefficients converge in sup norm. The base inverse exists by the usual Fredholm argument: the outgoing spherical multipliers are $-(l+1)/R_{\rm ext}+O(1)$ by large-order asymptotics, so the form is a compact perturbation of the coercive form with these negative principal multipliers and mass $+1$. The kernel vanishes by exterior uniqueness. A Neumann series gives uniform boundedness and continuity. A cutoff of the negative incident field lifts the scattered data continuously, and Green representation on a fixed enclosing sphere yields continuity of the far field. The latitude family is compact in the needed real spatial smooth topology. At a match (21) gives $c\le Ce^{-s}\|f_0\|_1$. This proves the lower bound and an upper bound $\log(C\|f_0\|_1/c)$ on time spent at any point in this neighborhood for a fixed start. It also precludes local smooth convergence of the added fields to zero for endpoints in this neighborhood, by the same uniform boundedness of the solution operators.

**Inputs at fixed t.** Choose the widths and input radius as before. Work in a small enough neighborhood that the preceding bounds, the spectral window and the selection estimates hold, with room to spare. Take t positive and sufficiently small, now fixed, with winding margin $\eta_t$ from Lemma 2. The selection stays in the required wall neighborhood by uniform continuity at the cylinder. We will build input fields $g(s,\theta,\lambda)$ with $g(0,0,\lambda)$ within $\eta_t$ of $g_\lambda$ and close throughout to
\[
                    g_\lambda+D_\lambda\theta .
\]
Here $\theta\in\mathbb R^2$ is in a fixed small ball $|\theta|\le r_0'$ ensuring interior inputs with a uniform margin. Fix a small tolerance $\eta>0$ to be specified before S. Choose $P_\lambda^0$ of the two-band type by real basis approximation with
$\|\mathcal H P_\lambda^0-(1-t)q_0(\lambda)\|\le\eta$
in $X_L$, uniformly and continuously in the cylinder. By density also for i times the two-band space, choose finitely many fixed densities $Q_j^0$ of that same type and bounded real coefficient vectors $\alpha(\lambda),\beta(\lambda,\theta)$, continuous with $\beta$ linear in $\theta$, such that
\[
 \left\|i\sum\alpha_j\mathcal H Q_j^0-(1-t)q_0(\lambda)\right\|\le\eta,\qquad
 \left\|i\sum\beta_j\mathcal H Q_j^0-D_\lambda\theta\right\|\le\eta|\theta|.
\]
Approximate a fixed real basis of the finite spans first, so the coefficient bounds depend only on that basis and the target family. Add a spare $Q_j^0=m_1+i m_2$ with both coefficients zero. These choices do not depend on S.

**Oscillations and the common density.** Given S, set $M=K e^S$ with K sufficiently large independent of S. Take real polynomials $C_j(\mu)$ approximating $\cos(j n\mu)$ on $[-1,1]$, with distinct positive integer indices j and sufficiently large n. Use
\[
 R_n=\sum_j Q_j^0 C_j,\quad
 P_\lambda=P_\lambda^0+M R_n,\quad
 r=e^{-s},\quad u_s=e^s/M,\quad
 A=\sum_j[(1-r)\alpha_j+\beta_j] C_j ,
\]
where A in this calculation is a scalar phase profile, not a material. Define
\[
 \phi(s,\theta,\lambda)=2u_s A,\qquad
 g(s,\theta,\lambda)=tp+r\mathcal H(P_\lambda e^{2iu_s A}).           \tag{22}
\]
The phase is identically zero at $s=0,\theta=0$. We can impose
\[
 M\|\mathcal H R_n\|\le\eta,\quad
 \left\|\mathcal H(Q_i^0 C_i C_j)-\tfrac12{\bf1}_{i=j}
                                   \mathcal H Q_i^0\right\|\le\eta
                                                                    \tag{23}
\]
for every i,j, with $\|C_j\|_\infty\le2$ on the real interval. Indeed the oscillatory integrals of the continuous compactly supported $X_L$-valued functions $Q_i^0(\mu)V_\mu$ vanish in norm by approximation by step functions. Use the cosine product identity and then uniform real polynomial approximation as accurate as needed after M is chosen. On each band the squared integral of the modulus of $R_n$ can simultaneously be made close to $\frac12\sum_j\int_{J_l}|Q_j^0|^2$ by the same calculation with ordinary scalar products. This gives a strictly positive lower bound for $\|R_n\|_1$ on each band by its uniform sup bound and the spare density. Taking K sufficiently large ensures $P_\lambda$ is nonzero on both bands, uniformly over $\lambda$. The polynomials may have high degree but are finite for each fixed S.

**Uniform residual and integrated derivative.** Use the input norm throughout. Write $\partial_s$ at fixed $\theta,\lambda$. Since $rMu_s=1$, Taylor expansion on the real interval gives
\[
 g=tp+r\mathcal H P_\lambda^0+rM\mathcal H R_n
       +2i\mathcal H(R_n A)+(2i/M)\mathcal H(P_\lambda^0 A)+E_2 .
\]
The remainder and its first s and $\theta$ derivatives are bounded by $C_\eta u_s$. Indeed $\|A\|_\infty,\|D_\theta A\|_\infty$ are bounded, $\|\partial_s A\|_\infty\le C r$, and the omitted exponential remainder and these derivatives are $O(u_s^2)$ for $K\ge1$. The input map from integrable densities is bounded, $\|P_\lambda\|_1\le C_\eta M$, and $rMu_s^2=u_s$. The constant $C_\eta$ may depend on the already chosen density approximants but not S, n or K. By (23) the leading term $2i\mathcal H(R_n A)$ approximates
$(1-r)(1-t)q_0+D_\lambda\theta$ to $O(\eta)$, with the same error for the $\theta$ derivative and $O(r\eta)$ error for the s derivative. In particular, uniformly on the prescribed parameter ball,
\[
 \begin{split}
 \|g-g_\lambda-D_\lambda\theta\|+\|D_\theta g-D_\lambda\|
       &\le C_0\eta+C_\eta u_s,\\
 \|\partial_s g\|&\le C_0\eta e^{-s}+C_\eta e^s/M .                \tag{24}
 \end{split}
\]
Here $C_0$ can be chosen independently of $\eta$ by the fixed-basis construction. The second estimate includes the cancellation of the two derivatives of $r(1-t)q_0$ and $(1-r)(1-t)q_0$. Its integral is at most $C_0\eta+C_\eta/K$, regardless of S. A mere uniform small bound on the derivative would not suffice.

**Solving both rows at all times.** First choose $\eta$ small, then K large enough, then choose n and the polynomial accuracy for each S as above. At $s=0,\theta=0$ winding gives some $\lambda_*$ with $c(g(0,0,\lambda_*),\lambda_*)=0$. Hold this parameter fixed. For each s solve the two-dimensional fixed point equation
\[
       \theta=\theta+c(g(s,\theta,\lambda_*),\lambda_*).
\]
By (15) at the actual input point, the derivative of the right side in $\theta$ has norm at most $\|D_gc\|\|D_\theta g-D_{\lambda_*}\|<1/2$. At $\theta=0$ its norm is bounded by the uniform bound for $\|D_gc\|$ times the integral of the second estimate in (24), less than $r_0'/2$. All inputs remain in the selection by the first estimate. Hence there is a unique fixed point in this ball at each time, with $\theta(0)=0$. The finite-dimensional implicit function theorem makes it $C^1$ on the interval including one-sided endpoint derivatives, and
\[
                 |\theta'(s)|\le 2\|D_gc\|\,\|\partial_s g\|.
\]
The full input derivative therefore has integral at most $C(C_0\eta+C_\eta/K)$. The selection derivative at the smaller width is uniformly bounded. Passing from the chart to the two parametrized walls costs only a fixed constant in any prescribed real $C^m$ norm by holomorphy with a strict width margin. At the poles this follows as well in Cartesian coordinates: the axial coordinate is even and the radius odd in the polar angle about each pole, and dividing the latter by the sine gives an even smooth factor multiplying the two transverse unit-sphere coordinates. Cauchy bounds on slightly smaller disks give uniform bounds for these operations. Thus the integrated speeds meet the prescribed budget by the same order of choices.

For these parameters the entire control c is zero. Consequently both complete physical traces vanish after adding the scattered wave for the inner material. Divide by the fixed t and take $f_0=P_{\lambda_*}/t$. This gives the claimed incidence and the upper bound $\|f_0\|_1\le C_\eta K e^S/t$. The phase coefficients vary $C^1$ in s and are real. The two materials stay embedded ball-like and strictly separated. Restricting the inner solution to the outer exterior and using outgoing uniqueness proves exact equality of all scattered far amplitudes at each s. Frozen walls alone cannot achieve two different s in this window: subtracting the two incidences would contradict the $L^1$ injectivity in Lemma 2 because their diffuse moduli differ.

Finally let O be a rotation with $Oe_3=d$ and map each normalized material $\widehat D$ to $k^{-1}O\widehat D$. Composition of the fields with $kO^t x$ changes the frequency and rotates the latitudes, keeps the coefficient of p one and preserves outgoing behavior. The FF4 far amplitude becomes $k^{-1}F_{\widehat D}(O^t\omega)$. Prescribe a correspondingly adjusted real motion budget before scaling. This proves the theorem. The cost constants depend on the seed neighborhood and motion budget. By (21), increasing the horizon in this construction does not remove the extra incident wave.


Use AGENTS.md to verify the above proof for the statement.