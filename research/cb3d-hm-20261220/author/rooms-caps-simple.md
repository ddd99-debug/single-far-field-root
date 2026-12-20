# Full room simplicity and a forced opposite atom after both infinite jet prescriptions

HM author proof. This is an existence refinement of [rooms-caps-allorders.md](rooms-caps-allorders.md). The rank conclusion no longer requires that the aperture derivative be zero. The argument first splits an unrestricted Dirichlet eigenspace by variations retaining a genuine common mode. The logarithmic edge coefficient of a *possible extra* mode detects the necessary variations. The final walls will have entirely different jets at the edge.

## 1. Result

Use $k=1$, $e=e_z$, $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$, $B=MA$, $JA=A$. Keep the fixed housing, center, radii, legal topology, positive size lower bounds and the full simultaneous conditions of the all-orders construction. In particular for each $0<\eta<1,\ L\ge1$, at both crossing circles the two smooth walls have all jets of the signed model paraboloids (U1) and their reflections. No open wall patch has rotational symmetry. Both circles admit the independent analytic $M,J$-even local model tests of every order. On the same pair an actual matched mixed wave has measure
\[
   \alpha=\delta_e+\delta_{-e}+h\,d\omega,\qquad
   h\in C^\infty(S^2;\mathbb C),\quad
   \alpha|_{\{\omega_z>\eta\}}=\delta_e,\qquad
   \Pi_L\alpha=\Pi_L\delta_e.
\]
It has nonzero outgoing far field and a real physical total. One can choose these examples so that
\[
      \dim_{\mathbb R}\ker_{\mathbb R}(-\Delta_Q^D-1)=1,\qquad
      \{\mu:\ F_A(\mu)=F_B(\mu)\}=\mathbb C\alpha .              \tag{S1}
\]
Here $F$ uses the whole complex far field, and the second space runs over **all** complex finite angular measures. No parity restriction or aperture equation is imposed on a possible rival. Thus one forward unit atom forces the other unit atom and the entire nonzero smooth correction. The two complete walls fail the pure pressure test and have a positive pure far-field discrepancy as in the all-orders note.

In this refinement closeness in $C^1$ may be taken to the fixed **rotating scalar** template. The preliminary nonrotating perturbations may depend on the requested data. We do not assert (S1) for every choice of parameters in the earlier construction.

## 2. The scalar fold and admissible variations

Start with the rotating scalar solution $W$ of [rooms-caps-mask.md](rooms-caps-mask.md) §2 at $\epsilon=0$, at sufficiently small fixed $\delta>0$. Work in relative coordinates, so $r^2=y^2+z^2$ and $(y,z)=r(\sin\phi,\cos\phi)$. The radius circles $C_i,C_o$ in $x=0$ are at $R_i=\sqrt{1/\delta}$ and $R_o=\sqrt{2/\delta}$. Recall the following facts from [rooms-caps.md](rooms-caps.md) §§2–5 with the scalar replacement. The common fluids are the unbounded $E$ and the hidden $H$. The material overlap $A\cap B$ is the connected open ring between the signed graphs for $R_i<r<R_o$. Put $O=\mathbb R^3\setminus\bar E$ and $Q=O\cap G_A$, using the actual own exterior $G_A$. This is a connected bounded Lipschitz room. Its boundary is smooth across $C_i$ and has just one edge, the right angle at $C_o$. Its two faces at $C_o$ are the negative annulus of $A$ touching the overlap and the exposed $\Sigma$ of $B$ touching $E$. There $Q$ takes the negative-$x$ wedge. The real analytic $W$ vanishes on both walls. Its outward pressure $q_W=\partial_{\nu_Q}W$ does not vanish anywhere on the open faces away from the two circles and has a simple zero on approach to either circle along each face. Indeed the roots are regular off the circles, including the fold, and at either circle the leading term is a strictly positive multiple of $(r-R)^2-x^2$.

Fix the compact source interval $K\Subset(R_i,R_o)$ of [rooms-caps-jets.md](rooms-caps-jets.md) §3 with $\sqrt{R_iR_o}$ in its interior. The standing operator $S$ uses $\cos|X-Y|/|X-Y|$ and the normalized angular averages of (P5) in the mask note. First use axisymmetric, $M$-even, real test waves
\[
                    P=P_{\rm reg}+S\lambda,
\]
with $P_{\rm reg}$ any real linear combination of rotational and $M$ averages of cosine plane waves, and $\lambda$ any finite list of uniform real densities on the concentric circles in $x=0$ of radii in $K$. Impose the four scalar rows
\[
       \mathcal R P=0,\qquad
       \mathcal R P=\big(P(0,R),\partial_rP(0,R)\big)_{R=R_i,R_o}.
\]
These waves are analytic near $\bar Q$ and both full walls. For small real $\tau$, $W+\tau P$ gives a smooth paired deformation with unchanged circles and slopes. This also holds for $J$-even finite angular additions to $P$ satisfying the rows in every angle. Indeed the double factors at both circles are retained and the derivative with respect to $x^2$ stays negative. Away from there use the ordinary simple roots and regular level surfaces. The fields all solve the Helmholtz equation off the carriers, so the prescribed pressure-zero crossings still have right angles. The deformations can be realized by ambient maps differentiable in $\tau$ in $C^1$. For example near either circle scale $x$ by the smooth ratio of the new and old signed graph heights, using their simple zeros, and use normal collar shifts away from the circles as in §4 of the jets note. These operations may be cut off smoothly in fixed transition regions off the crossings. The new field gives an exact mode on the varying $Q$.

## 3. A conormal logarithm in the negative wedge

All calculations in this section are at the initial rotating geometry. Put $R=R_o$ and
\[
 X=(r-R)/R=\rho\cos(t-\pi/4),\qquad
 Y=x/R=\rho\sin(t-\pi/4).
\]
Write $t_0(\rho)$ and $t_1(\rho)$ for the analytic angle functions from the exterior wedge in [rooms-caps-rank.md](rooms-caps-rank.md) §2. The rays of $Q$ are $t_1(-\rho)-\pi$ and $t_0(\rho)$, limiting to $-\pi/2$ and $0$. The last ray belongs to $\Sigma$. To avoid conflicts with chamber and field names denote the constants $H,W$ in (R2) of that note by $\mathfrak H,\mathfrak W$. Equations (R1)–(R2) and §3 there give
\[
 q_m^*=(m+1)(m+3),\qquad
 \mathfrak H>0,\quad \mathfrak W<-1,\qquad
 V_m=(q_m^*-15)\mathfrak W.                                      \tag{S2}
\]
The star distinguishes this scalar from a conormal. In particular $V_2=0$ exactly because the scalar fold has its actual analytic mode. Only the finite polynomial recurrence and this unperturbed sign are used from the rank note here.

Consider a nonzero real meridian solution $u$ of a single azimuthal order $n\ge0$, local $H^1$ up to this edge with zero trace on both rays. The meridian amplitude of its outward physical derivative along $t_0$ has the form
\[
 q_u(\rho)=a\rho^{m-1}
  \left(1+\sum_{j=1}^3 a_j\rho^j+
                   C_{m,n}\rho^4\log\rho+O(\rho^4)\right),
 \qquad
 C_{m,n}=\frac{\mathfrak H}{2\pi}
        \frac{m+4}{q_m^*}\big[(q_m^*-15)\mathfrak W-n^2\big] ,    \tag{S3}
\]
for some finite even $m\ge2$ and $a\ne0$. The gradient is $O(\rho^{m-1})$ in the closed local wedge. The first conormal coefficient determines the leading interior coefficient for the given mode.

### Existence of the expansion

Here are details for weak solutions, since actual room modes need not be smooth across a corner. Set $V=\sqrt{1+X}\,u$. Its transverse equation is
\[
       \Delta_{X,Y}V+p(X)V=0,\qquad
              p(X)=R^2+(1/4-n^2)(1+X)^{-2}.
\]
Use $s=-\log\rho$ and map the moving interval in $t$ affinely to $-\pi/2<\theta<0$ at each $s$. After multiplication by $\rho^2$ the operator on the half-strip is
\[
             \partial_s^2+\partial_\theta^2+\mathcal P ,
\]
with all coefficients of $\mathcal P$, through order two, $O(e^{-s})$ together with all their strip derivatives. This follows by the analytic endpoints and the limiting identity affine map. The transverse gradient energy and angular Poincaré give finite strip $H^1$ norm at the infinite end. Local elliptic estimates on translated slabs of bounded width, with homogeneous Dirichlet estimates on the two straight sides and Sobolev embedding, bound every fixed derivative there uniformly. The constants are uniform by the displayed coefficient bounds and ellipticity.

Use the following elementary strip expansion. For a bounded smooth function with bounded derivatives, zero side values and flat-strip Laplacian $O(e^{-\lambda s})$ through all derivatives, $\lambda>0$ not an even integer, the function is
\[
             \sum_{0<2j<\lambda} b_j e^{-2js}\sin(2j\theta)
                               +O(e^{-\lambda s})
\]
through all strip derivatives. Cut off at a finite $s$ and extend by zero to the full strip. In the sine coefficient of frequency $k=2j$ apply the full-line bounded inverse of $\partial_s^2-k^2$, with kernel $-e^{-k|s-t|}/(2k)$, to the resulting forcing. For $k>\lambda$ the bound is $C e^{-\lambda s}/(k^2-\lambda^2)$, summable. For $k<\lambda$ extract the integral with kernel $-e^{-ks}e^{kt}/(2k)$ on the full line, with remainder $O(e^{-\lambda s})$ from $t>s$. The uniformly converging expansion agrees with the function by completeness. The remainder estimates for derivatives follow from the same local slab estimates for the flat operator.

Start with $\lambda=1/2$ and increase by one whenever the residual has decayed at the previous exponent, using the extra $e^{-s}$ of $\mathcal P$. This yields either a first nonzero even order $m$ with leading term $A\rho^m\sin(mt)$ and error $O(\rho^{m+1/2})$, or decay faster than every power.

To rule out the latter alternative, choose a positive local solution $\psi(X)$ of $\psi''+p\psi=0$ with data $(1,0)$ at zero. Then $V/\psi$ satisfies $\operatorname{div}(\psi^2\nabla(V/\psi))=0$. The two orthogonal analytic arcs admit a local analytic chart from a quadrant which has orthogonal coordinate vectors along both axes. In detail let $\gamma_1(a),\gamma_2(b)$ be unit-speed parametrizations from the vertex on the two arcs, with inward unit normals $N_1,N_2$ into the sector. Start with $\gamma_1(a)+\gamma_2(b)-\gamma_1(0)+ab\,D(a,b)$. Require the missing transverse derivatives along the axes to be $l_1(a)N_1(a)$ and $l_2(b)N_2(b)$ respectively. Set $l_j(0)=1$ and choose their two first derivatives so these vector functions have the same derivative at zero. This is possible by independence of the two normals. Then
\[
 D(a,0)=\frac{l_1(a)N_1(a)-\gamma_2'(0)}a,\qquad
 D(0,b)=\frac{l_2(b)N_2(b)-\gamma_1'(0)}b
\]
are analytic with the same value at zero. Extend them by their sum minus that value. The map has orthogonal differential at zero and gives the required chart.

The transformed symmetric coefficient has off-diagonal zero on both axes. Oddly reflect the solution in each axis, reflecting the diagonal entries evenly and the off-diagonal entries oddly. This gives a weak divergence solution in a ball, by testing with the double odd part of a smooth test function, with positive uniformly elliptic Lipschitz coefficient equal to the identity at zero. The frequency computation of §2 of the rank note applies verbatim with dimension two to this divergence equation. The integrations are justified also for the weak reflection by local $H^2$ regularity for Lipschitz coefficients. It yields a power lower bound on the spherical square norm of each nonzero germ. This contradicts decay to all orders. Hence $m$ is finite.

Starting at that term, compute homogeneous terms of degrees $m+j$, $1\le j\le4$, by the polynomial recurrence in §2 of the rank note with the azimuthal operator replaced by $1/4-n^2$. The homogeneous terms through $j=3$ exist. In fact all terms of degree $m+i$ there are homogeneous polynomials, with frequencies of the parity of $m+i$. Replacing the ray $t_1(\rho)$ by $t_1(-\rho)-\pi$ multiplies its whole coefficient at total degree $m+j$ by $(-1)^{m+j}$, leaving the polynomial compatibility unchanged. In particular $h_{20}+h_{21}=0$ and the free sine at $m+2$ is retained. At degree $m+4$, use the particular solution and the cosine coefficient $h_{40}$. In the notation of that recurrence the remaining defect is
\[
             h_{40}-h_{41}
                 =\frac{m\mathfrak H}{4q_m^*}(V_m-n^2)A .
\]
Add the harmonic function
\[
       b\rho^{m+4}
        \big(\log\rho\,\sin((m+4)t)+t\cos((m+4)t)\big),
       \qquad b=2(h_{40}-h_{41})/\pi .
\]
It is the derivative with respect to the exponent of $\rho^\lambda\sin(\lambda t)$ at $\lambda=m+4$. Its contribution at the limiting second ray, after dividing by $(-1)^{m/2}$, is $-\pi b/2$, just what is needed. At the first ray it contributes zero at that order.

To see that these formal terms are actual asymptotic terms, suppose the error through degree $m+j-1$ is $O(\rho^{m+j-1/2})$ in every strip derivative. Subtract the next particular and boundary terms just specified. The new error still satisfies this coarse estimate. Its side values and the result of applying the full strip operator to it are $O(\rho^{m+j+1}(1+|\log\rho|))$ with all derivatives by the canceled equations. Subtract the linear interpolation of the two side errors in $\theta$, of the same small order. The flat-strip forcing is now $O(\rho^{m+j+1/2})$ because of the factor in $\mathcal P$. Apply the strip expansion at $\lambda=m+j+1/2$. Only a homogeneous sine at degree $m+j$ can be new, and only when this is even. Replacing $\theta$ by $t$ in that term costs $O(\rho^{m+j+1})$ throughout. This proves the induction including the free sines. Finally the physical conormal derivative on the first ray takes the leading angular derivative divided by $R\rho$, up to an analytic nonzero multiplier. Indeed the trace derivative along the ray vanishes and the normal differs from the angular normal by the analytic slope correction. The factor $(1+X)^{-1/2}$ is analytic too. Thus the relative logarithmic coefficient is $(m+4)b/(m A)$, giving (S3).

## 4. The full shape form

Let $\mathcal E$ be the real eigenspace of $Q$ at one, without any symmetries. It has finite dimension by compactness. All its functions use finitely many angular orders bounded by a common $n_*$ because $Q$ is rotational and the angular energy of order $n$ is at least $n^2/(\sup_Q r)^2$ times the squared norm. Apply this to each Fourier projection, which is a mode or zero. In particular their gradients vanish at least linearly toward $C_o$ by §3.

For $v,w\in\mathcal E$ the derivative of the pulled-back Dirichlet form minus the mass form under the deformation of §2 is
\[
        B_P(v,w)=-\int_{\partial Q}\dot X_\nu\,q_v q_w\,dS
                 =\int_{\partial Q}P\frac{q_v q_w}{q_W}\,dS .      \tag{S4}
\]
Here $\dot X$ is the ambient velocity at zero and $q_v=\partial_{\nu_Q}v$. For the first equality integrate the divergence of
\[
 \dot X(\nabla v\cdot\nabla w-vw)
       -(\dot X\cdot\nabla v)\nabla w-(\dot X\cdot\nabla w)\nabla v .
\]
The Helmholtz equations cancel the terms without derivatives of $\dot X$ and the remaining terms give the volume derivative by the Jacobian and inverse matrix rules. The edge tube contributes a vanishing error by §3. For the other equality differentiate the zero on each open face. At $C_i$ the quotient may have a simple pole, but $P$ vanishes to second order. Thus the integrals in (S4) are ordinary integrals. Also $B_P(W,v)=0$ by Green's identity, since $P$ solves on $Q$ and $v$ has zero trace.

We claim that for every $w\in\mathcal E$ independent of $W$, **some** constrained axisymmetric $P$ in §2 satisfies $B_P(w,w)\ne0$. The next two sections prove the claim. For now, it implies that some single form $B_P$ is invertible on $\mathcal E\ominus\mathbb R W$. Indeed choose one of maximal rank on this complement. If its kernel is nonzero choose another admissible form nonzero on the square of a kernel vector. The combination with a small nonzero multiple of the latter has higher rank, as seen on the previous nonsingular block enlarged by that vector. Its enlarged determinant has a nonzero first derivative. This contradicts maximality. When the complement is empty one can simply use zero.

This invertibility implies full simplicity on the deformed room for every small nonzero $\tau$. Otherwise take normalized second modes orthogonal to the retained $W+\tau P$ along a sequence $\tau\to0$. After pullback and extraction they converge weakly in $H^1_0(Q)$ and strongly in $L^2$ to a unit $w\in\mathcal E$ orthogonal to $W$. For any fixed $v\in\mathcal E$ both the pulled-back form and the original form vanish on the pulled-back mode paired with $v$. Subtract, divide by $\tau$ and pass to the limit, using differentiability in form norm from the $C^1$ maps. This gives $B_P(w,v)=0$ for every $v$, a contradiction. The proof works unchanged for the allowed finite angular additions.

## 5. A dual field forced by hypothetical failure of detection

Suppose the claim fails for some $w$. Subtract a real multiple of $W$ so that the azimuthal mean of $w$ has no leading degree two at $C_o$. This is possible by the nonzero scalar leading term of $W$, and (S4) still vanishes for the new $w$ paired with itself under every admissible variation. This $w$ is nonzero.

On the boundary of $Q$ form the compactly supported real distribution
\[
                         D=(q_w^2/q_W)\,dS .
\]
Near $C_i$ take the principal value by cutting out $|r-R_i|<\varepsilon$ on the smooth graph and passing to the limit. The quotient is a smooth numerator divided by $r-R_i$ there. Near $C_o$ it is $O(\rho)$ on either face by §3, requiring no regularization. Average $D$ by all rotations about $x$ and by $M$, calling the result $D_0$. On our symmetric waves with the four rows zero its pairing is still the ordinary integral (S4). Thus, on the entire unconstrained real test space of §2, the functional of $D_0$ factors through the four rows. This follows by linear algebra on the image of the row map, extending a functional to $\mathbb R^4$ if necessary. Subtract the corresponding linear combination of four invariant circle distributions, the uniform evaluations and uniform radial derivative evaluations at the two circles. The resulting real distribution $G$ annihilates every unconstrained test wave.

Consider the real potential
\[
       Z=\frac{\cos|\cdot|}{4\pi|\cdot|}*G,\qquad
                                (-\Delta-1)Z=G .
\]
It vanishes throughout $E$. In fact the symmetry of $G$ gives inversion invariance as well, so the regular tests force its Fourier transform to vanish on the whole unit sphere, including the sine part. The convolution with $\sin|\cdot|/|\cdot|$ is therefore zero by the spherical average identity. Consequently $Z$ equals the outgoing potential and has zero far field. This argument also applies to the present finite-order compact distribution by differentiating the smooth remote kernel expansion. Rellich uniqueness and continuation give the assertion. Furthermore testing $G$ against the standing unit charges on radii in $K$ gives $Z=0$ on the open annulus of those radii in $x=0$, since $Z$ is rotational. There $\partial_x Z=0$ by $M$ symmetry, hence $Z=0$ in the entire connected material overlap by Cauchy uniqueness. The support of $G$ is disjoint from both these open sets.

In a neighborhood of $C_o$ the averaged surface density terms have continuous bounded potentials. Locally their densities are bounded on finitely many smooth half-sheets, and the integral of $1/|X-Y|$ on such sheet pieces within distance $d$ of $X$ is $O(d)$ uniformly. All remote singularities give smooth terms. The additional uniform radial derivative and value distributions at $C_o$ would yield respectively a nonzero simple pole and a logarithm on approach along $x=0$ from within the overlap, by (U3) of the jets note with the differentiated radius taken as the source variable. Since $Z=0$ there, the derivative coefficient must vanish first, then the value coefficient. Thus $Z$ is continuous near $C_o$ and belongs there to local $H^1$. For the latter, the remaining surface densities are locally in $H^{-1}$ by the trace estimate, so the local elliptic estimate applies to the bounded potential.

The wedge of $Q$ near $C_o$ has zero boundary values of $Z$ on both sides. The adjacent regions are precisely the overlap and $E$ just treated. Off the vertex on either local face, the reflected surface of $M Q$ does not meet it. Testing the equation for $Z$ there and integrating by parts from the $Q$ side gives
\[
                q_Z=\frac12\,\frac{\langle q_w^2\rangle_\phi}{q_W},
                 \qquad
           \langle f\rangle_\phi=\int f(\phi)\frac{d\phi}{2\pi}.   \tag{S5}
\]
The factor $1/2$ is from the $M$ averaging. Both derivatives use the outward side of $Q$. We need only this local Dirichlet solution. No vanishing or smoothness through the hidden region is presumed.

## 6. The incompatible logarithms

Write $w$ in a real orthonormal azimuthal basis (normalized average). For each nonzero meridian component let $m_j,n_j,a_j^*$ denote its degree, order and leading conormal coefficient in (S3). No nonzero component can vanish identically near the edge, by interior continuation. Let $m$ be the least $m_j$. The leading order on the right of (S5) along $\Sigma$ is $2m-3$ and its coefficient is nonzero, since the numerator is a sum of squares and $q_W$ has a simple zero. The relative logarithm at the fourth correction has coefficient
\[
                2\sum_{m_j=m}\gamma_j C_{m,n_j},
       \qquad \gamma_j=\frac{(a_j^*)^2}{\sum_{m_l=m}(a_l^*)^2}.
\]
Indeed all higher degrees start at least two orders later, and their squares contribute at most ordinary power terms through this correction. The analytic denominator has no logs. Thus the meridian of $Z$ in this wedge is not identically zero. It has order zero in azimuth, so (S3) forces its leading degree to be $2m-2$ and
\[
                       C_{2m-2,0}
                            =2\sum_{m_j=m}\gamma_j C_{m,n_j}.      \tag{S6}
\]

For $m=2$ the left side vanishes and every order on the right is positive in azimuth by our subtraction. Each of its coefficients $C_{2,n_j}$ is strictly negative, impossible. For $m\ge4$ put
\[
           d(m)=(m+4)\left(1-\frac{15}{(m+1)(m+3)}\right).
\]
Then $d(2m-2)<2d(m)$. At $m=4$ this follows from $d(6)=480/63<320/35=2d(4)$. For $m\ge6$ the difference $2d(m)-d(2m-2)$ exceeds $6-30(m+4)/((m+1)(m+3))>0$. Since $\mathfrak W<0$ and every $n_j^2$ adds a nonpositive term in (S3), the right side of (S6) is strictly smaller than the left side. This proves detection, hence the spectral splitting in §4.

## 7. Simplicity with all outgoing moment conditions

Use the same translation $T e$, $0<T\in2\pi\mathbb N$, fixed sufficiently large as in §3 of the jets note. Fix the desired $\eta,L$. Let $A\lambda$ in this section denote the angular transform (P5) of a source list, and $\mathcal M\mu=\Pi_L(e^{-iT\omega_z}\mu)$. We need to make
\[
                           \mathcal M A\lambda=0                 \tag{S7}
\]
for the list in the chosen splitting perturbation $P$. It is sufficient to use extra real cosine densities of orders strictly greater than $2n_*$ on finitely many radii in $K$ with $\mathcal R S\lambda^{\rm hi}=0$. Such an addition is invisible to (S4) on the entire original $\mathcal E$, by azimuthal orthogonality against the products of its pressures and the radial denominator. This remains an ordinary integral since the four rows vanish.

Here is the needed high-order surjectivity. The range of $\mathcal M A$ on these additions is the entire real space $\mathcal P$ of $M,J$-invariant Hermitian spherical polynomials through degree $L$. Suppose $g\in\mathcal P$ is orthogonal to this range, using the real part of the complex inner product. As in §4 of the mask note,
\[
              Z_g(Y)=\int_{S^2}
                 e^{-i\omega\cdot(Y+Te)}\overline{g(\omega)}\,d\omega
\]
is real on real space and $M,J$ even. For each $n>2n_*$ its cosine coefficient in the mirror plane factors, on finite point combinations of radii in $K$, through the four scalar row functions of the kernel $L_n$ there. Consequently it is a linear combination of these functions first on $K$, then throughout $(R_i,R_o)$ by analyticity. The coefficient is smooth at both endpoints, so the pole and logarithm in (U3) force all four multipliers to vanish. The full angular mode of $Z_g$ therefore vanishes everywhere, by Cauchy uniqueness using evenness in $x$. The sine modes already vanish by $J$.

Projection onto azimuths commutes with the Fourier wave transform. Injectivity by polynomial moments shows that the density $e^{-iT\omega_z}\bar g(\omega)$ has only orders through $2n_*$ about the $x$ axis. If $g\ne0$, choose a latitude $|\omega_x|<1$ where $\bar g$ is a nonzero trigonometric polynomial. With $\zeta=e^{i\phi}$ this polynomial is multiplied by
\[
          \exp\!\left(-iT\sqrt{1-\omega_x^2}
                                  (\zeta+\zeta^{-1})/2\right).
\]
The product has an essential singularity at zero. It cannot equal a Laurent polynomial on the unit circle, by analytic continuation in the punctured plane. This contradiction proves surjectivity by finite dimensionality, using finite lists and no limit of densities. The nonzero translation is important here.

Choose one such addition canceling the moments in (S7). The combined perturbation, still called $P=P_{\rm reg}+S\lambda$, has finite azimuthal support, all four zero rows and unchanged splitting form. Fix sufficiently small nonzero $\tau$ so $W+\tau P$ has a simple full eigenvalue one on its own room. This property persists under sufficiently small simultaneous $C^1$ deformations carrying a known nonzero mode. Otherwise two orthonormal modes would have orthonormal limits on the original room by pullback compactness as in §4.

Add also a small regular solution $\epsilon W_c$, where $W_c$ is the even Helmholtz evolution of $(s-a)^3(s-b)^3\delta z^2$ of the jets note. This retains simplicity for small $\epsilon$. At either crossing the plane data in $t=r-R$ now have the form
\[
          t^2 c_R(\phi)+t^3 d_R(\phi)+O(t^4),
           \qquad c_R>0 .
\]
Both coefficients have finite cosine support. Varying $\epsilon$ leaves $c_R$ fixed and varies $d_R$ by a nonzero multiple of $\cos^2\phi$. Hence at each circle at most one choice of $\epsilon$ makes $d_R/c_R$ constant. Avoid both exceptions. In the even continuation the coefficient of $x^2$ is $-c_R-(3d_R+c_R/R)t+O(t^2)$ by the PDE. Therefore in the signed root the coefficient following the linear term is nonconstant. This supplies strict angular distinctions on each of the three sheet components required by §3 of the all-orders note. We may take $\tau,\epsilon$ as small as desired in this order. Write the resulting preliminary field as
\[
 W_{\rm reg}+S\lambda_b,\qquad
 W_{\rm reg}=W+\tau P_{\rm reg}+\epsilon W_c,\qquad
 \lambda_b=\tau\lambda,\qquad \mathcal M A\lambda_b=0 .
\]

## 8. Reinstating both all-order prescriptions and the physical incident wave

The exact modifications of the earlier constructions are as follows. Expand $c_R(\phi)=\sum_m c_{m,R}\cos(m\phi)$, with ordinary cosine coefficients. In place of (U2) take the plane datum
\[
                 \sum_m c_{m,R}P_{m,R}(r)^2\cos(m\phi) .          \tag{S8}
\]
Here $P_{m,R}$ is the normalized meridian ODE solution of §2 of the jets note. Its products in the two parabolic coordinates vanish on the same two model sheets for every $m$. Consequently (S8) has these model germs and exactly the preliminary field's rows of orders zero, one and two at each circle. Its leading coefficient is bounded away from zero.

First prescribe through any fixed $p_0\ge8$. The finite angular support, now allowed to be larger, suffices for the near-ring correction of §3 of the jets note. Solve for $\lambda_h$ to correct the preliminary jets to (S8), with distance parameter $h>0$. The scaled right sides are still $O(h^3)$ and all finitely many angular systems have the same invertible Vandermonde limits. Use
\[
               \lambda^0=\lambda_b+\lambda_h-B_0\mathcal M A\lambda_h,
                       \qquad \mathcal M A\lambda^0=0 ,
\]
where $B_0$ has zero rows through $p_0$ as there. All $C^1$ stability estimates of §4 of the jets note apply to the change from the preliminary field. The moving densities and their angular derivatives are $O(h^3)$, and $c_R$ is strictly positive in every angle. Take $h$ small enough to remain in the neighborhood of full simplicity and of the angular distinctions.

In the simultaneous regular approximation and (U4) of §5 of the jets note use $W_{\rm reg}$ throughout in place of the regular target $W$. It belongs to the allowed output space since it adds only a regular finite Herglotz measure and a finite directional derivative wave. In particular the subtraction in (U4) is $-N D_1W_{\rm reg}$, without adding the standing sources to the regular approximation. All nonzero rows are retained in this subtraction, including possible nonzero lower rows of $W_{\rm reg}$ separately. Use the new $\lambda^0$ above. Then
\[
    \mathcal R_{p_0}\big[(\mathcal Hq+S\lambda_{\rm out})/N\big]
                 =\mathcal R_{p_0}(W_{\rm reg}+S\lambda^0)
\]
by that equation, where $\lambda_{\rm out}$ denotes the full solved source list. Its two moment equalities (P10) use precisely $\mathcal M A\lambda^0=0$. Include the finite radii of $\lambda_b$ in the list for the mask correction. These radii lie in $K$ with fixed clearance. The norm estimate following (U4) still makes the scaled physical field arbitrarily close on the fixed collars after $h$ is fixed. Thus the preliminary simplicity, topology and strict inequalities persist.

Now run the all-orders increments (V2)–(V4) with targets $N$ times (S8). The target Fourier series are finite and the initial source densities have factorially decreasing coefficients as required. The hypotheses and bounds for each increment are unchanged. In the limiting smooth root formula (V5) the value at $t=0$ is $N c_R(\phi)(1-\zeta^2)$, with the same uniform nondegeneracy. Hence the full infinite jets, positivity and regularity follow there as proved. The chosen strict distinctions on the three components persist by sufficiently small $C^1$ changes, so the argument of §3 of the all-orders note rules out any open rotating patch. Taking the cumulative tolerance sufficiently small keeps both final walls within the full simplicity neighborhood by the same $C^1$ paired identifications. The final field supplies a nonzero Dirichlet mode on $Q$, and the mixed measure and radiation identities hold exactly by §4 of that note. The prescribed plane pressure gap and cost bound persist as well by staying near the original rotating template.

## 9. A unique input on the final pair

For any matching incident measure $\mu$ the actual own total $U_A(\mu)$ restricts to a Dirichlet mode on $Q$. On the exposed face this follows by equality on $E$, by Rellich and continuation, and by the zero trace of $U_B(\mu)$ there. On the other faces it is the own zero trace of $U_A(\mu)$. The mode is in $H^1_0(Q)$ since the room is Lipschitz and the physical field is smooth up to the own wall. There is no equality assumption in the hidden fluid. This complex linear restriction map is injective. Indeed a zero restriction forces zero on the connected own exterior, making the entire incident wave outgoing at infinity. Its imaginary flux vanishes by regularity in the ball, so its far field vanishes and continuation gives zero everywhere. Polynomial moments then give $\mu=0$.

The real eigenspace just proved simple has a one-dimensional complexification. The constructed $\alpha$ is nonzero and realized. This proves (S1). In particular the entire input is fixed by its forward atomic coefficient, including $h\ne0$ by the degree-zero moment. No correction, singular or smooth, lacking the reverse atom can retain the forward unit atom and give a match here. Neither can one obtain an independent real phase by changing the aperture derivative. This obstruction uses the complete room, even though both infinite sequences of model edge tests admit local alternatives. It leaves open geometries with a higher-dimensional room eigenspace in the original pure problem.
