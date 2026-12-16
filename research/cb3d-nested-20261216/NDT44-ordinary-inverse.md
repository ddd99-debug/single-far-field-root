# NDT44-01. An ordinary mark gives the reverse price on every direct low neighbor

In the one-sheet finite active alternative of N297–301 let the ordinary input path have disk coordinates $x$, physical coordinate $a=\psi(x)$, with a genuine mark $A$ having a finite limiting physical value in $D$. Let $c=\psi(y)$ be any other active output which dies at the circle. We use ordinary input Brownian paths, including the incidences charged by a compact source as in NGP40-01. We do not require another ordinary mark over $c$, through-analyticity of the coordinate relation, or convergence of the input pressure derivatives. Then almost surely on this event
\[
           0<\liminf \frac{t(x)}{t(y)}\le\limsup\frac{t(x)}{t(y)}
                         \le\lambda^{-1}<1,\qquad t(z)=-\log|z| .
                                                                    \tag{1}
\]
Moreover $dx/dy$ on the lifted germ has a finite nonzero limit. In particular whenever the forward input price is positive in NGP40-01 so is the reverse price. This deals only with a genuine **ordinary** mark; a high pole output conditioned by the singular measure is not such a mark.

## 1. The local inverse equations

Use ordinary restarts and separated terminal disks as in N285 and NSC22-01. The low limiting points are distinct almost surely by polarity of the difference. Each lies inside the actual material by N301. The mark and both low physical positions have finite clocks and limiting values. Write $F(a),G(c)$ for the two-entry weighted odd traces at fixed anchors. Let $M,N$ denote the memories at the first and second low slots, evaluated on independent variables as in NSC22-01:
\[
   dM=K_a(\cdot\,;a)F\,da,\qquad dN=K_c(\cdot\,;c)G\,dc.
\]
Use fixed buffered evaluation disks and Bergman spaces as there. Along this edge the two zero equations, after division by the first incidence, are
\[
 \begin{split}
      U(a,A)&=F+M(a,A)+R(a,A)=0,\\
      Z(a,c)&=F+M(a,c)+s(G+N(c,a))+B(a,c)=0,\qquad s\ne0 .
 \end{split}                                                       \tag{2}
\]
The regular terms include the actual plane and sine corrections. All arguments, kernels and derivatives are those of the weighted three-dimensional equation $U_{at}=VU$, $Z_{ac}=VZ$ with $V=h^2+1/(4(a-t)^2)$, $h=k/2$. The states and $F,G$ have limits by N285, or by eliminating $F$ with the mark and $G$ with the joint edge and applying the linear finite-clock estimate. Every nonidentically zero analytic pivot in these states has nonzero limit a.s. by N161 §2. This is used on countably many choices of initial data on the actual analytic germ, not on uncountably many functions constructed at a terminal value.

The equations imply a **local analytic differential system for $(a,A,M,N)$ driven by $(c,G)$**, whose coefficients are regular at the terminal state. Here is the pivot detail without assuming a mark at the second input. Set
\[
       p=U_t(a,A),\quad q=U_{tt}(a,A),\quad
       C=Z_a(a,c)-U_a(a,A),\quad I=J_a(c)-J_a(A),\quad
       (J_a)'(v)=V(a,v),
\]
where $p,q,C$ are columns of two components. In $C$ the unknown derivative $F'(a)$ cancels, leaving frozen evaluations and $IF$. In the following exact identities the unspecified coefficients are analytic functions of the state, including independent evaluation derivatives. In fact
\[
      C\,da-p\,dA=-s\,dG-H\,dc,\qquad
      dp=q\,dA,\qquad dC=L\,da-I p\,dA .                            \tag{3}
\]
For the first, subtract the two differentials of (2); the $c$ terms except $s\,dG$ use the regular kernel and frozen evaluation derivatives. For the last, before eliminating $dF$ the $dF$ coefficient is $I$. At fixed $a$ state the $dc$ partial of $Z_a$ and the $dA$ partial of $U_a$ are the mixed derivatives at zeros, so vanish. Equivalently differentiate the expression with the $F'$ terms canceled and the memory differentials retained: the $N$ increment differentiated in the other slot supplies exactly the $G$ term in the mixed derivative. Then use $dF=-(U_a-F')\,da-p\,dA$. There is no derivative of $G$ in the last identity, since $sG$ in $Z$ has zero partial in $a$. This also verifies the last identity with only one marked vertex. We have $\det(p,q)\not\equiv0$ by N161 §1, using the actual independent pair of physical fields.

If $[C,-p]$ is invertible as a germ, (3) determines the two desired velocities and the terminal pivot applies. If $C=\alpha p$ with $\alpha\not\equiv0$, differentiate $\det(C,p)=0$ along the true germ. This gives
\[
          \det(L,p)da+\det(C,q)dA=0 ,
\]
so $dA=f\,da$ analytically in the state. Then $C-pf$ cannot be identically zero: it is $Z_a$ along the true germ, since $U_a+p f=0$. Vanishing of $Z_a$ on a noncharacteristic common zero would force also $Z_c=0$ there, contradicting Cauchy uniqueness. Use one component of the first equation in (3). If $C=0$ identically and $I\not\equiv0$, use $dC=0$ for $dA=f\,da$ in the same way.

Finally if $C=I=0$ identically, the distinct opposite arguments and the displayed formula for $V$ give
\[
        c=a+\frac1{k^2(a-A)},\qquad dc=(1-H_*)da+H_*dA,\qquad
                       H_*=k^2(c-a)^2 .
\]
Indeed $J_a(t)=h^2(t-T)+\frac14[(a-t)^{-1}-(a-T)^{-1}]$. Here $1-H_*$ cannot vanish identically, as that makes $A$ an affine function of $a$. The mark equation with this analytic argument continues $F$ through the terminal point by the ordinary Volterra ODE for $M$ after eliminating $F$, contrary to the first inward nonextension. Now solve for $dA$ with the first equation of (3) and $da$ with the last displayed equation. In every case adjoin the two memory differentials, substituting $F$ from the mark. This proves the asserted system with coefficients analytic on a fixed state neighborhood for all sufficiently late times. It is an ODE identity on the true germ; no assertion of integrability for arbitrary independent variations of $c,G$ was used.

## 2. Uniform disks in the second coordinate

We use an elementary path fact. If a holomorphic function of the disk position $y$ has a finite limit along an ordinary disk Brownian path reaching the unit circle, its oscillation on the disks centered at the current position of radius $\delta(1-|y|)$ tends to zero along that path a.s., for a sufficiently small fixed $\delta>0$. Local determinations in an annulus suffice. To prove this, at a putative center of oscillation $>\epsilon$ take the difference from its central value. A point of modulus $>\epsilon/2$ lies in the stated disk. The component of the strict superlevel $>\epsilon/3$ containing the point extends to a larger circle of radius $3\delta(1-|y|)$ by the maximum principle. An ordinary Brownian motion from the center has probability bounded below independently of position of hitting this superlevel before leaving radius $5\delta(1-|y|)$. For instance a Brownian loop encircling the center in the intermediate annulus intersects the connected crossing. Take successive first bad centers after leaving the preceding larger disk, with rational thresholds or open margins. Infinitely many such times near the boundary force infinitely many large oscillations on the path by the strong Markov property. Finite convergence excludes this. Disk paths in the projection can be completed after earlier killing when proving this ordinary null-set assertion. On the indicated event the projection already survives to circle exit. Countable restarts handle arbitrary earlier histories.

Apply this to $G(c(y))$ and to $\psi(y)$. Thus, on a smaller disk of radius $\delta(1-|y|)/3$ at each sufficiently late time, both driving functions are analytic with variation along straight radii tending uniformly to zero by Cauchy. In particular the system of §1, with these driving functions and the actual state at center, gives holomorphic functions $a(y),A(y),M(y),N(y)$ on this disk. Indeed in the unit rescaled variable their analytic right-hand side is uniformly small with uniformly small state Lipschitz bound on the fixed state neighborhood. Picard iteration there works on a fixed smaller disk. These functions agree with the original inverse germ by uniqueness at ordinary centers; discard critical points at compact times by polarity. They stay in the chosen physical neighborhoods.

## 3. No early exit in this inverse disk

The analytic $a(y)$ just constructed need not a priori stay in $D$. It does stay there. If its image meets the omitted continuum, the preimage in this disk is nonpolar. In fact the nonconstant image contains a neighborhood of a point of the nondegenerate continuum $L$, and $L$ has a nonpolar portion in every such neighborhood by the annular loop test. A polar set cannot map onto such a portion by a holomorphic map, by countable ordinary charts off critical points and countability of the critical values. Thus from the center there is positive ordinary Brownian probability of hitting this preimage before leaving the disk. Work if needed on a smaller compact subdisk containing a nonpolar portion.

Up to the first hit, analytic continuation along this motion gives the genuine two roots $A,c$ over $a$. The identities hold by continuation of germs from the center in the physical product, and $a$ stays inside the first low neighborhood, chosen to lie in the outer disk-chart collar wherever it meets $D$. Such a choice is possible by compactness away from $L$. Both opposite arguments stay in compact subsets of $D$ for the chosen disk: $c$ on its compact subdisk, $A$ near its ordinary mark. Their two neighborhoods are separated. Critical values on compact parts cause no Brownian exception, and continuation uses actual reduced branches. At the hit the $a$ projection reaches $L$ with both opposite arguments still ordinary. Its conformed planar clock is finite there since $a(y)$ is holomorphic on a larger disk. This violates the two-ordinary-limit prohibition NRS-2–4, which applies from every such ordinary start. For precision about nonrandom choices, the prohibition holds on the normalized joint germ: after fixed chart restarts and avoiding the polar critical set, the projected path is ordinary Brownian and has the common future used in NRS-2. Its probability of an early forbidden endpoint is zero for every regular initial point, also by the Markov property and harmonicity on ordinary charts. Hence the asserted preimage is empty.

It follows that the inverse $x(y)=\phi(a(y))$ is holomorphic into the unit disk on a fixed multiple-depth disk at late centers. Schwarz's lemma there gives
\[
                        |dx/dy|\le C\, t(x)/t(y)\le C/\lambda .
\]
Along the ordinary joint path the derivative is a holomorphic scalar on the inverse germ, hence an ordinary complex Brownian motion up to its conformal clock or a constant, with the usual localization away from singular points on compact portions. It stays bounded on the final part, so has finite clock and finite limit. That limit cannot vanish by polarity at finite clock, since the inverse is nonconstant and the initial germ has nonzero derivative at ordinary points. This proves (1). The price consequence follows from $v/t(y)=(v/t(x))(t(x)/t(y))$ and the existing limits of NGP40-01.

The argument uses genuine paired transmission and the finite limiting mark. It does not identify $a(c)$ as an analytic germ through a missing point. It also does not allow the pivot comparison of §1 on the pole-tilted law, where the growing mark, the terminal memory limits and the driver bounds are all different.