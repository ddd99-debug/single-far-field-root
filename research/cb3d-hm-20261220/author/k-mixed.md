# The actual mixed response is bounded before testing the exposed face

HM author contribution. Fix the true intersection $K$, the disk $I$ of radius $a$, and the negative graph $\Gamma_-$ on $a<r<b$ in the two-circle geometry of ports.md and k-reentry.md. Let the genuine returning graph $x=f(u)$ over $I$ be arbitrary smooth positive with smooth joining to the fixed negative graph. Throughout the first three sections there is **no upper height bound**. Use $k=1$, the exact $p=e^{iz}$ and the mirror $M$. The auxiliary test in this note does not use $O$, $\Sigma$ or $\beta$ to choose a budget.

Let $U_f$ be the total in the domain below the full inner graph $x=f(u)$ for $r<b$ and below $x=0$ otherwise. It has zero Dirichlet value on the graph and Neumann zero on the exterior plane $r>b$. At the negative end $U_f-p$ is outgoing after even reflection. This is the actual mixed problem of oblique.md and oblique-edge.md, not the oblique derivative kernel. Its new role here is as a **uniformly bounded** test problem at arbitrary positive graph returns. The direct problem is invertible by the standard truncation proof with the even hemisphere map: on the truncated Lipschitz domain attach the bounded $Q_+$ across $I$, use the full zero graph trace, and truncate only the negative end. The imaginary flux and continuation give uniqueness, hence existence by the same Fredholm argument as in ports.md. Smoothness at the inner rim follows from the true smooth Dirichlet wall. No additional regularity at the outer mixed edge is needed.

## 1. A constant using the fixed negative geometry only

Use the fixed domain
$$
        D^-=G_K\cap\{x<0\}\cap B_R
$$
for a sufficiently large $R$ surrounding $K,\bar I$. Its boundary includes the hemisphere $\mathscr S$, exterior plane part, $I$ and $\Gamma_-$. Write $X$ for $H^1(D^-)$ with zero trace on $\Gamma_-$, and $X_0$ for its closed subspace with zero trace also on $I$. The norm is the full $H^1$ norm. Define
$$
  \begin{split}
  B(v,z)&=\int_{D^-}(\nabla v\cdot\nabla\bar z-v\bar z)
                         -\langle\Lambda^- v,z\rangle_{\mathscr S},\\
  \ell(z)&=\langle\partial_r p-\Lambda^-p,z\rangle_{\mathscr S}.
  \end{split}
$$
Here $\Lambda^-$ is the outgoing DtN at the negative hemisphere with **even** reflection. In sphere calculations the integral is one half the even full-sphere pairing. The fixed truncation can be chosen before any positive graph is selected.

Take $u=U_f|_{D^-}$, $g=u|_I$, $h=\partial_x u|_I$. Then
$$
      B(u,z)=\ell(z)+\langle h,z|_I\rangle\qquad(z\in X).
$$
In particular $\int_I h\bar g=\mathcal R$ is real by the positive chamber. Set $\mathcal D=\int_I(|h|^2+|g|^2-|\nabla_u g|^2)$. Use (A1)–(A2) of aperture-cone.md on $Q_+$ alone. They require zero values on its true positive wall and the actual derivatives, with no assumption at any exposed face. For a zero positive field use the non-strict inequalities. Thus
$$
                  \mathcal D\ge0,\qquad
                  \mathcal R\le\sqrt{\mathcal D}\|g\|_2 .
$$
Choose $\chi\ge0$ smooth, one near $\bar I$ and compactly supported away from the exterior plane, the outer rim and the hemisphere. The divergence-free momentum
$$
       J=2\Re(\bar u_x\nabla u)-e_x(|\nabla u|^2-|u|^2)
$$
gives
$$
     \mathcal D+\int_{\Gamma_-}\chi n_x|\partial_n u|^2
         =\int_{D^-}\nabla\chi\cdot J\le C_D\|u\|_X^2,\qquad
                      C_D=3\|\nabla\chi\|_\infty .
$$
Here the outward normal at the aperture is $+e_x$ and $n_x>0$ on the negative graph. The calculation is local to the inner rim, where $U_f$ is smooth up to the graph. Therefore
$$
             \mathcal R\le\sqrt{C_D}\,\|u\|_X\|g\|_2 .                \tag{M1}
$$

In fact suppose the same homogeneous graph field, with the same true positive chamber return, satisfies the negative equation with $\ell$ replaced by any continuous functional $l$ on $X$ supported away from the aperture cutoff, with no other forcing near that cutoff. This includes differences of solutions with additional loads on the visible plane and on $\mathscr S$. Let
$$
 c_-=\inf_{\|v\|_X=1}
      \max\left\{
        \|B(v,\cdot)|_{X_0}\|,\ |\Im B(v,v)|,\
        \Re B(v,v)-\sqrt{C_D}\|v|_I\|_2
      \right\}.
$$
Then
$$
           \boxed{\qquad c_->0,\qquad
                   \|u\|_X\le c_-^{-1}\|l\|_{X^*}.\qquad}            \tag{M2}
$$
The upper estimate follows from (M1) and normalization. To prove strict positivity, suppose a unit sequence made the maximum tend to zero. Pass to a weak limit with strong convergence in volume $L^2$ and boundary $L^2$. Since $\Im B(v,v)$ is the negative hemisphere power, every fixed spherical trace coefficient tends to zero by the strict Hankel Wronskian sign and positivity of every summand of that power. The weak limit thus has zero hemisphere trace. It satisfies $B(v,z)=0$ on $X_0$, hence also has zero derivative on that hemisphere and solves Helmholtz in the connected interior. It vanishes by continuation. But $\Re\langle\Lambda^- v,v\rangle_{\mathscr S}\le C\|v\|_{L^2(\mathscr S)}^2$ by the fixed-radius asymptotic in ports.md. Hence the liminf of the real energy on this sequence is at least one, while its disk traces tend to zero. This contradicts the last entry in the maximum. The definition of $c_-$ is a fixed negative-domain constant independent of the positive wall and of any actual aperture solution. No numerical lower bound for it is claimed.

For the original mixed field write $N_*=\|\ell\|/c_-$. Thus $\|u\|_X\le N_*$. Also $\|g\|_2\le C_g N_*$ by the fixed trace theorem and
$$
 |\mathcal R|\le(\|B\|+c_-)N_*^2,\qquad
 \mathcal D-2\mathcal R+\|g\|_2^2
       \le [C_D+2(\|B\|+c_-)+C_g^2]N_*^2 .
$$
Apply (A1) at $s=1$ as in k-dyadic.md §1. This gives a bound on $U_f$ in the positive room for $x<3$, independent of its height, and the identical calculation at any other fixed height works with changed constants. In particular the squared volume norm on $D^-$ and $Q_+\cap\{x<3\}$ together is bounded by
$$
          \big[1+96 C_g^2+288(C_D+2(\|B\|+c_-)+C_g^2)\big]N_*^2 .
$$
A local energy test with a fixed cutoff one around $\bar I$, supported away from $\mathscr S$ and the exterior plane and in $x<3$, now bounds the gradient there. This uses the Dirichlet condition on the graph only. Consequently the proof of k-weak.md §§2–3 gives
$$
              m(h):=\sup_{E\subset I,\ |E|>0}
                       |E|^{-1/2}\int_E |h|\le M_{\rm mix}.          \tag{M3}
$$
For example take the two real quadrature constants in (J5) of k-joint-budget.md, omitting the $g$ terms and using $C_L$ from the local $-\Delta(\chi_1 U_f)$ norm with a second cutoff $\chi_1$ inside the energy cutoff. This bound and (M2) use the negative geometry and the incoming load only. The estimates on all these mixed solutions hold before they pass any test on the exposed wall.

## 2. The positive equation with the actual $K$ exterior always has one response

Use the mixed operator $C_+$ of ports.md and set
$$
       z_0=Z_K|_I,\qquad
       \mathcal N h=2G_K[h\delta_I]|_I,\qquad
       \mathscr R=(C_+-1)+i(C_++1)\mathcal N,\qquad
       r_0=-i(C_++1)z_0.
$$
For **each** smooth positive graph as above,
$$
      \boxed{\qquad
           \mathscr R h=r_0\ \text{ has a unique solution in } L^{3/2}(I).
                \qquad}                                             \tag{M4}
$$
It is the actual derivative of $U_f$, hence smooth up to the aperture edge and satisfying (M3). Both $\mathcal N$ and $\mathscr R$ are compact $L^{3/2}\to L^2(I)$ by the energy estimates and trace compactness, using $C_+-1$ for the first term of $\mathscr R$. Existence at this special right side is not inferred by inverting a compact operator on arbitrary data.

Indeed reflect $U_f$ from the negative domain evenly into the positive side of the exterior of $K$. It vanishes at $K$ and has the sole interior load $2h$ on $I$ with the sign in (K1), by the mixed Neumann condition on the exterior plane. This is $W_h=Z_K+2G_K[h\delta_I]$ by uniqueness. Its disk value is $g=z_0+\mathcal N h$. The positive chamber's actual normal at the aperture is $-e_x$, so its input is $-h-i g$ and output $-h+i g$. The equation $C_+(-h-i g)=-h+i g$ is exactly (M4).

Conversely for a putative $L^{3/2}$ solution, glue the negative restriction of $W_h$ to the positive chamber solution with that input. The negative outward derivative at the aperture is $h$ by the reflected weak test in (K3), localized at the disk. The two values and derivatives match, and the ordinary mixed solution on the entire graph domain follows. There is no seam source. In detail, a test function across the disk restricts to a mixed test on each side; both Dirichlet traces at the graph are zero, and the opposite aperture derivatives cancel. Uniqueness gives $U_f$ and its true derivative. This proves (M4). The same argument with zero incidence gives injectivity for the homogeneous equation. No assumptions on any interior Dirichlet or mixed eigenvalue were made.

## 3. Testing an envelope

For a legal completion by a fixed envelope $O$ in the stated geometry put $D=F_O-F_K$. There is a mirror match exactly when the **one** solution of (M4) satisfies
$$
                          \mathcal H h=D .                             \tag{M5}
$$
Indeed $W_h$ then equals $Z_O$ throughout $E$ by Rellich. Restrict to $Q_-$ and use (K3) to recover $a=h-i g$ with the correct pressure, and use (M4) for its genuine positive return. The converse follows by restriction of the actual $U_A$ to the mixed graph domain or (K2). Thus one can impose the real positive return first without choosing a new incident solution, and then check the entire spherical residual. The physical normalizations and the two hidden branches are exactly those of ports.md.

There is also a prior bounded dual. For $Y$ the even full spherical space of (K4), the distance in $Y\oplus L^2(I)$ from $(D,r_0)$ to
$$
              \{(\mathcal H h,\mathscr R h):m(h)\le M_{\rm mix}\}
$$
equals
$$
   \max_{\|q\|^2+\|\zeta\|^2\le1}
       \big[\Re(\langle D,q\rangle+\langle r_0,\zeta\rangle)
           -M_{\rm mix}\Lambda(\mathcal H^*q+\mathscr R^*\zeta)\big].
                                                                    \tag{M6}
$$
Here $\Lambda$ is the level-set norm of k-joint-budget.md. The support-function and weak compactness arguments of (J6) apply directly since both maps are compact on $L^{3/2}$. The distance vanishes exactly for a physical match by (M3)–(M5). Even if one omits the second row, the image of the first ball is compact. Thus if $D$ does not belong to that weak-$L^2$ aperture image there is a positive lower bound on the full spherical residual in (M5) for **all** positive returns. The next section relates this statement to the actual single-body far fields.

## 4. Equivalence also for sequences without slope control

Now fix the remaining envelope and all of the material except the positive return, in the interval geometry (U) of dilation.md with outer radius $B_0>b$ and fixed bounded upper sheet. Let $A_j$ be arbitrary legal positive-graph completions, $B_j=MA_j$, and $h_j$ the true mixed responses of (M4). Only the automatic bounded height from this fixed housing is used in this section. All three assertions are equivalent:
$$
 \begin{split}
       &\|F_{A_j}-F_{B_j}\|_{L^2(S^2)}\to0,\\
       &\|F_{A_j}-F_O\|_{L^2(S^2)}\to0,\\
       &\|\mathcal H h_j-D\|_{L^2(S^2)}\to0 .                         \tag{M7}
 \end{split}
$$
The same equivalence holds with the first assertion replaced by convergence to zero of the single real projected mirror derivative in (8) on any fixed visible open plane disk with compact closure there. One may even take the minimum over the constant unit phase at each index.

Here is the proof. On the own total $U_{A_j}$ use (U1), including uniform boundedness for fixed-support $L^2$ volume loads as proved by the same normalization in joint.md. On exterior annuli one has subsequential smooth convergence by interior estimates and the full outgoing representation passes on a fixed sphere. The fixed common exterior $E$ has weak $H^1$ convergence on truncations and strong interior convergence after subselection. If the first assertion holds, the limits there for $A_j$ and the reflections $B_j$ coincide by Rellich. For the one-projection alternative take a limiting phase first. The real projection of the odd difference has zero Cauchy data on the visible patch, hence vanishes throughout connected $E$. The difference is outgoing; the far expansion along two sequences of radii separated by $\pi/2$ then gives its full complex far field zero. In either case the common limit has zero Dirichlet trace on both fixed exposed faces, since each is the genuine wall of one body on that face. Trace continuity on the fixed Lipschitz exterior gives this assertion. The limit is $Z_O$. This proves the second assertion, which also implies the first by symmetry. Under the first assertion the same compactness gives convergence to zero of the indicated visible-plane tests.

To compare with the third assertion, take the hemisphere $\mathscr S$ large enough to lie well outside the full housing. In the negative domain $u^A_j=U_{A_j}|_{D^-}$ has its own **positive return on exactly the same graph** as $U_{f_j}$. Its negative equation has the extra loads
$$
   l_j(z)-\ell(z)=
        \left\langle(\partial_r-\Lambda^-)(u^A_j-p), z\right\rangle_{\mathscr S}
       +\int_{\{x=0,\ b<r<R\}}\partial_x U_{A_j}\,\bar z\,du .
$$
These two loads tend to zero in $X^*$ if the first assertion holds. Indeed the shell limit is $Z_O$, whose scattered part is even outgoing. Restriction and even extension of the hemisphere trace are continuous on the smooth converging traces there, including in the $H^{1/2}$ sphere norm. On the visible planar annulus the derivative converges to zero away from the outer rim by interior convergence. It stays uniformly bounded up to that rim because the **own** wall near this fixed circle is smooth and unchanged. Apply local boundary estimates there to (U1). Thus convergence holds in planar $L^2$ up to the rim. These facts apply on every subsequence by the same limit argument. The additional loads avoid the cutoff of (M1). The difference with the mixed total satisfies the same homogeneous positive chamber and the same graph conditions, so (M2) gives
$$
                   \|u^A_j-U_{f_j}\|_{H^1(D^-)}\longrightarrow0 .
$$
The even outgoing continuation of the negative mixed scattered field from its hemisphere then has limit $F_O$ in FF4 by the bounded exterior sphere map. This proves the third assertion. In fact by the homogeneous estimates yielding (M3), the difference of the two aperture derivatives tends to zero in $m$ as well.

Conversely assume the third assertion. By (M3) take a weakly convergent subsequence of $h_j$ in $L^{3/2}(I)$ with limit $h_*$. Then
$$
          W_{h_j}\longrightarrow W_{h_*}
                      \quad\text{strongly in }H^1
          \quad\text{on bounded truncations of }G_K .
$$
Indeed the trace to $L^3(I)$ on the fixed truncation is compact by the local trace bound through $H^{1/2}$, so weak convergence of the densities gives norm convergence of the loads on energy tests. Use the bounded outgoing inverse. The limit equals $Z_O$ on $E$ by the third assertion and Rellich.

To build an approximate field in the actual own exterior of $A_j$, keep $U_{f_j}$ on $Q_{+,j}$, keep $Z_O$ on $E$, and use on the fixed negative room
$$
              W_{h_*}+\zeta(W_{h_j}-W_{h_*})
$$
with a fixed smooth cutoff $\zeta$ one near $\bar I$ and zero near $\bar\Sigma$. At the disk the two halves agree with the genuine mixed total, including derivatives. Across $\Sigma$ the common continuation by $W_{h_*}$ glues to $Z_O$. All required own-wall values vanish, because both $K$ fields vanish on the buried negative graph and the remaining walls have their actual Dirichlet traces. This gives a locally finite-energy field with the correct incident and outgoing parts. The only residual in the own fluid is the Laplacian commutator with $\zeta$ applied to the difference in the negative room, a fixed-support $L^2$ volume load tending to zero. No chamber was interchanged at the varying positive wall. By the uniform own inverse for these loads the actual $U_{A_j}$ has the same exterior limit on this subsequence. This proves the second assertion by subselection.

In particular if $D$ lies outside the prior compact image of $\mathcal H$ in §3, no positive graph in this fixed housing can even approach equal far fields or zero real projection on the prescribed visible disk. The quantities in the last line of (M7) involve only the fixed $K$, the true positive response and the true envelope. No member of a general varying family is asserted to have a smooth limit. In particular an infimum zero over varying closures is still insufficient for a single exact counterexample.

## 5. All matching envelopes fit in one housing fixed by the inner geometry

We now allow the entire exposed part and the height of the positive graph to vary, keeping only the annular $K$, its two rims and aperture fixed. Still assume the graph decomposition. Every **exact** match satisfies
$$
                   \bar O\subset\bar B_{R_*}                          \tag{M8}
$$
with one finite $R_*$ depending only on that fixed inner geometry and incidence. In particular there was no need for an assumed common bound on the outer radius to start this exclusion.

Take two fixed radii $R_1<R_2<R$ outside the housing of $K,\bar I$ in §1. On this full shell $W_{h_f}$ is the even continuation of the mixed solution and has uniformly bounded $H^1$ norm by (M2). For $s=W_{h_f}-p$ take a fixed radial cutoff $\chi_2$ zero inside $R_1$ and one outside $R_2$. The outgoing field $\chi_2 s$ has source
$$
               \sigma=-2\nabla\chi_2\cdot\nabla s-(\Delta\chi_2)s
$$
for $-\Delta-1$, supported on the shell. Its $L^1$ norm is bounded by some fixed $C_*$ by Cauchy–Schwarz, the derivatives of $\chi_2$ and the shell bound. Hence
$$
             |s(X)|\le \frac{C_*}{4\pi (|X|-R_2)}
                    \qquad(|X|>R_2).
$$
The unit plane modulus therefore rules out any total zero beyond $R_*=R_2+C_*/(4\pi)$. At a match the exposed sheets of $O$ are zeros of $W_{h_f}$ by (M5). The outer rim is already inside $R_1$. This proves (M8) by boundedness of each envelope. The same construction bounds the norms of every fixed angular derivative of $F_O$ there, by the Fourier transform of the compact load. For an unrelated illumination this last zero-free step requires a lower bound on its modulus competing with the radiative remainder.

## 6. A quantitative gap above the fixed buried wall

Write the candidate material as $f(u)<x<g_{\rm top}(u)$, with $g_{\rm top}>|f|$ as in the graph constructions. On **every** fixed compact planar $P\Subset\{a<r<b\}$ there are $C,\theta>0$ independent of the exposed sheets and positive closure such that all exact matches satisfy
$$
 \left|\left\{u\in P:\ g_{\rm top}(u)+f(u)<\epsilon\right\}\right|
                        \le C\epsilon^\theta\qquad(0<\epsilon<1).
                                                                    \tag{M9}
$$
In particular the integral of the inverse gap to any positive power smaller than $\theta$ is uniformly bounded on $P$. This prevents two whole sheets from being brought arbitrarily close above a positive-area part of that annulus. No derivative of the moving sheet enters (M9).

Here are details of the compactness argument. By (M3) the full family of actual mixed aperture responses is weakly relatively compact in $L^{3/2}(I)$. As in §4 the resulting fields $W_{h_f}$ are precompact in local $H^1$ up to $K$ on the fixed exterior. Every limit has the actual plane plus an outgoing wave and is nonzero. On compact patches of $\partial K$ away from either rim the convergence after extraction is smooth up to the wall, by the homogeneous Dirichlet condition and fixed smooth boundary estimates. Every nonzero limit has finite boundary order at each such point, by the reflection and frequency proof of rim-moments.md §5 applied to a nonzero real quadrature. The pressure
$$
                   q_f(u)=\partial_x W_{h_f}(f(u),u)
$$
therefore has a nonflat jet at every point, also for every limit field. Indeed the graph value is zero, $\partial_x$ is transverse, and flatness of this derivative on the graph at one point kills all derivatives of the field at that point by the elliptic equation.

Thus on the compact family of these pressures times $P$ there is a finite product cover in which a fixed planar directional derivative of some order $j\ge0$ of a fixed real projection has modulus bounded below by a positive constant. To obtain a pure direction from a nonzero differential of order $j$, use the associated homogeneous polynomial. Each spatial patch may be taken to be a small disk inside the open annulus. In an order $j\ge1$ patch the sublevel set $|q_f|<\eta$ has planar measure at most $C_j\eta^{1/j}$. Indeed on each parallel line in the chosen direction, a sublevel set of length $l>0$ supplies $j+1$ points with spacings at least $c_j l$, by removing intervals successively. The divided difference of the real projection at them has modulus at most $C_j\eta/l^j$ and at least the derivative lower bound divided by $j!$. Integrate in the other coordinate. An order-zero patch has no sufficiently small sublevels. The finite cover gives a common positive exponent.

On $P$ the exposed sheet $x=-g_{\rm top}(u)$ and buried sheet $x=f(u)$ both have zero value at a match. For small gap $\delta=g_{\rm top}+f>0$ use Taylor's formula from the fixed graph into its fluid along that vertical segment. The uniform second derivative bound on a fixed one-sided collar gives $|q_f(u)|\le C\delta$. The sublevel estimate proves (M9). This proof has used compactness of genuine mixed fields at the fixed **negative** sheet, not compactness of the unknown material walls.

One also has a uniform bound on the area of the exposed zero sheets on every fixed compact region away from $\bar I$ and the outer rim, allowing approach to the smooth portions of $K$. Indeed on the compact family of fields times the compact region in the closed exterior, use interior analyticity or the same boundary finite-order argument. In each member of a finite product cover, for three linearly independent directions the same-order directional derivatives of suitable real projections are bounded away from zero. At a boundary chart take the directions transverse to the wall, possible by the polynomial argument, and shrink charts so every line in each of those directions has a connected fluid interval in the chart. For example use a ball inside a graph chart for all these directions. Each such line intersects the common zero set at most the order of the derivative by Rolle's theorem. The projection area formula bounds the integral of the absolute normal component in each direction over any smooth exposed piece, counting all intersections on the line. The sum of the three absolute normal components has a positive lower bound on the unit sphere. This proves the area claim by summation. Neither this bound nor (M9) asserts any uniform estimate all the way to the aperture or the outer edge.
