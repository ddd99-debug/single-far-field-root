# Exact matching rank of the calibrated folded pair and the missing opposite atom

HM author proof. Use [rooms-caps-mask.md](rooms-caps-mask.md) for the actual scalar calibration, and the frozen HT edge equation in research/cb3d-ht-20261220/author/edge.md at f63a293f472ad1c4963507a25e6a9eba965708c6, §§1–2, with its R1401 antecedent. We give the recurrence and hypotheses explicitly below. The additional conclusions here are the spectral sign in this physical geometry, its uniform high-order consequence, sharp matching rank and necessity of the second atom. They apply to the **scalar** template (P4), distinct from the two-phase rotating construction (C2).

## 1. A test using only the exposed crossing

Take the fixed physical outer radius $R=r_o$ in the scalar construction at $\epsilon=0$ with $\delta$ sufficiently small. In physical polar coordinates $y=r\sin\phi,\ z=r\cos\phi$ relative to its center, suppose two otherwise arbitrary original legal walls have an exposed circular crossing there. Work at $k=1$. In the normal two-plane let
\[
               X=(r-R)/R,\qquad Y=x/R.
\]
The two walls have tangent rays $Y=\pm X$ into $X>0$ and the common wedge there lies in the unbounded common fluid. Assume that through degree five in the transverse variable they are mirror images and their jets are sufficiently close in $C^2$ in $\phi$ to the two unperturbed scalar jets, keeping the same first derivatives. Closeness may depend on the fixed $R$. We impose no symmetry of the continuation of either wall, no condition on bounded common components, and no $J$ symmetry of the incident measures. In particular these hypotheses hold on the nonrotating examples of (P1)–(P2) by taking their perturbations sufficiently small.

**Conclusion.** The complex vector space of finite angular measures giving equal complete complex FF4 patterns on this pair has dimension at most one. Each such nonzero measure gives a common exterior total real after a constant phase rotation. In particular a point mass in that measure requires an equal-modulus point mass at the opposite direction. Even an arbitrary finite complex correction having no reverse atom cannot achieve a match while retaining the given forward atom.

For **each calibrated pair** of (P1)–(P2) the space is precisely the line of complex multiples of its constructed measure. Among all matching measures on that pair the coefficient-one forward atom determines the entire input uniquely. For scalar-calibrated bodies it is impossible to extend the pure germ to the complete open forward hemisphere $\omega_z>0$ using the two unit atoms and any smooth remainder. Nevertheless (P1)–(P2) realize every smaller cap $\omega_z>\eta$ together with every prescribed finite low moment cutoff, on bodies that can stay in this same fixed class.

## 2. The edge calculation on the actual traces

For any matching incidence the difference of the two physical totals vanishes in the unbounded common component $E$ by the outgoing condition and Rellich uniqueness. At the crossing the full one-sided jets agree, since the solutions are smooth up to their respective physical walls and all derivatives agree in the exterior wedge. Each real or imaginary part has a common jet vanishing formally on both sheets. The same is true of real linear combinations from any such incidences. Nothing here extends equality to a hidden chamber.

A nonzero real solution of this kind on $E$ cannot have a flat jet at a smooth wall point. For reference, lift it to a harmonic function by multiplying by $e^t$ in one more physical coordinate. Straighten the wall by normal coordinates orthonormal at the point. Odd reflection of the function and even reflection of the tangential and normal metric-density blocks give a weak solution $w$ of $\operatorname{div}(G\nabla w)=0$ on a ball. The mixed normal coefficients vanish in these coordinates, the conormal is continuous, $G$ is symmetric uniformly positive and Lipschitz and $G(0)=1_{\rm mat}$. Here is the local frequency estimate. Write $d_0=4$, $\mu=\nu\cdot G\nu$, $Z=Gx/\mu$ with $x$ the lifted coordinate vector, and
\[
       H_0(s)=\int_{\partial B_s}\mu w^2,\qquad
       D_0(s)=\int_{B_s}\nabla w\cdot G\nabla w
                   =\int_{\partial B_s} w\,\nu\cdot G\nabla w .
\]
For a nonzero germ both are positive at small radii by the Dirichlet identity. For almost every radius,
\[
 \begin{split}
 H_0'&=((d_0-1)/s+O(1))H_0+2D_0,\\
 D_0'&=((d_0-2)/s+O(1))D_0+
                   2\int_{\partial B_s}(\nu\cdot G\nabla w)^2/\mu.
 \end{split}
\]
In the first equation the difference vector $\mu\nu-G\nu$ is tangential with size $O(s)$ and bounded tangential derivative, giving the indicated error by tangential integration by parts. In the second integrate the divergence of
$Z(\nabla w\cdot G\nabla w)-2(Z\cdot\nabla w)G\nabla w$ using $Z\cdot\nu=s$ and $\nabla Z=1_{\rm mat}+O(s)$. Reflected first derivatives and coefficients agree on the seam. Cauchy–Schwarz gives $(\log(sD_0/H_0))'\ge-C$. Thus the frequency $sD_0/H_0$ is bounded toward zero and the first equation gives a power lower bound for $H_0$. This rules out flatness as in HT §1.

On the transverse plane put
\[
      X=\rho\,(\cos t+\sin t)/\sqrt2,\qquad
      Y=\rho\,(\sin t-\cos t)/\sqrt2 .
\]
Write the rays of the actual two sheets as
\[
 t_l=l\pi/2+b_l\rho+c_l\rho^2+d_l\rho^3+e_l\rho^4+O(\rho^5),
                      \qquad l=0,1 .
\]
Use the abbreviations $b=b_0,\ B=b_1,\ c=c_0,\ d=d_0,\ D=d_1,\ e=e_0,\ E_1=e_1$ locally, with primes denoting $\phi$ derivatives. The assumed reflection of these jets gives $c_1=-c$. For a real common solution $u$ the function $V=\sqrt{1+X}\,u$ satisfies
\[
        (\partial_X^2+\partial_Y^2)V+
               [R^2+(1+X)^{-2}(\partial_\phi^2+1/4)]V=0 .
\]
The least transverse degree $m$ with a coefficient not identically zero on the circle is finite by the preceding argument. The first term is harmonic in the transverse variables, vanishes on the two rays, and thus is $\rho^m A(\phi)\sin(mt)$ for even $m\ge2$. Define
\[
 \begin{split}
 H&=8Bb+2\sqrt2(B-b)+4c-1,\qquad K=2Bb+c,\\
 J_0&=Bb(B^2+b^2)/3-2(Bd+Db)+E_1-e+B'b',\\
 q_m&=(m+1)(m+3).
 \end{split}
\]
The degree-$m+4$ compatibility equation (24) of HT is
\[
     H(A''+A/4)-(m+1)(H'A'+H''A/2)
                   +4(R^2K+q_m J_0)A=0 .                        \tag{R1}
\]
For clarity the finite calculation can be reproduced as follows. Let $P_j$ denote the coefficient of $\rho^{m+j}$ and write $T=\partial_\phi^2+1/4$ and $X_0=(\cos t+\sin t)/\sqrt2$. Start with $P_0=A\sin(mt)$. At each $j=1,2,3,4$ the particular solution $R_j$ is obtained from
\[
     (T+R^2)P_{j-2}-2X_0 T P_{j-3}+3X_0^2 T P_{j-4}
\]
by deleting negative indices and multiplying each frequency $m+i$ by $-1/[(j-i)(2m+j+i)]$. This is the polar Laplacian recurrence and the frequencies satisfy $|i|\le j-2$ for the nonzero terms. For each endpoint $l$, take minus the degree-$j$ coefficient of
\[
          \rho^j R_j(l\pi/2)+\sum_{i<j}\rho^i P_i(t_l)
\]
divided by $(-1)^{lm/2}$, and call it $h_{jl}$. Add to $R_j$ the cosine-sine pair at frequency $m+j$ given by $(h_{j0},(-1)^{(j-1)/2}h_{j1})$ for $j=1,3$ and $(h_{20},C)$ for $j=2$, retaining the free function $C$. The order-two consistency is $h_{20}+h_{21}=-m(c+c_1)A=0$. For direct multiplication the low terms are
\[
       P_1=-m A[b\cos((m+1)t)+B\sin((m+1)t)],\qquad
       h_{20}=mA((m+1)bB-c).
\]
In expanding the last row, a cosine-sine coefficient $(f,g)$ at shift $i$ differentiates in $t$ to $(m+i)(g,-f)$, and multiplying by $X_0$ contributes $(f-g,f+g)/\sqrt8$ at shift $i+1$ and $(f+g,g-f)/\sqrt8$ at shift $i-1$. At the second endpoint the signed evaluation row is $(\cos(i\pi/2),\sin(i\pi/2))$. Collecting the coefficients in $4q_m(h_{40}-h_{41})/m$ gives respectively
\[
 \begin{array}{c|l}
 A''&H\\
 A'&-(m+1)H'\\
 A&H/4-(m+1)H''/2+4R^2K+4q_mJ_0\\
 C,\ C',\ C''&0
 \end{array}
\]
and $h_{40}=h_{41}$ is necessary. This gives (R1), including the cancellation of all free data from the previous resonance. If $H>0$, set $A=H^{(m+1)/2}v$ to obtain
\[
        v''+V_m v=0,\qquad
 V_m=1/4+4R^2K/H+q_m W,\qquad W=4J_0/H-(H'/(2H))^2 .             \tag{R2}
\]
The equation is periodic on the full circle. No parity condition has been used.

## 3. The sign supplied by the actual folded scalar solution

Start on the rotating scalar template. In dimensional displacement $t_0=r-R$ write the upper sheet as
\[
               x=t_0+p t_0^2+q t_0^3+O(t_0^4).
\]
Here the scalar even wave has double radial trace zero with a nonzero constant quadratic coefficient along the whole crossing. Multiply by $\sqrt r$ and normalize this trace as $t_0^2+a_3t_0^3+a_4t_0^4+\cdots$. Since $s=2(1+t_0/R)^2$ and the data have a double zero at $s=2$ with a uniformly nonzero remaining factor, we have $a_3=O(1/R)$ and $a_4=O(1/R^2)$. Its two-dimensional equation has potential $1+1/(4r^2)$. Substituting the even expansion in $x$ in the zero trace gives at degrees three and four
\[
               a_3=-p,\qquad
        a_4=5p^2/4-q/2-(1+1/(4R^2))/12 .
\]
In fact the terms needed are the plane trace minus $x^2/2$ times its image by $\partial_{t_0}^2+1+1/(4r^2)$ plus $x^4/24$ times its second image. Thus $p=O(1/R)$ and $q=-1/6+O(1/R^2)$.

Dimensionlessly the upper sheet is $Y=X+\beta X^2+\gamma X^3+\cdots$ with $\beta=Rp=O(1)$ and $\gamma=R^2 q=-R^2/6+O(1)$. At the endpoint $t=\pi/2$ the angular coefficients are $B=\beta/\sqrt8$ and $c_1=(\gamma-\beta^2)/4$, by expanding $Y-X$ there. The reflected endpoint has $b=-B,\ c=-c_1$. Consequently
\[
         H=-(1-2\beta+\gamma)=R^2/6+O(1),\qquad
                   4K=-\gamma=R^2/6+O(1).
\]
We can recover the remaining coefficient in (R2) without a fit. The known exact even scalar mode has $m=2$ and nonzero constant $A$, with $H$ constant. It satisfies the local two-sheet equation regardless of its behavior at infinity. Hence $V_2=0$ exactly and
\[
                W=-(1/4+4R^2 K/H)/15=-R^2/15+O(1).
\]
Choose $\delta$ small and fix it, so $R=\sqrt{2/\delta}$ is large. In a sufficiently small neighborhood of these jets in the sense of §1, continuity gives $H>0$, $W<-1$ and $\|V_2\|_\infty<1/2$. Thus for **all** even $m\ge4$,
\[
                   V_m=V_2+(q_m-15)W<0 .
\]
Integration against $v$ rules out any nonzero periodic solution for those orders. At $m=2$ there is at most one real periodic direction. Two independent solutions would have a nonzero real combination with zero mean, for which
\[
          \int v^2\le\int (v')^2=\int V_2 v^2\le\tfrac12\int v^2
\]
on the circle of period $2\pi$, an impossibility. There is no bound on $m$ assumed in this argument and no assumption that the leading coefficient is pointwise nonzero.

## 4. Complete incidence line

Consider the real space of common exterior solutions obtained from real and imaginary parts of all matching measures. It has dimension at most one. Otherwise every nonzero member would start at $m=2$ and the common one-dimensional bound there gives a nonzero combination with that entire coefficient cancelled. It would have to start at some higher finite order, already excluded.

Mapping a matching measure to its complex total on $E$ is complex linear and injective. Indeed if the total vanishes then the entire incident field is outgoing outside a ball. Its imaginary flux on large spheres is zero by regularity in the ball, so its outgoing far field is zero and continuation gives the zero entire field. Differentiation at the origin and polynomial density then give the zero measure. This proves the complex dimension bound and shows that each nonzero matching total is real after multiplication by a scalar of modulus one. It stays real on the full own exterior by continuation, separately for each body.

For that real choice of phase, write the incident measure as $\alpha$, its FF4 amplitude as $F$, and $\mathcal C\alpha=\overline{\alpha(-\,\cdot)}$. The full sound-soft single-layer representation on either smooth body is
\[
 v(X)=\int_{\partial A}
      \frac{e^{i|X-Y|}}{4\pi |X-Y|}\sigma(Y)\,dS_Y,\qquad
         F(\omega)=\int_{\partial A}e^{-i\omega\cdot Y}\sigma(Y)\,dS_Y ,
\]
where $\sigma=-\partial_{\nu_A} U_A$ is real and $\nu_A$ points out of the material. To check the sign, extend $U_A$ by zero inside, giving distributional Helmholtz source $\partial_{\nu_A}U_A$ on the wall. Subtract the entire incident field and use the outgoing fundamental solution with source $-\delta_0$ and uniqueness of an entire outgoing difference. Thus $\mathcal H(\alpha-\mathcal C\alpha)=\bar v-v$ outside. The elementary spherical sinc integral and injectivity of the entire wave representation give
\[
                       \alpha-\mathcal C\alpha
                              =-\frac{i}{8\pi^2}F\,d\omega .      \tag{R3}
\]
The right side is real analytic as an angular density. In particular the opposite point masses are conjugate in this phase, proving the assertion about their moduli in any phase. This uses the actual incident and radiating field, not a relation on two abstract chamber functions.

On each pair of (P1) the known nonzero measure spans the full line just proved. Its unit atoms determine the phase making the total real up to an overall sign by (R3). More generally suppose the two unit atoms and a smooth density $h$ give a match in this class, with $h=0$ on $\omega_z>0$. We can use the real phase directly since conjugacy of the two unit atoms forces the phase multiplier to be real. Both $h$ and $\overline{h(-\,\cdot)}$ have zero jets of all orders along the equator by smoothness. Equation (R3) makes $F$ flat there, hence zero by real analyticity. Then $h=\mathcal C h$, so $h$ is zero on the entire sphere. With zero far field the actual scattered field is zero. The trace of $2\cos z$ would have to vanish on a compact connected smooth closed wall, impossible since its zero set is a discrete union of parallel planes and an embedded closed surface cannot be contained in one plane. This proves the strict open-hemisphere obstruction. It uses smoothness at the equator and is not asserted for arbitrary nonsmooth densities there.

The pure plane, and even the pure plane plus arbitrary finite corrections missing the opposite atom while keeping the original atom, are excluded by the same exposed-jet argument. This is a local-in-geometry exclusion, independent of how the rest of the hidden wall is built. It does not exclude other edge jets, other crossings or nesting.
