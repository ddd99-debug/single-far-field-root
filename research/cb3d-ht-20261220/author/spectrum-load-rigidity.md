# The pressure of a single plane forces the confocal parabolas at a circular crossing

**Author manuscript, 20 December 2026.** For the original three-dimensional CB problem at one prescribed positive frequency, unit plane and full complex far field, can two distinct legal smooth sound-soft obstacles have equal data? The general question is open here. We exclude an entire class of actual half-turn crossings. Neither obstacle is required to be a surface of revolution globally. The radiation step distinguishes the pure plane from local or mixed-wave examples.

## 1. Statement

Use the frequency-one scale. For each genuine obstacle $D$ the total is $U_D=p+v_D$ throughout $G_D=\mathbb R^3\setminus\bar D$, zero on its complete wall, with $p=e^{id\cdot X}$ and the three-dimensional outgoing Sommerfeld condition on $v_D$. Retain all original requirements on the bounded connected material, its entire smooth connected embedded one-sided boundary and its connected own exterior. On equality of FF4 columns the two fields initially agree on the unbounded common fluid by the exterior uniqueness continuation argument. The following assumptions concern a particular *exposed* crossing circle of radius $L>0$. Write $x$ for signed axial distance from its plane, $\rho$ for distance to its axis and $\phi$ for azimuth. Its axis need not be the axis of the half-turn.

* The crossing is transverse and orthogonal. In a tube around the **whole** circle the walls rotate about the circle axis, and the reflection $x\mapsto-x$ interchanges the two local wall sets. In particular their meridian tangents have slopes $d\rho/dx=\pm1$.
* The direction $d$ is not parallel to the circle axis.
* There is a path of complete fluid circles from the local common exterior to the end. More precisely, a small meridian disk in the open common sector is in the unbounded component of the set of $(\rho,x)$, $\rho>0$, whose full circles belong to $G_A$. One may use $G_B$ instead. No invariance of either material along that path is assumed.

**Local rigidity.** If the two complete complex far fields agree, the two sheets in a neighborhood of the circle must be exactly
\[
               \rho^2=L^2+2Lx,\qquad \rho^2=L^2-2Lx .                 \tag{LR1}
\]
Before returning to a physical frequency $k$ one can use $L=kL_{\rm phys}$ and multiply the two physical meridian coordinates by $k$. The form (LR1) is unchanged after cancellation of $k^2$.

**One-circle consequence.** In particular there is no half-turn match in the following class. Take $d=e_z$, $R(x,y,z)=(-x,-y,z)$ and smooth positive radial graphs about the origin with $B=RA$. Suppose the walls intersect only at $x=0,\sqrt{y^2+z^2}=L$, transversely at a right angle, and both rotate locally about the $x$ axis in a whole-circle tube. Away from the tube the profiles, the scale and the thickness are unrestricted. In this class the local exchange and the passage are automatic. The corresponding exclusion works with further wall topologies whenever the exterior face extending the outward sheet is connected and has only this circle as boundary.

The frozen proof R1989, *A locally rotational crossing is removable for every physical incidence*, proves real analyticity and common continuation for a smooth locally rotational exposed transverse circle. It does not impose (LR1). We use that proof for the conversion from formal rigidity to equality of smooth germs. It is not needed for an analytic pair. Its assumptions are identified below. The coordinate transform of [the motion calculation](parabolic.md) is used in a different way. Here the physical data force **two** different starting orders for **each** illuminated azimuth, and the geometric unknown is a single unperturbed pair of true walls. The proof does not use any smallness of a wall perturbation, germ amplitudes or scattering coefficients.

## 2. Every illuminated azimuth requires two independent real germs

Let $c$ be the circle center, $\tau$ the axial component of $d$, and $\beta=\sqrt{1-\tau^2}>0$. Choose the transverse direction of $d$ as azimuth zero. Use the mean against $\cos n\phi$, $n=0,1,\ldots$, with the measure $d\phi/(2\pi)$. The projected incident term is
\[
             e^{id\cdot c} i^n e^{i\tau x} J_n(\beta\rho) .          \tag{LR2}
\]
The real cylindrical Bessel function here can equivalently be defined by this Fourier coefficient, with its nonzero leading term $(\beta\rho/2)^n/n!$. In the local unbounded common sector, let $u_n$ be the total's corresponding coefficient. It vanishes on both meridian wall rays, using the appropriate genuine field on each side. Smooth one-sided jets agree at the vertex by passage from the open common sector. These statements use a tube of complete circles and no identity between fields in a different common component.

Suppose a unit multiple of $u_n$ is locally real, allowing the zero function. The meridian equation has real coefficients on $\rho>0$ and that reality continues to the end along the passage. At fixed $\rho$ with $J_n(\beta\rho)\ne0$, the scattered coefficient is $O(1/|x|)$ as $x\to+\infty$. Thus $\tau\ne0$ is impossible. For $\tau=0$ the same test shows that the rotated constant in (LR2) is real. The rotated scattered coefficient is real on the end. Multiplying it by $\cos n\phi$ gives a real outgoing wave there, smooth also on the axis by the Fourier projection of the smooth field. Such a wave vanishes by expansion in real spherical harmonics, since no nonzero multiple of a spherical outgoing Hankel function remains real. Continuing back now gives exactly (LR2) throughout the common sector. This contradicts zero on either arc with nonzero radial tangent component.

Thus for each $n$ the two real meridian parts are independent. This uses the actual pure incidence at infinity. In particular a single complex germ built by choosing two independent modes at $n=0$ and omitting all higher orders would not pass this test. It is sufficient below to use $n=1$ and one sufficiently large $n$.

For a smooth crossing we use the conclusion of R1989 under its exact hypotheses: an exposed transverse circle, smooth complete legal walls, a whole locally rotating tube, equality for the single physical plane, and no identification of hidden fields. One can also enter the coalescing-root argument of its §§3–6 directly. Indeed the order lemma there applies to any nonzero real meridian combination, after multiplication by $\cos n\phi$ and using the single smooth own side. At $n=0$ take independent real solutions of distinct finite orders $m,l$, canceling a proportional leading harmonic term if necessary. The nondegeneracy for the two-column continuation is
\[
 \frac{1+1/(4L^2)}{m+1}\ne\frac{1+1/(4L^2)}{l+1}.
\]
This is the hypothesis (C) of that argument. It gives analytic sheets at the circle. With analytic walls, the one-sided solutions with analytic zero data are analytic locally up to and through their respective sheets by analytic elliptic boundary regularity. Their continuations agree by the common sector. Only this local use of analyticity enters the following Taylor argument.

## 3. The two local meridian equations and the harmonic gauge

Set
\[
 \rho=ST,\quad x=(S^2-T^2)/2,\quad
 S=\sqrt L+u,\qquad T=\sqrt L+v.
\]
The local change is nonsingular. Reflection interchanges $u,v$. The two walls, including signed continuations, are
\[
              u=h(v),\qquad v=h(u),\qquad h(t)=\sum_{j\ge2}h_jt^j.
\]
Each projection satisfies the three-dimensional meridian equation with radial weight. On multiplying by $\sqrt\rho$ and changing coordinates, each real component $W$ satisfies
\[
  (\partial_u^2+\partial_v^2+V(u)+V(v)) W=0,\qquad
  V(t)=(\sqrt L+t)^2+\frac{\gamma}{(\sqrt L+t)^2}
       =\sum_{j\ge0}V_j t^j,\quad \gamma=1/4-n^2.                  \tag{LR3}
\]
Indeed the radial conjugation contributes $(1/4-n^2)/\rho^2$ and the conformal metric contributes $S^2+T^2$.

For a fixed $n$, the leading real homogeneous term in any nonzero germ is harmonic, vanishes on the two perpendicular rays, and has even degree $m\ge2$. At fixed degree it is unique up to real scale. The two independent solutions therefore yield two distinct such orders, by a real linear combination if required. For each solution separately, decompose under interchange $u\leftrightarrow v$ and keep the part carrying its leading term. Both the equation and the *pair* of local zero sets are invariant under interchange, so the retained germ retains both conditions. No reflection symmetry of either physical field is required. This part is symmetric when $m=2\bmod4$ and antisymmetric when $m=0\bmod4$.

We detail the harmonic gauge for the coefficient calculation. Let
\[
 {\cal T}f(t)=f(t)+\int_{-t}^{t}K(t,r)f(r)\,dr,\qquad
 K_{tt}-K_{rr}+V(t)K=0,\quad
 K(t,t)=-\tfrac12\int_0^t V(s)\,ds,\quad K(t,-t)=0 .
\]
In $\xi=(t+r)/2,\eta=(t-r)/2$ the kernel obeys $K_{\xi\eta}=-V(\xi+\eta)K$ with the stated axis data. Integrating on rectangles gives the unique analytic kernel near zero by the convergent iterates bounded by a constant times $(C|\xi\eta|)^j/(j!)^2$. Twice differentiating and integrating by parts gives
$(\partial_t^2+V){\cal T}f={\cal T}f''$. The endpoint coefficients in the difference vanish by the two axis data. The operator fixes the initial value and derivative at zero and differs from identity by order at least two on Taylor series. It has a formal inverse by degree, which suffices. Thus $W={\cal T}_u{\cal T}_v H$ for a harmonic series $H$ of the same interchange parity.

Write $a(t)=H(0,t)=\sum a_j t^j$ and $b(t)=H_u(0,t)=\sum b_{j-1}t^{j-1}$. Normalize $b_{m-1}=1$. In each degree $j$ of the chosen parity under interchange, the harmonic polynomial is a multiple of the real or imaginary part of $e^{-ij\pi/4}(u+iv)^j$ respectively. Thus
\[
 \begin{cases}
   a_j=0,\quad b_{j-1}\text{ free},& j-m\equiv0\pmod4,\\
   b_{j-1}=-j\cot((j-m)\pi/4)\,a_j,& j-m\not\equiv0\pmod4 .
 \end{cases}                                                     \tag{LR4}
\]
In particular $a(t)=O(t^{m+1})$. The physical Cauchy data in these coordinates are $A={\cal T}a$, $B={\cal T}b$ on $u=0$. With $D=\partial_t^2+V(t)+V_0$ the equation gives
\[
 0=W(h(t),t)
 = A+hB-\tfrac12 h^2 D A-\tfrac16 h^3 (D B+V_1 A)
                     +\sum_{j\ge4}\frac{h^j}{j!}W_{u^j}(0,t).       \tag{LR5}
\]
Here $W_{u^j}$ denotes the $j$th $u$ derivative. In particular $W_{u^4}(0,t)=D^2 A-2V_1 B-2V_2 A$. The resonant rows are exactly $j=m\bmod4$ of $\mathcal T^{-1}$ applied to the trace equation, because $a_j=0$ there.

## 4. Low orders and the first nonlinear correction

For a monomial $t^l$ put $T_r(l)=[t^{l+r}]{\cal T}t^l$. The terms needed below are
\[
\begin{array}{c|cc}
 &T_2(l)&T_3(l)\\ \hline
 l\text{ even}&-V_0/(2(l+1))&-V_1(1/(l+1)+1/(l+3))/8\\
 l\text{ odd}&-V_0/(2(l+2))&-V_1/(4(l+2)).
\end{array}                                                       \tag{LR6}
\]
For $l$ odd, $d=l+2$,
\[
 T_5(l)=-\frac{V_3}{16}\left(\frac1d+\frac1{d+2}\right)
        +\frac{V_0 V_1}{16}\left(\frac1d-\frac1{d+2}\right).
                                                                    \tag{LR7}
\]
Indeed the terms of degree one and two in the kernel are $-V_0\xi/2$ and $-V_1\xi^2/4$. The term of degree four, by the rectangle equation, is
\[
  -V_3\xi^4/8+V_0 V_1(\xi^3\eta/4+\xi^2\eta^2/8).
\]
Integration against $r^l$ yields (LR6)–(LR7). We have $T_1=0$.

Temporarily abbreviate $(h_2,h_3,h_4,h_5)=(a,b,c,d)$, using subscripts $a_j,b_{j-1}$ exclusively for the harmonic data in (LR4). The coefficients of (LR5) at degrees $m+1,m+2,m+3$ give in succession
\[
\begin{split}
 a_{m+1}&=-a,\qquad b_m=(m+1)a,\\
 A_2^*&:=a_{m+2}=-b-(m+1)a^2,\qquad b_{m+1}=0,\\
 A_3^*&:=a_{m+3}=-c-(m+1)ab-\tfrac{m^2+3m-1}{3}a^3
                  +\frac{V_0a}{(m+1)(m+3)},\qquad
 b_{m+2}=(m+3)A_3^* .
\end{split}
\]
At degree $m+4$, $a_{m+4}=0$. The four displayed terms of (LR5), in their order there, contribute
\[
\begin{split}
 &-V_0 A_2^*/(2(m+3))+V_1a/(4(m+3)),\\
 &d+(m+1)ac-bV_0/(2(m+1))
                  +a[(m+3)A_3^*-aV_0/2-V_1/(4(m+1))],\\
 &-\tfrac12 a^2(m+2)(m+1)A_2^*+a^2 b\,m(m+1),\\
 &-a^4 m(m-1)(m+1)/6-a^2 b(m-1)(m-2)/2 .
\end{split}
\]
All higher terms start later. For the fourth derivative use the expression after (LR5) and $A=O(t^{m+1})$. For $j\ge5$ one has order at least $m-j$ before multiplying by $h^j$. Summing gives the necessary row
\[
 d-2ac-3a^2b+2a^4+
 \frac{(2a^2-b)V_0-aV_1/2}{(m+1)(m+3)}=0 .                       \tag{LR8}
\]
For each illuminated $n$ there are two different $m$, forcing the numerator and constant term to vanish separately. As functions of $\gamma$,
\[
             V_0=L+\gamma/L,\qquad V_1=2\sqrt L-2\gamma/L^{3/2}.
\]
These affine functions are independent, so using two different $n$ gives $h_2=h_3=h_5=0$.

## 5. Elimination of the first surviving power

Suppose that $h_p$ is the first nonzero coefficient. Then $p\ge4$. We use a particular coefficient of the conjugated multiplication by $t^p$. Write
\[
 C_j(l,p)=[t^{l+p+j}]{\cal T}^{-1}(t^p{\cal T} t^l).
\]
Thus $C_0=1$, $C_1=0$, $C_j=T_j(l)-T_j(l+p)$ for $j=2,3$. Write $d=m+1$. For $p$ even and $l=m-1$ put $D_*=d+p$ and
\[
 A_*=\frac1d-\frac1{D_*},\qquad B_*=\frac1{d+2}-\frac1{D_*+2}.
\]
The recurrence for the fifth shift is
\[
 C_5=T_5(l)-T_5(l+p)-T_3(l+p+2)C_2-T_2(l+p+3)C_3 .
\]
Consequently by (LR6)–(LR7)
\[
 \begin{split}
 C_5&=-\frac{V_3}{16}(A_*+B_*)
       +\frac{V_0V_1}{16}\left(A_*-B_*-\frac{4A_*}{D_*+2}\right)\\
    &=-\frac{pV_3}{8(p+2)} X+
           \frac{p-2}{8}(V_3+V_0V_1)Z,\\
 X&=\frac1d-\frac1{d+p+2},\qquad
 Z=\frac{p}{d(d+2)(d+p)(d+p+2)} .
 \end{split}                                                       \tag{LR9}
\]

The following degree count controls all terms involving the as yet free harmonic coefficients. The first possible nonzero trace $a_j$ is at $j=m+p-1$, by (LR5). For $W_{uu}$ the term $h^2 DA$ starts at degree at least $m+3p-3$. All higher $h^j W_{u^j}$ with $j\ge3$ start at degree at least $m+j(p-1)$. Thus through degree $m+p+4$ one need only use
\[
                  a(t)+{\cal T}^{-1}(h{\cal T} b)(t)=0 .            \tag{LR10}
\]
For $p\ge7$, terms of $b$ supplied by nonresonant $a_j$ start contributing at degree $m+2p-2>m+p+4$. For $p=6$ we need only degree $m+p+2$, also before that bound. For $p=4$ the feedback must be kept and will be computed. The first free derivative after the normalization in (LR4) is at index $m+3$, four places later than $m-1$.

**Case $p=1\bmod4$.** The first term of $\mathcal T^{-1}(h{\cal T} b)$ is $h_p t^{m+p-1}$. That row is resonant, a contradiction.

**Cases $p=2,3\bmod4$.** Let $q=2\bmod4$ be $p$ or $p-1$ respectively, setting $h_q=0$ in the latter case. Thus $q\ge6$. At degree $m+q+2$ only the normalized $b_{m-1}$ contributes to the second summand of (LR10). Using the third shift for $q$, the second shift for $q+1$ and the zeroth shift for $q+3$ gives
\[
 h_{q+3}-
 \left(\frac1d-\frac1{d+q}\right)
             \left(\frac{V_1 h_q}{4}+\frac{V_0 h_{q+1}}2\right)=0 . \tag{LR11}
\]
For clarity the second shift uses $l=m-1$ odd and $l+q+1$ even, hence both shifts have exactly the same reciprocal difference. Two different $m$ give different differences. Two different azimuths now imply $h_q=h_{q+1}=0$, a contradiction.

**Case $p=0\bmod4$.** Degree $m+p$ gives $h_{p+1}=0$, since $C_1=0$. At degree $m+p+4$ the free $b_{m+3}$ can only multiply the first shift of $h_p$ or the zeroth shift of $h_{p+1}$, both zero. Every later free coefficient arrives too late. The normalized leading coefficient gives
\[
 h_{p+5}-X\left(\tfrac12 V_0h_{p+3}+\tfrac14 V_1h_{p+2}
                             +\frac{pV_3 h_p}{8(p+2)}\right)
                + Z\frac{(p-2)h_p}{8}(V_3+V_0V_1).                  \tag{LR12}
\]
Here the omitted fourth and first shifts of the intermediate powers vanish because $h_{p+1}=0$ and $C_1=0$ respectively.

When $p=4$ there is also feedback from the nonresonant rows. In detail,
\[
 a_{m+3}=-h_4,\quad a_{m+5}=-h_6-h_4 C_2(m-1,4),
\]
and $b_{m+2}=(m+3)a_{m+3}$, $b_{m+4}=-(m+5)a_{m+5}$. The extra contribution is exactly
\[
 \begin{split}
 &-(m+3)h_4[h_6+h_4 C_2(m+2,4)]
       +(m+5)h_4[h_6+h_4 C_2(m-1,4)]\\
 &\hspace{28mm}=2h_4 h_6-2 V_0h_4^2 X .
 \end{split}                                                       \tag{LR13}
\]
This is the last needed feedback since the target is degree $m+8$. In particular it changes neither the $Z$ coefficient nor the reciprocal variables in (LR12).

Put $s=d(d+p+2)$, so $X=(p+2)/s$, $Z=p/(s(s+2p))$. Equations (LR12)–(LR13) yield
\[
 0=P_n(s)=C\,s(s+2p)-D_n(s+2p)+
        \frac{p(p-2)h_p}8(V_3+V_0V_1),                             \tag{LR14}
\]
where $C=h_{p+5}+\mathbf1_{p=4}\,2h_4h_6$ is independent of $n$, and $D_n$ is $p+2$ times the bracket in (LR12) augmented inside by $\mathbf1_{p=4}\,2 V_0h_4^2$. The two real phases force two distinct **positive** roots for each selected $n$.

At $s=-2p$ the value is particularly simple, and the radial weight makes the sign change available:
\[
 V_3+V_0V_1
   =\frac{2}{L^{5/2}}\big[L^4+1-(\gamma+1)^2\big].                \tag{LR15}
\]
Here $V_3=-4\gamma/L^{5/2}$. This is strictly positive at $n=1$ and strictly negative for sufficiently large $n$. For both choices the value $P_n(-2p)$ is nonzero. Hence $C$ cannot be zero, since a nonzero affine polynomial cannot have the required two roots. But for a quadratic of leading coefficient $C$ with two positive roots, the sign at $-2p$ is exactly the sign of $C$. This is inconsistent with (LR15).

All choices for the first nonzero power have now been excluded. Analyticity gives $h=0$. The coordinate lines $S=\sqrt L$, $T=\sqrt L$ give exactly (LR1).

## 6. Global contradiction for one exposed circle

Here is the continuation on an open exposed face, without assuming real analyticity of that face away from the seam. Suppose a connected smooth open piece $S\subset\partial B\cap G_A$ is adjacent to the unbounded common exterior, so $U_A$ vanishes on it. If one open patch lies on the exact paraboloid $P$ of (LR1), the entire piece lies on it. In fact the subset of $S$ where the two surfaces agree in a neighborhood is relatively open. At an interior limit point all the jets agree by smoothness. Use analytic coordinates flattening $P$ to $z'=0$ and write the other graph as $z'=g(y')$ with $g$ flat at the point. Choose a real component $f$ of $U_A$ that is not identically zero nearby. It is analytic in the open fluid and $f(y',g(y'))=0$. If $f(y',0)$ is not the zero germ, it has finite vanishing order, impossible by flatness. Factor the largest power $(z')^h$ out of $f$ as an analytic germ and denote the remaining factor by $f_1$, with $f_1(y',0)$ a nonzero germ. If noncoincidence points approach the base point then $f_1(y',g(y'))$ vanishes on open sets approaching it. Every derivative at the point therefore vanishes, contradicting the nonzero Taylor series of $f_1(y',0)$. Thus the subset is relatively closed as asserted.

For the radial graphs, $R$ interchanges the two local profiles by axial reflection because the other transverse reflection is invisible on a rotating patch. The whole meridian line $x=0,\rho>L$ is in the unbounded common fluid and connects to the local sector. Since there is only one crossing circle, the inequality between the two radii is strict with fixed order over each open hemisphere and is reversed on the other. Interchanging the names if necessary, $B$ is larger on $x>0$. Its exterior face $S$ there is connected, is in $G_A$, and adjacent to the unbounded common fluid by radial escape. Thus $U_A$ vanishes on it. Near the seam the larger graph takes the outward branch $\rho^2=L^2+2Lx$. To check this ordering one may compare $d\rho/dx=\pm1$ at $x=0$ in a fixed radial direction approaching the equator from $x>0$. Equivalently the two local meridians are exactly the two graphs (LR1), with their larger radius on that side given by the plus sign. The continuation just proved forces $S$ to lie on that paraboloid. This is impossible at the positive $x$ pole, where $\rho=0$.

More generally a connected bounded smooth exposed face in the open fluid of the other material, adjacent to the unbounded common exterior and with relative closure adding only the crossing circle, cannot extend the outward branch. Indeed the face is open in the corresponding paraboloid by equal dimension. Its intersection with the exterior component $\rho>L$ of the paraboloid minus the circle is nonempty, open and relatively closed. That entire component is unbounded. This argument uses neither a source ball nor a common fluid identity on any bounded component.

## 7. Dependence and countertests

* The formal geometric conclusion needs two distinct real starting orders for each of two values of $n$ for which (LR15) has opposite signs. Arbitrary choices of analytic germs at one azimuth, and mixed incident waves with missing orders, do not provide this input. In particular the parabolic comparison in [the finite-order construction](spectrum-global.md), §11, has only one angular order. A sequence of its finite jet matches has no implication of exact agreement of the true sheets with that comparison on a neighborhood.
* The physical step uses only the coefficient-one plane, one actual exterior, the correct weighted meridian operator, and outgoing radiation. The projection calculation is inspired by the exactly solvable [remote-load test](spectrum-load.md), but neither a spherical core model nor its transfer estimates are hypotheses here. A passage in the three-dimensional fluid that does not permit passage of complete circles is insufficient for §2.
* The local interchange of the two *wall sets* is used in §3. It does not require the incident plane to be invariant under this local exchange. Both interchange parities of the projected field are kept. In (LR14) the two positive roots need not have the same parity or the same values at the two azimuths. Their existence follows before setting either $n$ or $m$ to any special trial number.
* This proof leaves arbitrary nonrotating seam neighborhoods, nonorthogonal intersections and several other configurations open. Neither the local classification nor the one-circle corollary decides the unrestricted half-turn problem.

## 8. Related argument and arithmetic checks

The local classification is extended to independent, possibly non-mirror wall germs in [the confocal calculation](spectrum-load-confocal.md). The single-circle application has a separate route via a globally rotational outer envelope in [the exposed-patch argument](one-patch.md). The local result here identifies the meridian germs without assuming such an envelope. The [exact arithmetic script](spectrum-load-rigidity.py) checks 120 samples of the recurrence against a direct homogeneous solution of the planar PDE with raw traces on the graphs. It does not replace the all-orders proof or an independent mathematical review.
