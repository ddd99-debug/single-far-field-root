# A window in terms of aperture area, and both mirror parity ranks

HM author theorem for the actual chamber in throat-sign.md and gate-spectrum.md. The squared radius proxy is the **area of the open transmitting part** $I$, even for an aperture that is very thin compared with its enclosing ball. The comparison uses the Neumann condition of the visible exterior plane exactly once in a mixed-domain radial mean. A second step gives the two-dimensional conclusion of gate-spectrum.md also in each parity of the whole hidden fluid, with the same little-oh scale there.

## 1. Setup and claims

Use the mirror geometry with $k=1$, tangent unit plane, $C=H\cap\{x>0\}$, $M$ denoting reflection, and
$$
             H=C\cup I\cup M C,\qquad
             \mathcal D=D_-\cup I\cup C,\qquad
             D_-=G_A\cap\{x<0\}.
$$
Use the true mixed domain and regularity in throat.md §1. In particular the true field on $\mathcal D$ has zero Dirichlet values on the real walls, the Neumann condition on the exposed exterior plane at a match, and actual transmission on the aperture $I$. We use the piecewise smooth Lipschitz chambers with open planar aperture and the zero extensions in that setup. In the second result use also $MC\subset D_-$. For that result it is enough that the displayed $H$ is the union of the relevant whole hidden components. Any other hidden components give a direct summand and the conclusions on the displayed $H$ extend by zero to the whole hidden fluid. Indeed the positive and negative outer faces of the displayed region lie on true walls, and we require the aperture rims to be on the walls as in the chamber geometry. Write
$$
                  A_I=|I|,\qquad s=\sqrt{A_I}.
$$
Assume a match of distinct bodies. All estimates for $s$ are for $s$ sufficiently small.

1. If the distributed parameter $\alpha(K\cup\bar I)$ of separator.md is sufficiently small, the physical complex total restricted to $C$, normalized in $L^2(C)$, has at least half of its squared mass in the Dirichlet energy interval $[1-C_0 s^3,1+C_0 s^3]$. This holds too on every open $C\subseteq O\subseteq H$ for the **same restriction extended by zero**. Both mirror parities on $H$ have such a window. The proof needs no small total capacity of the aperture. It needs no finite covering by small balls beyond the conditions imposed on the mixed geometry itself.
2. Under the shrinking tangent-housing assumptions of gate-spectrum.md §1 at scale $\epsilon$, the two real physical restrictions have rank two after projection to the interval
$$
            [1-C_0 s^3,\,1+C_0 s^3]
                 \ \cap\
            [1-\eta_\epsilon\epsilon^3,\,1+\eta_\epsilon\epsilon^3],
               \qquad \eta_\epsilon\longrightarrow0 .         \tag{AW1}
$$
This holds on $C$ and in **each mirror parity of $H$**, yielding at least four spectral dimensions on $H$. There is also rank two on any intermediate $O$ in the preceding sense. The relative error of projection onto just the little-oh interval tends to zero in operator norm on each indicated two-dimensional space. The assertion about the $C_0 s^3$ interval is injection with a bounded error strictly below one. No comparison between $s$ and $\epsilon$ from below is assumed.
3. If the original $J$ symmetry is present, the conclusions can be taken in the $J$-even space on invariant regions. All combinations below come from the original column at the fixed unit incidence.

We do not replace one hidden physical field by the other. The zero extensions and parity combinations are vectors for spectral tests. They are not asserted to solve the physical equation across the opening.

## 2. A Poisson estimate and the radial average

For nonnegative planar trace $h\in H^{1/2}(\Pi)$ supported a.e. on $I$, with $\Pi=\{x=0\}$, write $\mathcal P h$ for the decaying Yukawa extension into $x>0$ solving $(-\Delta+1)\mathcal P h=0$. Its tangential Fourier multiplier is $e^{-x\sqrt{1+|\xi|^2}}$, and it belongs to $H^1$ in the half-space by integration of this formula. The kernel is nonnegative. For example, it is
$$
          \frac{x e^{-R}(1+R)}{2\pi R^3},\qquad
                   R=\sqrt{x^2+|u|^2}
$$
in tangential difference coordinates $u$, by the negative doubled $x$ derivative of the full-space kernel. Its integral in $u$ equals $e^{-x}$. Thus if $0\le h\le T\mathbf1_I$,
$$
    \|\mathcal P h\|_\infty\le T,\qquad
    \int_{\{0<x<R\}}\mathcal P h\le \min(1,R)T A_I .           \tag{AW2}
$$
The comparisons below use the true $H^{1/2}$ traces. The characteristic function in the bound need not belong to that space.

Let $w$ be a real projection of the physical field on $\mathcal D$, or use the complex physical field itself. Set
$$
      T=\sup_I |w|,\qquad N=\|w\|_{L^2(C)} .
$$
We first work under the auxiliary **local** condition
$$
  |w|\le \tfrac54 T
     \quad\text{in }D_-\cap \bigcup_{Y\in I} B_{R_0}(Y),       \tag{AW3}
$$
where $R_0>0$ is an absolute small number. This will be deduced separately in both applications.

On $C$ extend the positive part $q$ of any unit real projection by zero into the remainder of $x>0$. It has plane trace $h$ bounded by $T\mathbf1_I$. It satisfies
$$
                 (-\Delta+1)q\le 2q \quad (x>0)
$$
by convex truncation through the true zero wall. The full-space Yukawa convolution of $2q$ extended by zero is nonnegative and bounded by $C N$ by the $L^2$ kernel estimate. Comparing with this convolution plus $\mathcal P h$ gives $\|w\|_{L^\infty(C)}\le C N+T$. All these comparisons are justified by testing the positive part of the difference, which has zero plane trace. Comparing again with $2(CN+T)(1-e^{-x})+\mathcal P h$ gives
$$
                 q(X)\le C (N+T)x+\mathcal P h(X).             \tag{AW4}
$$
For the latter comparison the test is supported in the bounded chamber since the supersolution is nonnegative.

At each $Y\in I$, take the projection attaining $|w(Y)|$. Its positive part $q$ on all of $\mathcal D$ satisfies
$$
    |w(Y)|\le\frac{1}{|B_R^4|}\int_{B_R^4(Y,0)\cap(\mathcal D\times\mathbb R)}
                                      e^t q(X)\,dX\,dt .        \tag{AW5}
$$
To verify this, the lift $e^t q$ satisfies the subsolution inequality against bounded nonnegative compact tests up to the mixed faces. Indeed use a smooth convex approximation of the positive part of the harmonic lift, with derivative vanishing at and below zero. Multiplying by this derivative gives an admissible test vanishing on the true Dirichlet walls, and the Neumann condition is the actual one on the other faces. Pass to the limit. For radial nonnegative smooth tests about $(Y,0)$, integrate the gradient of the test by parts once more. On Dirichlet faces the lifted value vanishes. On the planar Neumann faces the test has zero normal derivative because its center lies in the plane. Interior aperture terms cancel by transmission. Hence the zero extension of the lift has nonnegative distributional Laplacian **against radial nonnegative tests about this center**. Its spherical rotational average about the center is therefore subharmonic in the full four-dimensional ball. Apply the ball mean inequality at its center, where the lift is continuous since $Y$ is an interior point of $\mathcal D$. This proves (AW5) with the full ball denominator. No general subharmonicity of a zero extension through a Neumann face is asserted.

For $R<R_0$ the negative side contributes at most $(5/8)e^R T$ to (AW5), since it occupies at most half the ball. On the positive side use (AW4),(AW2) and the thickness $2R$ of the $t$ integration. Consequently
$$
            T\le(5/8)e^R T+C(N+T)R + C T A_I/R^2 .
$$
Choose $R=L s$ with sufficiently large absolute $L$, then $s$ small. We obtain
$$
              T\le C s N,\qquad
                   \|w\|_{L^\infty(C)}\le C N .                \tag{AW6}
$$
There is no estimate of a normal derivative by the width of a physical wall in this step.

## 3. Why the local condition holds

For the first claim use the complex physical field. The mirror selection of separator.md agrees with $U_A$ on $D_-$, since the omitted part for $A$ is in $x>0$. At $I$ the mirror relates the two values exactly, and the edge values follow by the true zero traces or continuity. Thus the physical $T$ of §2 is the maximum of the two traces on $\bar I$. In the notation of (DW5) of separator-distributed.md, restoring the true amplitude, we obtain
$$
             |W|\le C\alpha M_s+(1+C\alpha)T,
               \qquad M_s=\sup_{\mathbb R^3\setminus S}|W|.
$$
Here the coefficient one uses $0\le v_i\le1$ in that comparison. It follows that $M_s\le(1+C'\alpha)T$. This proves (AW3) at small $\alpha$. The calculation through (DW5) uses only the local capacity and the selected-field bound (CW3).

For the second claim let $w=\Re(\eta U_A)$ for an arbitrary unit phase, even varying with the sequence. Use the first assertion and the relative estimate in gate-spectrum.md §2. Namely at $2\epsilon$ the absolute spherical integral $L_\epsilon$ of the projected even continuation dominates $M_w$ by every inverse power of $\epsilon$, where $M_w=1+\sup_{|X|=1/2}|\Re(\eta\mathcal U)|$. On $D_-\cap B_{1/2}$ compare **both signs** of the actual projection with
$$
       \max\!\left\{\frac{T}{j_0(\epsilon)},
                        \frac{M_w}{j_0(1/2)}\right\}j_0(|X|),
                    \qquad j_0(r)=\sin r/r .
$$
On $I$ this dominates since $I\subset B_\epsilon$. On real walls the value is zero, and on the exposed plane the radial test satisfies the correct Neumann equation. The comparison follows by the positive-part test after division by $j_0$. It bounds $L_\epsilon\le C(T+M_w)$ by even extension from the negative hemisphere. Thus $M_w=o(T)$ uniformly for all phases in the sequential sense. We get (AW3) on the required neighborhood, with any sufficiently small fixed $R_0$, since $j_0(\epsilon)\to1$.

## 4. Transfer to all intermediate domains without a normal trace estimate

Write $V=w\mathbf1_C$ on any $C\subseteq O\subseteq H$ open, and set
$$
              Z_O=2(L_O+1)^{-1}V,\qquad G_O=V-Z_O .
$$
By (AW6), $\|V\|_\infty\le C N$ and $\|V\|_2=N$. We claim
$$
     \|G_O\|_1\le C s^3 N,\quad \|G_O\|_2\le C s^2 N,\quad
     \|\mathbf1_{[0,2]}(L_O)(L_O-1)V\|_2\le C s^3 N.            \tag{AW7}
$$
In the last expression the operator is the bounded spectral multiplier restricted to the stated interval, so no global Dirichlet trace of $V$ is required.

First $Z_O$ has Dirichlet zero extension in $H^1(\mathbb R^3)$ and $\|Z_O\|_\infty\le C N$ by the full-space Yukawa comparison. In fact
$$
                         \sup_{O\cap\Pi}|Z_O|\le C s N .       \tag{AW8}
$$
Use the positive part $q_0$ of a real projection of the extension. Then $(-\Delta+1)q_0\le 2\|V\|_\infty$ by the zero-trace convex approximation. Its plane trace is zero almost everywhere off $O\cap\Pi$, by approximation from compact supports in $O$. If $T_0=\sup_{O\cap\Pi}|Z_O|$, the positive trace $h_0$ is bounded by $T_0\mathbf1_I$ because $O\cap\Pi\subset I$. On both half-spaces compare with $2\|V\|_\infty(1-e^{-|x|})+\mathcal P h_0(|x|,u)$. At any $Y\in O\cap\Pi$ take the ordinary three-dimensional mean for the projected solution with source bounded by $C N$, using $\Delta q_0\ge-CN$. This is legitimate by interior continuity from elliptic regularity with bounded load. Using the two comparisons and (AW2) under the mean gives
$$
                    T_0\le C N(R+R^2)+C T_0 A_I/R^2.
$$
Taking $R=L s$ proves (AW8). If $O\cap\Pi$ is empty its trace is zero and no mean is needed.

The function $G_O$ extended by zero off $O$ belongs to $H^1$ on each **separate open half-space** and solves the homogeneous Yukawa equation on its fluid parts there. Indeed on $x>0$ the entire chamber $C$ lies in $O$, $( -\Delta+1)V=2V$ there, and on $x<0$ both $V$ and the load vanish. Its two plane traces, which need not agree, are supported on $I$ and bounded by $C s N$ by (AW6),(AW8). For each half take the modulus of its trace, denoted $h_\pm$. We have
$$
                   |G_O|\le\mathcal P h_\pm(|x|,u).           \tag{AW9}
$$
For clarity, compare each projection with the nonnegative extension. The positive difference has zero plane trace, and is an admissible zero-boundary test on the fluid in that half. To see this first cut off in $|x|\le t$ and pass $t\downarrow0$ in $H^1$ by the one-dimensional zero-trace Hardy inequality, or its direct line-integral version on a strip. Away from the plane the extension of $Z_O$ has the $H^1_0(O)$ approximation property. On the positive side the analogous property holds for $V$ away from the plane by the true zero walls of $C$. Taking positive parts against a nonnegative function preserves this approximation property by first approximating the Dirichlet function with compact supports. This proves (AW9) on arbitrary intermediate $O$.

From (AW2),(AW9) we get $\|G_O\|_1\le C s^3 N$ and $\|G_O\|_\infty\le C s N$, proving the $L^2$ bound of (AW7). Every unit vector $\phi$ of the low spectral subspace has $\|(L_O+1)\phi\|_\infty\le C$ by the $L^2$ Yukawa kernel bound applied to $(L_O+1)^2\phi$. Test against these functions:
$$
                (V,(L_O-1)\phi)=(G_O,(L_O+1)\phi).
$$
This proves the low estimate in (AW7). Also the multiplier $G_O=(L_O-1)(L_O+1)^{-1}V$ has magnitude at least $1/3$ on $\lambda>2$. Thus the high mass norm is at most $C s^2 N$. These inequalities prove the fixed $C_0 s^3$ window for a sufficiently large absolute $C_0$. The error bounds hold for every phase to which §3 applies.

On $H$, the two copies $V$ and $V\circ M$ have disjoint nonzero sets. Their sums and differences divided by $\sqrt2$ have the same norm as $V$ and the estimates with at most an extra $\sqrt2$ in the constants. The spectral projections commute with both required isometries. This proves the first claim and the area part of the second claim. We now show the stronger little-oh assertion in the second case.

## 5. Two dimensions in each mirror parity at little-oh cubic scale

From now on use the hypotheses of gate-spectrum.md and the arbitrary real projection of §3. Divide it by its chamber norm, so $\|w\|_{L^2(C)}=1$. Write $w_-$ here for the **signed restriction** to $D_-$, not the negative part. Gate-spectrum.md §3 proves
$$
 \|w\|_{L^2(I)}=o(\epsilon^2),\quad
 \|w_-\|_{L^2(B_3^\epsilon\cap D_-)}=o(\epsilon^{5/2}),\quad
 \|\nabla w_-\|_{L^2(B_3^\epsilon\cap D_-)}
                                      =o(\epsilon^{3/2}),       \tag{AW10}
$$
where $B_3^\epsilon=B_{3\epsilon}(0)$. Indeed the last two follow by undoing the rescaling $w_-(\epsilon X)/\epsilon$ in its negative-side energy proof, including the annulus of smooth decay. All are sequential statements uniform in the real phase. No regularity of any limiting positive chamber is assumed. Also $\|w\|_{L^\infty(C)}\le C$ by (AW6) and $s\le\sqrt\pi\epsilon$.

Put $g=w|_C-2(L_C+1)^{-1}w|_C$, the Yukawa extension of the true aperture trace into $C$ with zero wall values. By (AW2),(AW9) on $O=C$,
$$
             \|g\|_{L^1(C)}\le\|w\|_{L^1(I)}=o(\epsilon^3).
$$
Use the positive-energy and Helmholtz forms
$$
 B_D(f,h)=\int_D(\nabla f\cdot\nabla h+fh),\qquad
 E_D(f,h)=\int_D(\nabla f\cdot\nabla h-fh)
$$
on real functions. Test the genuine mixed equation by $g$ on $C$ and $\chi w_-$ on $D_-$, with $\chi$ smooth radial equal to one up to $2\epsilon$, zero from $3\epsilon$ onward, $|\nabla\chi|\le C/\epsilon$. The traces agree on $I$. By (AW10),
$$
                 E_C(w,g)=-E_{D_-}(w_-,\chi w_-)
                                       =o(\epsilon^3).
$$
Since $w-g\in H^1_0(C)$ and $g$ is homogeneous for the Yukawa operator, we obtain
$$
             B_C(g,g)=B_C(w,g)
                      =E_C(w,g)+2\int_C w g=o(\epsilon^3).       \tag{AW11}
$$
The use of the actual mixed equation here controls the energy of the lifting even if the aperture edge degenerates.

Let $\phi$ be **any** normalized real vector of the $[0,2]$ spectral subspace on $O$, $C\subseteq O\subseteq H$. The following bounds use only the full Dirichlet condition of that operator:
$$
 \|(L_O+1)\phi\|_\infty\le C,\qquad
 \sup_{O\cap B_{4\epsilon}}|\phi|\le C\epsilon,\qquad
             \|\chi\phi\|_{H^1(O)}\le C\epsilon^{3/2}.          \tag{AW12}
$$
For the second, repeat (AW8) for the bounded load $(L_O+1)\phi$, then the comparison in the two halves gives $|\phi|\le C(|x|+s)$. For the third use the energy estimate with $\chi^2\phi$ on $O$. The derivative term is controlled by $C\epsilon^{-2}\int_{B_{3\epsilon}}|\phi|^2\le C\epsilon^3$ and the volume load term by $C\epsilon^4$.

The first use of $\phi$ in the actual equation is by its restriction to $C$, paired with the reflection of $\chi\phi|_C$ on $MC\subset D_-$ and zero elsewhere on $D_-$. This is an admissible mixed test. Indeed inside the open half-space the extension by zero is in $H^1$ by $H^1_0(O)$ approximation, as $O\cap\{x>0\}=C$. Its reflected support is in the true negative fluid up to boundary, it vanishes on the real Dirichlet faces there, and the two plane traces agree on $I$. Equivalently first use compactly supported smooth approximants on $O$, reflecting their positive parts of the domain with the cutoff, then pass to the limit. From (AW10),(AW12),
$$
                           E_C(w,\phi)=o(\epsilon^3).           \tag{AW13}
$$
Also $(1-\chi)\phi|_C\in H^1_0(C)$ since the aperture is inside $B_\epsilon$. Thus
$$
   B_C(g,\phi)=B_C(g,\chi\phi)=o(\epsilon^3)
$$
by (AW11),(AW12). Finally use $w-g\in H^1_0(C)$ extended by zero to $O$ to obtain the identity
$$
 \int_C w (L_O-1)\phi
       = E_C(w,\phi)-B_C(g,\phi)+\int_C g(L_O+1)\phi
       =o(\epsilon^3).                                        \tag{AW14}
$$
The last integral uses the $L^1$ bound on $g$. No matching of the two physical hidden branches or differentiation of an unknown edge is used. This proves the uniform little-oh low spectral estimate on every $O$, including $H$.

The high spectral error tends to zero by (AW7). For the mirror parity vectors, (AW14) holds with at most a fixed constant by covariance. Choose a common positive $\eta_\epsilon\to0$ sufficiently slowly that the norm in (AW14), divided by $\eta_\epsilon\epsilon^3$, tends to zero uniformly for the unit chamber projections. Thus the spectral projection onto the little-oh interval has relative error $o(1)$. The area interval has relative error at most $1/3$ after taking the absolute constant large. Spectral projections commute, so their intersection has relative error strictly below one eventually. The two real quadratures are independent on $C$ by continuation in the true connected own fluid and the nondecaying real projection of the prescribed plane. Their normalized linear combinations are precisely the phases just tested. Restriction followed by either parity extension is isometric with the stated normalization. The intersected projection is therefore injective on each two-dimensional space, proving (AW1).

The argument gives no contradiction for a chamber with the required two-dimensional cluster on $C$ and four-dimensional cluster on $H$. It does not supply such a physical chamber or measure the spectral gap from below.
