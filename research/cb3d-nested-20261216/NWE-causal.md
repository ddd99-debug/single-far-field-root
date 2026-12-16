# N-WE. Causal truncations and the actual two columns

## NWE-1. Simultaneous loss against both genuine columns

Use N92, N94 and NBG-1,2,5,6 and their far normalization $e^{itr}/(4\pi r)$. The first slot in complex pairings is conjugate-linear. The fixed shell eigenspace $E$ can include all modes. Put $Q\phi=e^{-ikz}\partial_{\nu_B}\phi$, $z=d\cdot x$. For each nonzero real auxiliary $t$ let $\Pi_{AB}(t)$ project in angular $L^2$ onto
$\operatorname{span}\{F_A(t),F_B(t)\}$, the two outgoing columns for the same unit plane $p_t$. Extend the projection measurably at rank drops.

Outside a locally finite set of $t\in\mathbb R$, the two columns are linearly independent and
\[
                 (I-\Pi_{AB}(t))E_A(t)Q
\]
is injective. Here $E_A(t)$ is the outgoing far map of $p_tT_t^A$ in the true exterior of $A$. Thus even allowing arbitrary frequency-dependent coefficients of **both** genuine columns, the N92 loss holds on every open frequency interval for every nonzero shell mode. More precisely for each such interval $I$, there is $\epsilon_I>0$ depending on $A,B,k,I$ with
\[
 \int_I\frac{t^2\|(I-\Pi_{AB}(t)) E_A(t)Q\phi\|^2}{16\pi^3(t-k)^2}\,dt
       \ge \epsilon_I\,2k^2\|\phi\|^2_{L^2(\Omega)} .                    \tag{1}
\]
The norm is always that of the full three-dimensional problem. For an axial mode, spatial integration has the weight $2\pi\rho$. No assumption concerning intersection with the axis is needed.

**Proof.** In NBG notation, $c(s)=\partial_{\nu_B}\eta_s$ is the driven shell load and $h_B(s)=p_s^{-1}\partial_{\nu_B}U_B(s)$ is the actual exterior load. At nonresonant real $t$, $E_A(t)$ is injective on loads on $\Gamma_B$ and
\[
 E_A(t)c(t)=-F_A(t),\qquad E_A(t)h_B(t)=F_A(t)-F_B(t).
\]
It suffices to show independence of a basis of $QE$ together with $c(s),h_B(s)$ for all sufficiently large $s=iY$. A nonzero determinant of scalar smooth tests there is meromorphic throughout the upper half-plane and through each real point on the outgoing determination. Its possible real zeros and poles, together with the shell resonances, form a locally finite set. The two identities and injectivity then prove the first assertion. Formula (1) follows by N92 and compactness of the unit sphere of $E$, the claim being vacuous for $E=0$.

We give the imaginary-frequency proof, since independence of each of two vectors separately from $QE$ is insufficient. At $s=iY$ both scalar loads are positive by the maximum principle. NBG-5 gives, for every nonnegative nontrivial smooth wall test $\chi$,
\[
 \int\chi c(iY)=\exp\{-Y\min_{\operatorname{supp}\chi} b+o(Y)\},
 \qquad
 b(y)=\min_{\xi\in\Gamma_A}\{z(\xi)+d_\Omega(\xi,y)-z(y)\}\ge0,
\]
where $d_\Omega$ is intrinsic length in the closed shell. N94 gives $\operatorname{cap}(B)\le\int h_B(iY)\le C(1+Y)$.

At **every** point $y$ of $\Gamma_B$ with $\nu_B(y)\cdot d>0$, on some patch about $y$ the moments of $h_B(iY)$ are exponentially small. To check this extension of NBG-6, put $\beta=\sqrt{1-(\nu_B(y)\cdot d)^2}<1$. For sufficiently small $r>0$ the exterior in the radius $r$ ball has $z(x)\ge z(y)-\beta r-Cr^2$ by the supporting tangent half-space to second order. The function $V=e^{-Yz}(1-w_B(iY))$ satisfies $(-\Delta+Y^2)V=0$, has zero wall trace and $0\le 1-w_B(iY)\le1$. Comparison in this ball intersected with $G_B$ gives
\[
 V(x)\le e^{-Y(z(y)-\beta r-Cr^2)}
       \frac{r\sinh(YR)}{R\sinh(Yr)},\qquad R=|x-y|.
\]
Choose $r$ so $Cr<(1-\beta)/4$. For $R<(1-\beta)r/8$ this bounds $1-w_B(iY)$ by $O(e^{-aY})$ for some $a>0$, absorbing polynomial factors. Moments of its normal derivative on the smaller patch have the same property, with possibly reduced $a$, by moving $-\Delta+2Y\partial_z$ onto smooth compact test extensions and using the zero trace.

There are two patches needed in the argument.
* Choose a regular value of transverse projection on both smooth walls inside the projection of the open set $A$. From the highest $A$ point on this vertical line go upward to the first exit from $B$, say $y_+$. This gives $\nu_B\cdot d>0$ and $b(y_+)=0$. Fix a nonnegative test $\chi_+$ positive there, supported in the patch of exponential suppression of $h_B$.
* Choose a regular value of projection on $\Gamma_B$ in the projection of the open set $B$ outside the projection of $\bar A$. This region is nonempty and open by strict containment. At the highest $B$ point on this line the outer normal has positive $d$ component, and $b>0$ by a uniform positive transverse distance to $\bar A$ and bounded heights. On a smaller patch $P$ both loads therefore have exponentially small moments. Regular values in both choices exist by Sard's theorem. For coaxial problems one can still use all wall tests to establish independence of the axial functions.

If $a_Y c(iY)+b_Y h_B(iY)=q_Y\in QE$, test with $1,\chi_+$. The absolute determinant is bounded below by $e^{-o(Y)}$ up to a fixed positive constant, since $\int c(iY)=e^{o(Y)}$, $\int\chi_+ c(iY)=e^{o(Y)}$, $\int\chi_+ h_B(iY)=O(e^{-aY})$ and $\int h_B(iY)\ge\operatorname{cap}(B)>0$. The entries grow at most subexponentially. Hence $|a_Y|+|b_Y|\le e^{o(Y)}\|q_Y\|_{L^2(\Gamma_B)}$. Restriction to $P$ is injective on $QE$ by boundary Cauchy uniqueness in the connected shell. Finitely many smooth moments supported there thus control the entire norm on $QE$. Each is bounded by $C e^{-a'Y}(|a_Y|+|b_Y|)$ for some common $a'>0$, by the patch estimates (for a signed test use a dominating nonnegative cutoff). This implies $q_Y=0$ and then $a_Y=b_Y=0$ for large $Y$.

In particular at a hypothetical match, $X(t)=tE_A(t)h_B(k)/(t-k)$ has a strict orthogonal component outside the fibre span even when one includes the physical difference quotient $G=(F_A-F_B)/(t-k)$. A nonzero part of $X-kG$ on every interval is unavoidable. This alone would contradict an asserted saturation identity but the match does not assert saturation.

## NWE-2. The actual load with a common time cutoff

Denote $\mathcal H_D=\dot H^1_0(G_D)$ with energy scalar product, extending by zero to all of space, $\mathcal R=L^2(\mathbb R\times S^2,dt\,d\theta/(16\pi^3))$. Use the upper outgoing determination at every real $t$, with $e^{itr}$ also at negative $t$. For nonreal $s$, the resolvent uses the decaying determination above and below. Write $c_D=w_D(0)$ for the equilibrium potential (distinct from the shell load $c(s)$ above), $\gamma_D=\operatorname{cap}(D)$. There is a unitary $V_D:\mathcal H_D\to\mathcal R$ with
\[
 V_D T_s^D f(t)=\frac{t E_D(t) f}{t-s},\qquad
 V_D(w_D(s)-c_D)(t)=-\frac{s F_D(t)}{t-s}=:Y_D(s)(t).         \tag{2}
\]
Here $f$ is a smooth compact source in $G_D$ or smooth density on a compact internal smooth surface. The first assertion also holds at $s=0$ and for $D=A,s=k,f=Q\phi$.

Indeed N92 applied to each compact load (all its estimates and integration by parts also apply to compact smooth volume sources) represents
$M_{f,g}(s)=s\langle f,T_s^D g\rangle$ by polarization of the Herglotz formula. The measure is $t^2\langle E_D(t)f,E_D(t)g\rangle\,dt/(16\pi^3)$ without linear term. The lower determination has $M_{f,g}(s)=\overline{M_{g,f}(\bar s)}$ by resolvent adjointness after multiplication by $p_s$. Eliminating the common drift form from the equations as in N94 gives
\[
 \langle T_r^D f,T_s^D g\rangle_{\mathcal H_D}
 =\frac{M_{f,g}(s)-M_{f,g}(\bar r)}{s-\bar r}.
\]
At coincidence use continuity. This proves the first isometry on the span for both half-planes. At zero let $s=i\eta\to0$ using dominated convergence in $\mathcal R$ (the spectral measure divided by $t^2$ is finite by local analyticity and the Herglotz tail condition), and local convergence in space. The same argument at $k$ uses (1) of N92 and local convergence. The domain is dense since $T_0(-\Delta u)=u$ for $u$ smooth compactly supported in $G_D$. If $g\in\mathcal R$ annihilates the image, then $\langle g(t),E_D(t)f\rangle$ is $L^1(dt)$ and both its Cauchy transforms vanish, by using (2) at $s$ and zero. It vanishes a.e. Take a countable test set dense on compact subsets of $G_D$, so the annihilation holds simultaneously for every compact smooth $f$ at almost every $t\ne0$. At each such $t$ use
\[
 E_D(t)f(\theta)=\int_{G_D} e^{itz(x)}U_D^+(x;t,-\theta) f(x)\,dx,
\]
by Green reciprocity with a unit plane of direction $-\theta$. Annihilation says that the superposed total field with density $\overline{g(t,\theta)}$ is zero. Its incident Herglotz wave is then an entire outgoing solution, hence zero by uniqueness and consequently has zero density by Fourier injectivity. This proves surjectivity. For the second part of (2), take a smooth compact cutoff $\chi$ equal to one near $D$. Then $w_D(s)-\chi=-T_s^D L_s\chi$ and $E_D(t)L_t\chi=F_D(t)$. Subtract the formula at zero and use $tL_s-(t-s)L_0=sL_t$.

Let $J:\mathcal H_B\to\mathcal H_A$ be the isometric inclusion and $S=V_A J V_B^*$. It is generally only an isometry. Put $\ell_D(\theta)=\min_{\bar D}(d-\theta)\cdot y$ and use the time convention $g^\vee(u)=\int e^{-itu}g(t)\,dt/(2\pi)$. Then
\[
 Sg=g\qquad\text{whenever }\quad g^\vee(u,\theta)=0\ \text{for }u\ge\ell_B(\theta).
                                                                    \tag{3}
\]
We detail the support argument. For smooth compact time and angle tests in the open past region, first pair $V_D^* g$ with $T_0^D f$ in the energy product. This is precisely the spatial distributional pairing against $f$. In the above reciprocity formula the outgoing scattered part of
$e^{itz(x)}U_D^+(x;t,-\theta)$
has inverse time support in $u\ge\ell_D(\theta)$. In fact at each wall point $y$ the incident signal for direction $-\theta$ starts at $-\theta\cdot y$. Its travel time to $x$ is at least $|x-y|$, and multiplication by $e^{itz(x)}$ adds $z(x)$. The resulting sum is at least $(d-\theta)\cdot y$. This is a finite propagation statement, including obstacles with trapping. To justify its distributional use, first smooth the incident time delta by a compact smooth causal approximate identity. The scattered Dirichlet wave with the resulting compact-time boundary data is retarded. The local cone energy inequality for the wave equation gives the stated lower bound: before the earliest boundary signal on the backwards cone the wall flux on that cone vanishes. A compact collar lift reduces this solution to the wave with smooth compact-time forcing and homogeneous trace. Its conserved energy after forcing ends gives polynomial growth as a distribution on bounded spatial sets, also for time derivatives. Its Fourier-Laplace transform for $\Im s>0$ is the outgoing Helmholtz response times the smoothing multiplier, by the decaying resolvent. The distributional boundary value on every finite real interval is the ordinary real outgoing solution times that multiplier by local holomorphy. After pairing with $f$ the unsmoothed response lies in $L^2(dt\,d\theta)$ by (2) at zero and the free formula (the same isometry with no obstacle). Thus smoothing can be removed by $L^2$ convergence. This proves the needed support including tests varying in $\theta$.

As a result only the free part contributes to the above pairing with $g$. On $G_D$, $V_D^*g$ is the same free function for both $D$, namely
\[
             \frac1{8\pi^2}\int g^\vee((d-\theta)\cdot x,\theta)\,d\theta .
\]
It vanishes throughout $B$ by the assumed support. Therefore $V_A^*g=J V_B^*g$ and (3) follows by density. Similarly $F_D^\vee$ is supported in $u\ge\ell_D(\theta)$. For this last claim the plane of direction $d$ reaches a wall point $y$ at $z(y)$, and a scattered signal cannot arrive there before that by the same cone estimate. The retarded surface source at $y$ in the zero extension of the total wave thus has this lower support, and the outgoing free far retarded time adds $-\theta\cdot y$. This distributional argument can again be made first with smooth causal temporal input. Time derivative energy bounds and local elliptic regularity for the lifted homogeneous trace problem give tempered normal traces. Removal of the input smoothing is justified in tempered distributions by N94, $\int\|F_D(t)\|^2/(1+t^2)\,dt<\infty$.

Choose any bounded measurable $\ell\le\ell_B$, including $\ell=\ell_B$. Under a genuine match write $F=F_A(k)=F_B(k)$, $\phi=U_A(k)|_\Omega$, $W={\bf1}_\Omega\bar p_k\phi$ and
\[
 \begin{aligned}
 d_0&=V_A(c_B-c_A)=E_A(t)h_B(0),&
 X&=V_A W=tE_A(t)h_B(k)/(t-k),\\
 C_\ell(t,\theta)&=e^{i(t-k)\ell(\theta)}F(\theta),&
 Z_D(t,\theta)&=-k\frac{F_D(t,\theta)-C_\ell(t,\theta)}{t-k},\\
 G(t)&=(F_A(t)-F_B(t))/(t-k). &&
 \end{aligned}
\]
All vectors except the reference $C_\ell$ itself lie in $\mathcal R$. Then the exact changing-load identities are
\[
 \boxed{\quad Z_A=S Z_B+d_0-X,\qquad Z_B-Z_A=kG,\qquad S^* Z_A=Z_B.\quad}    \tag{4}
\]
The three terms on the right of the first equality are mutually orthogonal. In particular
\[
 \begin{aligned}
 \|Z_A\|^2-\|Z_B\|^2&=\gamma_B-\gamma_A+2k^2\|\phi\|^2,\\
 \|(S-I)Z_A\|^2&=\gamma_B-\gamma_A+2k^2\|\phi\|^2+k^2\|G\|^2,\\
 X-kG&=d_0+(S-I)Z_B .
 \end{aligned}                                                              \tag{5}
\]

To prove (4) take $s=k+i\eta$ and use (2) on
$w_B(s)-w_A(s)=T_s^A h_B(s)$. Its $V_A$ image tends to $X$ strongly by N94 and is $d_0+SY_B(s)-Y_A(s)$. Add to both $Y_D(s)$ the **same** vector $s C_\ell(t)/(t-s)$, fixed by (3) since the inverse transform of $(t-s)^{-1}$ is $i e^{-isu}{\bf1}_{u<0}$. The resulting vectors converge in $\mathcal R$ to $Z_D$ by local analyticity at $k$ and the N94 tail bound. This proves the first equation. The second is immediate. In space $W$ is supported in the shell and has zero traces, and $c_B-c_A$ is harmonic in the shell and in $G_B$. Both are perpendicular to $J\mathcal H_B$, and to each other. Moreover $\|c_B-c_A\|^2=\gamma_B-\gamma_A$ by equilibrium orthogonality. This proves the third identity and the norm formulas, using N92 for $\|X\|$.

The truncation is exact in time. The inverse of $Z_D$ vanishes before $\ell$ and equals $-ik F e^{-iku}$ on $\ell<u<\ell_D$ by the support just proved and the simple upper pole (equivalently take the limit of the inverse of $Y_D(s)+s C_\ell/(t-s)$ there). To see the sign, convolution of $F_D^\vee$ with $i e^{-isu}{\bf1}_{u<0}$ for $u<\ell_D$ gives $i e^{-isu}F_D(s)$, while the reference term has ceased at $\ell$. This convolution can be read after temporal smoothing, or as the Laplace transform of a lower-supported tempered distribution in a half-plane. Accordingly if $Z_D^{\rm own}$ uses $\ell_D$ instead, Parseval gives
\[
 \|Z_D\|^2=\|Z_D^{\rm own}\|^2+
      \frac{k^2}{8\pi^2}\int_{S^2}(\ell_D-\ell)|F|^2\,d\theta.
\]

## NWE-3. Loss survives the shortest common truncation, including the static correction

Take $\ell=\ell_B$ and let $P(t)$ be angular projection onto the span of $F_A(t),F_B(t),C_\ell(t)$. For every open interval $I$ there is $\beta_I>0$ such that
\[
 \int_I\|(I-P(t))(a d_0(t)+X_\psi(t))\|^2\,\frac{dt}{16\pi^3}
 \ge \beta_I\big(|a|^2(\gamma_B-\gamma_A)+2k^2\|\psi\|^2\big),
 \qquad a\in\mathbb C,\ \psi\in E,                                \tag{6}
\]
where $X_\psi=tE_A(t)Q\psi/(t-k)$. One may take $F=F_B(k)$ in the definition of $C_\ell$, even without assuming a match. The capacity difference is positive by strict inclusion and the strong maximum principle for $c_A$.

In fact, $F_B(k;d)\ne0$ by the optical theorem and Rellich. The homogeneous support cutoff $\ell_B$ restricted to the sphere is not differentiable at $d$. The one-sided derivatives along opposite tangent vectors $v,-v$ of unit length have sum $\min_{\bar B}v\cdot y-\max_{\bar B}v\cdot y<0$, by the uniform first-order expansion along great circles. Thus $C_\ell(t)$ is not $C^1$ there whenever $t\ne k$. All other columns involved in (6) are smooth angular functions at each $t\ne k$. Equality of continuous representatives follows from equality in angular $L^2$. Accordingly the added column cannot occur in an exact linear representation of $a d_0(t)+X_\psi(t)$.

Suppose the left side vanishes on an open interval. NWE-1 gives the claim if $a=0$. Otherwise injectivity of $E_A(t)$ off shell resonances would put the entire load
\[
                H(s)=a(s-k)h_B(0)+s Q\psi
\]
in the span of $c(s),h_B(s)$ on a real set of positive measure, by the identities used in NWE-1. Every three-by-three determinant of smooth moments thus vanishes by meromorphic continuation. For large $s=iY$, the tests $1,\chi_+$ of NWE-1 give independence of $c(iY),h_B(iY)$ with inverse moment matrix growing at most subexponentially. Hence $H(iY)$ is in their span with coefficients of at most subexponential growth, including the linear factor in $H$. Its moments on $P$ (the patch in NWE-1) are then exponentially small. But a nontrivial nonnegative test on that patch gives a polynomial in $iY$ with nonzero constant term since $a k\ne0$ and the equilibrium exterior pressure $h_B(0)>0$ by Hopf's lemma. This is impossible. Compactness of the finite-dimensional unit sphere now proves (6).

It follows for the actual, common-plane match that
\[
 \boxed{\;
 \|Z_B^{\rm own}\|^2\ \ge\
 \int_I\|(I-P(t))(S Z_B)(t)\|^2\frac{dt}{16\pi^3}
 \ \ge\ \beta_I\big(\gamma_B-\gamma_A+2k^2\|\phi\|^2\big).
 \;}                                                               \tag{7}
\]
Indeed $PZ_A=Z_A$, $PZ_B=Z_B$ and $(I-P)S Z_B=(I-P)(X-d_0)$ by (4). Thus the transfer **must** create a component outside the two columns and the common cutoff on every interval. In particular (4) is compatible with, and requires, a nonzero off-column part of the transfer acting on the physical truncated response.

### Scope and attempted contradiction

For an unrestricted isometry $S$ these features are consistent. For example the unilateral shift on $\ell^2(\mathbb N_0)$, $Z_B=e_1$, $Z_A=e_2+e_0$, $d_0-X=e_0$ and $P$ projection onto $\operatorname{span}\{Z_A,Z_B\}$ satisfy $S^*Z_A=Z_B$, $PZ_D=Z_D$ and $(I-P)S Z_B\ne0$. The example tests only a Hilbert-space inference. One can adjoin a fixed past subspace by an identity summand. Nothing in this example realizes physical fields.

Using a fibrewise scattering multiplier in place of $S$ would erase a crucial operation. The transfer here identifies energy data on the same null slice $t_{\rm physical}=z$ through the actual two exteriors. It need not commute with frequency multipliers. For instance, any decomposable operator fixing every packet in (3) would be the identity: test a nonzero scalar time bump below $\min\ell_B$ times each member of a countable dense angular set. The frequency transform of the bump is nonzero a.e. But $S$ has proper range since $J$ misses nonzero shell test functions. A conservation argument commuting $S$ through a sharp real-frequency projection is therefore invalid.

Nor does upper causality of the varying load imply the absence of off-column components in (7). The exact residual is
\[
   X-kG=E_A(t)\frac{t h_B(k)-k h_B(t)}{t-k}=d_0+(S-I)Z_B .
\]
The adjoint relation $S^*Z_A=Z_B$ kills $X$ and $d_0$ but does not control the off-column portion of $SZ_B$. A contradiction from (7) would require an independent reverse estimate for the actual response or another physical argument excluding this transfer. None has been shown.

R998 mixed real walls still supply a genuine shell mode for NWE-1 and (6), which use auxiliary pure columns as tests. For the mixed physical column one cannot insert its far pattern into (2) by renaming it. The compact lift uses the exact constant demodulated trace and the outgoing field of a pure unit plane, and the support $\ell_D$ comes from precisely that wave front. For a mixed plane component of different direction $d'$ the corresponding incident arrival is $d'\cdot y$ and demodulation by $e^{-isz}$ gives a frequency-dependent boundary input for the scattered part. Thus (4) as a statement about the actual pair employs purity. No step transfers an auxiliary-frequency conclusion to an exclusion at the designated $k$.

## NWE-4. Both radiation windows and the surviving cross term

Keep the minimum cutoff $\ell_B$ and put $m_B(\theta)=\max_{\bar B}(d-\theta)\cdot y$. Let $\mathcal P_-,\mathcal P_+$ denote the closed spaces of packets in $\mathcal R$ with time support respectively $u<\ell_B(\theta)$ and $u>m_B(\theta)$ (endpoints are null sets). Let $\mathfrak S_D$ be multiplication by the signed-frequency unitary scattering operator, with amplitudes on the sphere written
\[
 \frac{e^{itr}}{4\pi r}\,b(\theta)
         -\frac{e^{-itr}}{4\pi r}\,a(-\theta),\qquad b=\mathfrak S_D(t)a .
\]
Specifically $\mathfrak S_D(t)=I+it\,\mathfrak F_D(t)/(8\pi^2)$ where the kernel of $\mathfrak F_D(t)$ is the far field for incidence in the second argument. Stationary phase on smooth input densities gives these constants since a free plane superposition with density $g$ has $a=b=8\pi^2g/(it)$. The flux identity gives an isometry, onto since the perturbation of identity is compact for each fixed $t\ne0$.

These definitions yield an orthogonal decomposition and action for the genuine transfer:
\[
 \begin{split}
 \mathcal R&=\mathcal P_- \oplus \mathcal K_D
                 \oplus \mathfrak S_D\mathcal P_+,\qquad D=A,B,\\
 S|_{\mathcal P_-}&=I,\qquad S\mathfrak S_B g=\mathfrak S_A g
                             \quad(g\in\mathcal P_+),\\
 \mathcal K_A&= S\mathcal K_B\oplus V_A(\mathcal H_A\ominus J\mathcal H_B).
 \end{split}                                                         \tag{8}
\]
Here $\mathcal K_D$ is defined by the first orthogonal complement with **both** windows computed using the same outer body. Indeed the outgoing kernel of $\mathfrak F_D(t;\theta,\alpha)$ has time support $u\ge\min_{\bar D}(\alpha-\theta)\cdot y$ by NWE-2 applied with direction $\alpha$. Thus an input $u>m_B(\alpha)$ has output no earlier than $\ell_B(\theta)$, since for $y\in\bar D$ one has $m_B(\alpha)+(\alpha-\theta)\cdot y\ge(d-\theta)\cdot y\ge\ell_B(\theta)$. The multiplier $it$ is a time derivative up to sign. Smooth packet tests and unitary density give the claimed orthogonality.

For compact spatial sources let $E_D^-(t)$ use $e^{-itr}$ as outgoing-to-the-past kernel, at the same real $t$ and the same remodulating plane. Then
\[
 \mathfrak S_D(t)^* E_D(t)f=E_D^-(t)f(-\,\cdot).
\]
Indeed subtracting the incoming source solution from the outgoing one gives a homogeneous exterior solution with zero trace, incoming amplitude $E_D^-(t)f(-\,\cdot)$ and outgoing amplitude $E_D(t)f$. It must have this scattering relation by subtraction of the corresponding plane superposition solution and uniqueness. Thus $\mathfrak S_D^* V_D$ is the incoming version of the transform on $T_0^D f$. In its reciprocity formula the incident factor remains $e^{-it\theta\cdot x}$, direction $-\theta$ for the positive-exponent incident convention. The remodulated scattered part has upper time support $m_B(\theta)$, since
\[
 z(x)-\theta\cdot y-|x-y|\le(d-\theta)\cdot y\le m_B(\theta)
 \quad(y\in\bar D).
\]
The proof of (3) with advanced propagation gives the second action in (8). The last decomposition follows by isometry.

Under matching, $d_0,X\in\mathcal K_A$ and $Z_D\in\mathcal K_D$. The first two inclusions follow from (8) and their spatial orthogonality. The early orthogonality for $Z_D$ was proved in NWE-2. For late orthogonality put $F_D^-(t)$ equal to the additional incoming coefficient of the same plane problem (the coefficient multiplying $+e^{-itr}/(4\pi r)$). Subtracting the two total fields shows $\mathfrak S_D(t)^* F_D(t)=F_D^-(t,-\,\cdot)$ by exactly the same argument as for sources. This last coefficient is supported in time $u\le m_B$ by advanced propagation. Hence $\mathfrak S_D^*Y_D(s)$ has this support for $\Im s>0$, because $(t-s)^{-1}$ has inverse supported in negative time. For instance approximate that multiplier by transforms of smooth compact negative-time kernels converging pointwise with a uniform $C_s/(1+|t|)$ bound by truncation and one-sided mollification of $i e^{-isu}{\bf1}_{u<0}$. Apply the N94 tail estimate and unitarity. The reference packet is in $\mathcal P_-$ before taking the limit, giving the claimed late orthogonality. No identification of the two incoming columns at $k$ has been used.

In this language the noncommutation in (4) is confined to the middle spaces. In particular, even both window identities do not prescribe the mixed norm pairing. They alone are invariant upon precomposing $S$ with any unitary on $\mathcal K_B$ extended by identity on its orthogonal complement. This is a limitation of those two support identities, not a freedom to alter the physical transfer. At a putative match the remaining term $SZ_B$ is nonzero by (7), belongs to $\mathcal K_A$ and is orthogonal to the whole spatial defect in (8). A proof replacing that term by either $Z_B$ or $\mathfrak S_A\mathfrak S_B^* Z_B$ on the basis of the two exterior windows would extend a window identity into precisely the space where it has not been proved.

## NWE-5. Explicit two-window lower bound using the actual outer pressure

To fix direction notation in NWE-4, the incident factor for the incoming far coefficient evaluated at $-\theta$ is $e^{-it\theta\cdot x}$, hence direction $-\theta$ when all incident planes are parameterized by $p_t(x;\alpha)=e^{it\alpha\cdot x}$. Write $\mathcal K_D(B)$ for the middle space of (8) and $\mathcal K_A(A)$ for the version with both windows computed on $A$. Denote by $\mathcal P_J$ the space of packets with inverse time support in the indicated angle-dependent interval $J$. Then
\[
 \mathcal K_A(B)=
 \mathcal P_{(\ell_B,\ell_A)}\ \oplus\ \mathcal K_A(A)\
       \oplus\ \mathfrak S_A\mathcal P_{(m_A,m_B)}
\]
orthogonally, by (8) twice. Put $h=h_B(k)$, $h_0=h_B(0)$ as surface densities, $\tau=(d-\theta)\cdot y$ and
\[
 D(u,\theta)=
  \int_{\Gamma_B}(h-h_0)(y)\,\delta(u-\tau)\,dS_y+
  ik\int_{\Gamma_B:\ \tau>u} h(y)e^{-ik(u-\tau)}\,dS_y .
\]
The surface transform is interpreted in distributions. Put $J_-=(\ell_B,\ell_A)$ and $J_+=(m_A,m_B)$. At a match, with the common minimum cutoff,
\[
 (S Z_B)^\vee=D\quad\text{on }J_-,\qquad
 (\mathfrak S_A^* S Z_B)^\vee=D\quad\text{on }J_+ .                    \tag{9}
\]
In particular these restrictions are $L^2$, and
\[
 \|Z_B^{\rm own}\|^2=
   \frac1{8\pi^2}\int_{S^2}\int_{J_-\cup J_+}|D(u,\theta)|^2 du\,d\theta
   +\|\operatorname{proj}_{\mathcal K_A(A)}SZ_B\|^2.                   \tag{10}
\]
This retains both windows and the central residual.

Indeed $SZ_B=Z_A-d_0+X$. On the early gap $Z_A^\vee=-ikF e^{-iku}$ by NWE-2. For the surface source on $B$, the remainder after subtracting the free outgoing coefficient from $E_A(t)h$ has time support above $\ell_A$, by exactly the reciprocity propagation bound at the source points in NWE-2. The same holds with $h_0$. The time transform of the free coefficient is $\int h(y)\delta(u-\tau)\,dS_y$. To compute $X$ on this gap take the **lower** pole prescription for the factor $(t-k)^{-1}$, permitted since $E_A(k)h=0$. Then $t/(t-k)$ has time kernel $\delta(u)-ik e^{-iku}{\bf1}_{u>0}$. This is causal, so no later part enters the early gap. The resulting expression for $(SZ_B)^\vee$ there is
\[
  -ikF e^{-iku}+\int(h-h_0)\delta(u-\tau)\,dS_y
         -ik\int_{\tau<u}h(y)e^{-ik(u-\tau)}\,dS_y.
\]
Because the true zero-extended field satisfies $L_k w_B(k)=h$ on all space, $F=-\int h(y)e^{ik\tau}\,dS_y$. This gives the first identity. Endpoint equalities inside the integral are immaterial distributionally.

On the late gap $(\mathfrak S_A^*Z_A)^\vee=0$. Indeed the proof of NWE-4 with the window of $A$ itself applies since $\ell_B\le\ell_A$, so its subtracted reference packet is still earlier than $\ell_A$. Also $\mathfrak S_A^*E_A(t)h$ differs from the free coefficient by a distribution supported before $m_A$, by the advanced reciprocity argument in NWE-4. This time use the **upper** pole, so the inverse kernel is $\delta(u)+ik e^{-iku}{\bf1}_{u<0}$. It only uses later values. This proves the second formula and (10) by Parseval and (8). In both pole computations one may first give the pole nonzero imaginary part of the indicated sign, keeping the factor $t$ in the numerator. Convolution then uses an exponentially decaying one-sided kernel plus the identity. As the imaginary part tends to zero, convergence after multiplication by $E_A(t)h$ holds in $\mathcal R$ by N92 and the zero at $k$. Free time data on the two gaps have compact support in the surface variable push-forward, so their restricted convolutions converge distributionally as used above.

No strict sign of the difference of the explicit window energy and the actual truncated energy is known independently of (10). In particular omitting the central term would assert that $SZ_B$ misses the whole interaction space of $A$ with its own two windows. That conclusion is not supplied by the outgoing or incoming radiation condition.
