Run_id: 20261221T133200Z_ca920e268c21. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$

Use the right-angle one chamber setting with fixed impedance $i\mathrm{Id}$. Prove HW1–5 (phase-level sign in the true interior shape form) and HS1–7 including the limiting arguments on finite-regularity priors, the high-frequency remainder and the step and cost assertions. The chart and physics inputs are included below and must be checked. No HS8 physical application, no realization of indefinite descent and no general uniqueness claim are part of this submission.
# Paid descent from a visible component of the true Robin error

## HS1. Scope and statement

Use the one-room mirror geometry of (R1) with the fixed envelope $O$, incident $e^{iz}$, and two true pressure inputs $g=(g_1,g_2)$. In this proof take the fixed local impedance $C=i\,\mathrm{Id}$ throughout. This is a separate experiment with the same physical zero as the other Robin tests. No decreases of different objectives are added. Write
$$
       v=(v_1,v_2),\quad t=\gamma v,\quad
       \tau^2=\Phi=\|t\|_2^2=-\Im\sum_j\int_\Sigma g_j t_j,
       \qquad b=\partial_\nu v|_I=P+i\tau Q_0                  \tag{HS.1}
$$
at a positive-error state. $\nu$ points out of the room. The pairs $P,Q_0$ are real. All controls will be real smooth graph velocities on a fixed compact **interior** patch of the buried face, at positive distance from $\Sigma$. They need not preserve extra symmetries or a Dirichlet eigenvalue at nonzero losses.

Use the full reference graph chart of HR1 with its safe margins. Impose in addition a fixed sufficiently high finite $C^M$ bound. One can choose $M$ once, independent of the desired smooth motion norm. All arguments below need only finitely many derivatives for the estimated signs, then the chosen velocities are smoothed in the reference chart. In particular the $C^{M-1}$ closure is compact and the real local field estimates hold through the required finite orders there.

Here is the local geometric condition on that chart class. On a buried patch in a slightly larger compact coordinate neighborhood, the real pressure pair $P=p(\cos\theta,\sin\theta)$ has $p>0$ and a regular real phase $\theta$ with a rectangle of level arcs as in HW4 of [flow-phase-wave.md](flow-phase-wave.md). On all arcs of an open interval of the level values require (HW.9). It is sufficient to impose this at each **zero-loss limit** in the closure, allowing the rectangle to depend on the limit, with the patch neighborhood prescribed in advance. Equivalently for the applications below one can arrange a neighborhood on which the test has strict margins. For example it suffices that the relevant arcs have subarcs of length $L>\pi$ on which $|w|^2<1-\pi^2/L^2$ with strict margin, where $w$ is the mixed entry of the second fundamental form between the level tangent and the perpendicular tangent.

Choose any finite list of bounded real linear functionals $\ell_l$ on the pair of complex $L^2(\Sigma)$ spaces, and $\delta>0$. Call a state visible for this list if
$$
                       \max_l|\ell_l(t)|\ge\delta\tau .           \tag{HS.2}
$$
There exist $\tau_*>0$, $c>0$, $A<\infty$ and, for each fixed $r\ge0$, finite $C_r,A_r$ such that at every visible state with $0<\tau\le\tau_*$ and fixed safety margin one can make a smooth reference increment $\xi$, supported in the patch neighborhood, with
$$
 \begin{split}
         \|\xi\|_{C^r}&\le C_r\sqrt\tau\,(1+|\log\tau|)^{A_r},\\
          \Phi_{\rm new}
             &\le\big(1-c(1+|\log\tau|)^{-A}\big)\Phi .            \tag{HS.3}
 \end{split}
$$
This is an actual nonlinear update with the same $O,g,C$. It does not assume a lower bound on any projected shape derivative. Even where all the leading first-order tests and the rank test are nearly degenerate, we use the high-frequency **second** variation and pay for its dissipative term.

In particular from a sufficiently small positive starting state with fixed low-order margin, one can keep paying for the updates until (HS.2) fails or a true zero is reached as a finite state or a smooth limit. In the latter cases the physical conditions give a genuine mirror counterexample. In the former case the cost of reaching a state past this test is itself controlled as in HS7. The result gives no claim that small visible states persist. A trajectory losing visibility at higher and higher frequencies is a remaining case. The geometry test is local on the buried patch and the constants may depend on the full fixed chart and envelope.

. Proof:
# theorem thm:phase_step_dissipative

## statement
Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$

Use the right-angle one chamber setting with fixed impedance $i\mathrm{Id}$. Prove HW1–5 (phase-level sign in the true interior shape form) and HS1–7 including the limiting arguments on finite-regularity priors, the high-frequency remainder and the step and cost assertions. The chart and physics inputs are included below and must be checked. No HS8 physical application, no realization of indefinite descent and no general uniqueness claim are part of this submission.
# Paid descent from a visible component of the true Robin error

## HS1. Scope and statement

Use the one-room mirror geometry of (R1) with the fixed envelope $O$, incident $e^{iz}$, and two true pressure inputs $g=(g_1,g_2)$. In this proof take the fixed local impedance $C=i\,\mathrm{Id}$ throughout. This is a separate experiment with the same physical zero as the other Robin tests. No decreases of different objectives are added. Write
$$
       v=(v_1,v_2),\quad t=\gamma v,\quad
       \tau^2=\Phi=\|t\|_2^2=-\Im\sum_j\int_\Sigma g_j t_j,
       \qquad b=\partial_\nu v|_I=P+i\tau Q_0                  \tag{HS.1}
$$
at a positive-error state. $\nu$ points out of the room. The pairs $P,Q_0$ are real. All controls will be real smooth graph velocities on a fixed compact **interior** patch of the buried face, at positive distance from $\Sigma$. They need not preserve extra symmetries or a Dirichlet eigenvalue at nonzero losses.

Use the full reference graph chart of HR1 with its safe margins. Impose in addition a fixed sufficiently high finite $C^M$ bound. One can choose $M$ once, independent of the desired smooth motion norm. All arguments below need only finitely many derivatives for the estimated signs, then the chosen velocities are smoothed in the reference chart. In particular the $C^{M-1}$ closure is compact and the real local field estimates hold through the required finite orders there.

Here is the local geometric condition on that chart class. On a buried patch in a slightly larger compact coordinate neighborhood, the real pressure pair $P=p(\cos\theta,\sin\theta)$ has $p>0$ and a regular real phase $\theta$ with a rectangle of level arcs as in HW4 of [flow-phase-wave.md](flow-phase-wave.md). On all arcs of an open interval of the level values require (HW.9). It is sufficient to impose this at each **zero-loss limit** in the closure, allowing the rectangle to depend on the limit, with the patch neighborhood prescribed in advance. Equivalently for the applications below one can arrange a neighborhood on which the test has strict margins. For example it suffices that the relevant arcs have subarcs of length $L>\pi$ on which $|w|^2<1-\pi^2/L^2$ with strict margin, where $w$ is the mixed entry of the second fundamental form between the level tangent and the perpendicular tangent.

Choose any finite list of bounded real linear functionals $\ell_l$ on the pair of complex $L^2(\Sigma)$ spaces, and $\delta>0$. Call a state visible for this list if
$$
                       \max_l|\ell_l(t)|\ge\delta\tau .           \tag{HS.2}
$$
There exist $\tau_*>0$, $c>0$, $A<\infty$ and, for each fixed $r\ge0$, finite $C_r,A_r$ such that at every visible state with $0<\tau\le\tau_*$ and fixed safety margin one can make a smooth reference increment $\xi$, supported in the patch neighborhood, with
$$
 \begin{split}
         \|\xi\|_{C^r}&\le C_r\sqrt\tau\,(1+|\log\tau|)^{A_r},\\
          \Phi_{\rm new}
             &\le\big(1-c(1+|\log\tau|)^{-A}\big)\Phi .            \tag{HS.3}
 \end{split}
$$
This is an actual nonlinear update with the same $O,g,C$. It does not assume a lower bound on any projected shape derivative. Even where all the leading first-order tests and the rank test are nearly degenerate, we use the high-frequency **second** variation and pay for its dissipative term.

In particular from a sufficiently small positive starting state with fixed low-order margin, one can keep paying for the updates until (HS.2) fails or a true zero is reached as a finite state or a smooth limit. In the latter cases the physical conditions give a genuine mirror counterexample. In the former case the cost of reaching a state past this test is itself controlled as in HS7. The result gives no claim that small visible states persist. A trajectory losing visibility at higher and higher frequencies is a remaining case. The geometry test is local on the buried patch and the constants may depend on the full fixed chart and envelope.

## proof
### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. We prove below that $g=sG(\theta)+O(s^{2-1/16})$ with smooth coefficients and differentiated estimates. Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

Use $X=\{v\in H^1(Q):v|_I=0\}$ with its full $H^1$ norm. The weak operator is represented bilinearly by
$$
 a(u,w)=\int_Q(\nabla u\cdot\nabla w-uw)+
 \int_\Sigma (C\gamma u)\gamma w .
$$
The load is $\ell_j(w)=\int_\Sigma g_j\gamma w$. Conjugation of the test is allowed. Relative to the coercive form with positive mass the two differences are compact by compact volume and $L^2$ trace maps. A null solution tested against its conjugate has zero trace on $\Sigma$ by the positive imaginary part. It has zero conormal there as well, hence vanishes by local continuation and connectedness. This gives the unique bounded inverse even at full Dirichlet resonances. Symmetry gives $V_{ij}=a(v_i,v_j)$. For real $\xi$ test the combination $\sum\xi_jv_j$ against its conjugate. With $K=-\Im V$ (entrywise imaginary part),
$$
 \xi^t K\xi=\|H^{1/2}\textstyle\sum_j\xi_j\gamma v_j\|_2^2,\qquad
 \Phi=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
 \tag{R1}
$$
Also $\|V\|_2\le \left(\sum\|g_i\|_2^2/c\right)^{1/2}\sqrt\Phi$, using the operator norm for matrices.

If $\Phi=0$ both traces vanish, the nonlocal terms are zero and both solutions are real by conjugation and uniqueness (the conjugate again has zero trace and the same real conormal). Glue $v_1+iv_2$ on $Q$ to $Z$ on $E$. This gives an $H^1_{\rm loc}$ field, also $H^1$ on bounded truncations of the fluid, by equality of the two traces on $\Sigma$. In the distributional equation the two outward fluxes $q$ and $-q$ cancel on the open face. The edge lies on the physical boundary and is avoided by compactly supported tests in the fluid. There is no interior edge source. On $I$ and $M\Sigma$ the trace is zero and the remainder of the wall has area zero. The scattered part is exactly the outgoing one at infinity. Thus it is $U_A$, and reflection gives $U_B$ with the same incident coefficient and the same field on $E$. Conversely equality of far fields gives equality on $E$ by Rellich and continuation, hence zero on both exposed faces and equality with $Z$ by exterior uniqueness. The restriction of $U_A$ to $Q$ has zero Dirichlet trace on both faces. Its real parts in the sense of the two quadratures have conormals $g_j$ on the open $\Sigma$ by interior smoothness there. To pass to weak tests up to the seam, one can first truncate boundedly the real and imaginary parts of an $X$ test and then cut out the edge by a logarithmic cutoff between radii $\delta^2,\delta$. The squared $L^2$ gradient cost is $O(1/|\log\delta|)$ and the cutoffs converge in this use in $H^1$. Integration away from the edge and density prove the mixed identities. Thus the two components are $v_j$, giving $\Phi=0$. At zero the chamber necessarily contains two independent real Dirichlet modes by independence of $g$. For any original $k,d$, the transformation $X=k^{-1}P X_{\rm mod}$, $P$ orthogonal with $P e_z=d$, preserves all the material conditions and sends the far field to $k^{-1}F(P^t\omega)$ by direct substitution.

### First variation and admissible graphs

Use normal speed $h\in C_c^\infty(I;\mathbb R)$ with the $Q$ sign, extend $h\nu$ smoothly by a vector field $Y$ supported near that compact set off $\Sigma$ and the seam, and use $\mathrm{Id}+\tau Y$. Near $I$ it changes the boundary of $A$, and its reflection changes $B$ on $MI$. Both are diffeomorphic motions preserving their exteriors. Supports can be taken inside $B\cap\{x<0\}$ and respectively $A\cap\{x>0\}$. This leaves $O,\Sigma$ fixed, preserving the partition, connectedness and the smooth joins. Pullback keeps the load and boundary form fixed. In the volume it replaces the identity by $J D^{-1}D^{-t}$ and mass by $J$, $D=\mathrm{Id}+\tau DY,\ J=\det D$. Inversion in bounded operators is analytic for small $\tau$. Thus $DV_{ij}=-a'(v_i,v_j)$ by symmetry. The differentiated form is the integral of the divergence of
$$
 Y(\nabla v_i\cdot\nabla v_j-v_i v_j)
  -(Y\cdot\nabla v_i)\nabla v_j-(Y\cdot\nabla v_j)\nabla v_i .
$$
This identity follows by differentiation and the equation on the support, where smoothness up to $I$ is local. The only flux is $-h b_i b_j$, $b_j=\partial_\nu v_j|_I$. Therefore with $b=(b_1,b_2)^t$,
$$
 DV_{ij}[h]=\int_I h b_i b_j,\qquad
 D\Phi[h]=-\int_I h\,\Im(b^t b).
 \tag{R2}
$$
The full nonlocal transpose has already been used in $a$. There is no Hermitian factor in (R2). For the specified finite sum it suffices to fix
$$0<\epsilon\le [4(1+\sum_{p=3,4}\|a_p\|_2\|g_{i(p)}\|_2)]^{-1}$$
since each rank-two summand has norm at most $2\|a_p\|_2\|g_{i(p)}\|_2$. This gives $H\ge\mathrm{Id}/2$. From here on we use that same fixed choice.



# Resolving a descending sequence of buried walls from the actual Robin losses

## HR1. A sufficient high-frequency budget and its converse obstruction

This result concerns a single fixed envelope $O$ throughout. It uses the real three-dimensional equations and the true Robin losses at the endpoints. No seam equations, spectral restrictions on the room, slope condition or path between endpoints are assumed. The result pays the higher-order costs of a sequence **if** one obtains small physical losses within the indicated frequency budget. It does not produce that sequence.

Use physical units $k=1$, $p=e^{iz}$ and the one-room mirror setting of the question. Fix a legal smooth starting geometry $A_0,MA_0$. Write the full smooth wall $S_0=\partial A_0$ as the buried face $I_0$, exposed face $M\Sigma$ and common seam $\Gamma$. Use scalar graphs
$$
                P\longmapsto P+h(P)n_0(P),\qquad P\in S_0
$$
in a fixed smooth tube, with $n_0$ pointing into the fluid and $h=0$ on $M\Sigma$. Use only smooth real $h$. Take a sufficiently small fixed closed $C^1$ graph ball inside a larger safe tube of legal graphs with the same envelope, and assume
$$
                            \|h\|_{C^2}\le K.                     \tag{HR.1}
$$
The ball can be chosen before the higher norms. Indeed on a collar of the seam the amplitude is at most the $C^1$ size times distance on the wall to the seam. Transversality bounds from below the distances of the original buried points to the test face and to the reflection plane by positive multiples of that distance. Off the collar the corresponding margins are positive by compactness. Small graphs therefore stay buried on the same side and keep the complete wall embedded. The graph motion extends by a cutoff to a diffeomorphism on the original material and its exterior. It can also be extended bi-Lipschitzly in the room, fixing $\Sigma$. In normal coordinates $(P,t)$ near the rim cut the added displacement off at $|t|$ a small multiple of distance from $P$ to the seam on the buried side, leaving it zero on the other side. Its Lipschitz norm is small by the amplitude bound. The construction extends over the rest of the compact face by a fixed cutoff. Thus the partition and connectedness persist, with a common ball of positive volume in the room. The same geometric statements hold in the $C^1$ closure with the corresponding boundary regularity.

Use impedances as in (1) of the question, bounded in operator norm with a common positive lower bound on the dissipative part. They may be the same at every step. Write $\Phi(h)$ for the actual loss, with the full exterior pressure $g$ for $O$ fixed. In this file $\log$ is natural.

**Summable motion from resolution.** Suppose a sequence in this graph ball satisfies (HR.1) and
$$
            \Phi(h_j)\le C e^{-c j},\qquad c>0,                    \tag{HR.2}
$$
including the case of repeated halving. For each integer $l\ge3$ define
$$
             p_l=\limsup_{j\to\infty}
                       \frac{\log(2+\|h_j\|_{C^l})}{\log(2+j)} .
$$
If
$$
                         \liminf_{l\to\infty} p_l/l<1,             \tag{HR.3}
$$
then for all fixed nonnegative integers $r,N$ one has
$$
             \|h_{j+1}-h_j\|_{C^r}\le C_{r,N}(1+j)^{-N}.           \tag{HR.4}
$$
In particular all the sums in (10) converge. The smooth limit gives a genuine physical mirror match with positive symmetric difference. Starting on a sufficiently late tail makes the total payment in each fixed prescribed finite list of norms arbitrarily small. No finite $C^\infty$ radius is being charged simultaneously.

One instance of (HR.3) is a spatial resolution parameter $\Lambda_j\lesssim (1+j)^\kappa$, $\kappa<1$, with bounds $C_l\Lambda_j^{l-1}$ through each fixed derivative order. Frequencies here are described by derivative bounds, without imposing finite Fourier support. Conversely on a graph ball **without** any genuine smooth completion, an actual sequence satisfying (HR.1) and (HR.2) must have
$$
                         \liminf_{l\to\infty}p_l/l\ \ge\ 1 .       \tag{HR.5}
$$
This necessity concerns the same sequence, including all its higher derivatives. The result does not require $C^\infty$ compactness of the sequence as an input.

Even with only (HR.1), any sequence with $\Phi\to0$ converges in $C^1$ to a single $C^{1,1}$ physical completion in the closure. This completion need not a priori be smooth and cannot on that information alone be claimed as an original counterexample. There is at most one such completion in the closure. In particular if every $C^{1,1}$ completion is excluded, all the losses in this ball have a common positive lower bound.



# A phase-level term beyond the rank test in the buried shape Hessian

## HW1. Local wall and notation

This calculation is for the actual mirror room $Q$ at wave number one. Use the fixed local impedance $i\,\mathrm{Id}$ on $\Sigma$ and a compactly supported Dirichlet datum $f$ in a smooth open patch of $I$ at positive distance from $\bar\Sigma$. Write $w_f$ for the Helmholtz solution with that datum on $I$, zero elsewhere on $I$ and homogeneous Robin condition on $\Sigma$. The inverse with zero data on $I$ is bounded by the variational proof of (R1), irrespective of the whole Dirichlet spectrum. Set $\Lambda f=\partial_\nu w_f|_I$ with $\nu$ out of the room. Write $L=(\Lambda+\overline\Lambda)/2$ where $\overline\Lambda f=\overline{\Lambda\bar f}$. Green's identity gives transpose symmetry of $\Lambda$. Hence $L$ is real symmetric and
$$
   \mathcal E(f)=\Re\int_I \bar f\Lambda f
       =\int_I\bar f Lf=\int_Q(|\nabla w_f|^2-|w_f|^2).          \tag{HW.1}
$$
Complex conjugation of the datum leaves this energy unchanged. In estimates only the output on fixed compact patches is needed. The usual local Dirichlet estimates give $\|Lf\|_{L^2(\text{patch})}\le C\|f\|_{C^2}$ for the supported inputs. Indeed extend $f$ smoothly along a short normal collar, cut off and use the bounded variational inverse and local $H^2$ estimate away from the edge.

Use real smooth amplitude $\chi$ compactly supported in the patch and a real smooth phase $\phi$ with $g=|\nabla_I\phi|>0$ there. Use the following orthonormal frame on $I$,
$$
         e_1=\nabla_I\phi/g,\qquad e_2\ \text{tangent to the level}.
$$
Write $\mathbf n=-\nu$ for the inward normal and $S=D\mathbf n$ on tangent vectors, with matrix entries
$$
                     \begin{pmatrix}s&w\\w&v\end{pmatrix}
$$
in this frame. Let $\kappa_c$ be the ordinary space curvature of a level curve of $\phi$ and $l$ its arclength. We prove
$$
 \begin{split}
 \mathcal E(\chi e^{iN\phi})&=
             N E_{-1}(\phi)+E_0(\phi)+N^{-1}E_1(\phi)
                  +N^{-2}E_2(\phi)+N^{-3}E_3(\phi)+O(N^{-4}),\\
 E_{-1}(\phi)&=\int_I g\chi^2,\qquad
 E_0(\phi)=\frac12\int_I v\chi^2,\\
 E_1(\phi)&=\frac12\int d\phi\int_{\{\phi=\mathrm{const}\}}
       \left(\left|\partial_l(\chi/g)\right|^2+
               \left(w^2-\kappa_c^2/4-1\right)(\chi/g)^2\right)\,dl .
                                                                    \tag{HW.2}
 \end{split}
$$
The outer integral in $E_1$ is over level values. The higher coefficients need only be smooth local expressions with bounded fixed derivatives under the bounds given below. The mixed normal curvature $w$ and the last negative unit term will both matter.

All finite expansion and error estimates below hold uniformly under fixed sufficiently high **finite** derivative bounds on the wall charts and data, a positive gradient margin, fixed patch and collar margins and a uniform bound on the Robin inverse. The estimates hold as the phase and amplitudes vary under those bounds. They can also be differentiated once in a uniformly smooth finite parameter on taking a few extra expansion orders first. No assumption on uniform analytic geometry is needed.

## HW2. Boundary layer expansion

Use coordinates $(y,r)$ with $y\in I$ and $r\ge0$ inward normal distance. Put $t=Nr$. The Jacobian $J(r)=\det(1+rS)$ and tangential density matrix $G(r)=J(r)(1+rS)^{-2}$ have expansions
$$
 \begin{split}
   J&=1+Hr+Kr^2,\qquad H=s+v,\quad K=sv-w^2,\\
   G&=1+r(H\,1-2S)+r^2(K\,1-2HS+3S^2)+O(r^3).
 \end{split}                                                       \tag{HW.3}
$$
The tangential gradients and area below are for the base surface. We justify using a cutoff expansion
$$
        w_f\simeq e^{iN\phi(y)}
          \sum_{j=0}^{J_0} N^{-j} U_j(y,t),\qquad
        U_0=\chi e^{-gt},\qquad U_j(y,0)=0\quad(j\ge1),            \tag{HW.4}
$$
where every coefficient is $e^{-gt}$ times a polynomial in $t$ supported over the same patch. Indeed the equation in these coordinates is
$$
      -\partial_r(J\partial_r w_f)
                 -\operatorname{div}_I(G\nabla_I w_f)-Jw_f=0.
$$
After removing the exponential and dividing by $N^2$, the leading operator is $D=-\partial_t^2+g^2$. Taylor expand the coefficients in $r=t/N$. Each next equation has $D U_j$ equal to a known polynomial times $e^{-gt}$. It is solved uniquely with zero value at $t=0$ in this class by the polynomial equation $-P''+2gP'=F$. Thus all calculated terms depend smoothly on finitely many derivatives of the data and metric.

Multiplying by a fixed normal cutoff equal to one near zero costs exponentially small errors on its derivative support. Away from the cutoff derivatives the strong residual before division by $N^2$ is bounded by $C N^{1-J_0}(1+t)^A e^{-c t}$ for some finite $A$, using Taylor's formula in (HW.3) to the needed further orders. These estimates hold also with fixed spatial derivatives at the cost of fixed powers of $N$, and one finite parameter derivative of the original unmodulated expressions costs at most one extra power of $N$ if the phase varies. Taking $J_0$ sufficiently large makes the error between the approximate and true fields smaller than any requested fixed inverse power in $H^1$ by the homogeneous Robin inverse. Local $H^2$ and higher fixed estimates give the same conclusion on the compact patch and for the conormal there, using additional orders. The proof also applies to the conjugate operator with impedance $-i\,\mathrm{Id}$, with exactly the same local expansion. The finite estimates follow directly from this construction. In particular a differentiated expansion for a phase $\phi+\eta/N$ with a parameter-dependent $\eta$ has the same remainder after retaining one or more extra terms and then discarding the unnecessary ones.

For the energy, after removing the exponential use in the collar the integral in $dt\,dS_y$ of
$$
 N J |U_t|^2
  +N\,G\big(i\nabla\phi\, U+N^{-1}\nabla U,
                        \overline{i\nabla\phi\, U+N^{-1}\nabla U}\big)
  -N^{-1}J|U|^2,\qquad U=\sum_j N^{-j} U_j .
$$
All coefficient integrals may be extended to $0\le t<\infty$ by exponential decay. The justified energy expansion follows by substitution. We next compute its first three coefficients.

## HW3. Calculation through inverse first order

With the overall $N$ removed the first quadratic form is
$$
       F_0(U)=\int (|U_t|^2+g^2|U|^2).
$$
Its derivative at $U_0$ on zero-trace variations is zero. The coefficient of $N^{-1}$ in the form is
$$
 F_1(U)=\int\big( t H |U_t|^2+t g^2(v-s)|U|^2
                 +2\Im(\bar U\,\nabla\phi\cdot\nabla U)\big).
$$
Thus $F_0(U_0)=E_{-1}$ and $F_1(U_0)=E_0$ in (HW.2). For the next coefficient write $D=-\partial_t^2+g^2$ with zero boundary value. The real and imaginary linearized sources of $F_1$ at $U_0$, using the convention of dividing the first derivative by two, are
$$
 \begin{split}
   L_R&= (H g-2s g^2 t)\chi e^{-gt},\\
   L_I&= -\left(2\nabla\phi\cdot\nabla\chi+
             \Delta_I\phi\,\chi-2t\nabla\phi\cdot\nabla g\,\chi\right)e^{-gt}.
 \end{split}
$$
The first is obtained by integrating the $t$ derivative in $F_1$ by parts. For an imaginary perturbation $iV$ the cross term gives $2\int(U_0\nabla\phi\cdot\nabla V-V\nabla\phi\cdot\nabla U_0)$, giving the second source. The equation for $U_1$ is $D U_1=-L_R-iL_I$ by the same local expansion of the real Helmholtz equation. The net contribution involving $U_1$ to $E_1$ is therefore
$$
                  -\int\left(L_R D^{-1}L_R+L_I D^{-1}L_I\right).
$$
No $U_2$ term survives since its trace is zero. For $L=(B+Ct)e^{-gt}$ one obtains
$$
 \begin{split}
 D^{-1}L&=e^{-gt}\left[
        \left(\frac{B}{2g}+\frac{C}{4g^2}\right)t+\frac{C}{4g}t^2\right],\\
 \int_0^\infty L D^{-1}L\,dt
     &=\frac{B^2}{8g^3}+\frac{BC}{4g^4}+\frac{5C^2}{32g^5}.
 \end{split}                                                       \tag{HW.5}
$$
The direct term at the next order, from (HW.3) evaluated at $U_0$, is
$$
 \int\left[ t^2g^2(s^2+w^2)\chi^2 e^{-2gt}
                            +|\nabla U_0|^2-|U_0|^2\right] .
$$
In fact the $11$ entry of the quadratic tangential coefficient is $s^2-sv+2w^2$, and adding the normal $K$ gives the displayed coefficient. The curvature contribution after subtracting the $L_R$ cost in (HW.5) is $(2sv-v^2+2w^2)\chi^2/(8g)$ under $dS_y$.

For the rest write $\chi_j=e_j\chi$, $b_j=e_j\log g$ and $c=\operatorname{div}_I e_1$. The direct tangential term, after multiplying its density by $2g$, is
$$
      \chi_1^2+\chi_2^2-(b_1\chi_1+b_2\chi_2)\chi
                               +(b_1^2+b_2^2)\chi^2/2 .
$$
The $L_I$ cost in the same normalization is
$$
         \frac14\left[(2\chi_1+(c-b_1)\chi)^2+b_1^2\chi^2\right].
$$
Subtracting and integrating the term $-c\chi_1\chi$ by parts in measure $dS_y/g$ gives the full expression
$$
 E_1=\frac12\int_I\frac{dS_y}{g}
 \left[\chi_2^2-b_2\chi_2\chi+
   \left(\frac{b_2^2}{2}+\frac{e_1 c}{2}+\frac{c^2}{4}
         +\frac{2sv-v^2+2w^2}{4}-1\right)\chi^2\right].           \tag{HW.6}
$$
For this integration the divergence of $e_1$ in the indicated measure is $c-b_1$.

Use the tangential Levi-Civita connection. Symmetry of the Hessian of $\phi$ gives $\nabla_{e_1} e_1=b_2 e_2$ and by the definition of $c$, $\nabla_{e_2}e_1=c e_2$. The Gauss equation reads
$$
                      e_1 c-e_2 b_2+b_2^2+c^2=-K .
$$
This follows also by computing the $e_2$ component of $R(e_1,e_2)e_1$ from these connection coefficients. In measure $dS_y/g$ the divergence of $e_2$ is $-2b_2$. Substitute the Gauss equation into (HW.6) and integrate $e_2 b_2$ by parts. The result is
$$
       E_1=\frac12\int_I \frac{dS_y}{g}
                \left[(\chi_2-b_2\chi)^2
                     +(w^2-(c^2+v^2)/4-1)\chi^2\right].
$$
Since $\kappa_c^2=c^2+v^2$ and $\chi_2-b_2\chi=g\partial_l(\chi/g)$, the coarea formula gives exactly (HW.2).

## HW4. The cross term and its two possible negative orders

Suppose on the patch $P=p(\cos\theta,\sin\theta)$ is a real two-vector with $p>0$ and $\theta$ a smooth real phase. Write $J$ for the positive quarter turn of pairs in this part and let $a$ be a real smooth scalar. For the real carrier
$$
              h_N=\chi\cos(N\phi)/p
$$
consider the cross term
$$
         \mathcal B(h_N)=\int_I (a J P h_N)\cdot L(P h_N).
$$
Here $L$ acts on each component. For $D^j E_l$ denoting variation in the scalar phase $\phi$ in (HW.2), with $\chi$ kept fixed, one has
$$
 \begin{split}
     4\mathcal B(h_N)
       ={}&N^{-1}D^2 E_{-1}[\theta,a]+N^{-2}D^2 E_0[\theta,a]\\
          &+N^{-3}\left(D^2 E_1[\theta,a]
                     +\tfrac16 D^4 E_{-1}[\theta,\theta,\theta,a]\right)
                                    +O(N^{-4}).                    \tag{HW.7}
 \end{split}
$$
Indeed twice $\mathcal B$ is the derivative at $\delta=0$ of the sum of energies for the two real inputs
$$
              \chi\cos(N\phi)
             \big(\cos(\theta+\delta a),\,\sin(\theta+\delta a)\big).
$$
This sum equals the energy of $\chi\cos(N\phi)e^{i(\theta+\delta a)}$ because $L$ is real symmetric. Expand the cosine. The cross terms between opposite oscillations are smaller than any prescribed fixed inverse power by (HW.4) and integration by parts against $2N\phi$, also after one $\delta$ derivative. Hence the sum is one fourth the sum of the energies in (HW.2) for the two phases $\phi\pm(\theta+\delta a)/N$ up to these errors, using conjugation invariance. Taylor expansion in the phase shifts now proves (HW.7). This derivation retains the subprincipal term even where the leading test degenerates.

The first derivative test from the cross term is
$$
            D^2 E_{-1}[\theta,a]
                 =\int_I\frac{\chi^2}{g}(e_2\theta)(e_2 a).         \tag{HW.8}
$$
If at a point some unit tangent $w_0$ gives $(w_0\theta)(w_0a)<0$, choose $\phi$ with gradient perpendicular to that vector at the point and take $\chi$ supported in a small neighborhood. This gives a strictly negative coefficient at order $N^{-1}$, stable under small perturbations in finite smooth norms.

We give a test for the other case. Suppose $\nabla_I\theta\ne0$ on a coordinate rectangle with one coordinate $\theta$, the other following the level arcs. Assume that on every level in an open subinterval there is a real function $y$ compactly supported in its interior with
$$
           \int_{\{\theta=\mathrm{const}\}}\!
                    \left(|\partial_l y|^2+
                       (w^2-\kappa_c^2/4-1)y^2\right)\,dl<0 .       \tag{HW.9}
$$
The quantities $w,\kappa_c$ in this test belong to the $\theta$ levels. One sufficient condition is a subarc of length $L$ with $L>\pi$ and $\sup |w|^2<1-\pi^2/L^2$ there. Use the first Dirichlet sine and approximate it by smooth compactly supported tests in the first Sobolev norm. The condition is stable with strict margins. If $(w_0\theta)(w_0a)\ge0$ for every tangent at every point of this rectangle, then $da$ is a nonnegative multiple of $d\theta$ at every point. This follows by varying a tangent with fixed nonzero $d\theta$ component and arbitrary component in the kernel. Consequently $a=A(\theta)$ on the rectangle and $A'\ge0$.

Suppose $A$ is nonconstant on the indicated subinterval. Pick $\theta_0$ in it with $A'(\theta_0)>0$, and put
$$
           \lambda=\frac1{A'(\theta_0)},\qquad
                              \phi=\theta+\lambda a .             \tag{HW.10}
$$
For the moment $a=A(\theta)$. On the patch of interest $\phi=B(\theta)$ with $B'=1+\lambda A'>0$. The $N^{-1},N^{-2}$ and fourth-variation terms in (HW.7) vanish there. Indeed the level curves and frame of $\phi$ are unchanged for the indicated phase variations and $E_{-1}$ is affine in $B'$. For $E_1$, (HW.2) gives
$$
 E_1(B(\theta))=\frac12\int\frac{d\theta}{B'(\theta)}
           \int_{\{\theta=\mathrm{const}\}}\!
              \left(|\partial_l y|^2+(w^2-\kappa_c^2/4-1)y^2\right)\,dl ,
                   \qquad y=\chi/|\nabla_I\theta|.
$$
Here $B'$ is constant along each of these level arcs. Differentiating twice in the directions $\theta,a=A(\theta)$ yields
$$
 D^2 E_1[\theta,a]=\int\frac{A'(\theta)\,d\theta}{B'(\theta)^3}
           \int_{\{\theta=\mathrm{const}\}}\!
              \left(|\partial_l y|^2+(w^2-\kappa_c^2/4-1)y^2\right)\,dl .
                                                                    \tag{HW.11}
$$
Choose a test from (HW.9) at $\theta_0$, extend it smoothly in the rectangle, and multiply by a cutoff in a small interval of $\theta$. This gives a strictly negative coefficient of order $N^{-3}$.

## HW5. Stability at the degenerate test

For subsequent application the above rank-one relation is known only in a limit. The order $N^{-2}$ term, if left untreated, could overwhelm (HW.11). We show why the specific tilt (HW.10) prevents this loss.

Consider nearby data in a common chart. Use the same number $\lambda$ from the limiting $\theta_0$ and use $\phi=\theta+\lambda a$ with the **current** $\theta,a$. Keep the amplitude $\chi$ computed in HW4 at the limit, in common chart coordinates. All necessary estimates use finite smooth norms. The first two derivatives in (HW.7) obey
$$
 \begin{split}
    D^2 E_{-1}[\theta,a]&=-\lambda\int_I\chi^2(e_2 a)^2/g,\\
    |D^2 E_0[\theta,a]|&\le C\int_I\chi^2
              \left((e_2 a)^2+
                      |e_1\theta-\lambda e_1 a|\,|e_2 a|\right).  \tag{HW.12}
 \end{split}
$$
Indeed $e_2\theta=-\lambda e_2 a$ identically. For the second line the frame rotates by an angle whose first variation under a phase change $u$ is $e_2u/g$. Its mixed second variation under $\theta,a$ is
$$
             -\frac{(e_1\theta)(e_2a)+(e_1 a)(e_2\theta)}{g^2}.
$$
This follows by differentiating the two-coordinate argument of the gradient. Differentiating $\langle S e_2,e_2\rangle$ in this angle gives (HW.12). The constants are bounded on a fixed smaller patch where $g$ stays positive.

At the limit $e_1\theta-\lambda e_1a=0$ on the entire chosen central level. Restrict the $\theta$ support so that its absolute value is at most $\varepsilon$ there and throughout that support, also for close data with a small extra margin. In doing this the strict negativity in (HW.11) can be kept at least a fixed multiple of $\int\chi^2$. Indeed take the same transported transverse test in a fixed small rectangle and vary only the level-value cutoff. The strict margin on each level before multiplying by that cutoff is uniform on a smaller interval. No derivative of this cutoff occurs along the levels. The fourth-variation term is zero at the limit and all terms at order $N^{-3}$ are continuous in fixed finite norms after this choice of cutoff.

Using (HW.12), absorb the quadratic error of order $N^{-2}$ by the negative first term for large $N$. Absorb the mixed error by that term and $C'\varepsilon^2 N^{-3}\int\chi^2$ by completing the square. Choose $\varepsilon$ small relative to the strict margin, then fix the cutoff and neighborhood. Equations (HW.7) and (HW.11) now give
$$
                        \mathcal B(h_N)\le -c N^{-3}              \tag{HW.13}
$$
uniformly in that neighborhood for large $N$. No convergence rate of the approximate $a$ toward a function of $\theta$ is required. In the nondegenerate case of (HW.8) a fixed phase and amplitude give the stronger negative order $N^{-1}$ in a neighborhood.

One may use either conclusion on an entire real subspace of carriers. For instance take
$$
         N_i=N+i\lfloor N^{1/2}\rfloor,\qquad
                        1\le i\le N^{1/3}
$$
with one common $\phi,\chi,p$. The off-diagonal entries of the polarized form for $h_{N_i},h_{N_j}$ are $O(N^{-6})$ for $i\ne j$. To check this use (HW.4) for $L$ on each modulated amplitude through a remainder of order $O(N^{-8})$ on the patch. The displayed coefficients have size at most $C N$ with fixed derivatives after removing the exponential. Every cross integral has phase $(\pm N_i\pm N_j)\phi$ with absolute coefficient at least $c N^{1/2}$. Repeated integration by parts, for instance twenty times, gives the bound. Coefficient derivatives and the local remainders require only finitely many smooth bounds. Thus the symmetric matrix has a negative bound $-c' N^{-3}$ on each real coefficient vector of Euclidean norm one, by summing the off-diagonal bounds. The same construction without the negative test gives no sign conclusion.

The cross term just estimated is only one part of the physical Hessian. In particular the term from the dissipative face is not included in (HW.13). The separate payment of that term is required before taking a true step.


# Paid descent from a visible component of the true Robin error

## HS1. Scope and statement

Use the one-room mirror geometry of (R1) with the fixed envelope $O$, incident $e^{iz}$, and two true pressure inputs $g=(g_1,g_2)$. In this proof take the fixed local impedance $C=i\,\mathrm{Id}$ throughout. This is a separate experiment with the same physical zero as the other Robin tests. No decreases of different objectives are added. Write
$$
       v=(v_1,v_2),\quad t=\gamma v,\quad
       \tau^2=\Phi=\|t\|_2^2=-\Im\sum_j\int_\Sigma g_j t_j,
       \qquad b=\partial_\nu v|_I=P+i\tau Q_0                  \tag{HS.1}
$$
at a positive-error state. $\nu$ points out of the room. The pairs $P,Q_0$ are real. All controls will be real smooth graph velocities on a fixed compact **interior** patch of the buried face, at positive distance from $\Sigma$. They need not preserve extra symmetries or a Dirichlet eigenvalue at nonzero losses.

Use the full reference graph chart of HR1 with its safe margins. Impose in addition a fixed sufficiently high finite $C^M$ bound. One can choose $M$ once, independent of the desired smooth motion norm. All arguments below need only finitely many derivatives for the estimated signs, then the chosen velocities are smoothed in the reference chart. In particular the $C^{M-1}$ closure is compact and the real local field estimates hold through the required finite orders there.

Here is the local geometric condition on that chart class. On a buried patch in a slightly larger compact coordinate neighborhood, the real pressure pair $P=p(\cos\theta,\sin\theta)$ has $p>0$ and a regular real phase $\theta$ with a rectangle of level arcs as in HW4 of [flow-phase-wave.md](flow-phase-wave.md). On all arcs of an open interval of the level values require (HW.9). It is sufficient to impose this at each **zero-loss limit** in the closure, allowing the rectangle to depend on the limit, with the patch neighborhood prescribed in advance. Equivalently for the applications below one can arrange a neighborhood on which the test has strict margins. For example it suffices that the relevant arcs have subarcs of length $L>\pi$ on which $|w|^2<1-\pi^2/L^2$ with strict margin, where $w$ is the mixed entry of the second fundamental form between the level tangent and the perpendicular tangent.

Choose any finite list of bounded real linear functionals $\ell_l$ on the pair of complex $L^2(\Sigma)$ spaces, and $\delta>0$. Call a state visible for this list if
$$
                       \max_l|\ell_l(t)|\ge\delta\tau .           \tag{HS.2}
$$
There exist $\tau_*>0$, $c>0$, $A<\infty$ and, for each fixed $r\ge0$, finite $C_r,A_r$ such that at every visible state with $0<\tau\le\tau_*$ and fixed safety margin one can make a smooth reference increment $\xi$, supported in the patch neighborhood, with
$$
 \begin{split}
         \|\xi\|_{C^r}&\le C_r\sqrt\tau\,(1+|\log\tau|)^{A_r},\\
          \Phi_{\rm new}
             &\le\big(1-c(1+|\log\tau|)^{-A}\big)\Phi .            \tag{HS.3}
 \end{split}
$$
This is an actual nonlinear update with the same $O,g,C$. It does not assume a lower bound on any projected shape derivative. Even where all the leading first-order tests and the rank test are nearly degenerate, we use the high-frequency **second** variation and pay for its dissipative term.

In particular from a sufficiently small positive starting state with fixed low-order margin, one can keep paying for the updates until (HS.2) fails or a true zero is reached as a finite state or a smooth limit. In the latter cases the physical conditions give a genuine mirror counterexample. In the former case the cost of reaching a state past this test is itself controlled as in HS7. The result gives no claim that small visible states persist. A trajectory losing visibility at higher and higher frequencies is a remaining case. The geometry test is local on the buried patch and the constants may depend on the full fixed chart and envelope.

## HS2. The two phases and a limiting rigidity

The variational inverse and the physical equivalence at zero follow from (R1), also for this $C$. The form on $H^1(Q)$ with zero trace on $I$ has the term $i\int_\Sigma\gamma v\gamma w$. Testing against the conjugate gives (HS.1), and bilinear testing gives symmetry of
$$
                              V_{ij}=\int_\Sigma g_i t_j.
$$
The inverse is uniform on the fixed chart closure by norm continuity after pullback and uniqueness. The pullback uses the Lipschitz extensions fixing $\Sigma$ in HR1 or the supported motions of HF7. Local $H^1$ and the finite smooth bounds used below follow by the inverse and the homogeneous Dirichlet estimates on the larger buried patch. In particular $P$ is uniformly bounded in the needed finite orders.

Set $Y=\Im v/\tau$. Its two components have zero trace on $I$, and
$$
                 \gamma Y=\Im t/\tau,\qquad
                  \partial_\nu Y|_\Sigma=-\Re t/\tau .             \tag{HS.4}
$$
Consequently $Y$ has bounded $H^1$ norm by the same Robin inverse, using the two displayed quantities to give the Robin input. Its pressure $Q_0$ is uniformly bounded through the needed finite orders on the patch. Given a visible sequence with $\tau\to0$, take a subsequence converging in $C^{M-1}$ of the graphs and in the required local orders of $v,Y$ after pullback. The $v$ converge to a zero-loss solution $u$ by continuity. It is real by (R1). The normalized traces $t/\tau$ have a weak $L^2$ limit still satisfying the finite-list visibility by subselection. The $H^1$ weak limit $Y_*$ satisfies (HS.4) in the limit, using the trace theorem and the weak Green identity. Thus $Y_*$ is nonzero. The notation $P_*,Q_*$ refers to the limiting pressures of $u,Y_*$ on the patch.

If $P_*\cdot Q_*=0$ on the rectangle, write $Q_*=a J P_*$ with the quarter turn $J$ of HW4. Then $a$ cannot be constant on any open subpatch. Indeed if $a=c$ there, both $Y_*$ and $cJu$ have the same Cauchy data on the subpatch. Zero extension of their difference across the subpatch and interior uniqueness give $Y_*=cJu$ throughout the connected room. Hence $\Re(t/\tau)$ has weak limit $-c Jg$. Symmetry of $\Re V$ would then require the matrix $\int_\Sigma g_i (cJg)_j$ to be symmetric. Its two off-diagonal entries differ by $c\int_\Sigma(g_1^2+g_2^2)$ up to sign. This forces $c=0$, since the actual plane pressure cannot be identically zero on an open face by Cauchy uniqueness and the plane at infinity. It contradicts $Y_*\ne0$.

This is where an arbitrary solution of the homogeneous equation on the buried patch would not suffice. The relation between the two real phases at the opposite face and the exact transpose symmetry enter the argument.

## HS3. The actual Hessian at the current geometry

Let $X$ denote a supported reference displacement vector on the wall, obtained by multiplying the original fixed reference normal by a scalar speed $\xi_0$. On the current buried face write $h=X\cdot\nu$, $X_T=X-h\nu$. Vary in a straight line in the reference chart. All quantities differentiated here are at the current geometry. The Eulerian derivative of $v$ has zero Robin datum on $\Sigma$ and Dirichlet value $-h b$ on $I$. This follows by pulling the variational equation back under the motion, differentiating the inverse, then subtracting the transport. The motion is supported off the interface. Ordinary local Dirichlet regularity justifies the boundary differentiations on its support. Write $w_f,\Lambda,L$ as in HW1, componentwise. The three identities needed are
$$
 \begin{split}
       t'&=-\gamma w_{hb},\\
       \Phi'&=-2\tau\int_I h\, P\cdot Q_0,\\
       \Phi''&=2\|\gamma w_{hP}\|_2^2
          -2\tau^2\|\gamma w_{hQ_0}\|_2^2
          +4\tau\int_I h Q_0\cdot L(hP)+\mathcal R,\\
       |\mathcal R|&\le C\tau\|P\cdot Q_0\|_{L^\infty(\operatorname{supp} h)}
                                             \|\xi_0\|_{C^1}^2 .
                                                                    \tag{HS.5}
 \end{split}
$$
Indeed Green's identity gives $(\sum_j V_{jj})'=\int_I h\,b\cdot b$, with the dot bilinear. The material derivative of $b$ is
$$
             -\Lambda(hb)-H h b+X_T\cdot\nabla_I b ,
$$
where $H=\operatorname{div}_I\nu$. Here $\partial_{\nu\nu}v=-H b$ by the equation at the zero wall. The derivative of the unit normal pairs to zero with the purely normal original gradient. The area derivative is $Hh+\operatorname{div}_I X_T$. Differentiating the scalar integral and integrating its tangential derivative by parts leaves $-2\int_I h b\cdot\Lambda(hb)$ plus the integral of $(h'-Hh^2-X_T\cdot\nabla_I h)b\cdot b$. The material derivative $h'$ uses the varying unit normal and is bounded by $C\|\xi_0\|_{C^1}^2$. Taking the negative imaginary part gives the claimed remainder. In the leading term use transpose symmetry and $\Im\int f\Lambda f=\|\gamma w_f\|_2^2$ for real $f$, which follows by Green's identity and the homogeneous Robin condition. This proves (HS.5).

On a slightly larger safe neighborhood the trace map is three times differentiable and its directional derivatives through order three along this segment have norm bounded by $C_j\|\xi_0\|_{C^1}^j$. Indeed the supported reference extension can be made with this first spatial derivative control. The pulled forms on a fixed space use smooth rational functions of the deformation gradient near identity and the inverse is uniform. Their boundary data are unchanged. This argument also supplies all Taylor remainders used in the actual update below.

## HS4. The subspace of negative cross terms

It suffices to prove (HS.3) along a subsequence of every visible sequence with $\tau\downarrow0$, with uniform powers independent of the sequence. Indeed if fixed powers obtained this way failed with any uniform constants, choose a sequence violating the bounds with increasing constants and shrinking thresholds. A convergent subsequence would contradict the claimed estimates. We make all controls by the fixed constructions below with constants allowed to depend on the limiting data. The powers and a fixed rule for the higher derivative bounds in the smoothing step can be chosen in advance.

Put $l=\lceil 1+|\log \tau|\rceil$, $N=l^{20}$. Pass to the limit subsequence of HS2 and take a fixed compact strip containing the needed level rectangle in the interior of the patch. On it the normal projection of the reference normal is bounded away from zero, since the graphs are in the safe tube. First suppose
$$
                      \sup_{\text{strip}}|P\cdot Q_0|\ge N^{-20}.  \tag{HS.6}
$$
A bump of unit height on a disk of radius $cN^{-20}$, extended inside the larger patch neighborhood, can use the favorable sign so that $-\Phi'\ge c'\tau N^{-60}$. This follows by the uniform first derivatives of $P,Q_0$ and the area and normal projection margins. Its $C^m$ norm in reference coordinates is at most $C_m N^{20m}$. The second derivative of the loss along this reference direction is at most $C N^{40}$ in absolute value by HS3. Taking a step of size $c''\tau N^{-100}$ gives a true decrease at least $c'''\tau^2 N^{-160}$ by Taylor's formula. The single-step cost obeys (HS.3).

In the remaining case $P_*\cdot Q_*=0$ on the strip. On a suitable smaller rectangle write
$$
    P=p(\cos\theta,\sin\theta),\qquad
    Q_0=a JP+\epsilon_0 P,\qquad
       a=\frac{JP\cdot Q_0}{p^2},\qquad
                     \|\epsilon_0\|_\infty\le C N^{-20}.           \tag{HS.7}
$$
Here all the geometric phase variables belong to the current state, with local phase lifts converging in the required finite norms. Use a rectangle with level arcs as in (HW.9) at the limit. The function $a_*$ of HS2 cannot be constant on any open subpatch. If the product of the directional derivatives of $\theta_*$ and $a_*$ is negative somewhere on the rectangle, apply (HW.8). Otherwise $a_*=A(\theta_*)$, $A'\ge0$, with $A'>0$ on a subinterval by nonconstancy. Apply (HW.10)–(HW.13). In both cases we obtain carriers
$$
               h_i^0=\chi\cos(N_i\phi)/p,\qquad
       N_i=N+i\lfloor \sqrt N\rfloor,\qquad 1\le i\le\lfloor N^{1/3}\rfloor
$$
for which the cross quadratic form of HW5 has upper bound $-c N^{-3}$ on real coefficient vectors of Euclidean norm one. The order $N^{-3}$ is needed even though the generic direction in (HW.8) uses only the order $N^{-1}$.

For each carrier divide by the current normal projection of the reference normal and pull back to the reference chart. Smooth this scalar in the fixed chart by a fixed compact mollifier at scale $N^{-64}$, using zero extension within the chart. The supports lie in a fixed compact subset of the open patch neighborhood. Before smoothing the fixed $C^j$ bounds for $j\le3$ are $C N^j$. The $C^2$ change per carrier is at most $C N^{-61}$. After smoothing one has the higher bounds $C_m N^{64m}$ using only the sup norm before smoothing. Take any real coefficient vector of norm one and let $\xi_0$ be the corresponding linear combination of these smoothed scalar speeds. Write $h$ for its actual room-normal component. By the sum bound $N^{1/6}$ on the absolute coefficients,
$$
       \|\xi_0\|_{C^2}+\|h\|_{C^2}\le C N^3,\qquad
                     \|\xi_0\|_{C^m}\le C_m N^{64m+1}.            \tag{HS.8}
$$
The physical $h$ differs from the corresponding original combination by $O(N^{-60})$ in $C^2$. By the local $\Lambda$ estimate of HW1 this changes its cross form by at most $C N^{-57}$. The extra term $\epsilon_0 P$ in (HS.7) contributes at most $C N^{-14}$ by moving $L$ onto $hP$ as written in (HS.5). No high derivative of the small longitudinal error is used. Consequently
$$
                    \int_I h Q_0\cdot L(hP)\le -c' N^{-3}.        \tag{HS.9}
$$
The geometric term in (HS.5) is bounded by $C\tau N^{-14}$, choosing the initial strip to contain all these supports with room. All estimates hold on the entire coefficient sphere. This freedom will remove the positive dissipative term.

## HS5. Removing the first-order transfer on the same room

Consider $w=w_{hP}$ for the true current pressure $P$. Its global $H^1$ norm is at most $C N^3$ by HS4, an ordinary Dirichlet trace lift on the support and the uniform inverse. The following choice of the real unit coefficient vector yields
$$
                           \|\gamma w\|_2\le \tau^2 .              \tag{HS.10}
$$
The construction is a finite linear system and does not assume an analytic buried wall.

Choose a fixed smooth ambient separating function $s$ equal to zero near the support neighborhood of the carriers and one near $\bar\Sigma$, using the compact charts with a positive gap. For the limiting configuration and sufficiently close configurations on the subsequence such a common function exists. In $1/8<s<7/8$ the field is homogeneous with zero Dirichlet value on every boundary portion present. The extension by zero beyond the room is $H^1$ there. For $m=\lceil10l\rceil$ consider nested bands
$$
             A_j=\{1/4+j/(8m)<s<3/4-j/(8m)\},
                         \qquad 0\le j\le m
$$
and the analogous half indices. We integrate in the room or use the zero extension there. Work in a fixed large box containing the rooms and the bands of interest, or take $s$ equal to one outside such a box. Caccioppoli with cutoff equal to one on $A_{j-1/2}$ and supported in $A_{j-1}$ gives
$$
              \|\nabla w\|_{L^2(A_{j-1/2})}
                        \le C m\,\|w\|_{L^2(A_{j-1})} .
$$
Indeed test with the cutoff squared times $w$ in the weak equation, using the zero trace on the buried boundary in this band.

Cover $A_j$ by cubes from a regular grid of side $\eta/m$, with fixed small $\eta>0$. Cubes meeting this band lie in $A_{j-1/2}$ by the fixed gradient bound on $s$. Impose that the average of the zero extension of $w$ on every such cube is zero, for both components and both real and imaginary parts. These requirements for every $1\le j\le m$ are at most $C_\eta m^4$ homogeneous real equations in the real coefficients, by linearity of the boundary value problem. There are $\lfloor N^{1/3}\rfloor$ unknowns, larger than this count for large $l$. Choose a unit real vector in the nullspace. Poincaré on the cubes and the preceding estimate give
$$
            \|w\|_{L^2(A_j)}\le C'\eta\|w\|_{L^2(A_{j-1})}.
$$
Choose $\eta$ so that $C'\eta\le1/2$. Thus on a fixed smaller central band the $H^1$ norm is at most $C2^{-m} N^3$ by one more cutoff estimate. Cut $w$ off to zero toward the carrier support, leaving it unchanged near $\Sigma$ and placing the transition in that smaller band. The resulting solution has zero Dirichlet data on $I$, homogeneous Robin data on $\Sigma$ and a volume forcing bounded by $C2^{-m}N^3$ in $L^2$ by the product rule. The uniform inverse proves (HS.10), since $2^{-m}N^3=o(\tau^2)$.

The vector is chosen after the actual pressure, graph and all the smoothed carriers are known. Thus no truncation of the physical pressure, approximation of the far field or fictitious control of separate quadratures has been made.

## HS6. A genuine negative step

By (HS.5), (HS.8)–(HS.10) the selected direction has
$$
             \Phi''\le-c\tau N^{-3},\qquad
                       \|t'\|_2\le C\tau N^3 .                    \tag{HS.11}
$$
For the latter estimate use $t'=-\gamma w_{hP}-i\tau\gamma w_{hQ_0}$ and the uniform energy bound for the second field from its own real patch input. Change the sign of the unit coefficient vector if needed so that $\Phi'\le0$. Let $z\ge0$ be the step parameter. On the segment the trace derivatives of order two and three have bounds $C N^6$ and $C N^9$ by HS3, using (HS.8). Thus
$$
 \left|\Phi(h_{\rm ref}+z\xi_0)-\Phi(h_{\rm ref})
             -z\Phi'-z^2\Phi''/2\right|
          \le C\left(\tau z^3 N^9+z^4 N^{12}\right)              \tag{HS.12}
$$
for $zN^3\le c'$ with chart margin. Here $h_{\rm ref}$ is the current reference height. To see the improved cubic error expand $t+zt'+z^2 t''/2$ with trace remainder at most $Cz^3 N^9$, use $\|t\|_2=\tau$ and the second inequality in (HS.11), and square the norm. All products of higher degree are absorbed by the displayed terms. A bound by a geometry-dependent third derivative of $\Phi$ alone would lose the small factor in the cubic term.

Take $z=\sqrt\tau\,N^{-20}$. The error in (HS.12) is then $o(\tau z^2 N^{-3})$. Hence the true recomputed loss drops by at least $c\tau^2 N^{-43}$, with scalar displacement cost at most $C_m\sqrt\tau N^{64m+1}$ in order $m$. Together with (HS.6) this proves (HS.3), for example with $A=3200$ and $A_r=20(64r+1)$ after adjusting constants.

For the uniformity assertion of HS4, all the mollifier and bump estimates of order $r$ after the finite tests use a single fixed atlas and derivative constants of order $r$ for fixed reference kernels. In the first case one can fix the small disk fraction using the uniform first derivative bounds. In the second case the limiting amplitude may be normalized to sup norm at most one and the quotient by $p$ and the normal projection is bounded on the chosen support. Thus the higher costs have bounds by a fixed sequence of constants depending on the atlas, kernels and $r$, times one sequence-independent power of $N$ at that order and a finite common factor for the chosen subsequence. A contradiction to uniform constants would select a sequence where the permitted common factor tends to infinity, the gain constant tends to zero and the threshold tends to zero. On its compact subsequence the constructions just given supply one fixed finite factor and a positive gain constant, a contradiction. The local expansions, their finitely many differentiated remainders, the twenty integrations by parts and the presmoothing $C^3$ bounds all require only fixed finite derivatives of the field and wall. One can take $M$ in HS1 larger than all these finite requirements after the local elliptic estimates, with extra orders for subsequence compactness. None of these choices grows with $r$.

## HS7. Iteration and the remaining escape

Use dyadic ranges $a/2<\tau\le a$ starting at $a=\tau_{\rm start}$. The number of steps starting in each range before visibility fails or the range has been left is at most $C(1+|\log a|)^A$, by the gain in (HS.3) or by summing decreases at least $c' a^2(1+|\log a|)^{-A}$. Thus the total cost of these steps in any fixed $C^r$ norm is bounded by
$$
                  C'_r\sqrt a(1+|\log a|)^{A+A_r}.                \tag{HS.13}
$$
This holds even for a step crossing several ranges. These bounds are summable. Use the finitely many low-order bounds through $M$ to choose a starting threshold with total costs below half the given safe margin and single-step bounds inside the remaining margin. Induction keeps the estimates valid without an assumption on all higher norms of future states. If a finite step gives a zero, (R1) applies. If the motion continues through all ranges, the same reference heights converge smoothly. They preserve the fixed complete-wall joins, the unchanged open arm, the connectedness conditions and a positive asymmetric room by the safe chart margins. The pulled forms converge and the limit loss is zero, so (R1) again gives a true physical match.

There is a useful contrapositive. In a chart without a smooth completion, from every sufficiently small visible state with the prescribed margin there is a paid trajectory to a state where **all** the given measurements of $t/\tau$ are smaller than $\delta$. If there is a sequence of arbitrarily small starting losses with that margin, let the finite lists increase to a countable dense list of unit Hilbert tests and $\delta$ decrease to zero, choosing the starting losses below the corresponding thresholds. The states at the ends have normalized traces converging weakly to zero. One can require the cumulative changes to tend to zero in every fixed smooth norm by the diagonal choice using (HS.13). This implication does not assert that any such starting sequence exists. The thresholds can deteriorate as the list grows or the visibility margin shrinks.


Use AGENTS.md to verify the above proof for the statement.