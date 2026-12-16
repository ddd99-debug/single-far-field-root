# NRM55-2. Simultaneous outward phase and inward amplitude coordinates all the way around the pure end

**Dependency scope.** The boundedness of two-dimensional zero pieces of the actual scattered field is already a result of the frozen library R533, as noted by the coordinating researcher. NRM55-1 §2 supplies a direct axial check of that fact in the workspace. Its role here is to exclude the identically real root of the exceptional odd Hermite branch. NQS31-02 supplies the earlier leading Hermite and Laguerre layers. The result below uses the actual perturbed roots and their simultaneous motion.

Keep $H=U-p=e^{ikR}Q(1/R,\cos\vartheta)/R$, $v=1/R$ and $h=|H|$. There is a smooth family of increasing diffeomorphisms
\[
             \vartheta=\Theta(v,\theta):[0,\pi]\longrightarrow[0,\pi]
\]
which agree with the identity near the poles, are analytic in $v$ near zero and differ from the identity by $O(v)$ in every fixed angular $C^j$ norm. For the pulled-back variables on this end one has
\[
 \begin{split}
    1-C\sqrt v &\le (v\partial_v)\log h \le C,\\
    |(v\partial_v)^j\log Q(v,\cos\Theta(v,\theta))|&\le C_j,\qquad j\ge1,\\
    \partial_R\arg H\big|_{\theta}&=k+O(1/R)>0 .
 \end{split}                                                         \tag{1}
\]
The logarithmic derivatives here are independent of a branch, and $\partial_v$ in (1) keeps $\theta$ fixed. The phase of $Q$ has a bounded continuous lift on this whole end. The bounds are uniform in $\theta$, even if the measured radiation vanishes at some angles.

## 1. Center the exceptional moving roots

Use the factorization of NRM55-1 §1 at each angle. At an interior odd-order zero let $g_j(v)$ denote the root analytic in $v$ with $g_j(0)=0$ in the local angular coordinate $u=\vartheta-\vartheta_j$. Its imaginary part is nonzero for small $v>0$ and equals $b_j v^{q_j}(1+O(v))$ with $q_j\ge1$ and $b_j$ real nonzero. Choose disjoint smooth angular cutoffs $\chi_j$, supported near these angles and equal to 1 on smaller fixed neighborhoods. Put
\[
                \Theta(v,\theta)=\theta+\sum_j\chi_j(\theta)\Re g_j(v).
\]
The real part here means the real-analytic function of real $v$. Its real power series gives an analytic extension in $v$ if needed. Since all shifts are $O(v)$ this is a diffeomorphism for small $v$. In a smaller neighborhood with $u_0=\theta-\vartheta_j$ fixed, the exceptional linear factor becomes $u_0-i\Im g_j(v)$. Hence
\[
       v\partial_v\log|u_0-i\Im g_j(v)|
               =\frac{v\Im g_j(v)(\Im g_j)'(v)}{u_0^2+(\Im g_j(v))^2}
                 \ge0
\]
for small positive $v$. Every positive-order logarithmic derivative with $v\partial_v$ is bounded there since each such derivative of the imaginary part is bounded by a constant times its modulus.

At each interior zero, group the remaining angular roots in pairs with leading parts $\pm\sqrt{i/k}\,b\sqrt v$, $b$ real nonzero. The two roots are permuted by replacing $\sqrt v$ by $-\sqrt v$, so their combined monic factor is analytic in $v$. After the indicated shear its form is
\[
               u_0^2-i\lambda v+O(v|u_0|+v^2),\qquad
                        \lambda=b^2/k>0 .
\]
The error has the same bound after any fixed number of differentiations $v\partial_v$. Its size relative to the leading modulus is $O(\sqrt v)$ since $|u_0^2-i\lambda v|\ge c(u_0^2+v)$. For the leading pair the modulus derivative is
\[
                    v\partial_v\log|u_0^2-i\lambda v|
                    =\frac{\lambda^2 v^2}{u_0^4+\lambda^2 v^2}\ge0.
\]
The error in that derivative is $O(\sqrt v)$, and all positive-order logarithmic derivatives of the full pair are bounded by the same relative estimates. For an even angular zero no shear is required. At the backward pole put $q=1+\mu$. Each factor is $q-i\lambda v+O(v^2)$ with positive $\lambda$, and the same calculation gives a lower bound $-Cv$ for its logarithmic modulus derivative. On the remaining compact angles, including all transitions of a cutoff, the limiting profile is bounded away from zero, so derivatives with $v\partial_v$ are $O(v)$ there. Every analytic unit in a factored neighborhood has that same bound. Multiplying the factors and then including the prefactor $v$ in the modulus proves (1).

For the lift, the parameter rectangle is simply connected and $Q$ is nonvanishing. The argument variations between two points on each fixed angular slice are uniformly bounded independently of $v$. Indeed in each fixed neighborhood an analytic unit has bounded variation, and every linear root factor on a real interval has angular variation at most $\pi$. The outer intervals have bounded ordinary derivatives. The lifted forward phase tends to a finite limit by the optical identity and analytic expansion, so the whole lift is bounded. This use of a phase is confined to the verified nonzero end.

## 2. Whole-level geometry and the integer degree

Take a far starting sphere $R_0$ on which (1) holds outside it. For every sufficiently small $t>0$ the entire portion of the surface $|H|=t$ in $R\ge R_0$ is a single graph $R=R_t(\theta)$ in the sheared coordinates, meeting both axes. Its radius tends uniformly to infinity as $t\downarrow0$. This follows from the strict derivative in (1), positivity on a compact sphere and decay. Ordinary radial monotonicity at fixed unsheared angle is not asserted.

In the original target write $w=U/p$ and $s=w-1$. On the outward graph the phase of $s$ is
\[
      \Psi_t(\theta)= k R_t(\theta)(1-\cos\Theta(1/R_t,\theta))
                       +\arg Q(1/R_t,\cos\Theta(1/R_t,\theta)).
\]
At regular values $1+t e^{i\phi}$ off the axis, the signed number of meridian inverse points on the graph, using $J=\det D_{(\rho,z)}w$, is
\[
             \left\lfloor\frac{\Psi_t(\pi)-\phi}{2\pi}\right\rfloor
           - \left\lfloor\frac{\Psi_t(0)-\phi}{2\pi}\right\rfloor .    \tag{2}
\]
Indeed the coordinate change $(R,\theta)\mapsto(\rho,z)$ is orientation reversing and the level derivative $h_R|_\theta$ is negative. Thus at each crossing the Jacobian sign is that of $\Psi_t'$, and the signed count is the net change of the floor through all crossings. This is valid in the presence of arbitrarily many ordinary turns. The graph is compact at fixed $t$ and its regular roots form a finite list.

If $d_b$ is the zero order of $f$ at the backward polar cosine (zero if $f(-1)\ne0$), write $Q(v,-1)=c_b v^{d_b}+O(v^{d_b+1})$ with $c_b\ne0$ from the Laguerre calculation. Then (2) is
\[
            \frac{k}{\pi}\left(\frac{|c_b|}{t}\right)^{1/(d_b+1)}
                                    +O(1)                            \tag{3}
\]
uniformly over the indicated regular targets. This follows from the bounded lift, the zero longitudinal phase at the forward axis and the inversion $R_t(\pi)=(|c_b|/t)^{1/(d_b+1)}+O(1)$.

The signed count in the rest of the exterior is bounded uniformly and so (3) is also the full signed degree. Indeed the degree of the truncated meridian is the winding of its boundary map. Its full walls have constant value zero. Its finite axis portions have bounded net argument change about targets approaching 1 by the derivative-box argument of NFA53-4: the axial equality $w\equiv1$ on an interval would force $H\equiv0$ by axial regularity. Near wall endpoints the values are separated from 1. The far closing arc at $R_0$ has $|w-1|$ bounded below. This proves the bounded remainder for either topology.

The real geometry in (1) and the growing degree in (3) refer to the pure, common end. Compact differences are not claimed to vanish from those facts. The family also supplies uniform control of arbitrary high radial integrations by parts when the direction is away from the forward pole, used next.