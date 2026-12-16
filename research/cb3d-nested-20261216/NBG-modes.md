# N-BG. A pole expansion and frequency-by-frequency angular loss in the actual inner exterior

This works with the hypotheses of N92 and its actual inner obstacle, without identifying a frozen load at a second frequency with the new physical response there. Use full three-dimensional measures throughout, hence $2\pi\rho$ in any axial calculation. Under a hypothetical match $B$ is coaxial by the real rotation-generator argument: $U_A$ agrees with $U_B$ throughout $G_B$ by Rellich and connectedness, and the generator annihilating $U_A$ is tangent on the dense nonzero-pressure part of the complete outer wall by Cauchy uniqueness. Tangency everywhere gives invariance under its flow. The full-space calculations below do not otherwise need both bodies to be coaxial.

## NBG-1. The first derivative at the designated frequency is injective on every shell mode

Let $P=-i\partial_z$, $L_t=-\Delta+2tP$, $p_t=e^{itz}$. Let $E$ be the full complex Dirichlet eigenspace at $k^2$ on $\Omega=B\setminus\bar A$, and
\[
 Q\phi=\bar p_k\partial_{\nu_B}\phi,\qquad W_\phi={\bf1}_\Omega\bar p_k\phi.
\]
Surface densities always include surface measure when inserted as sources. The first slot in pairings is conjugate-linear. Write $T_t h$ for the N92 drift solution in $G_A$ with zero trace at $A$ and outgoing remodulation $p_tT_t h$ at real positive $t$. Write $\mathcal E(t)h$ for its far coefficient, with $e^{itr}/(4\pi r)$ normalization. We use the local analyticity of the trace and far coefficient near each positive real $t$ proved in N92 by the free layer plus the true exterior Dirichlet correction at $A$. As there, $T_k Q\phi=W_\phi$. Define
\[
 R\phi=\partial_t(\mathcal E(t)Q\phi)|_{k},\qquad
 G\phi=\operatorname{Tr}_B\,\partial_t(T_t Q\phi)|_k .
\]
Then
\[
 Q^*G=2k I_E,\qquad
 \ker\mathcal E(k)=QE,\qquad
 \operatorname{Ran} R\ \cap\ \operatorname{Ran}\mathcal E(k)=\{0\}.      \tag{1}
\]
Here the kernel and range of $\mathcal E(k)$ can be taken on smooth surface densities. The same results hold in the axial channel of a coaxial pair, using its full axial shell eigenspace.

Indeed $V_\phi=\partial_t T_t Q\phi|_k$ has zero trace at $A$ and $L_k V_\phi=-2P W_\phi$, since the demodulated source is frozen. Testing against $W_\psi$ gives
\[
 \langle Q\psi,G\phi\rangle=
       -2\langle W_\psi,P W_\phi\rangle=2k\langle\psi,\phi\rangle_\Omega .
\]
For the second equality use $(-\Delta-k^2)(z\phi)=-2\partial_z\phi$ in the shell, with $z\phi$ zero on both boundaries. Thus the entire momentum matrix vanishes on $E$. The integration against $V_\phi$ is local and uses the full zero trace at $A$; there is no infinity pairing of two real-frequency singular kernels. In $G_B$ the remodulation $p_k V_\phi$ is a homogeneous outgoing solution with coefficient $R\phi$, since the undifferentiated solution there is identically zero. One can see this by differentiating its exterior Poisson representation with zero zeroth-order trace. For every $h$, the field $p_k T_k h$ is homogeneous in the shell, zero on $A$, and hence $Q^*\operatorname{Tr}_B T_k h=0$ by Green's formula against all shell modes. Equality of its exterior far coefficient and $R\phi$ therefore forces $\phi=0$ by Rellich and the first equality. In particular $R$ is injective. If $\mathcal E(k)h=0$, the background field vanishes outside $B$ and its restriction to the shell is an eigenfunction with outer conormal $p_k h$ by the jump. This proves (1). For a full-space version outside the axial channel one may still use all angular directions with the same drift.

With $m=\dim E>0$, at most one modal direction can have $R\phi$ parallel to the actual unit-plane pattern $F_A(k)$. In fact set $v=Q^*1$. The demodulated scattered field of $A$ on $B$ has pairings $-v$ since its total is homogeneous in the shell and vanishes on $A$. Thus $R\phi=\alpha F_A(k)$ implies $\phi=-\alpha v/(2k)$. If the true pressure belongs to a physical match with state $\phi_*=U_A(k)|_\Omega$, then $\langle\phi_*,v\rangle=-\overline{F_A(k;d)}\ne0$ by the optical theorem. Nothing here forces $\phi_*$ to be proportional to $v$.

## NBG-2. Strict angular separation holds simultaneously for every mode except at discrete auxiliary frequencies

Define the shell solution and its unweighted surface density
\[
 L_t\eta_t=0,\qquad \eta_t|_A=0,\quad \eta_t|_B=1,\qquad
 c(t)=\partial_{\nu_B}\eta_t .
\]
This meromorphic function of $t$ uses no radiation approximation. Indeed $p_t\eta_t$ has boundary data zero and $p_t$ respectively on the two banks; subtract a smooth lift and apply the bounded-shell Dirichlet resolvent of $-\Delta$ at $t^2$. Poles are at most simple at nonzero signed square roots of eigenvalues. The meromorphic expansion holds in smooth Sobolev norms by the spectral resolvent on the orthogonal complement of each eigenvalue and elliptic regularity.

At every positive real nonresonant $t$ the only load line having its background pattern proportional to $F_A(t)$ is $\mathbb C c(t)$. In fact
\[
                      \mathcal E(t)c(t)=-F_A(t).                   \tag{2}
\]
To verify this, put $v_A(t)=p_t^{-1}U_A(t)$ for the true varying pure experiment. The piecewise field $\eta_t-v_A(t)$ in the shell and $1-v_A(t)$ outside $B$ has the same trace on both sides of $B$, zero trace on $A$, the jump for $c(t)$, and its remodulation is outgoing on the end. This proves (2). The kernel of $\mathcal E(t)$ is zero at such $t$ by the argument for (1).

Let $\Pi_t$ be orthogonal projection onto $F_A(t)$. Then
\[
       (I-\Pi_t)\mathcal E(t)Q:E\longrightarrow L^2(S^2)
       \quad\text{is injective outside a locally finite exceptional set of }t>0.  \tag{3}
\]
In particular a single auxiliary frequency can test every mode except for a discrete set of frequencies. One can even vary the mode with frequency. For the proof, failure away from the discrete shell resonances is equivalent to $c(t)\in QE$. If this happens on a set with finite accumulation, after clearing any local poles the meromorphic function modulo the closed finite-dimensional space $QE$ vanishes identically. We now exclude this by a physical-space barrier.

Take $t=iY$, $Y>0$, and $H_Y=1-\eta_{iY}$. In the shell,
\[
 (-\Delta+2Y\partial_z)H_Y=0,\quad H_Y|_A=1,\quad H_Y|_B=0 .
\]
Writing $z_*=\min_{\bar A}z$ gives
\[
 0\le H_Y\le \min\{1,\exp(2Y(z-z_*))\}
\]
by the maximum principle and the two comparison solutions. Strict nesting gives an open patch on the outer wall below $z_*-\delta$ for some $\delta>0$. For every smooth test $\psi$ supported in that patch choose a smooth ambient extension supported below $z_*-\delta/2$ and away from $A$. Green's formula gives
\[
 \left|\int_{\Gamma_B}\bar\psi\,c(iY)\,dS\right|
       \le C_\psi(1+Y)e^{-Y\delta}.
\]
Indeed $H_Y=0$ on that wall and the remaining volume term uses the formal adjoint $-\Delta-2Y\partial_z$ on the extension. No bound on the large drift normal derivative has been assumed.

Every nonzero element of $QE$ is detected on this fixed patch by boundary Cauchy uniqueness. The shell is connected: the interior collar of the complete connected outer wall misses $\bar A$, and every point of the shell has a path in the connected own exterior of $A$ to infinity reaching the collar before leaving $B$. A fixed finite collection of patch tests thus separates $QE$ and controls its whole norm. If $c(iY)$ belonged to that space for all $Y$, its total charge would tend to zero. But integration against the real solution $\eta_{iY}$ yields
\[
 \int_{\Gamma_B} c(iY)\,dS=\int_\Omega|\nabla\eta_{iY}|^2\,dx
                   \ge \int_\Omega|\nabla\eta_0|^2\,dx>0 .
\]
The drift work is $Y\int_{\partial B}\nu_z\,dS=0$, and the harmonic lift minimizes energy. This contradiction proves (3), including absence of exceptional accumulation at finite shell resonances.

## NBG-3. Exact order of the smallest projected angular singular value at the designated pole

Near $t=k$ write
\[
 c(t)=\frac{Qv}{2k(t-k)}+\sum_{j=0}^\infty c_j(t-k)^j,\qquad
 n=\min\{j\ge0:c_j\notin QE\}.
\]
The residue formula follows from Green's identity
\[
   (t^2-k^2)\langle\psi,p_t\eta_t\rangle_\Omega
      =\int_{\partial B}p_t\,\partial_{\nu_B}\bar\psi\,dS ,
                                    \qquad\psi\in E ,
\]
and holomorphy of the complementary shell projection. If $v=0$ the pole is removable. The finite index $n$ exists by the preceding barrier argument.

Let $P_t$ project orthogonally onto the range of $D_t=\mathcal E(t)Q/(t-k)$, taking $D_k=R$. By (1) this is a real-analytic rank $m$ projection on an interval about $k$: use $D_t(D_t^*D_t)^{-1}D_t^*$. From (2) we obtain
\[
  (I-P_t) F_A(t)=-(t-k)^n(I-P_k)\mathcal E(k)c_n+O(|t-k|^{n+1}).
                                                               \tag{4}
\]
The leading coefficient is **nonzero** by (1), since $c_n\notin QE$. Thus
\[
 \sigma_{\min}((I-\Pi_t)\mathcal E(t)Q)
                       \asymp |t-k|^{n+1} ,
 \qquad t\longrightarrow k,\quad t\ne k .                       \tag{5}
\]
All remaining singular values are comparable to $|t-k|$. Indeed on the range of $D_t$, projection off the unit vector $F_A(t)/\|F_A(t)\|$ has smallest singular value $\|(I-P_t)F_A(t)\|/\|F_A(t)\|$ and the other $m-1$ singular values equal to one. The singular values of $D_t$ are uniformly bounded above and below on a small interval, so composition changes these estimates by fixed factors only, by the variational characterization.

In particular $F_A(k)\in\operatorname{Ran}R$ holds precisely when $c_0\in QE$; if so $v\ne0$ and $R v=-2k F_A(k)$. If $v=0$, (2) and nonvanishing of the actual plane scattering force $n=0$. Independently, in a matched pure experiment a proportionality $R\phi_*=\alpha F_A(k)$ would require
\[
            \frac{\int_\Omega\phi_*^2}{\int_\Omega|\phi_*|^2}
                   =\frac{F_A(k;-d)}{\overline{F_A(k;d)}} .
\]
Indeed $\phi_*=-\alpha v/(2k)$; pair with $\phi_*$ and $\bar\phi_*$ and use the real conormal relation for $\bar\phi_*$. For the latter pairing $\langle\bar\phi_*,v\rangle=\int p_k q_B=-F_A(k;-d)$. Its left side has modulus strictly below one, since a phase-real total on an open shell would be phase-real on the connected exterior by continuation, impossible at the single plane end. This conditional restriction is not a premise that the proportionality occurs.

## NBG-4. Physical modal sampling by the derivative and its reverse

There is a fixed-frequency interpretation of the derivative in (1). For any real unit vector $e$ used only to modulate the fixed source, put $P_e=-i\partial_e$ and denote by $R_e\psi$ the far coefficient derivative at $t=k$ of the actual outgoing Dirichlet solution in $G_A$ of
\[
 (-\Delta-t^2)Z(t)=e^{i(t-k)e\cdot x}\partial_{\nu_B}\psi\,dS_B .
\]
Thus $R_d=R$. Write $U_g=U_A(k;g)$ for the true total for the angular incident distribution $g$, $S_A=I+ikF_A^{\rm op}/(8\pi^2)$ in the standard FF4 convention, and $\mathcal P_E$ for the spatial $L^2(\Omega)$ projection onto the entire shell eigenspace. An adjoint applied to an angular distribution means smooth evaluation against its finite-dimensional smooth range. Then
\[
 \boxed{\displaystyle
 R_e^* S_Ag=2\mathcal P_E(k-P_e)U_g,\qquad
 \langle S_Ag,R_e\psi\rangle
     =\frac1k\int_\Omega
       \overline{\nabla(e^{-ik e\cdot x}U_g)}
                \cdot\nabla(e^{-ik e\cdot x}\psi)\,dx .}          \tag{6}
\]
No additional incidence is presumed in (6). The source modulation direction $e$ may vary with the original physical incident held fixed.

Indeed $Z(k)=\mathbf 1_\Omega\psi$. Its derivative has right side
$2k\mathbf1_\Omega\psi+i(e\cdot x)\partial_{\nu_B}\psi\,dS_B$ for $-\Delta-k^2$. Subtract $i(e\cdot x)\mathbf1_\Omega\psi$ from that derivative. By the commutator with $-\Delta$, the new field is the outgoing response of the compact volume source $2(k-P_e)\psi$ in the shell. It has exactly the same exterior coefficient, since the subtracted compact function vanishes outside $B$. This derivation includes the outer pressure term; retaining just the unmodulated derivative while dropping the compact correction would give the wrong source.

For any compact volume source $f$ in $G_A$ with outgoing coefficient $a_f$ and zero Dirichlet condition at $A$, Green's identity gives $\langle S_Ag,a_f\rangle=\langle U_g,f\rangle$. For smooth angular inputs this follows because the outward coefficient of $U_g$ in the total-field $e^{ikr}/r$ normalization is $2\pi S_A g/(ik)$, while that of the source solution is $a_f/(4\pi)$. The leading inward component has zero Wronskian against the outgoing field in the conjugated pairing. The signs follow from $-\Delta-k^2$. Smooth approximation extends this to the fixed plane and angular distributions. Thus $\langle S_Ag,R_e\psi\rangle=2\langle U_g,(k-P_e)\psi\rangle$; move $P_e$ across using the zero traces of $\psi$. Expanding the gradients in (6) uses $\int\nabla\bar U_g\cdot\nabla\psi=k^2\int\bar U_g\psi$, again with no exterior limit on the separate gradients.

The norms of the actual shell modes in the demodulated gradient space satisfy
\[
 \int_\Omega \overline{\nabla(e^{-ik e\cdot x}\psi_1)}
        \cdot\nabla(e^{-ik e\cdot x}\psi_2)
         =2k^2\langle\psi_1,\psi_2\rangle .
\]
Consequently $\phi_{\rm eff}=(2k)^{-1}R_e^*S_Ag$ is the unique minimizer in
\[
 \min_{\phi\in E}\int_\Omega
   |\nabla(e^{-ik e\cdot x}(U_g-\phi))|^2
   =\int_\Omega|\nabla(e^{-ik e\cdot x}U_g)|^2
                    -\tfrac12\|R_e^* S_Ag\|^2 .                  \tag{7}
\]
The minimum is zero exactly at a genuine match: a constant demodulated difference must be zero by the inner trace; conversely a match makes $U_g|_\Omega$ a shell mode. For the pure $g=\delta_d$ and $e=d$, the first integral on the right uses only the demodulated true scattered field, since the incident part is constant. Equation (7) is an equality test, not a proof that the residual has to be nonzero.

For any true matching input with state $\phi_g$, $R_e^*S_Ag=2k\phi_g$ for **every** $e$. If $g=\delta_d$ matched, reciprocity with the actual time reversal $C S_A\delta_d$, $Cf(\omega)=\overline{f(-\omega)}$, would yield
\[
          R_e^*C\delta_d=2k\overline{\phi_g}.
\]
Equivalently, $(R_e\psi)(-d)=2k\int_\Omega\phi_g\psi\,dx$ for every $\psi\in E$, using $S_A C S_A=C$. This is a pole evaluation of the derivative, not the presumption of a second pure match. Subtracting the equations for $e,-e$ measures the modal momentum projections, whereas adding them recovers the full mass projection. These formulas apply also to true mixed matches with their actual angular profiles, replacing the clean pole evaluation by the corresponding density pairing.

### The minimum-norm regular angular substitute cannot be silently substituted

For $e=d$ the following regular illumination is defined from the background, shell and first atom:
\[
     g_0=S_A^*R(R^*R)^{-1}R^* S_A\delta_d .
\]
The inverse exists by (1). This is the unique minimum-$L^2$-norm angular density giving the same derivative measurements as the atom, by the ordinary orthogonal projection onto $S_A^*\operatorname{Ran}R$. It is smooth. The profile $\delta_d-g_0$ necessarily separates the two obstacles. Indeed if it matched, (6) would give zero shell state, hence its total field would vanish in $G_A$ by unique continuation. A nonzero atom plus a smooth Herglotz correction cannot have total zero there, already by the $O(1/r)$ end for the smooth incident and scattered terms. Thus under a hypothetical match of the atom the regular substitute itself must separate. This uses the actual first derivative of the full inner resolvent, not a free-space outgoing model. The separation does not transfer to the prescribed atom. It also occurs when a nonzero smooth belt was present to start with, upon replacing the atom in this construction by that corrected incidence.

## NBG-5. Intrinsic travel costs force infinite rank of the exact driven load on every frequency interval

The high imaginary drift argument has a stronger geometric form, without any condition on restriction of a finite-dimensional load space to a wall patch. Use the length metric $d_\Omega$ in the closed shell, and put
\[
 m(x)=\inf_{\xi\in\partial A}\{z(\xi)+d_\Omega(\xi,x)\},
                  \qquad b(y)=m(y)-z(y),\quad y\in\partial B .
\]
Thus hidden obstructions to straight segments are retained. For every smooth nonnegative $\chi$ on $\partial B$ not identically zero,
\[
 \lim_{Y\to+\infty}\frac1Y
      \log\int_{\partial B}\chi(y)c(iY,y)\,dS_y
          =-\min_{\operatorname{supp}\chi} b .                    \tag{8}
\]
In particular the actual family $c(t)$ has infinite linear span on every open real frequency interval with its poles omitted.

Here are details. The connected smooth shell has finite intrinsic diameter by compactness, local smooth boundary flattening and interior paths. The function $m$ is continuous up to its boundary, has $|\nabla m|\le1$ a.e. inside by local straight-line comparison, and equals $z$ on $\partial A$ by the displacement lower bound on length. The local boundary charts also give a global finite Lipschitz bound. The positive function
\[
             V=e^{-Yz}(1-\eta_{iY})
\]
solves $(-\Delta+Y^2)V=0$, with values $e^{-Yz}$ on $\partial A$ and zero on $\partial B$. Thus $c(iY)=-e^{Yz}\partial_\nu V>0$ on the latter.

For the upper bound fix $0<\epsilon<1/2$ and put $f=(1-\epsilon)m$. Choose a smooth lift $V_0=e^{-Yz}\chi_0$ using a cutoff equal to one near $\partial A$ and supported in its inner shell collar of width $\epsilon$ (reduce the width if necessary). On this collar $m-z\le 2\epsilon$ by the straight segment to the nearest point. With $Z=V-V_0$, testing the forced zero-boundary equation by $e^{2Yf}Z$ gives
\[
 \int_\Omega \left\{|\nabla(e^{Yf} Z)|^2+
      Y^2(1-|\nabla f|^2)e^{2Yf}|Z|^2\right\}
   =-\int_\Omega e^{2Yf}Z(-\Delta+Y^2)V_0 .
\]
The right side is bounded by $\|e^{Yf}Z\|_2 C_\epsilon(1+Y)^2 e^{C\epsilon Y}$ with $C$ independent of small $\epsilon$ by boundedness of $m$. Therefore $\|e^{Yf}V\|_2$ has a bound of the same exponential order for $Y\ge1$. Extend $\chi$ smoothly along short normals to a function $\tilde\chi$ supported in the outer collar over its support, of width at most $\epsilon$. On this support $f-z\ge\min_{\operatorname{supp}\chi} b-C'\epsilon$ by the same length bound. Green's identity against $e^{Yz}\tilde\chi$ expresses the desired integral up to sign as $\int V(-\Delta+Y^2)(e^{Yz}\tilde\chi)$. The asserted upper bound follows by Cauchy–Schwarz and then $\epsilon\downarrow0$.

For the lower bound we give the exact exponent of the elementary interior comparison used here. On a ball of radius $s$ around an interior point $x$, spherical averages with normalized area satisfy, writing $u=Ys$,
\[
 \fint V(x+s\theta)\,d\theta=\frac{\sinh u}{u}V(x),\qquad
 \fint\theta V(x+s\theta)\,d\theta
 =\frac{u\cosh u-\sinh u}{u^2}\frac{\nabla V(x)}{Y}.
\]
Indeed the zeroth spherical moment solves the radial modified Helmholtz equation regular at zero, giving the first formula. For the second apply the first also to each derivative, integrate the gradient over the ball, and use the divergence theorem. Positivity therefore implies
\[
 |\nabla\log V(x)|\le \frac{Y}{\coth(Ys)-1/(Ys)}
                        =Y+O_s(1)\qquad(Y\to\infty).              \tag{9}
\]
This costs distance times $Y$ with leading coefficient exactly one along any fixed compact interior path.

Fix a point $y$ with $\chi(y)>0$, and $\xi\in\partial A$ and a rectifiable path from $\xi$ to $y$ in the closed shell within $\epsilon$ of the infimum defining $m(y)$. For small fixed $r>0$ push this path into the interior by a smooth inward collar vector field for time $r$, equal to the normal translation at the boundary. In collar coordinates take depth $u$ to $u+r\zeta(u)$ with cutoff one near depth zero. The map has derivative norm at most $1+O(r)$ and sends the endpoints to $\xi_r=\xi+r\nu_A$ and $y_r=y-r\nu_B$. The pushed path stays a positive distance from the boundary.

At $\xi$ take a tangent ball of radius $r$ inside $A$ with center $\xi-r\nu_A$. In its concentric radius-$3r$ ball intersected with the shell, compare $V$ from below with
\[
 e^{-Y(z(\xi)+4r)}
    \frac rR\frac{\sinh(Y(3r-R))}{\sinh(2Yr)},\qquad
    R=|x-(\xi-r\nu_A)| .
\]
It solves the same equation for $r\le R\le 3r$, vanishes at $3r$, and does not exceed the prescribed inner boundary values. For small $r$ there is no outer wall in that ball. At $\xi_r$ the comparison gives $V(\xi_r)\ge c_r e^{-Y(z(\xi)+5r)}$ for large $Y$. Propagate by (9) along the pushed path to $y_r$. For $y'$ on a sufficiently small open neighborhood of $y$ with $\chi$ bounded below, the interior radius-$r$ tangent balls centered at $y'_r=y'-r\nu_B(y')$ lie in the shell up to the contact point. On their concentric spheres of radius $r/2$, $V$ has the same lower estimate with an additional cost $O(r)Y+O_r(1)$, uniformly: one may take $|y'_r-y_r|<r/4$ and use (9) along segments in the ball of radius $3r/4$ about $y_r$. The comparison on the annulus $r/2\le R\le r$ about $y'_r$ by the lower value times
\[
       \frac{r/2}{R}\frac{\sinh(Y(r-R))}{\sinh(Yr/2)}
\]
gives the same estimate for $-\partial_\nu V(y')$ with an extra factor $Y/(2\sinh(Yr/2))$, by the one-sided derivative at contact. Multiplication by $e^{Yz(y')}$ and integration over this fixed neighborhood gives the lower exponent at least $-b(y)-\epsilon-O(r)$, shrinking the neighborhood so that $|z(y')-z(y)|<r$. First let $r\downarrow0$, then $\epsilon\downarrow0$, and use continuity to approach the minimum over the support. This proves (8).

There is an outer point with $b=0$ by following the upward axial ray from a highest point of $\partial A$ to its first exit through $\partial B$. At a lowest point of $\partial B$ the length bound gives $b\ge2(\min_{\partial A}z-\min_{\partial B}z)>0$. Connectedness of the complete outer wall yields arbitrarily many patches with mutually disjoint ranges of $b$. Nonnegative tests in those patches give linearly independent scalar meromorphic functions $t\mapsto\int\chi c(t)$, since the distinct exponential rates in (8) preclude any nontrivial linear relation by taking the slowest decaying term first. The identity theorem gives independence on every real open interval away from poles.

Thus (3) holds in the following additional sense. For any fixed finite-dimensional space of smooth demodulated loads, the only load producing a pattern parallel to $F_A(t)$ at a nonexceptional frequency is zero; the discrete exceptional set may depend on the space. All Laurent coefficients of $c(t)$ at any chosen pole also have infinite-dimensional joint span, by the same meromorphic argument. In a coaxial configuration the test patches may be rotationally averaged without changing the moments. This last strengthening uses the real three-dimensional equation on the actual shell, without replacing the intrinsic distance by an unobstructed one.

## NBG-6. The actual varying outer load necessarily leaves the fixed modal space

Write $h_B(t)=p_t^{-1}\partial_{\nu_B}U_B(t)$ for the true pure exterior solution, in contrast to the driven shell load $c(t)$. The identity on $G_A$
\[
 T_t h_B(t)=w_B(t)-w_A(t),\qquad
 F_A(t)-F_B(t)=\mathcal E(t)h_B(t)
\]
uses $w_D=1-p_t^{-1}U_D^0$ as in N94. It follows from zero trace of the difference on $A$, its distributional equation in $G_A$, and outgoing uniqueness. If the match holds, the real derivative of the true pattern difference is
\[
              R\phi_*+\mathcal E(k)h_B'(k).
\]
The second term cannot cancel the first by (1). There is no justification for discarding it.

In fact $h_B(t)\in QE$ holds at most on a locally finite set of positive real frequencies, independently of any hypothesized match at $k$. To see this, local holomorphic dependence through the real frequencies and the upper-half-plane inverse of the nonnegative exterior Laplacian would extend a nondiscrete inclusion to all $t=iY$, $Y>0$. There $w_B$ satisfies $0\le w_B\le1$ by its real drift equation, trace one and decay at infinity. Put $v=1-w_B$. At a point $y_0$ of maximum height $z_0$ on $B$, take a ball of small fixed radius $r$ about $y_0$. In its intersection with the exterior, $z\ge z_0-Cr^2$ by the smooth graph with horizontal tangent. The function $e^{-Yz}v$ solves the modified Helmholtz equation and is zero at the actual wall. It is bounded above by
\[
 e^{-Y(z_0-Cr^2)}\frac{r\sinh(YR)}{R\sinh(Yr)},\qquad R=|x-y_0|,
\]
by comparison with the regular ball solution, using the bound one on $v$ at $R=r$. Thus for $R\le r/4$, $v\le C_r(1+Y)e^{-Yr/4}$ for sufficiently small fixed $r$ and large $Y$. Green's identity with patch tests there gives exponentially small moments of $h_B(iY)=\partial_\nu v$. As in NBG-2 this would give exponential decay of the full load in $QE$. But N94 gives $\int h_B(iY)=\|\nabla w_B(iY)\|^2\ge\operatorname{cap}(B)>0$ by the equilibrium variational principle. This proves the assertion.

The two high-drift suppressions compare distinct physical problems: the driven shell load is exponentially small on a low patch, the true outer load on a high patch. Neither limit continues its smallness to one preassigned real value. At that value the actual matching pressure can lie in $QE$ at an isolated frequency without violating either proof. In R998 the auxiliary modal statements NBG-1 through NBG-5 apply to the genuine geometry and the mixed shell mode. The actual mixed incident family would not have the maximum principle normalization used for the pure exterior in NBG-6. In particular the argument identifies where the prescribed illumination is used but does not turn a simple or isolated zero into impossibility.
