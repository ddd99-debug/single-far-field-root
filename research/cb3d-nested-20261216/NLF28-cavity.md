# NLF28. Why the interior-disk exclusion does not extend to every conformal radial alignment

This is a local countertest to extending NLF28-primitive solely from a primitive maximum and the axial chord equation. It uses the actual $k>0$ in the regular axis formula. It has neither the pure incident field nor its two independent continued entries, and asserts no physical scattering counterexample. The obstruction is present even for a **positively oriented** crossing of the radial ratio as counted in NLF28-rays.

## A cavity with a narrow opening

In an auxiliary plane take the full compactum
\[
         K_\epsilon=\{1\le |t|\le1+\epsilon,\ 
                                      |\arg t|\le\pi-\epsilon\}.
\]
The physical exterior contains the open unit disk and continues to infinity through the gap on the negative real axis. The point $t=1$ is an ordinary smooth boundary point viewed from the disk. Use the Riemann map $\psi_\epsilon$ from the exterior in the sphere to the disk normalized by $\psi_\epsilon(0)=0$, $\psi_\epsilon'(0)>0$. It is real under conjugation, and $\psi_\epsilon\to t$ with derivatives on each compact inner disk and in a neighborhood of 1. Here is one verification. On the unit disk this is a normal family. If the derivative at zero approached zero along a subsequence, consider the inverse maps. They omit the same three points $1,i,-i$, so have a spherically normal subsequence. They take 0 to 0 and would have unbounded derivative there, impossible. Their normalized limits thus have nonzero derivative. Each such limit omits every fixed point of the unit circle except possibly $-1$, by eventual omission and Hurwitz. By openness it has image in the unit disk. The inverse identities on an initial neighborhood now force the direct limit to be the identity by Schwarz's lemma on both limits. At the arc near 1 the maps have real-analytic continuation by reflection in the unit circle. They take 1 to 1 by symmetry and their sign on the interval $(0,1)$. These continuations are locally bounded uniformly since on the unit disk the normalized univalent maps have a uniform positive lower modulus away from zero by the one-quarter distortion bound. This proves convergence with derivatives there.

The real conformal radial path from the boundary point 1 toward infinity passes, in order, through all real $y$ in $(-1,1)$. Indeed the real fixed arcs of conjugation are sent to real arcs and the map is univalent. More explicitly in the coordinate $Z$ of the disk with **infinity** sent to zero, $Z$ is a real disk automorphism of $\psi_\epsilon$. The physical real interval $(-\infty,1)$ maps to one half of that diameter. Thus $0<Z(y)/Z(1)<1$ there, with derivatives of the same real sign at 1 and $y$.

## A primitive saturated on the boundary

Let $\eta=e^{i\theta}$, with $\theta$ near $\pi/2$, and $0<a<1$. Use the primitive
\[
   P(t)=
    \frac{a-\bar\eta\,\psi_\epsilon(t)}{1-a\bar\eta\,\psi_\epsilon(t)}
    \frac{a-\eta\,\psi_\epsilon(t)}{1-a\eta\,\psi_\epsilon(t)} .
\]
It is bounded by one throughout the exterior, of modulus one on its boundary, and real on the real chord. It is analytic across the arc near 1. For $a\uparrow1$, the functions $(P-1)/(1-a)$ converge on compact neighborhoods of any fixed chord from $y>-1$ to $1$ to
\[
       -\frac{\eta+\psi_\epsilon}{\eta-\psi_\epsilon}
       -\frac{\bar\eta+\psi_\epsilon}{\bar\eta-\psi_\epsilon}.
\]
All derivatives needed below converge, including the derivative in $\theta$ near $\pi/2$. The displayed limiting functions are also regular near the real chord.

Choose a length factor $R>0$ and set $\xi=R(t-1-\epsilon/2)$, so the puncture 0 belongs to the transformed compactum and the whole selected chord is strictly on the negative real physical axis. Use the real local axis trace $F(\xi)=dP/d\xi$. In the notation $x,y$ for the two auxiliary endpoint coordinates consider its exact chord integral, multiplied by $R/(1-a)$:
\[
       J(x,y)=\int_0^1
           \frac{P'(qx+(1-q)y)}{1-a}
       \cosh(kR(x-y)\sqrt{q(1-q)})
                            \,\frac{dq}{\pi\sqrt{q(1-q)}} .           \tag{1}
\]
Thus the zeros agree with those of the locally regular three-dimensional solution. The solution can be defined on a neighborhood of this chord using the regular axis formula. Its reality gives the identical zero for its real-space conjugate. This test makes no assertion of independence of these two entries.

In the successive limits $a\uparrow1$, $R\downarrow0$, $\epsilon\downarrow0$ the last display for real endpoints tends to $-4\Re I(\eta;x,y)$, where
\[
    I(\eta;x,y)=
           \frac{\eta(\eta-(x+y)/2)}
                  {(\eta-x)^{3/2}(\eta-y)^{3/2}}
\]
with the branch from the arcsine integral. Include first derivatives in $x,y,\theta$. Finally send $x=1$, $y\downarrow-1$ in this limiting expression. At $\eta=i$ one has
\[
 I(i;1,-1)=-i\,2^{-3/2},\quad
 \partial_x\log I=-3/4-i/4,\qquad
 \partial_y\log I=3/4-i/4 .
\]
In particular the two real partial derivatives of $I$ have the same strictly negative real part. Also for $x=1,y=-1$ and $\theta$ near $\pi/2$,
\[
        I=(2\sin\theta)^{-3/2}
                          e^{i(\theta/2-3\pi/4)},
\]
so $\partial_\theta\Re I\ne0$ at the stated point. Choose $y>-1$ sufficiently close to $-1$, then $\epsilon,R$ sufficiently small, and $a$ sufficiently close to 1. Varying $\theta$ slightly gives **exactly** $J(1,y)=0$ by the opposite signs on a short parameter interval and continuity, with $J_x,J_y$ both strictly positive there. All parameters are now fixed, and the true $k$ has not been set to zero.

On the real analytic zero graph through these points, $dy/dx=-J_x/J_y<0$. Put $z=Z(x)$ and $w=Z(y)$ with the physical dilation and translation understood. Consequently at this point
\[
          \frac{d\arg\tau}{d\arg z}
              =\tfrac12\left(\Re\frac{z\,dw}{w\,dz}-1\right)<0 ,
                  \qquad \tau^2=w/z .
\]
Here $z,w$ have the same real sign and so do $Z'(x),Z'(y)$. The actual radial determinations along the negative real interval are continuous from the diagonal without any turn. The same crossing persists under a small inward change of the first circle, since one can continue the real graph and the sign is strict. Its ratio is strictly below one at these fixed parameters. Thus local primitive saturation can coexist with the signed radial crossing required by the positive winding, outside the interior-disk range of NLF28-primitive.

This construction does not furnish an entire puncture continuation, a prescribed plane, a radiating remainder or a pair of physical walls. It shows why control of the chosen circular contact via disk Herglotz positivity cannot simply be applied to the full family of conformal rays. Any exclusion of these crossings in the physical problem needs extra information.
