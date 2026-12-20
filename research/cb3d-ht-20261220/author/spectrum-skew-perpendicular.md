# A nonplanar seam test for two perpendicular tilted axes

**Author theorem for the original half-turn search.** Use the one-plane data and the one-circle radial geometry of [core.md](core.md). This is an additional skew-axis exclusion. No planarity or circularity of the seam $\Gamma$ is assumed. We assume orthogonal crossing. The conclusion concerns the stated subclass, and the unrestricted CB question remains open.

Suppose a nonempty open patch of the exposed face $S_A$ is tangent to rotation about a line $l_A$ skew to the incident axis, making an angle of $\pi/4$ with that axis as unoriented lines. Put $l_B=Rl_A$, which is perpendicular to $l_A$ in direction. Suppose on the seam the normal of $A$ is never parallel to $l_A$. The corresponding conditions on $B=RA$ follow by rotation. Then the complete complex far fields for the original unit plane differ. Umbilics are permitted.

## 1. Recovering common analytic profile data

Assume equality. Use the analytic exposed-face propagation of [one-patch.md](one-patch.md), §1. It applies on both connected exposed faces by the actual common exterior equality and the interior analyticity of the opposite field. Thus the angular fields are tangent on the corresponding full faces, with their identities on the seam by continuity of all jets from these open sides.

Place the origin of the following coordinates at the height $b$ of the common perpendicular between the incident line and $l_A$. This is just a change of variables. Set
\[
             t=(x+z-b)/\sqrt2,\qquad u=(-x+z-b)/\sqrt2 .
\]
Choose the horizontal axes so $l_A$ is the $t$ direction through $y=a,u=0$, $a>0$, and $l_B$ the $u$ direction through $y=-a,t=0$. In the orthonormal coordinates $(t,u,y)$,
\[
        R(t,u,y)=(u,t,-y),\qquad p=e^{ikb}e^{ik(t+u)/\sqrt2}.
\]
Let $M_t$ and $M_u$ reflect the indicated coordinate only. Neither is assumed initially to preserve even the exposed faces.

No seam point belongs to either axis. At a point on the axis the angular vector is zero, and differentiating its tangency identity along the face would force the normal parallel to the axis. Since the normal is nonaxial, one can use coordinates consisting of the axial variable and the azimuth to write each full smooth surface near the seam as a graph in its transverse radius. On the exposed side and to all orders at the edge the angular derivatives of its profile vanish. Use the notation
\[
  t^2+u^2+(y-a)^2=f(t),\qquad t^2+u^2+(y+a)^2=g(u) .              \tag{PT1}
\]
For the moment the right sides mean local graph values and derivatives on the seam. For instance $f'$ means the axial partial derivative, and $df/ds=f'\dot t$ along the seam since the angular derivatives vanish. Dots denote arclength derivatives. The normals are parallel to
\[
             (2t-f',2u,2(y-a)),\qquad (2t,2u-g',2(y+a)).
\]
On the first tangent plane the signed second form for this defining normal is
\[
        \frac{2V\cdot W-f''V_tW_t}{|(2t-f',2u,2(y-a))|}.
\]
Thus an umbilic at a nonaxial normal corresponds to $f''=0$. On any interval of variable $t$ this identity would make the profile affine and give an exposed spherical patch by (PT1), excluded by [one-patch.md](one-patch.md), §2. The same holds for $g$.

The projection $(t,u)$ of the seam is an immersion: a vertical tangent in the $y$ direction would require $y=a$ and $y=-a$. The two equations (PT1) and orthogonality give
\[
\begin{split}
 y&=(g-f)/(4a),\\
 0&=t^2+u^2+a^2+\frac{(f-g)^2}{16a^2}-\frac{f+g}2,                 \tag{PT2}
\end{split}
\]
\[
\begin{split}
 4a^2&= f-t f'+g-u g',\\
 0&= t f''\dot t+u g''\dot u.                                     \tag{PT3}
\end{split}
\]
A simultaneous zero $t=u=0$ would make the scalar product of the two displayed normal vectors $4(y^2-a^2)$, requiring an axis contact, already excluded. The two rotational vectors are independent at every seam point. If parallel, both would be in the $y$ direction, which is impossible for $a>0$. At a regular $t$ value along the curve the first angular vector is transverse to the seam. The exposed profile then analytically extends to the point by sweeping the analytic face through the seam along that rotation. The same holds for regular $u$.

Here is the justification at a critical point of $t$. We have $\dot u\ne0$, so $g(u)$ is analytic. We must have $t\ne0$, since otherwise the unit $t$ direction, perpendicular to both the seam tangent and the second normal, would be parallel to the first normal. Regard $u$ as parameter and $F(u)$ as the first graph value along the seam. Denote the right side of the zero equation (PT2), with $F$ an independent variable and with the analytic $g(u)$, by $G(t,u,F)$. From (PT3) and differentiation of (PT2),
\[
 f'=\Phi(t,u,F)=\frac{F+g(u)-u g'(u)-4a^2}{t},\qquad
 \frac{dt}{du}=-\frac{G_u}{G_t+G_F\Phi},\qquad
 \frac{dF}{du}=\Phi\frac{dt}{du}.                                   \tag{PT4}
\]
The denominator is nonzero. Indeed eliminating $y$ using the difference of the defining functions has nonzero $y$ derivative $4a$. Transversality therefore gives a nonzero remaining gradient in the two projected variables; the graph angular derivatives vanish at the point, so its entries are exactly $G_t+G_F\Phi,G_u$. The second is zero at the critical point. Analytic ODE uniqueness gives analytic $t,F$ near it.

The parameter $t$ cannot be constant on an arc, since (PT3) would give $g''=0$ on an interval and hence a sphere patch. After an analytic parameter change $t-t_0=\pm v^j$ for some finite $j\ge2$. The Taylor series of $F$ contains only powers of $v^j$ because all angular derivatives in the original smooth profile vanish at the seam from the exposed side. Convergence gives an analytic profile in $t$ on the seam. This also describes the open exposed germ: the angle around $l_A$ is a regular coordinate on the seam there. At fixed $t$ each connected angular slice of the exposed chart has constant profile. On the sampled side, each slice near the extremum has an endpoint on the seam. If the exposed side also reaches unsampled $t$, two fixed nearby angles on opposite sides of the extremum give analytic profiles across $t_0$ agreeing on the unsplit range. Thus the same single profile holds in either case. At a critical $u$ interchange the labels. In particular this proof has not assumed prior analyticity of the hidden pieces.

These germs give a single analytic $f$ on an open interval containing the entire range of $t$ on the seam. To see this, traverse the compact seam once using finitely many of the preceding charts, chosen consecutively with open-arc overlaps. The profiles agree as analytic germs on the overlaps since the parameter is nonconstant on every arc (critical points are isolated). The parameter intervals glue into an interval by ordinary one-variable identity, extending the same analytic function at each step. By the action of $R$ on the faces, $g=f$ on the identical $u$ range.

## 2. The level equation is regular on the seam

We show that the two numbers $t f''(t), u f''(u)$ cannot vanish simultaneously. In particular this step rules out certain combinations of umbilic points, without excluding umbilics as a hypothesis. Use the frame and (SK2)–(SK3) of [the transport proof](spectrum-skew.md), §2. Only the local finite-order consequence (SK3) for the genuine field is needed so far. Use the defining-function normals from (PT1). Changes of their signs give a consistent local choice of rays, as in (SK9). Set
\[
 e_1=N_B,\quad e_2=N_A,\qquad T=e_1\times e_2,\qquad
 p=\dot t,\quad q=\dot u,\quad
 P=(N_A)_t,\quad B_1=(N_B)_t,\quad C_1=(N_A)_u,\quad D=(N_B)_u .
\]
Write $L_A,L_B$ for the lengths of the corresponding unnormalized gradients in (PT1), $k_A=2/L_A$, $k_B=2/L_B$, $d_A=f''(t)/L_A$, $d_B=f''(u)/L_B$. Thus $B_1=2t/L_B$ and $C_1=2u/L_A$. Using the second forms gives
\[
 \omega=d_A p B_1=-d_B q C_1 .
\]
The seam and the normals are analytic from §1. Neither $p$ nor $q$ vanishes on an interval. Neither $f''$ nor its composition with a varying coordinate vanishes on an interval, by the spherical-patch exclusion. Thus $\omega$ has only finite-order zeros.

The same directional curvature calculation as for (SK9), with the two axial directions here *different*, gives
\[
\begin{split}
 6J={}&-3 k_A P d_A B_1+B_1^3\big(f'''(t)/L_A+3P d_A^2\big)\\
      &+3 k_B D d_B C_1-C_1^3\big(f'''(u)/L_B+3D d_B^2\big).
                                                                    \tag{PT5}
\end{split}
\]
Indeed for the normal slice in direction $N_B$ the derivative of $\mathrm{II}_A$ along the geodesic is $3 k_A P d_A B_1-B_1^3(f'''/L_A+3P d_A^2)$. This follows from $d k_A/dt=k_A P d_A$, $d d_A/dt=f'''/L_A+P d_A^2$ and the $t$ component of its acceleration, $-P(k_A-d_A B_1^2)$. For $B$ replace the $t$ components by the $u$ components. Take the signed difference for the two rays, as in §4 of the transport proof.

At a zero of $\omega$ of order $h\ge1$, (SK3) requires $J$ to vanish through order $h-2$ and the residue of $J/\omega$ in arclength to be strictly negative.

* Suppose first $p q\ne0$ at a proposed simultaneous zero. If $t\ne0$, then $f''(t)$ has order $h$ along the seam. The first line of (PT5) divided by $6\omega$ has residue $h B_1^2/(6p^2)>0$, from logarithmic differentiation of $f''(t)$. If $t=0$, then $B_1$ vanishes simply and $f''(t)$ has order $h-1$. The first line is $O(|s-s_0|^h)$ and contributes no residue. The second line gives $h C_1^2/(6q^2)>0$ when $u\ne0$, and zero residue otherwise. Since $t=u=0$ is impossible, the total residue is positive, a contradiction.
* Suppose $p=0$ at the proposed simultaneous zero. Then $q\ne0$ and $t\ne0$ by the nonaxial normal condition. Let $r\ge1$ be the order of $p$ in arclength. The simultaneous zero requires $f''$ to vanish at $t_0$ to some finite order $j\ge1$ in its argument. We have $h=j(r+1)+r$. The $B_1^3 f'''(t)/L_A$ term in (PT5) has order exactly $(j-1)(r+1)$, all other first-line terms have strictly greater order. The second line has order at least $h-1$, using $q\ne0$ as in the first case. But $(j-1)(r+1)=h-1-2r<h-1$. This contradicts the required order of $J$. The case $q=0$ follows by exchanging labels.

This proves the asserted regularity. The function $H(v)=f(v)-v f'(v)$ is analytic and nonconstant on the parameter interval. By (PT3) the seam projects into the regular part of $H(t)+H(u)=4a^2$. Equation (PT2) also makes this projection injective since it determines $y$.

## 3. Four local pairs force a reflection

Take a maximum of $t$, where $p=0$ and $q\ne0$, and write $v$ for the corresponding $u$ coordinate. Equation (PT3) and regularity give $H'(v)=0$ and $H'(t)\ne0$. At **every** seam point with $u=v$ this same conclusion holds, with $p=0$ and $q\ne0$. Hence $v$ is a regular value for $u$ along the closed curve. It occurs at least twice, by the change of sign across each crossing of that level. Choose two such points, with distinct coordinates $t_1^*,t_2^*$ by injectivity.

Near the selected maximum, $t$ is a nonconstant analytic function of $u$ with a strict local maximum at $v$. The equation $H(t)=4a^2-H(u)$ and $H'(t)\ne0$ therefore make $v$ a strict local extremum of $H$. On the side of $w=H(v)$ where there are two nearby roots $u_1(w),u_2(w)$ of $H(u)=w$, both roots are analytic in $w$ on a sufficiently short open interval excluding its endpoint. The roots $t_i(w)$ of $H(t_i)=4a^2-w$ near $t_i^*$ are analytic by the simple-root condition. All four pairs $(t_i(w),u_j(w))$ occur on the actual seam. Indeed near each of the two chosen points $u$ is a regular coordinate and $t$ is uniquely recovered from the implicit level equation for both nearby $u$ values.

Subtract the four instances of (PT2) with alternating signs. All terms except the product cancel, giving
\[
              [f(t_1)-f(t_2)][f(u_1)-f(u_2)]=0.                    \tag{PT6}
\]
One factor must vanish identically on an open parameter interval. If the first does, (PT2) gives $t_1^2=t_2^2$ there, hence $t_1=-t_2$, and the recovered $y$ values coincide. Thus $M_t$ maps a seam arc onto another seam arc. If the second does, the corresponding assertion holds for $M_u$. The seam is a connected closed analytic embedded curve, so an open coincidence with its reflected image continues around the curve by analytic identity and compactness. Since $R$ preserves the seam and exchanges the two reflections, **both** $M_t,M_u$ preserve it. The two parameter ranges are now symmetric and $f$ is even there: compare $y=(f(u)-f(t))/(4a)$ before and after $M_t$.

The same reflections preserve the two exposed faces near the seam by (PT1). Each defining normal has fixed relative sign to its corresponding outward unit normal along the connected seam, so the correct sides are preserved as well. In fact each reflection preserves the entire exposed surfaces. For example compare the connected analytic surfaces $S_A$ and $M_t S_A$, which agree in a collar and have the same boundary $\Gamma$. The locus of local coincidence in $S_A$ is open. At an interior limit point the other surface is present since its only boundary is $\Gamma$, and the local analytic graphs agree by identity. Thus coincidence holds everywhere, in both directions by involution. The same proof applies to $S_B$ and to $M_u$. Hence both reflections preserve the unbounded exterior $E$ of the outer envelope.

## 4. Opposite parities of the actual field

Use the common total $U$ on $E$ and form the two fields
\[
 U_\pm=(I\pm M_t^*)(I\pm M_u^*)U,\qquad M_j^*U=U\circ M_j .
\]
These combinations are entirely from the given experiment. They vanish on the exposed faces and are smooth up to the seam from $E$. They are both $R$-even because $U$ is $R$-even and conjugation by $R$ exchanges the two commuting reflections. Their $M_t$ parities are opposite. At infinity the incident parts are proportional to $\cos(kt/\sqrt2)\cos(ku/\sqrt2)$ and $\sin(kt/\sqrt2)\sin(ku/\sqrt2)$, neither decaying identically. Thus both are nontrivial.

In the frame of [the parity calculation](spectrum-skew.md), §2, the twist is a smooth nowhere-zero factor times $f''(t)t\dot t$. Indeed differentiation of the first normal in direction $T$ paired with the second normal uses the first second form displayed above, with $(N_B)_t$ a nonzero factor times $t$. The zeros have finite order by §2. At either pole fixed by $R$, $t=u\ne0$ and the twist is even under arclength reversal. At a point fixed by $M_t$ we have $t=0$, both normals in its plane and an odd twist under arclength reversal. Such a point exists by the symmetry and connectedness of the seam.

The order contradiction of §2 of the transport proof applies to these two combinations regardless of how many pulls of the actual field defined them. At the pole the two leading coefficients have vanishing orders of the same parity by (SK3), since the twist has even order there, counting a regular point as order zero. The two field parities under $R$ then require $m_+\equiv m_-\bmod4$. At the fixed point of $M_t$ the same equation requires the vanishing orders to have the same parity, in contradiction with opposite $M_t$ parities. This proves the theorem.

The proof retains the nonaxial-normal assumption on the seam. The graph coordinate and the denominator in (PT4) have not been justified at a point where a material normal is parallel to its rotational axis. It does not assume the angle or rotation of an arbitrary CB pair.
