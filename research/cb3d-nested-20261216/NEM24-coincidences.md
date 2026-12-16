# NEM24-2. Forced ordered coincidences on regular level curves of the physical value map

Use NEM24-1, with $e=e_0$ exactly, $P_M=-2i a_+(1)$, $u+i v=\bar e w$,
$E=e\cdot M$, $F=K u-E=-e\cdot B_0$, $K=k\rho^2$, $J=\det Dw$ and $S$ as in N176a. The scalar $F$ is single valued, including around a toroidal hole, since the chosen component annihilates the full period. Let $t$ be a nonzero regular value of $v$ in the actual meridian shell, also regular on the open free-axis pieces. The conclusions apply as well in the exterior of a single body, or a component of it cut by an additional actual zero wall, with $t\ne-\Im e$. In that case the uniform far limit of $v$ keeps the level compact. Sard's theorem allows almost every such $t$. This does not require a choice of phase for $w$.

## 1. Closed components

On **every** closed component $\Gamma$ of $v=t$ in the open positive half-plane there exist distinct $x_+,x_-$ on that very component with
\[
 \begin{gathered}
 w(x_+)=w(x_-),\qquad F(x_+)=F(x_-),\qquad J(x_+)>0>J(x_-),\\
 k(\rho_+^2-\rho_-^2)\ \ge\
      \frac{\rho_+|\nabla v(x_+)|^2}{J(x_+)}
     +\frac{\rho_-|\nabla v(x_-)|^2}{|J(x_-)|}>0.                   \tag{1}
 \end{gathered}
\]
In particular the two coincident fields and scalar primitives must have strictly ordered radii. The comparison is pointwise with the exact three-dimensional weights. Neither smallness of $k$ nor a bound on the oscillation of $v$ enters.

Parametrize $\Gamma$ in the direction
$T=(v_z,-v_\rho)/|\nabla v|$ by arclength $s$. From (1) in NEM24-1 one has
\[
                 u'=\frac{J}{|\nabla v|},\qquad
                 F'=K u'-\rho|\nabla v| .                          \tag{2}
\]
Here and below primes on $u,F$ are in arclength. In particular the projected curve $(u,F)$ is regular, with a strictly downward tangent whenever $u'=0$.

We use an elementary fact for any $C^1$ closed parametrized curve $(h,f)$ for which $f'<0$ whenever $h'=0$. At some point of its image there are two inverse parameters with opposite nonzero $h'$ and with the slope $f'/h'$ of the positive one at least the slope of the negative one. Otherwise at every image point there exists a real constant $c$ with
\[
                        f'-c h'<0
\]
at **all** its inverse parameters. To see this, the regular parametrized curve has only finitely many inverse parameters at a point, by local injectivity and compactness. Choose $c$ strictly above the slopes on the positive parameters and below those on the negative ones, omitting the corresponding bound when one set is empty. The vertical tangents already satisfy the strict inequality. By compactness the same constant works on the entire inverse of an open neighborhood of that image point. A finite smooth partition of unity and a cutoff yield a smooth compactly supported $c(h,f)$ on the plane with the same inequality everywhere on the parametrized curve. The equation $dy/dh=c(h,y)$ has a global smooth flow with derivative in the initial value strictly positive, by the scalar linearized equation. The initial ordinate at $h=0$ of the solution through $(h,f)$ defines a smooth function $I(h,f)$ with $I_f>0$ and $I_h=-c I_f$. Along the curve $dI/ds<0$, impossible on a closed traversal. This proves the fact without assuming transverse crossings or a finite number of folds.

Apply it to (2). The two parameters must be distinct physical points since $\Gamma$ is an embedded circle traversed once. The slope at either parameter is $K-\rho|\nabla v|^2/J$. The slope comparison gives (1). Equality of $u$ and the common $v=t$ gives equality of the whole complex field $w$.

For an off-axis $B$, the nested shell misses the axis. All its nonempty regular levels in this assertion contain such closed components, since $v=0$ on both complete walls. There are nonempty intervals of nonzero values: if $v$ were constant in the shell then it would be zero by the walls, contrary to its continuation into the exterior of $A$ and its nonzero far limit. Thus mere membership of one pressure in a large shell eigenspace leaves the additional necessary family (1). In particular a matching off-axis shell cannot have an injective map $(w,F)$, or lack the ordering (1) on even a single such component.

## 2. Arcs meeting the axis

A regular nonzero level reaching the free axis is transverse there by even axis regularity and the regularity of the axis restriction. Each such compact component is an arc with two axis endpoints. Along each one there is a point of positive radius with
\[
              F=0,\qquad K J\ge \rho|\nabla v|^2>0 .                 \tag{3}
\]
Indeed $E$ has zero axis value and
$E_\rho=\rho(v_z+2ku)$, so at a regular endpoint the even expansion is
\[
            F(\rho,z)=-\tfrac12\rho^2 v_z(0,z)+O(\rho^4).
\]
With the orientation in (2), the starting endpoint has $v_z>0$ and the other has $v_z<0$. Hence $F$ is negative near the start and positive near the end. At some interior zero its derivative is nonnegative, giving (3) by (2). This argument uses the actual common period on all axis portions. It supplies a one-point assertion, without claiming (1) on an arc.

## 3. Curved paths in the target where no period is lost

There is a useful variant when a regular closed lifted component $\Gamma$ has zero period of the full $M$, as happens for example for a contractible loop. Take any embedded $C^2$ arc $\gamma(h)$ in the target parametrized by arclength, and let $\Gamma$ be a regular closed component in the inverse of the interior of this arc, disjoint from the axis. Put $\tau=\gamma'(h)$, $n=i\tau$, $\tau'=\kappa n$ and $N=(Dw)^t n$. Regularity here requires $N\ne0$ along $\Gamma$. Use the continuous scalar
$f=-B_0\cdot\tau$ there. With orientation $T=(N_z,-N_\rho)/|N|$, where subscripts on $N$ are components, the identity $DB_0=\rho\operatorname{cof}(Dw)-K Dw$ gives
\[
       h'=J/|N|,\qquad
       f'=(K-\kappa B_0\cdot n)h'-\rho |N|.
\]
These follow by resolving the rows of $Dw$ in the oriented frame $\tau,n$. The same elementary fact gives a coincidence of $w$ and $B_0\cdot\tau$ at opposite signs of $J$, with
\[
 K_+-K_- -\kappa(B_{0,+}-B_{0,-})\cdot n
       \ge\frac{\rho_+|N_+|^2}{J_+}
          +\frac{\rho_-|N_-|^2}{|J_-|}.
\]
The primitive is chosen consistently along that traversal. The curvature term cannot be dropped when the comparison curve is changed. In the straight case only the corresponding scalar period is required.

None of these arguments proves equality of both real components of $B_0$ at an ordered coincidence. Near the real physical end the absence of a smooth incoming part was used for the optical sign in NEM24-1. The local derivative identities, the ordinary closed-curve argument and the axis continuation survive an altered illumination if the indicated end, level and period requirements persist. They therefore give no contradiction to a genuine mixed double wall such as R998. A way to exclude the forced coincidences using the entire actual pure angular response is still missing.
