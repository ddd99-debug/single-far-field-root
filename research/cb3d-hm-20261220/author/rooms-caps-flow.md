# Two real return pressures, but only one mode extends even locally through the whole exposed rim

HM author proof. The conclusion here is independent of the spectral simplicity construction in [rooms-caps-simple.md](rooms-caps-simple.md). Here the **full chamber really is resonant in at least two independent $J$-even directions**, and the construction needs no simplicity or genericity of its eigenvalues. The second direction fails a local physical continuation constraint despite formal compatibility of the wall pair to every order.

## 1. Statement

Use $k=1$, $e=e_z$, $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$. Fix the translated housing as described below. For every $0<\eta<1$ and integer $L\ge1$ there are legal smooth bodies $B=MA$, $JA=A$ in this housing, with the following simultaneous properties.

* There is one bounded common fluid $H$, one aperture disk $I$, a connected room $Q=O\cap G_A$ for $O=\mathbb R^3\setminus\bar E$, and two right-angle crossing circles $C_i,C_o$ in the mirror, the outer one exposed to the unbounded common fluid $E$. The walls are connected smooth embedded spheres and have no open rotational patches. At **both** circles, to every order, the wall germs agree formally with the paraboloids
\[
             x=\pm\frac{r^2-R^2}{2R}                              \tag{F1}
\]
in coordinates centered at the fixed translation. The relative radius is $r=\sqrt{y^2+z^2}$. The two radii $R_i,R_o$ may vary in a fixed compact range. The volumes $|A\triangle B|,|H|$ and the aperture area have fixed positive lower bounds.
* At either circle two independent real analytic $M,J$-even Helmholtz germs vanish on both formal wall jets through **every** order. For each finite order there are even two such independent smooth-density Herglotz waves serving both circles simultaneously to that order.
* Let $\mathcal E$ be the **real** eigenspace of $-\Delta^D_Q$ at one. Its $J$-even part $\mathcal E^+$ has dimension at least two. The true pressures of these modes on the exposed negative face $\Sigma$ are independent for independent modes. Thus the real space of pressures on the full chamber return has rank at least two even in this parity. The zero-aperture-derivative subspace has exactly one real direction.
* Exactly **one** real direction in $\mathcal E$, without parity restriction, extends locally through the whole exposed edge in the sense below. This direction is the one with $\partial_x w|_I=0$. It is realized by the physical total of a genuine mixed incidence
\[
        \alpha=\delta_e+\delta_{-e}+h\,d\omega,\qquad
        h\in C^\infty(S^2;\mathbb C),\qquad
        \alpha|_{\{\omega_z>\eta\}}=\delta_e,\quad
        \Pi_L\alpha=\Pi_L\delta_e .                               \tag{F2}
\]
The complete complex scattered patterns agree and are nonzero. This gives both the actual exposed pressure and the complete aperture equations for $\alpha$. All matching finite complex angular measures on these bodies form precisely $\mathbb C\alpha$. In particular fixing the forward unit atom forces the reverse unit atom and the entire nonzero smooth correction.
* For the **original** pure plane the full pressure gap (C6) of [rooms-caps.md](rooms-caps.md) and a positive physical far-field discrepancy hold uniformly. The factorial cost lower bound (P3) of [rooms-caps-mask.md](rooms-caps-mask.md) holds with fixed constants. These are mixed countertests, with no removal of the extra illumination.
* More strongly, even **without imposing either return or symmetry** on the input $a\in L^2(I)$, equality of $Ta$ to the envelope pressure $\beta[\mu]$ of a finite incident measure on any positive-area part of $\Sigma$ forces $(\mu,a)$ to be a complex multiple of the constructed pair $(\alpha,a_0)$, with $a_0=-iU_0|_I$ for the unscaled physical total $U_0$. In particular the unrestricted transfer pressure range is dense but does not contain the prescribed pure pressure, even on arbitrarily small open patches. Its exact inverse cost is infinite there.

Here is the local condition. For $d>0$ small put
\[
   \mathcal T_d=\{x^2+(r-R_o)^2<d^2\},\qquad
                        D_d=G_A\cap\mathcal T_d.
\]
Let $\mathscr L_d$ be the real $H^1$ Helmholtz solutions in $D_d$ vanishing on $\partial A\cap\mathcal T_d$ and on the interior sheet $\Sigma\cap\mathcal T_d$. No incident field, parity, norm bound or condition at the artificial tube boundary is required. On the constructed bodies this space has exactly one real direction for every sufficiently small $d$. A mode of $Q$ extends if, for some such $d$, it agrees on $Q\cap\mathcal T_d$ with an element of $\mathscr L_d$. This is necessary for an actual restriction of an own-exterior solution. The local space requires the whole circular collar. The pressure result on smaller patches will additionally use analytic propagation along the open exposed face.

The proof uses the scalar geometry and calibration of [rooms-caps-mask.md](rooms-caps-mask.md), its radial interpolation upgrade [rooms-caps-jets.md](rooms-caps-jets.md), and the convergent increments of [rooms-caps-allorders.md](rooms-caps-allorders.md). We specify the changes and uniform choices in §§4–7. A new finite-order obstruction can be placed at increasingly high orders. Each successive geometry erases the preceding formal obstruction but preserves its consequences for extensions with bounded local norms. A continuous change of scale then forces extra return modes on the final family.

## 2. A finite test which can be placed arbitrarily far out in the jets

At the exposed circle $R=R_o$ introduce
\[
  u=\sqrt{x^2+r^2}-x,\quad v=\sqrt{x^2+r^2}+x,\quad
  a=2(\sqrt u-\sqrt R),\quad b=2(\sqrt v-\sqrt R),\quad
  \lambda=2\sqrt R,\qquad (y,z)=r(\sin\phi,\cos\phi).
\]
The variables $a,b$ here are local coordinates only. The mirror $M$ interchanges them. For any smooth actual Helmholtz jet $U$, put $V=(uv)^{1/4}U$. Its angular mode of order $n$ obeys
\[
 (L_{n,a}+L_{n,b})V_n=0,\qquad
   L_{n,t}=\partial_t^2+T_n(t),\qquad
   T_n(t)=\frac{(\lambda+t)^2}{16}
                          +\frac{1/4-n^2}{(\lambda+t)^2}.         \tag{F3}
\]
Indeed multiplying the Helmholtz equation by $(u+v)/4$ gives a sum of the two terms $\partial_u(u\partial_u)+u/4+\partial_\phi^2/(4u)$ and the same in $v$. The square-root variables and gauge remove their first derivatives. In particular all radial weights are retained.

Let $p\ge6$, $p\equiv2\bmod4$. Suppose the two actual sheets have jets
\[
       a=F(b)+O(b^{p+4}),\qquad b=F(a)+O(a^{p+4}),\qquad
       F(t)=c t^p+d_1 t^{p+1}+e_1t^{p+2}+f_1t^{p+3},             \tag{F4}
\]
with coefficients constant in $\phi$. Use $c=1,\ d_1=2/\lambda$. Suppose a known local extendible mode has leading gauged term $A_0 ab$ with $A_0$ a nonzero constant. Then **$\dim_{\mathbb R}\mathscr L_d\le1$** whenever the tube is sufficiently small and $D_d$ is connected.

To prove this, take a nonzero member of $\mathscr L_d$. This local field is smooth up to the own wall locally by Dirichlet regularity, so its smooth jets satisfy the PDE and vanish on both formal sheets. The latter follows from the zero trace on $\Sigma$ on one side of the crossing, where the local field is smooth through the face itself. There is a finite least transverse degree $m$ with coefficient not identically zero along the circle. Otherwise the full jet at a wall point would vanish, contrary to boundary nonflatness and continuation. For nonflatness use the harmonic lift, odd normal reflection and frequency estimate in §2 of [rooms-caps-rank.md](rooms-caps-rank.md). Its hypotheses are local to one smooth Dirichlet wall. The local field cannot vanish on an open part of $D_d$ by connectedness.

The leading transverse term is harmonic and zero on both axes, so $m=2l$ is positive and even. Its swap parity is $\varepsilon=(-1)^{l+1}$, as seen on $\operatorname{Im}[(a+ib)^m]$. Project the full formal jet onto this swap parity and any real Fourier component of order $n$ with nonzero leading coefficient. This is a formal operation only. It is valid through the needed boundary orders since the two jets (F4) are exchanged and their displayed coefficients are constant. Denote this projected series by $V$ and write $L=L_n$ in this calculation. Put
\[
                 f(t)=V(0,t),\qquad g(t)=\partial_a V(0,t).
\]
We have $g(t)=A t^{m-1}+\cdots$ with $A\ne0$. The two sheet equations give
\[
             f(t)=-F(t)g(t)+O(t^{m+p+3}).                         \tag{F5}
\]
Indeed the omitted sheet errors multiply a derivative of order at least $m-1$ in $t$, and the quadratic correction costs order at least $2p+m-2\ge m+p+3$. This reasoning applies before projection too.

The separated operators commute. At zero, applying $L_b^j V=(-1)^j L_a^j V$ and the swap parity, also with one or both ordinary derivatives applied *after* this equality, gives
\[
 \begin{split}
       L^j f &=\varepsilon(-1)^j L^j f,\\
       L^j g &=\varepsilon(-1)^j \partial_t L^j f,\\
       \partial_t L^j g &=\varepsilon(-1)^j\partial_t L^j g .
 \end{split}                                                       \tag{F6}
\]
All three identities are evaluations at zero. In particular $L^l g,\ \partial_tL^l g,\ L^{l+1}g$ vanish there, since $f$ begins at order at least $m+p-1$. Using
\[
     L^j=\partial_t^{2j}+jT_n\partial_t^{2j-2}
              +j(j-1)T_n'\partial_t^{2j-3}
                    +\text{terms of derivative order at most }2j-4
\]
with nonexistent terms omitted, these equations give
\[
    g=A t^{m-1}
     \left(1-\frac{T_n(0)t^2}{2(m+1)}
             -\frac{T_n'(0)t^3}{4(m+1)}+O(t^4)\right).
\]
The operator formula follows by induction, using the two differentiations in the next factor $L$. For example the coefficient at degree $m+2$ of $g$ comes from $(l+1)l T_n'(0)(m-1)!A$ divided by $-(m+2)!$ after the coefficient at degree $m$ has vanished.

Now $j=(m+p+2)/2$ has the parity of $l$, so $L^j f(0)=0$. In this row the top derivative uses the coefficient at degree $m+p+2$ in (F5), the next uses $-d_1 A$ and the next $-c A$. Dividing by $-(m+p+2)! A$ gives
\[
  0=f_1-\frac{2d_1T_n(0)+cT_n'(0)}{4(m+1)}
               +\frac{2d_1T_n(0)+cT_n'(0)}{4(m+p+1)} .
\]
In particular
\[
                f_1=\frac{p\,[2d_1T_n(0)+cT_n'(0)]}
                               {4(m+1)(m+p+1)}.                  \tag{F7}
\]
The known solution fixes the same number by $(m,n)=(2,0)$. For the chosen $c,d_1$ the bracket is
\[
                     3\lambda/8+2(1/4-n^2)/\lambda^3 .
\]
Its initial value is positive and it decreases strictly with $n^2$. Since the denominator increases with $m$, equality forces $m=2,n=0$. This applies to every nonzero component at the leading degree. Thus any independent member would have a linear combination with the known one canceling the full leading coefficient, forcing a larger finite order. This is impossible by the same calculation. No high modes are discarded and no analytic continuation of formal series is used in this test.

## 3. Realizing the test by plane rows

The scalar preliminary field below is normalized to have leading ungauged plane coefficient $C_R(r-R)^2$, $C_R>0$ constant, at each circle. At the inner circle retain the target germ of the jets note
\[
                       U_{\rm mod}=C_R P_{0,R}(u)P_{0,R}(v),
\]
where $(\xi P')'+\xi P/4=0$, $P(R)=0,\ P'(R)=1$. At the outer circle use this as an initial germ too. It is symmetric in $a,b$ and its gauged version $V_{\rm mod}$ starts with $A_0ab$, $A_0=C_R R^{3/2}>0$. There is no cubic term since the two axes are exact zeros and no homogeneous harmonic cubic vanishes on both.

On the diagonal $a=b=t$ add to $V_{\rm mod}(t,t)$ two terms
\[
                       d_{p+1}t^{p+1}+d_{p+2}t^{p+2}
\]
and keep symmetry. These analytic Cauchy data determine a local symmetric analytic solution by (F3) at $n=0$, equivalently by the noncharacteristic plane $x=0$ with zero $x$ derivative. The difference begins with the two harmonic homogeneous polynomials $d_j H_j$ at these degrees. Indeed the potential is of order zero, and the symmetric Cauchy recurrence has no first derivatives. The harmonic polynomials normalized on the diagonal are
\[
       H_j(a,b)=2^{-j/2}\operatorname{Re}
                                \left[\big(e^{-i\pi/4}(a+i b)\big)^j\right] ,
               \qquad H_j(0,1)=2^{-j/2}\cos(j\pi/4).
\]
The two axis values for $j=p+1,p+2$ are nonzero. With
\[
          d_{p+1}=-A_0 c/H_{p+1}(0,1),\qquad
          d_{p+2}=-A_0 d_1/H_{p+2}(0,1)
\]
the resulting root near $a=0$ is $a=c b^p+d_1 b^{p+1}+O(b^{p+2})$. To see this divide the gauged field at $a=b\kappa$ by $b^2$ and use the nonzero derivative $A_0$ in $\kappa$ at the origin. Equivalently its first normal derivative on the axis is $A_0 b+O(b^3)$, giving the same first two root coefficients. By symmetry the other root is swapped. The next two coefficients $e_1,f_1$ are simply those of this exact local solution. No value of either is imposed independently.

Use the resulting **ungauged** trace on $x=0$ as the radial target at the outer circle for this stage. This means substituting $t=2(\sqrt r-\sqrt R)$ and dividing the indicated diagonal data by $\sqrt r$. It changes no row through order $p$ from the model. Prescribing through order $p+4$ on $x=0$ and keeping the even $x$ evolution suffices for the physical total to have both wall jets (F4). Indeed the full transverse jet through that degree follows by the PDE from the plane data, and passage to the signed simple crossing branches loses one order as in §2 of the jets note. More explicitly dividing by $b^2$ in $a=b\kappa$ makes the difference $O(b^{p+3})$ and the implicit root in $a$ therefore differs by $O(b^{p+4})$. The local choices depend smoothly on the scalar coefficients and radius at every fixed stage.

## 4. A compact family with a forced index change

Use the rotating scalar templates of §2 of the mask note with small $\delta>0$, $s=\delta r^2$, crossing radii $R_i=\sqrt{1/\delta}, R_o=\sqrt{2/\delta}$. Their pressure gap for $e^{iz}$ follows from the full angular and compactness proof (C6) in §6 of rooms-caps.md. In particular pure matching fails, and the far-field discrepancy and pressure separation persist on a sufficiently small $C^1$ paired neighborhood of each template. One may use the same fixed order above the maximal transverse radius over any fixed compact parameter interval, or use finitely many smooth exposed bands of that proof in a finite cover. Nothing here requires a uniform order as $\delta\to0$.

Choose $\delta_1>0$ sufficiently small. Let $M_1$ be the number of $J$-even Dirichlet eigenvalues of its room at most one, with multiplicities. Choose $0<\delta_0<\delta_1$ so small that the room at $\delta_0$ has at least $M_1+1$ such eigenvalues strictly below one. This is possible directly from the fibers of §5 of rooms-caps.md. On $s\le1/2$ one has the whole interval $-g<x<f$ in $Q$, and $g\to3\pi/2,\ f\to\pi/2$ uniformly there. Thus $(-4,1)$ times a centered transverse square of side going to infinity lies in the room. On this box use the first $x$ Dirichlet mode, the first even mode in $y$ and the first $M_1+1$ modes in $z$. Their span, extended by zero, has Rayleigh quotients bounded above by $\pi^2/25+o(1)<1$. This proves the claim by the minimum principle.

Fix the compact interval $\mathcal J=[\delta_0,\delta_1]$. We use the $J$-equivariant topology of small simultaneous ambient $C^1$ identifications of the paired walls. These maps can be chosen equivariant under the reflections by the construction of §4 of the jets note or the equivariant deformation velocities of rooms-caps.md §6. The two strict inequalities on eigenvalue $M_1+1$ at the endpoints persist on sufficiently close paired families. Indeed the energy and mass coefficients under pullback vary continuously in uniform norm, and $J$ parity is preserved. The same argument gives continuity of each ordered eigenvalue for any continuous family in this topology.

Choose also the small cubic anisotropy of §2 of the jets note,
\[
                \epsilon(s-1)^3(s-2)^3\,\delta z^2 ,
\]
on the scalar plane data, evolved evenly in $x$, leaving the two positive constant $C_R$ unchanged. One fixed small nonzero $\epsilon$ suffices on $\mathcal J$ by compactness. Denote this preliminary field by $W_\delta$. The positivity on $H$, the two true circles and complete topology follow from the cited scalar proof. At each crossing the normalized cubic term has a nonconstant angular part, giving actual angular distinctions on each of the three sheet components cut by the circles as in the all-orders note §3. The distinguishing pairs of points can be chosen locally continuously in $\delta$ and with differences bounded away from zero in a finite cover. Keep the family and all later variations close enough to preserve these strict distinctions, the endpoint spectral inequalities and the pure pressure and far-field gaps. The positive volume and clearance bounds away from the crossings are uniform on the compact family. The true paired topologies are constant by the stated maps.

For a continuous final family this close with an exact nonzero $J$-even mode at one for every parameter, some interior member must have $\dim\mathcal E^+\ge2$. Otherwise the number below one is locally constant in the interior, since a simple persistent eigenvalue at one stays isolated from its two neighbors. But on interior points close to $\delta_0$ the count is at least $M_1+1$ and close to $\delta_1$ it is at most $M_1$. This proves the assertion without assuming transversality of individual eigenvalue branches.

## 5. Uniform radial correction on this interval

We give details on continuity in scale. They ensure that the later use of the index is for one continuous family of exact physical bodies. Use the operators $S,A,\mathcal H$ of (P5) of the mask note. Thus the standing rings have kernel $\cos|X-Y|/|X-Y|$ with normalized angular integration and $A\lambda$ is the plane transform of their source measure. Each list uses real $J$-even angular densities. All regular parts have $M,J$ symmetry and Hermitian real form as there. For each $\delta$ take a remote interval
\[
         K_\delta=[\theta_- R_i,\theta_+ R_i],\qquad
                         1<\theta_-<2^{1/4}<\theta_+<\sqrt2.
\]
All remote radii stay in the common material with fixed clearance. All near radii will be in the same inward cones of §2 of the all-orders note, with uniform sizes chosen by compactness. Use the same compact region of estimates $\mathcal D_{*,\delta}$ as there, removing the open cones and the remote tubular region from a large common closed ball $\overline B_D$. The elementary distance estimates hold with common constants. Labeled lists of moving circles may keep coincident carriers as different summands, with the sum of their $L^1$ norms as source norm.

### Remote solves

At each fixed required row order $k_*$, put $\mathcal R_*$ for the radial rows of orders zero through $k_*$ on both circles. The following choices in the earlier proof can all be made continuous in $\delta$ with uniform bounds at this order.

1. The inverse producing $D_0$ of the jets note uses $2(k_*+1)$ radii split at $\sqrt{R_iR_o}$. Choose such radii at any one parameter as in §3 there and vary them by keeping their ratios to $R_i$ fixed. The low angular determinants stay nonzero in a neighborhood. For high orders $n$ the scaled block Vandermonde limits in that proof are uniform on this compact scale range, since the ratios stay separated and the limiting determinants are nonzero. Thus the bound $C_{k_*}D_*^n$, for any fixed $D_*>2^{1/4}$, holds on a neighborhood, uniformly for every $n$. The same inverses apply to arbitrary prescribed Fourier row coefficients, with this cost for each mode. Take finitely many neighborhoods and combine the **outputs** on their labeled lists by a continuous partition of unity with supports in those neighborhoods. This still solves the same rows. In particular the resulting incident solve satisfies
\[
                         \mathcal R_*(\mathcal H\mu+S D_0\mu)=0 .
\]
The factorial incident estimates of the mask and jets notes give continuity in operator norm on finite angular measures into the list $L^1$ norm. Indeed each fixed Fourier matrix and incident row depends continuously in the uniform direction norm on the indicated support, and the tails are uniformly summable. All outputs there have the stated factorial angular bounds for bounded input measures. Entire directional growth has one exponent independent of $k_*$ and of the chosen finite smooth approximation norm, by the same calculation as §3 of the jets note with the radii bounded above and $D_*$ fixed. Polynomial factors at each fixed order change only the constants and can be absorbed by the same fixed extra exponential. Choose a common $T\in2\pi\mathbb N$ larger than twice this type and twice the regular output type on $\overline B_D$, as in (P7). Put $\mathcal M\mu=\Pi_L(e^{-iT\omega_z}\mu)$.

2. The finite moment inverse $B_0$ on the kernel of the rows can be made continuous too. At a fixed parameter take the finite preimages from the endpoint singularity proof of §3 of the jets note. Move their radii by fixed ratios and correct their now small row errors using step 1 on their finitely many angular modes. This changes the outgoing moment columns continuously and their determinant stays nonzero on a neighborhood. Invert it there and patch the exact inverses by a finite partition as above. The result uses finitely many angular orders and satisfies $\mathcal R_* S B_0=0,\ \mathcal M A B_0=1_{\rm mat}$. All maps from labeled lists to angular transforms, including any fixed number of angular derivatives on the sphere, are uniformly bounded and continuous by the kernel formula. Consequently
\[
                         D_1=D_0-B_0\mathcal M A D_0
\]
has the same row solve and zero outgoing moments, continuously.

3. The band correction (P8) for the output $(\mathcal H\mu|_{\overline B_D},D_0\mu)$ is continuous in this parametrized version. In fact obtain the finite-rank linear band correction first at a fixed parameter with half the desired tolerance. Its moment cancellation is independent of $\delta$. It keeps the output estimate on a neighborhood by operator-norm continuity and boundedness at that fixed choice. Patch finitely many of these input measures by a partition of unity, preserving the moments and the estimate. The resulting correction has image in a fixed finite span of smooth band densities. The same argument applies to the initial approximation of a continuously varying target $N W_\delta$ and its solved component $N D_1 W_\delta$ for fixed $N$. The latter component is continuous since $W_\delta$ has finite angular support and continuously varying rows. One retains the two unit atoms, prescribes the same global moment vector in the approximation, and patches the initial approximants with a smaller tolerance before patching. The directional-derivative targets used here are exactly those allowed in §5 of the mask note.

These facts give a continuous mask operator $K_1$ as in §6 of the mask note, on any list of the allowed radii. In particular $\mathcal M K_1=0$, $K_1\lambda=i A\lambda/(4\pi)$ on $\omega_z>\eta$, and $\|D_1K_1\|<1/2$ by choosing the tolerance sufficiently small. Its smooth angular density norms of any fixed order are controlled by the list norm with constants uniform on $\mathcal J$. The constants may depend on the stage, $L,\eta$. No joint bound in those quantities is used.

### Initial family

Start with $p=p_1=10$ and order $k_*=p+4$. Prescribe the targets of §3 at both circles. They agree through second order with $W_\delta$. The near-circle Vandermonde solves of §3 of the jets note use a common small length $h>0$. The angular orders of the initial corrections are only zero and two. The scaled matrices and their inverse bounds there are uniform and continuous on the compact interval for sufficiently small $h$, since the radii are bounded above and away from zero, the inward distances are fixed distinct multiples of $h$, and the limiting determinants are uniformly nonzero. The initial source norm is $O(h^3)$, also after the remote moment subtraction by $B_0$. The sector estimates of §4 there giving $C^1$ closeness of the corrected roots are uniform by the same compactness and positivity of $C_R$. In particular these close roots are obtained even though changes at high derivatives are prescribed.

With $h$ now fixed, use (U4) of §5 there with $W_\delta$ and this new initial source list of zero outgoing moments. In full, writing $\lambda^0$ for that list,
\[
 \begin{split}
   \lambda_*&=B_0(4\pi i\,\Pi_L P_A),\qquad P_A=(\delta_e-\delta_{-e})/2,\\
   \lambda&=N\lambda^0+\lambda_*+D_1 q_0-N D_1W_\delta+D_1K_1\lambda,
                             \qquad q=q_0+K_1\lambda .
 \end{split}                                                       \tag{F8}
\]
The initial $q_0$ of step 3 has the atoms, the smooth part supported in the band $|\omega_z|<\eta/2$, and $\mathcal M q_0=\Pi_L(\delta_e+\delta_{-e})/2$. As in (U4), first choose the tolerance in the mask sufficiently small and then one common $N>0$ large, approximating the regular target within a fixed bound for this $N$. Uniform contraction gives continuous solutions and the exact prescribed rows of the normalized total $(\mathcal H q+S\lambda)/N$. The proof of (U4) bounds the difference from $W_\delta+S\lambda^0$ on the fixed fluid collars by any desired tolerance after $h$ is fixed. The physical identification (P11) gives (F2), including nonzero radiation. The solved lists have uniform factorial angular bounds for this finite stage by step 1. All fields vary continuously on their collars in the indicated finite norms, by continuity of the lists and kernels. The surfaces and rooms consequently vary continuously in the paired topology. The known real normalized field is an extendible nonzero $J$-even mode and (F4) applies.

## 6. Preserving a local exclusion when the diagnostic jets are erased

Use the same normalized distinguished field $w=(\mathcal H q+S\lambda)/N$ on the local own exterior. Take tube radii $d_i=d_*/i$ with $d_*>0$ small enough to see only the two local sheets throughout the family. The $D_d$ for $d\le d_*$ are connected. Indeed in each transverse disk the one own graph $x=f(r,\phi)$ has $f(R_o,\phi)=0$ and $1/2<\partial_r f<2$ after the choices on the compact family. It is a simple arc between two boundary points, by strict radial growth of $x^2+(r-R_o)^2$ on either half of the graph away from its zero. The local own exterior takes the side $x<f$, connected and communicating in angle through the region $x=0,\ r>R_o$. A small ball $K_i$ centered at $(0,0,R_o+d_i/2)$ of radius $d_i/16$, in relative coordinates, lies compactly in $E\cap\mathcal T_{d_i}$ by the same estimates. Both tube and ball are allowed to move with $R_o$.

For each pair $i,l\ge1$ define the following forbidden event.
There is a real $v\in\mathscr L_{d_i}$ with
\[
       \|v\|_{L^2(K_i)}=1,\qquad
       \int_{K_i}vw=0,\qquad
                       \|v\|_{H^1(D_{d_i})}\le l .               \tag{F8a}
\]
Both indices are needed. A normalized extension on a shrinking ball need not have norm bounded by any preassigned function of its radius.

Absence of this event is open in the paired $C^1$ topology together with local $L^2$ convergence of the distinguished fields on the moving ball. Indeed suppose a sequence of events with converging data. On each tube extend the local field by zero into the own material, which is locally $H^1$ throughout the tube by the zero own trace. Exhaust the limiting open tube by compactly contained subdomains. Each lies in the varying tubes eventually. Weak compactness and a diagonal extraction give a limit with $H^1$ norm at most $l$ by lower semicontinuity and exhaustion. It vanishes inside the limiting material, hence has zero trace on the local own wall. It solves the equation on the limiting own fluid by interior testing. On each compactly contained piece of the limiting interior sheet $\Sigma\cap\mathcal T_{d_i}$ it has zero trace too. Indeed the sheets converge there and the fields converge locally uniformly along a subsequence by the interior elliptic estimates in the own fluid. On a slightly larger ball than $K_i$ the same convergence now preserves the unit norm and orthogonality. This gives the limiting event.

For a compact continuous family with no such event there is therefore a common positive tolerance preserving its absence. In using the tolerance one can take ordinary local coordinates on the data. For example compare the walls as small normal graphs in a fixed smooth paired atlas around $W_\delta$ and compare the distinguished fields in the supremum norm on the common compact fluid sets $\mathcal D_{*,\delta}$ containing the balls. Use the signed heights near the crossings. The comparison of two nearby signed heights with fixed zero and slopes gives small simultaneous ambient $C^1$ maps. Indeed the two defining functions $x-f,\ x+f$ replace the coordinates $(x,r)$ with nonzero Jacobian near the crossing, giving near-identity maps directly. Away from the circles use separate regular charts and the same smooth transition procedure as in §2 of the mask note. These comparisons also give the room identifications for the spectrum argument. Ordinary zero extensions of the distinguished modes from $Q$ to the common large ball vary continuously in $L^2$ by the uniform field bounds and small symmetric difference of the rooms.

## 7. Iterating to a single family

Enumerate all pairs $(i,l)$ of positive integers, one at each stage $j$. Take $p_j=10+4(j-1)$. At stage $j$ require the normalized plane rows through $p_j+4$ to equal the targets of §3 for $p_j$. By §2 its distinguished direction is the only local one on each tube. Thus every forbidden event is absent at stage $j$. Reserve a tolerance as in §6 for the event enumerated at stage $j$, uniformly over this stage's compact family.

We show that a continuous next family can be produced with arbitrarily small change in the comparison metrics, while retaining all incident constraints. Its new required row order is $n=p_{j+1}+4=p_j+8$. Both the old and new normalized targets agree with the parabolic model through order $p_j$. The unnormalized residual vector $\mathcal E_{\rm rows}$ for the new prescription, using the same $N$, is therefore zero through order $p_j$. Its remaining angular coefficients through row $n$ are bounded by $C^{m+1}/m!$ at order $m$, uniformly at this fixed stage. This is exactly the finite-stage property in §2 of the all-orders note, using compactness for each of the already chosen separations and the known uniform angular coefficients. The new target uses just order zero.

Use the order-$n$ remote operators of §5. On a high angular tail solve $\mathcal R_n S\lambda^{\rm hi}=(\mathcal E_{\rm rows})_{\rm hi}$ exactly using the remote inverses. Their cost at order $m$ is at most $C_n D_*^m$, so this list is arbitrarily small uniformly by increasing the cutoff. Its factorial bound and continuity persist by summability. On the remaining finite angular set use $n+1$ near circles per end at distances $h$ times distinct fixed numbers between one and two, with $h$ sufficiently small. For the corresponding $\lambda^{\rm lo}$ the scaled right sides in (U3) cost $O(h^{p_j+1})$, since the first $p_j+1$ rows starting with the value vanish. The same bound holds for the near list by the limiting Vandermonde inverses. The choice of $h$ comes **after** the cutoff. In particular
\[
           \|\lambda^{\rm lo}\|_{\ell^1 L^1}\le C_{j,\rm cutoff}\,h^{p_j+1},
        \qquad
   \|S\lambda^{\rm lo}\|_{C^{p_j-1}(\mathcal D_{*,\delta})}
                                   \le C'_{j,\rm cutoff}h .
\]
The last bound uses only the distance at least a fixed multiple of $h$ to the near circles on this set and the kernel derivative bound of order $k$ by $C_k h^{-1-k}$.

Write $\ell_0=\lambda^{\rm lo}+\lambda^{\rm hi}$. Exactly as in (V4), with the operators for order $n$, solve
\[
     \Delta\lambda=\ell_0-B_0\mathcal M A\ell_0+D_1K_1\Delta\lambda,
                    \qquad \Delta q=K_1\Delta\lambda .             \tag{F9}
\]
All terms except $\lambda^{\rm lo}$ on the source side are remote. Uniform contraction proves continuity and a source norm bound by a fixed multiple of $\|\ell_0\|$ at this stage. This also bounds the regular correction in $C^n$ with stage-dependent constants. The row equalities and zero moment and cap increments are exact by substitution as in (V4). The new finite lists have uniform factorial angular bounds at this stage because the last term is an incident solve and finite moment correction. Thus we can make
\[
 \|\Delta\lambda\|_{\ell^1 L^1}+\|\Delta q\|_{C^n(S^2)}
 +\|\mathcal H\Delta q+S\Delta\lambda\|_{C^{p_j-1}(\mathcal D_{*,\delta})}
\]
arbitrarily small, uniformly. Require also that the lengths $h$ decrease at least geometrically. These estimates give arbitrarily small change of the paired walls in $C^1$ by the root charts (V5) and the implicit charts elsewhere. They give arbitrarily small change in the distinguished modes since the fields are bounded there, the symmetric differences of the rooms have uniformly small volume and the field change is uniformly small on the common part. The new family therefore has all the required continuity and approximation properties. It has the fresh obstruction (F4) at $p_{j+1}$ even though the old one has disappeared.

Choose changes summably small, keeping the sum within the initial comparison neighborhoods of §4. After the tolerance $\epsilon_l>0$ for event $l$ has been reserved, make each later change from stage $j$ to $j+1$, $j\ge l$, smaller in the comparison metrics than $2^{-(j-l+2)}\epsilon_l$. At every step these are only finitely many strict requirements. The limit family thus has none of the countably many events (F8a). There is no independent choice of a limiting member for each norm cutoff.

For completeness the limiting fields and walls are actual ones. For each fixed derivative order the changes are uniformly summable from some stage on in the compact fluid regions. The source series gives finite real signed measures with bounded support in the common material up to accumulation at the two circles and no mass on either limiting circle. The regular corrections and angular transforms converge in all fixed smooth orders on $S^2$. In the signed chart $x=t\zeta,\ t=r-R$, use (V5) of the all-orders note to divide by $t^2$ by the integral of the second directional derivative along the chart ray. The value at $t=0$ is $N C_R(1-\zeta^2)$, uniformly nondegenerate at the two roots. This gives smooth paired roots across the crossing and continuity of the family in $C^1$. Away from the two circles use the uniform regular implicit charts, with analyticity on every fixed closed subpatch away from the circles by separation from the limiting source support. The limiting room modes vary continuously in the comparison topology of §6. The topology, positive hidden field and own regularity follow from the same root and compactness arguments as in §3 of the all-orders note, with the chosen uniform small changes. Each fixed row eventually agrees exactly with the parabolic germ, so both infinite wall jets are (F1). The strict angular distinctions on each component then exclude all rotational patches by the affine rotation tangency calculation of that same section. In particular no analytic agreement with an open paraboloid patch is used.

The physical verification is §4 of the all-orders note, with the identical formula (P11) for the finite signed source measure. The two atoms have coefficient one since $T\in2\pi\mathbb N$. The smooth cap correction and prescribed low moments from (F8) survive exactly by (F9). The nonzero degree-one outgoing moment ensures actual nonzero radiation. Both complete traces vanish on the constructed walls, there are no sources on either open own exterior, and the standing-to-outgoing identity gives the genuine physical fields throughout those exteriors. The positive hidden restriction and zero aperture derivative follow from the common real $M$-even expression, and division by $N$ in the distinguished mode is only a normalization. The pure pressure and pure far-field separations remain uniform by §4, and (P3) follows by the same fixed-ball Taylor estimate as in §8 of the mask note. The independent formal tests on these final bodies are exactly the parabolic products for orders zero and one of §2 of the jets note, with the finite joint Herglotz interpolation of §6 there.

## 8. The physical distinction on the resonant member

For each final member and each $i$, the distinguished real field is a nonzero element of $\mathscr L_{d_i}$. If there were another independent element, subtract its projection onto the distinguished field on $K_i$. By continuation in connected $D_{d_i}$ the remainder is nonzero on this ball. Normalize there. Its norm in $H^1(D_{d_i})$ is finite, giving a forbidden event for some $l$ at this **fixed** $i$. Thus $\mathscr L_{d_i}$ is one-dimensional. For arbitrary $d\le d_*$ restrict to a smaller $d_i$ and use continuation. This proves the local assertion and, by connectedness of $Q$, the one-dimensional extension statement for the real room modes.

Take an interior parameter with $\dim\mathcal E^+\ge2$ supplied by §4. The pressure restriction $\partial_{\nu_Q}v|_\Sigma$ is injective on the eigenspace by the zero trace and Cauchy uniqueness on an open face, followed by continuation in connected $Q$. Each mode gives the actual chamber return by restriction to the two parts cut at the aperture. The opposing aperture normals give matching scalar values and opposite normal derivatives. Conversely gluing with these two conditions yields the room mode without any interface source. Thus the two independent real pressures occur on the **same** physical geometry. Their real independence is the independence of the return map outputs, with the fixed normal orientation on $\Sigma$. Only the distinguished direction can have zero aperture derivative. In fact in that case $v-v\circ M$ has zero Cauchy data on $I$ and is zero on $H$. Both hidden traces vanish by reflection. The positive hidden Dirichlet mode at one is simple by the first-mode argument, and restriction from $Q$ is injective. Every independent return therefore involves a genuinely nonzero aperture derivative.

For any matching finite complex measure the true total on $G_A$ restricts to a complex room mode. Its trace on $\Sigma$ vanishes by Rellich, equality on the unbounded common fluid and the zero own trace of the other body. The remaining faces have the own zero trace. The real and imaginary components separately satisfy the local extension condition. There is no identification of two hidden total fields in this deduction. Hence the restricted field is a complex multiple of the distinguished mode. The restriction is injective on incident measures, since a zero restriction forces zero on the connected own exterior, then an entire outgoing incident field, zero by its imaginary flux and Rellich. Differentiation at the origin and polynomial density give the zero measure. Since (F2) is realized, the whole matching incidence line is exactly $\mathbb C\alpha$.

Thus even a second independent **actual return pressure** in the correct parity, together with all parabolic formal tests and the specified mixed calibration, need not yield a second pressure extendible through the exposed edge. This conclusion is obtained on selected finite geometries. It does not imply a universal edge obstruction for arbitrary folded walls, nor does it construct a pure traveling-plane match.

## 9. The unrestricted pressure range on a patch

Here use the negative-room impedance solve and the envelope of HM ports.md. We state the conventions explicitly. On $Q_-$ use the impedance input $a=\partial_{\nu_-}w_- -i w_-$ on $I$, with outward normal $\nu_-=e_x$. The other traces of $w_-$ vanish, including on $\Sigma$. Take the pressure normal $n$ from $Q_-$ into $E$ on both sides of $\Sigma$. Write
\[
              Ta=\partial_n w_-|_\Sigma,\qquad
          \beta[\mu]=\partial_n Z[\mu]|_\Sigma
\]
with $Z[\mu]$ the actual envelope solution in $E$ for the entire incident wave of a finite complex measure $\mu$. The pressure map $T:L^2(I)\to L^2(\Sigma)$ is compact with dense range. The geometry assumptions of the weak, normal-trace and density arguments of ports.md hold here by the fixed paired topology. The rooms are connected Lipschitz with nonzero angles, $\partial Q$ is smooth near $\bar I$ and $\bar I,\bar\Sigma$ have positive separation. In particular for any $a$ the negative-room solution is $H^1$, and the same local regularity holds for $Z[\mu]$ up to the envelope. These statements use no returning equation.

First the pressure intersection can be identified with no radiation assumption on any sufficiently thin whole circular collar $\Sigma_d=\Sigma\cap\mathcal T_d$. Use the real local conormals $\mathcal P_-(d),\mathcal P_E(d)$ of arbitrary $H^1$ Helmholtz solutions in $Q_-\cap\mathcal T_d$ and $E\cap\mathcal T_d$ respectively, with zero traces on both actual faces of their sector. No data are required on the artificial tube boundary. Then
\[
       \mathcal P_-(d)\cap\mathcal P_E(d)
                        =\mathbb R\,\partial_n w|_{\Sigma_d} .     \tag{F10}
\]
Indeed equality of the conormals on that collar glues the two functions into an element of $\mathscr L_d$. Inside the open own exterior the interface $\Sigma_d$ is smooth and separates the two pieces locally. The traces are zero and testing with compactly supported functions cancels the conormals. The actual edge belongs to the boundary of the own exterior, so no test supported in that open set meets it. The glued function and gradient have finite square integral by the assumed norms. The own zero trace holds off the circle, hence almost everywhere on the smooth own wall. This proves the inclusion by §8, and the physical mixed solution proves equality.

Suppose for some $a,\mu$ one has $Ta=\beta[\mu]$ on $\Sigma_d$. The glued field belongs to the complexification of $\mathscr L_d$, so it is a complex multiple of the physical total $U_0$ for $\alpha$. Here $U_0=Nw$ without normalizing the prescribed input. Continuation into the connected $Q_-$ and $E$ from their respective sectors then gives the same multiple of the two physical restrictions throughout. In $E$, the difference of the incident waves with this multiplier is entire and outgoing, forcing the same measure identity as in §8. The aperture datum is the same multiple of $a_0=-iU_0|_I$ since $\partial_x U_0|_I=0$. The converse holds by the exact calibration.

### Propagation on the connected exposed face

In these examples the whole open $\Sigma$ is connected and real analytic. In the scalar construction it consists of the reflected upper graph, closing fold and reflected lower graph beyond the exposed circle. The same connected open face persists under the paired identifications, and is analytic at every point by the regular level continuation away from the circles. Thus the equality of pressures on **any positive-area measurable subset** of the open face implies equality on the full open face. We give details of analytic regularity here to avoid any assumption of analyticity at its edge.

At each open point both solutions are locally $H^1$ and Dirichlet on the analytic face. A graph coordinate $t>0$ on the relevant side, with graph variables $y\in\mathbb R^2$, gives $\operatorname{div}(C(y)\nabla u)=-u$ in a half-ball after a rotation and a vertical shear of absolute Jacobian one. The matrix is uniformly elliptic and analytic, with tangential derivative bounds $H^{j+1} j!$ on a smaller half-ball. The field is smooth up to the flat boundary by ordinary Dirichlet regularity. Here is the factorial estimate. Write $N_m(r)$ for the largest $L^2$ norm of $\nabla\partial_y^\gamma u$ on the concentric half-ball of radius $r$ over $|\gamma|=m$. For $0<r<r'<R\le1$ in this chart and $m\ge1$,
\[
 N_m(r)\le C_0\left[
  (r'-r)^{-1}N_{m-1}(r')+
       \sum_{j=1}^m\binom mj H^{j+1}j!\,N_{m-j}(r')\right].
\]
Differentiate the weak equation tangentially, keep the leading divergence term and test with the differentiated field times a squared cutoff. The differentiated field has zero Dirichlet trace there. Cauchy's inequality absorbs half the gradient energy, and the flux commutators give the sum. The undifferentiated norm of the order-$m$ field is bounded by $N_{m-1}$. This proves the displayed estimate with a uniform constant.

Set $r'=r+(R-r)/(m+1)$. Induction gives $N_m(r)\le C_1 B^m m!/(R-r)^m$. Indeed the previous radii cost at most $(1+1/m)^m\le e$, the first term relative to the proposed bound costs at most $2e C_0/B$ and the other terms at most $e C_0 H\sum_{j\ge1}(H/B)^j$. Choose $B$ large and $C_1\ge N_0(R)$. The flux $C\nabla u$ has the same factorial tangential bounds on a smaller half-ball by the product rule. Its last component has a vertical derivative equal to $-u$ minus the tangential divergence of the remaining components. This gives the corresponding estimates with one extra order for its vertical derivative. The one-dimensional trace bound in $t$ on an interior half-cylinder, then two additional tangential orders for Sobolev embedding in $y$, give uniform factorial bounds on all tangential derivatives of the boundary flux, absorbing fixed polynomial factors into the exponential constant. The unit conormal differs by an analytic nonzero surface factor. This proves the needed analyticity of each pressure.

A real analytic function on a connected surface vanishing on a set of positive area is identically zero. For example in a rectangle containing a positive-measure zero set apply one-variable uniqueness along lines in one coordinate and then in the other, followed by continuation. Apply this to the real and imaginary parts of the pressure difference. The collar result thus gives, for every measurable $S\subset\Sigma$ of positive area,
\[
       (Ta)|_S=\beta[\mu]|_S
                   \quad\Longleftrightarrow\quad
       (\mu,a)\in\mathbb C\,(\alpha,a_0).                          \tag{F11}
\]
This is an unrestricted test on the input, before imposing $C_+ C_- a=a$. It does not identify two hidden physical fields from a far-field equality.

In particular the prescribed pure datum $\beta[\delta_e]|_S$ is outside the range of the restricted transfer $T_S$, while the range is dense by restriction of the dense full range. Any sequence of $L^2(I)$ inputs approximating it in $L^2(S)$ has norm tending to infinity. Otherwise a bounded subsequence has a weak limit providing an exact input. Equivalently the sum of squared coefficients divided by squared singular values diverges in the complete singular system of $T_S$. This follows from compactness, density and injectivity (the latter by (F11) with $\mu=0$), or directly from the Hilbert space inverse criterion in ports.md. Thus no bounded aperture sequence can account for the pure pressure even locally on this resonant family.

## 10. Angular stability of the finite obstruction

For clarity the finite test used before the limiting construction admits angular perturbations and does not require a prior known mode in its exclusion version. In (F4) allow all coefficients to be smooth functions of $\phi$ with the same interchange of sheets. Keep $p\equiv2\bmod4,\ p\ge6$. Define
\[
 \begin{split}
  D&=2d_1/\lambda^2-2c/\lambda^3,\\
  B_*&=2d_1(\lambda^2/16+1/(4\lambda^2))
                                  +c(\lambda/8-1/(2\lambda^3)),\\
  W_*&=\left(\frac{D'}{pD}\right)^2+\frac{4 f_1}{pD},\qquad
  V_m^*=\frac{B_*}{D}-(m+1)(m+p+1)W_* .
 \end{split}
\]
Suppose $D$ is nowhere zero, $W_*>0$, $V_4^*<0$, and $\max V_2^*<1$. Then at most one real direction extends, again without parity assumptions. These inequalities hold for all sufficiently small $C^2$ changes of the displayed coefficients at any one of the finite stages in §7. When considering only $J$-even physical fields on $J$-invariant walls, the last inequality is unnecessary.

Indeed use the swap projection of §2 and keep the whole leading angular coefficient $A(\phi)$. Replace $T_n(t)$ in (F3) by the operator $T(t)$ with $-n^2$ replaced by $\partial_\phi^2$. The separated operators still commute. The proof of (F6) is unchanged. The last two coefficients of $g$ there now use $T(0)A$ and $T'(0)A$ where the derivative on the operator is in $t$. The last resonance gives
\[
  4f_1 A=
     \frac{2d_1T(0)A+cT'(0)A}{m+1}
       -\frac{2T(0)(d_1 A)+T'(0)(c A)}{m+p+1}.
\]
In particular the angular derivatives of the wall coefficients cannot be suppressed. Expanding yields
\[
 pD A''-2(m+1)D'A'
    +\big(p B_*-(m+1)D''-4(m+1)(m+p+1) f_1\big)A=0.
\]
The substitution $A=|D|^{(m+1)/p}v$ gives $v''+V_m^*v=0$. Integration excludes all even $m\ge4$. At two, a two-dimensional space of periodic solutions would contain a nonzero mean-zero combination, contradicting the period-$2\pi$ Poincaré inequality and $\max V_2^*<1$. In the $J$-even case evenness and uniqueness of the regular second-order Cauchy problem at $\phi=0$ suffice. The same leading-coefficient subtraction proves the dimension claim. At the finite stages $D>0$, $B_*>0$, and (F7) for the scalar mode gives $V_2^*=0$ and $W_*>0$, hence the asserted stability.

In particular no pair with these exposed jets can match under a pure traveling plane. Its two real phases would be independent on the connected own exterior by the fixed incident wave and decay, hence also on the connected room, and both would extend. This finite condition allows changes elsewhere on the walls preserving the stated local exposure and connected geometry. On the final infinitely flat pair $D$ from any such finite test is zero. Its exclusion uses the limiting argument of §§6–9.

## 11. All connected hidden replacements with the same negative room and envelope

The same experiment answers a fixed-data cavity question. Keep $E,Q_-,I$ and the exposed and negative walls exactly as constructed, hence also $T,C_-$ and every $\beta[\mu]$. Allow a new connected positive chamber with the same aperture disk and a connected smooth positive wall $\widehat\Gamma_h$ with boundary $C_i$, in $x>0$ off this circle. Require the same legal mirror decomposition, in particular smooth continuation of the fixed negative annulus through $C_i$ and no additional positive-chamber faces. No graph or closeness is required in the interior of the cap. One may change its topology subject to these conditions.

For these replacements the original chamber is the **only** one for which the two equations hold at any nonzero finite incident measure. In the original chamber all those solutions are the complex multiples of $(\alpha,a_0)$. Indeed (F11) already forces this pair up to scale and the zero-aperture-derivative data. Normalize away the nonzero multiplier. The new positive solution must have both the value $U_0|_I$ and derivative $\partial_x U_0|_I=0$ on the open disk. The formula for $U_0$ in the construction, namely the regular wave plus the standing measure on bounded circles in $x=0$, defines a real analytic Helmholtz field throughout **all** of $x>0$ and across every compact subdisk of $I$. This continuation uses the placement of the actual calibrated sources. Cauchy uniqueness and connectedness identify the new solution with that formula throughout the new positive chamber. In particular the formula vanishes on the new open wall.

At $C_i$ put $t=r-R_i$. The fixed annulus and smooth continuation force the new wall on the inner side to be a local graph $x=t\zeta(t,\phi)$ with $\zeta(0,\phi)=-1$. In this sector the desingularized function (V5) of the all-orders note is smooth with value $N C_{R_i}(1-\zeta^2)$ at zero and nonzero $\zeta$ derivative at $-1$. This applies to the indicated formula on the **whole sector** used in that argument, not only at the old zeros. Its unique local root gives exact agreement of the two caps on an open collar. The old wall is regular for the formula at every interior point, by the simple-root continuations and the uniform construction away from $C_i$. At each such point the local zero set is a single smooth surface. The intersection of the two open walls is consequently relatively open in each by local equality of embedded surfaces of the same dimension, and relatively closed in each by compactness of their closures with boundary only on $C_i$. Both are connected, proving equality of the entire walls and hence of the chambers, which take the same side at the aperture.

Thus even on the one incident line where the unrestricted outer transfer succeeds, no different admissible cap in this class can return its Cauchy data. On every other incident direction the failure is already at the outer transfer. This assertion concerns the specific negative room and exposed geometry constructed here.
