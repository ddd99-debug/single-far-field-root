# Countably many oblique directions with arbitrary admissible tails

We prove a stronger version of the physical construction. The prespecified sets on different rays do not need any **joint** summability condition. The price is that the starting threshold can depend on the direction. We will also enforce a uniform positive observation on a fixed arc. Thus the exponent in the criterion below is exact for this interpolation problem with a nonzero arc, and the construction is an explicit obstruction to inferring physical equality from weaker counts.

Use kelvin.md, the exact Helmholtz pole formula (L3) and testing convention of lattice.md, and the weight argument of square.md. In this chapter $m=0,1,\ldots$ indexes the given rays. To distinguish the sector angle from the schedule angle put
$$
 \gamma_m=\sin\frac{\pi}{12(m+1)},\quad c_m=(1-\gamma_m^2)^{1/2},
 \quad a_m=c_m/\sqrt2,\quad
 \psi_m=\arcsin a_m,\quad \alpha_m=\frac{\pi}{2\psi_m},\quad
 \vartheta_m=\frac\pi2-\psi_m,\quad
 \beta_m=\frac{\pi}{2\vartheta_m}=\frac{\alpha_m}{\alpha_m-1}.
$$
Thus $2<\alpha_m\le\alpha_0<3$. Take a fixed
$$
 \alpha_0<\alpha_*<3,\qquad \beta_*=\alpha_*/(\alpha_*-1).
$$
This strict slack will be used only for uniform Fourier estimates. In particular it will not change the summability threshold on **any** ray. Retain $T_y=(1+|y|)^{\alpha_*-1}$ and $v_*$ from (S2) with this $T_y$. Use the polynomial tests of square.md §2. Temporary tests, integrals against them and interpolating functions may be complex. The physical moment space, controls and contraction maps remain real.

For each $m$ choose a subset $\mathcal J_m$ of its positive schedule indices. Assume
$$
                \sum_{j\in\mathcal J_m} j^{-\alpha_m/3}<\infty .
                                                                  \tag{U1}
$$
We can suppose each is infinite by adding a sufficiently sparse sublist. For each $j$ we use both endpoints, with the same inverse distances
$$
            \rho_j^\pm=r(D+(2j+v)^{1/3}),\qquad v=0,1 .
$$
Here $r$ is the single scale to be fixed in the Kelvin construction. We keep **all** indices in each prescribed list beyond some threshold. These thresholds may depend on $r$. Our bounds for all those lists will be uniform for sufficiently small $r$. Directional constants arising before the choice of a threshold may be paid by taking that threshold larger. The thresholds may be chosen before solving for any of the auxiliary parameters.

## 1. The nonzero arc and the exact exponent

In addition to the complex prefix minus readings, take
$$
 \mathcal C=\{P+(D+1)^{-1}(\cos\theta\,e_z+\sin\theta\,e_y):
                                         0\le\theta\le\pi/12\}.
$$
It is disjoint from the prefix, contained in the common visible chart, and at positive distance from the central wall and from its reflection. At the finite start we can ensure $\Re\partial_x U>3/4$ throughout $\mathcal C$ while keeping all the finite equations. Here are the details of the small addition to illumination.md.

For a fixed receiver, append to the finite complex pressure and point coordinates the entire restriction of $\partial_x U$ to $\mathcal C$, in the uniform norm. The span of the plane responses from the available open cap is dense in this product. In the annihilator proof of illumination.md an extra term is a finite complex measure on the arc applied to $\partial_x U$. The corresponding field is the integral of the source $x$ derivative of the Dirichlet Green function against this measure. It is locally integrable near the arc, since the free derivative singularity has order two in dimension three and the correcting term is smooth there. It gives the corresponding far-field pairing by the same Green identity. Rellich and continuation force the combined auxiliary field to vanish off the finite points and arc: removing a finite smooth compact arc and finitely many points leaves the connected three-dimensional exterior connected, by small polygonal detours or general position of paths. The point derivatives are therefore zero as in illumination.md. In a neighborhood of the arc the combined function is locally integrable and zero almost everywhere. Applying the operator distributionally implies the measure paired with $\partial_x$ is the zero distribution. Tests of the form $x f(y,z)$ times a cutoff, with $f$ arbitrary near the arc, give the zero measure. The wall part vanishes by the original argument. This proves the claimed density by separation.

Approximate the desired vector, including constant one on the arc, after subtracting the direct response. Correct the finite coordinates exactly by a previously chosen finite basis whose map into continuous arc functions is bounded. The further coefficient splitting, insertion of cancelling pairs for the finite derivative rank, and perturbation to generic positions use only finitely many directions. The response on the arc changes by arbitrarily little by continuity. In the plate limit and then in the positive-width construction, convergence on a fixed neighborhood of the arc controls the restriction uniformly. Thus retain the arc margin in the whole small finite calibration box. The independent failed reflected-wall test of receiver.md is also retained. The infinite small correction will leave $\Re\partial_x U>1/2$ on the arc. Here one may initially make the finite approximation error less than $1/16$.

Conversely for a smooth wall with the indicated tangent and a visible radial segment to that arc, nonvanishing at its point on the $m$th ray precludes even the weak pair condition on a list violating (U1). For precision we give the sharp angular argument, distinct from the uniform narrower sector of sector.md. Use the real holomorphic projection described there and a parameter
$$
 z=(D_1+w^{1/\alpha_m})^{-1},\quad \Re w>0
$$
with $D_1$ sufficiently large for this one wall. If $z=x+i y$, then
$$
       |y|<\tan\psi_m(x-D_1|z|^2),\qquad x\asymp |z|.
$$
For a real wall point $Y$ write $Y-P=l e_m+V$ with $V\perp e_m$ and $e_m=(a_m,a_m,\gamma_m)$ in the orthonormal frame. When $|Y-P|\le C |z|$ the graph and $e_m\cdot e_a=a_m$ give
$$
         |V|\ge \tan\psi_m\, l-C'|z|^2.
$$
Indeed the tangential-to-$e_m$ component of $e_a$ has length $\cos\psi_m$. The two linear factors of $(z-l)^2+|V|^2$ are bounded below by $c|z|^2$: use $|x-l|\ge |z|^2$ or the displayed margin with $D_1$ large. At $l=x$ the squared distance avoids the negative real cut. Farther sources satisfy the elementary distance bound by the triangle inequality for the two factors when $C$ is large. Hence the genuine layer potential and its derivative have a holomorphic branch of at most fixed power growth in $1/|z|$, as in sector.md. Division by a sufficiently high power of $1+w$ gives a bounded holomorphic function. On the real tail each successful disjoint pair gives a distinct zero with
$$
        w=(1/z-D_1)^{\alpha_m}\asymp j^{\alpha_m/3}.
$$
Blaschke requires (U1), since identity on the small radial interval would continue to the nonzero arc reading. This is necessity under the nonzero arc test only.

## 2. A way to add directions without losing the preceding bounds

We detail the harmonic interpolation behind the uniform estimates. A component of the data will be a function $G(t,s)$ holomorphic in the tube
$$
 \mathcal T=\{\Re t>0,\quad(\Re t)^2>(\Im t)^2+2(\Im s)^2\}.
$$
Put $Z=t^2+s^2$, $v=s/\sqrt Z$ with principal root. Then $\Re Z>|s|^2$ and $|v|^2<\cos(\arg Z)$. On an oblique complex line $(t,s)=(c_m\rho,\gamma_m\rho)$ this is $|\arg\rho|<\psi_m$ since $\cos(2\psi_m)=\gamma_m^2$.

Let $G$ be holomorphic on this tube, with the boundary bounds specified below. The Cauchy solution of the harmonic equation in $(t,x,s)$ with zero value and derivative $G$ at $x=0$ is initially
$$
 W_{\rm aux}(t,x,s)=x\,\operatorname{avg}_{\omega\in S^2}
          G(t+ix\omega_1,s+ix\omega_2)
$$
as in lattice.md §3.2. The undeformed formula need not be valid at $|x|=t$. To continue it to $0\le x<t$, write $(\omega_1,\omega_2)=h(\cos\varphi,\sin\varphi)$ with $0\le h\le1$. For each $h$ deform the angular contour to
$$
 \varphi+i\chi(\varphi),\qquad
 \sinh\chi(\varphi)=\sin\varphi,\qquad 0\le\varphi\le2\pi .
$$
The contour differential is $(1+i\chi'(\varphi))\,d\varphi$ with bounded factor. At $X=xh$ and
$$
 t'=t+iX\cos(\varphi+i\chi),\qquad s'=s+iX\sin(\varphi+i\chi)
$$
one has $\Re t'=t+X\sin^2\varphi$ and
$$
 (\Re t')^2-(\Im t')^2-2(\Im s')^2
     =t^2-X^2+2X(t-X)\sin^2\varphi .
$$
Thus the deformed contour lies in $\mathcal T$ for $x<t$ and in its closure up to $x=t$. For sufficiently small $x$ the interpolation from the real circle to this contour stays in the tube and the end segments cancel by periodicity. Thereafter the deformed integral is real analytic for $x<t$ by compactness of the contours locally in the open region. It is the harmonic continuation from small $x$ by the identity theorem. Use oddness for $-t\le x<0$. Along all these contours
$$
 |t'^2+s'^2|\asymp (t+|s|)^2 .
$$
Indeed use homogeneity on $t+|s|=1$. Vanishing would give $s'=0$ by $\Re Z\ge |s'|^2$, then $t'=0$, inconsistent with $\Re t'\ge t$ and the normalization.

For each $G$ used below the integrand and its first derivatives are bounded up to the contour endpoint, rapidly decreasing at infinity, with the boundary norm estimates made explicit below. Thus $h_G(u,s)=W_{\rm aux}(u/\sqrt2,u/\sqrt2,s)$ for $u>0$, extended oddly, is an admissible dual. By the Poisson and odd reflection calculation of lattice.md §3.2, including (L3), it obeys
$$
 \langle h_G,Q_\rho\rangle=\frac{\rho^3}{2}
   \left[G(c_m\rho,\gamma_m\rho)
    +\int_0^1 L_\rho(b)b^{-3}G(c_m\rho/b,\gamma_m\rho/b)\,db\right]. \tag{O3}
$$
The pairing here is bilinear. By Green's formula on the quadrant it annihilates all allowed polynomial terms except possibly $u$ and $us$. Indeed even terms in $u$ vanish by oddness. In the constrained degrees the odd-in-$u$ part of the corresponding harmonic is odd in both $a,u$ and antisymmetric under their interchange by orthogonality to the symmetric subspace. Its two boundary values are zero and its two derivative pairings with the antisymmetric $W_{\rm aux}$ coincide. Their sum vanishes by Green, using bounded first derivatives near the edge and rapid decay at infinity.



### Angular extension

Fix one $m$ and omit its subscript from $c,\gamma,\psi$. Put $\vartheta=2\psi=\arccos\gamma^2$. Suppose $f(\rho)$ is holomorphic on $|\arg\rho|<\psi$ and six times continuously differentiable up to its sides away from zero. In the variable $w=\log\rho^2$, suppose the function $F(w)=f(e^{w/2})$ and its derivatives through order six decay integrably and uniformly on $|\Im w|\le\vartheta$, tending to zero at both ends. Specifically below each of these integrals is bounded by $C_j M$, for a common size $M$. Contour shifting in the Fourier transform of $F$ on the real axis and integrating by parts $N$ times ($0\le N\le6$) on the sides gives
$$
 |\widehat F(\nu)|\le C_N M e^{-\vartheta|\nu|}(1+|\nu|)^{-N}.
$$
For example one may shift first to the interior and use the uniform estimates as the side is approached.


Take $n(\nu)=\lceil 2|\nu|\cot\vartheta\rceil$ and use
$$
 \mathcal E f(Z,v)=\frac1{2\pi}\int_{\mathbb R}
       \widehat F(\nu)e^{i\nu\log Z}(v/\gamma)^{n(\nu)}\,d\nu .
$$
For $\omega=|\arg Z|$, the maximum over $[0,\pi/2)$ of
$$
 |\nu|\omega+|\nu|\cot\vartheta\log(\cos\omega/\gamma^2)
$$
occurs at $\omega=\vartheta$ with value $|\nu|\vartheta$. Rounding up costs at most $1/\gamma$. Hence the integrand on the full tube is dominated by an integrable majorant and the result is bounded by $C M$, holomorphic there and continuous on the indicated boundary away from $Z=0$. The same holds through two derivatives in $\log Z,v$. Indeed, after $j$ derivatives in $v$ there are only powers with $n\ge j$, multiplied by at most $C_j(1+|\nu|)^j$. If $n-j$ is smaller than $2|\nu|\cot\vartheta$, lower $|\nu|$ in the maximization by a fixed constant depending on $j,\gamma$, absorbing the bounded change in the angular exponential. The remaining bounded $\nu$ interval is elementary. On the selected ray $v=\gamma$ the extension equals $f(\rho)$ by Fourier inversion.

For a different slope $\gamma_l$ the extension along that slope has **all** its logarithmic derivatives bounded by constants times $M$. Indeed the exponent after rounding is governed by
$$
   2\psi_l+\cot(2\psi_m)\log(\gamma_l^2/\gamma_m^2)<2\psi_m
$$
by strictness of the same maximization. This holds throughout that closed angular sector. This strict inequality will permit repeatedly adding directions without increasing the number of derivatives demanded of a given input.

Choose $D_m=2+2^{-m}$ and use the auxiliary polynomial
$$
            A_m(v)=\prod_{j<m}\frac{v-\gamma_j}{\gamma_m-\gamma_j}.
$$
For the empty product take one. From a scalar function $f$ as in the preceding argument form
$$
 G(t,s)=A_m(v)Z^3 e^{-D_m\sqrt Z}\mathcal E f(Z,v).                 \tag{U2}
$$
This vanishes identically on all earlier rays and their radial dilations. Its restriction on ray $m$ is $\rho^6e^{-D_m\rho}f(\rho)$. Throughout the deformed contours $\Re\sqrt Z\ge c(t+|s|)$ by the proved bounds, and $|v|\le1$. Thus the constructed $W_{\rm aux}$ and its first derivatives are bounded up to the edge and rapidly decreasing. At the origin $Z^3$ covers the inverse powers from one derivative; this also gives continuity of the derivative there. The boundary $h_G$ of (O3) satisfies
$$
                    \|h_G/v_*\|_2\le C_m M.
$$
One uses that $1/v_*$ grows subexponentially times a fixed polynomial. On every later ray the logarithmic derivatives through order six of $G$ at $|\rho|\ge1$ are bounded by
$$
       C_{m,l}M(1+|\rho|)^{12}e^{-D_m\Re\rho}.                      \tag{U3}
$$
Constants here are allowed to depend on the two directions. In particular the analytic envelope in (U2) has no complex zeros on the later rays. This will allow the normalizations in the next step.

## 3. Exact interpolation of a late tail on a single new direction

Keep $m$ fixed for this section and use the sector $|\arg\rho|<\psi_m$. Let
$$
 w=\rho^{\alpha_m},\qquad H(\rho)=
       \rho^{12}(1+\rho)^{-50}e^{-D_m\rho}.
$$
The variable $w$ is now in the right half-plane. For a function $b$ of $w$ use the norm
$$
  \mathcal N(b)=\max_{0\le j\le6}\sup_{\Re w\ge0,\ w\ne0}
                  (1+|w|)^{-j}|(w\partial_w)^j b(w)|.
$$
Use holomorphic functions with the indicated continuous derivatives up to the sides away from zero. On an exterior part of this half-plane the restricted norm has the same meaning. These are complete spaces by uniform convergence on compact sets, including the derivatives. If $b$ has this bound, then $f(\rho)=\rho^6(1+\rho)^{-50} b(w)$ satisfies the hypotheses of (U2) with $M\le C\mathcal N(b)$. Indeed at infinity each derivative costs at most $C(1+|\rho|)^{\alpha_m}$ with $\alpha_m<3$, and at zero the sixth power ensures decay in the logarithm. The actual restriction of (U2) is $H b$.

Fix $L_0\gg1$ and restrict exterior data to $|w|\ge L_0^{\alpha_m}=:L$. Select a tail in (U1) with both node coordinates $w_d=\rho_d^{\alpha_m}$ greater than $10L$, and
$$
                    L\sum_d 1/w_d<1/100 .
$$
This is possible with $r$ fixed by (U1); one can take any later tail. The product
$$
                B(w)=\prod_d\frac{w_d-w}{w_d+w}
$$
is holomorphic, bounded by one on the closed half-plane, and has the prescribed simple zeros. The product converges normally locally up to the sides. On $|w|\le 3L$ it is bounded away from zero with the scaled derivatives of $1/B$ uniformly bounded (use the product on the complex disk of radius $4L$). Throughout the closed half-plane derivatives of $B$ through order six are uniformly bounded: a derivative of positive order $j$ of one factor costs at most $2j!/w_d^j$, and untouched factors have modulus at most one.

Let $\chi_L$ be a fixed smooth radial cutoff scaled to be zero up to $L$, one from $2L$ on. For exterior data $a$ define
$$
 Pa=\chi_L a - B\,\mathcal C\left((\bar\partial\chi_L)a/B\right),
                  \qquad \mathcal C g=(1/(\pi w))*g .             \tag{U4}
$$
Extend the integrand by zero outside the right half-plane. The cutoff product is defined to be zero in the missing inner disk. The result is holomorphic in the open half-plane, agrees with $a$ at every selected node, and
$$
                  \mathcal N(Pa)\le C\mathcal N_{\rm ext}(a).
$$
To see the uniform derivative bound write $\mathcal D=w\partial_w+\bar w\partial_{\bar w}$ for the real dilation generator. In the Cauchy integral $\mathcal D\mathcal C g=\mathcal C((1+\mathcal D)g)$ by scaling, with no boundary derivative from the zero extension, because dilations preserve the half-plane. This identity through six derivatives also follows by differentiating the integral after the dilation change of variables. The integrand derivatives of order $j$ cost $C L^{j-1}\mathcal N_{\rm ext}(a)$ in supremum norm. The integral of the absolute Cauchy kernel over the supporting half-annulus is bounded uniformly by $C L$. Thus on $|w|\ge L/2$ the cost $C L^j$ and corresponding products with $B$ are absorbed by the weights in $\mathcal N$. On $|w|< L/2$ one differentiates the kernel instead, using the separation to bound every fixed dilation derivative by the order-zero cost. Continuity up to the sides follows from local integrability and translation continuity of the Cauchy kernel. Interior holomorphy then identifies the dilation derivatives with the desired holomorphic derivatives including their boundary limits. The estimate of $\chi_L a$ is direct. This proves the bound.

On the exterior part put
$$
 (\mathcal K b)(w)=\int_0^1 L_\rho(v') (v')^{-3}
       \frac{H(\rho/v')}{H(\rho)}
                         b\big(w/(v')^{\alpha_m}\big)\,dv' .
$$
Here $L_\rho$ is the true multiplier of (L3). One has
$$
          \mathcal N_{\rm ext}(\mathcal K b)
             \le C r^2 L_0^{-2}\mathcal N(b).                      \tag{U5}
$$
Indeed all logarithmic derivatives through order six of the kernel $L_\rho$ are bounded by $C r^2|\rho|^{-2}(v')^{3/2}$ by the series. The ratio of the elementary factors of $H$ and their logarithmic derivatives costs at most a fixed power of $1/v'$. The exponential factor retains $e^{-c|\rho|(1/v'-1)}$ after absorbing powers of $|\rho|(1/v'-1)$, since $\Re\rho\ge|\rho|/\sqrt2$. In the norm of the differentiated $b$ the increase of weights costs another fixed power of $1/v'$, which still gives a bounded integral. All constants in (U4)–(U5) can be taken uniform in $m$. They do not involve the number of nodes.

Thus for any exterior data $a$ choose
$$
             b=P(I+\mathcal K P)^{-1}a
$$
by the Neumann series. Formula (O3) with (U2) gives
$$
     \int h_G Q_d=\tfrac12 \rho_d^3 H(\rho_d)\,a(w_d)
                                     \quad\text{at every new node}. \tag{U6}
$$
The resulting scalar norm $\mathcal N(b)$ is at most $C\mathcal N_{\rm ext}(a)$. This is a *tail interpolation operator on functions*, not an inverse of a pointwise matrix without a norm estimate.

Here are three uses of (U6). All statements apply to both members separately. For any direction $m$ write $G_m(\rho)=G(c_m\rho,\gamma_m\rho)$ and
$$
 \mathcal R_m G(\rho)=G_m(\rho)+
                 \int_0^1 L_\rho(b)b^{-3}G_m(\rho/b)\,db.
$$

* Suppose $G$ has a bound on the $m$th sector, through six logarithmic derivatives, by $C(1+|\rho|)^C e^{-D'\Re\rho}$ for $|\rho|\ge1$, with $D'>D_m$. Then $a=H^{-1}\mathcal R_m G$ has exterior norm tending to zero as $L_0\to\infty$. This follows directly as in (U5), using the exponential gap to absorb every polynomial. The same holds if the initial bound has a common extra factor for a family of inputs. The new component (U2) with data $-a$ therefore kills all these new node readings at arbitrarily small cost and leaves all earlier directional values unchanged. It obeys (U3) on each later sector.
* In particular an input need only be prescribed on this one sector to supply its readings at small cost, by using the positive sign. This supplies a dual supported in its *readings* on just one of the directions used so far.
* To read an individual coefficient, omit just the specified node $d$ from the product $B$, calling the result $B^{[d]}$. Take $a$ equal to $B^{[d]}$ times the constant that gives $\tfrac12\rho_d^3 H(\rho_d)a(w_d)=1$. Then (U6) reads 1 at $d$ and zero at all other nodes on the same ray. We impose also $\rho_d\ge 1/r$ on every retained node, by delaying the starts. For $w_e\in[w_d/2,2w_d]$ with $e\ne d$ the spacing $|w_e-w_d|\ge c r^3\rho_d^{\alpha_m-3}$ follows by the mean value theorem on the integer labels $2j,2j+1$. This is at least an inverse fixed power of $\rho_d$. There are at most $Cw_d$ nodes in this range by the reciprocal sum bound. For $w_e>2w_d$ the negative log of the factor is at most $C w_d/w_e$. The smaller nodes $w_e<w_d/2$ cost at most a constant each and there are at most $C w_d$ of them. Therefore
$$
         \mathcal N_{\rm ext}(a)\le C
           \exp[C\rho_d^{\alpha_m}\log(e+\rho_d)].                \tag{U7}
$$
The product derivative estimate is unchanged by deleting one factor. This crude separation argument is legitimate only at the delayed scales: here the **entire** cost is allowed in (U7), and the next Fourier argument must pay it. There is no use of a common-radius bound on the unnormalized inverse spacing as $r$ varies.

## 4. One set of starting indices and estimates uniform over all directions

Fix $\alpha_0<\alpha'<\alpha_*$, and write $A_0$ for a sufficiently large fixed positive number, say 20. For every finite combination (S2) of the polynomial tests and the retained poles, normalize $\|q\|_*\le1$ with the present $T_y$. We choose the starts **once**, independently of $q$, to obtain
$$
 \begin{split}
     |[u]q_{\rm pol}|+|[us]q_{\rm pol}|&\le C,\qquad
                      |b_d|\le C\exp(\rho_d^{\alpha'}),\\
     |F_m(P)|&\le C\,2^{-m}(1+|P|)^6,
         \qquad |\arg(P-A_0)|\le\vartheta_m,                     \tag{U8}\\
 F_m(P)&=\sum_{d\text{ on }m} b_d\rho_d^3
     \left[e^{-P\rho_d}+
             \int_0^1 L_{\rho_d}(b)b^{-3}e^{-P\rho_d/b}\,db\right].
 \end{split}
$$
Include the vertex by continuity. Again $b_d$ denotes the coefficient of an individual node, not the normalized scalar interpolant. In choosing the starts require
$\sum_{d\text{ on }m}\rho_d^{-\alpha_m}\le 2^{-m-1}$
as well as the requirements of §3. Thus the global number of retained radii below $R$ is at most $R^{\alpha_0}$ for $R\ge1$, without a factor depending on $r$.

For the two exceptional moments begin with the two means of square.md §2.3, with fixed large Gaussian constants. Their moment matrix is invertible by the proof there. On every individual complex sector of this construction the restriction of each initial $G$ and six logarithmic derivatives decay faster than any fixed linear exponential: along this direction $\cos(2\psi_m)=\gamma_m^2>0$, and both quadratic coefficients on the real ray are positive. We will correct these two means to annihilate **all** retained nodes. Corrections small enough in $\|h/v_*\|_2$ preserve the invertible moment matrix, because the two polynomial moments are continuous in that norm.

At step $m$ the first use of (U6) corrects all the duals already constructed at steps $j<m$ and the two initial means. For the new duals we prescribe the following two families.

1. Apply (U7) for each node on this direction. Normalize the family by dividing the outputs by $\exp(\rho_d^{\alpha'})$. Since $\alpha_m\le\alpha_0<\alpha'$, by delaying the beginning sufficiently we can make the resulting $\mathcal N$ bounds and $\|h/v_*\|_2$ costs less than one, **uniformly over this entire family**. The factor $C_m$ in (U2) is fixed before the delay.
2. For every $P$ in the translated sector in (U8) take the input $G_m(\rho)=2 e^{-P\rho}$ on this ray. The inequality $\Re(P\rho)\ge A_0\Re\rho$ holds on the entire closed $\rho$ sector since $\vartheta_m+\psi_m=\pi/2$. Through six logarithmic derivatives the bound in the first use of (U6) therefore holds with factor $(1+|P|)^6$, uniformly in $P$. Use the second application there, normalizing by $2^{-m}(1+|P|)^6$. By choosing $L_0$ sufficiently large first, the results in this normalization again cost at most one in both norms. Unnormalized, (O3) reads precisely the terms defining $F_m(P)$ on this direction. The factor $A_m(v)$ eliminates the preceding directions. No uniform inverse of an infinite angular Vandermonde matrix is required.

For precision about the recursion: before step $m$ only finitely many **families** have been introduced. After the specified normalization each consists of sums of the initial means, when present, and finitely many components of form (U2) with bounded scalar norms. On direction $m$ the prior components have bounds (U3) with $D_j>D_m$ and constants uniform in each such family. Thus $L_0$ can be chosen to make the new corrections in each old family smaller than $\delta 2^{-m-1}$ in both norms, with $\delta>0$ fixed small for the initial moments. Enlarge $L_0$ for the second new family as needed. Then take the node start large enough for every condition above, including (U7) in the first new family. The estimates of (U4)–(U5) hold with the same constants however late the start. This proves the simultaneous choice by induction over the countably many directions, without taking a different material at each stage.

For each test so produced the boundary duals converge in $\|h/v_*\|_2$ by summation. One need not assert convergence of a global Cauchy potential: evaluation of any pairing used here is continuous in this norm, and each previously obtained node value is unchanged by all later corrections. Green annihilation persists on the stated polynomial subspace. Pair first with the two corrected initial means to get the exceptional coefficient bound. Pair now with each of the other corrected duals, subtracting those two exceptional terms. This proves (U8). It also proves uniqueness of a finite representation by homogeneity of the estimates. In particular none of the estimates assumes a relation already known only for a matching body.

## 5. Grouping poles without an inverse-spacing loss

The individual $\exp(C w_d\log w_d)$ cost in (U7) is **too large** to justify the critical sector estimate by summing absolute values. We add a third normalized family at each step of §4. It bounds the transform of a *whole block* of radii. This will be the estimate used in the proof. The additional delays below are part of the same choice of starting indices.

Write $R$ for the dyadic numbers $2^j$, $j\ge0$. Choose a cut $d_R\in[R,1.2R]$ on each scale and each direction. For $P$ in the corresponding sector in (U8) let $F_{m,R}$ be the contribution of the entire interval $d_R\le\rho_d<d_{2R}$ to $F_m$, including exactly those members of the finite test that it contains. The claim is
$$
        |F_{m,R}(P)|\le C 2^{-m}
               \exp(C_1 R^{\alpha_m}-c_1 |P|R)                     \tag{U9}
$$
with absolute constants independent of $m,r,R$ and the number of terms. There is no requirement that an endpoint pair remain in the same block.

To choose a cut write $\alpha=\alpha_m$ temporarily and $W_0=R^\alpha$. Average $-\log |B(w)|$ for real $W_0\le w\le(1.2)^\alpha W_0$. Each $w_d$ between $W_0/4$ and $8W_0$ contributes a bounded average by integrability of the logarithm after scaling. There are at most $C W_0$ such terms. The other terms contribute at most $C W_0$ in total, by counting smaller nodes and summing $C W_0/w_d$ over larger ones. On a subset of length a fixed positive fraction of $W_0$ we have $-\log |B(w)|\le C W_0$ by the mean bound. We can also choose $w$ there at distance at least a fixed small constant $c_2>0$ from every $w_d$, by the count. Use this $w=d_R^\alpha$. In the vertical strip of real width $c_2$ centered at the cut the product satisfies
$$
                      |B(w)|\ge e^{-C W_0}
$$
for $\Re w\ge0$. Indeed changing the real part by at most $c_2/2$ loses at most a fixed factor per comparable node and the far terms have the same aggregate estimate. Increasing $|\Im w|$ can only increase each modulus at fixed positive real part. The same lower bound holds at $|w|\asymp W_0$ a fixed angular distance away from the positive real axis in the closed right half-plane by the same counts. All comparisons here use only $2<\alpha\le\alpha_0<3$ and the reciprocal sum bound.

On the $w$ plane take a smooth real cutoff $\chi_R$ equal to one on the real interval between the two cuts and zero outside it on all other **nodes**. Take transitions of fixed small width inside the two safe vertical strips, and multiply by an angular cutoff equal to one around the real positive axis, supported in $|\arg w|\le1/10$, with transition bounded away from zero angle. The support has $|w|\asymp W_0$. On it, take
$$
 a_P(w)=H(\rho)^{-1}\left[2e^{-P\rho}+
                 2\int_0^1 L_\rho(b)b^{-3}e^{-P\rho/b}\,db\right].
$$
Its derivatives through order six cost at most $C e^{-c |P|R}$ in ordinary $w$ coordinates, after the exponential absorbs polynomial factors, since $\Re(P\rho)\ge c |P|R$ there and $A_0=20$ leaves ample margin for $H^{-1}$. Put
$$
 b_0=\chi_R a_P-B\mathcal C((\bar\partial\chi_R)a_P/B).
$$
This is holomorphic and has the desired uncorrected node values. Its norm $\mathcal N$ is at most $C\exp(C W_0-c |P|R)$. To check this, the nonholomorphic integrand is compactly supported in the interior of the half-plane, with derivatives through order six bounded by the same type of estimate by the product lower bound, the bounded derivatives of $B$, and the polynomial costs of the cutoff. Transfer derivatives to this integrand in the Cauchy transform and use the $O(W_0)$ bound on the integral of the kernel. The normalized logarithmic derivatives involve only bounded multiples of the ordinary derivatives up to their respective orders. This proves the norm estimate.

To pay the true radial correction use
$$
           b=b_0-P_{\rm ext}(I+\mathcal K P_{\rm ext})^{-1}
                                                            \mathcal K b_0,
$$
where $P_{\rm ext}$ denotes the operator (U4), distinguished from the frequency variable. At the nodes $(I+\mathcal K)b$ equals $b_0$ since $P_{\rm ext}$ preserves the value of its input there. The norm changes by at most a fixed factor. Consequently the dual (U2) reads exactly the desired block in (U8). Use the family of these probes normalized by the right side of (U9) without its initial constant $C$. By increasing $C_1$ and decreasing $c_1$ by fixed amounts we can absorb the directional factors and the $2^m$ cost at the stage of choosing the first radius on each direction: every nonempty block then has $R$ large enough. Empty blocks simply use the zero probe. In this normalization both costs for the entire new family are at most one, and its members satisfy (U3) uniformly on each later direction. Thus the induction in §4 now with three new families gives (U9) at the limit by the same pairing estimate. There is no choice of a starting index using future directions or using the test coefficients.

## 6. Critical sector propagation and the actual two-frequency contour

On each sector the following estimate holds with uniform constants:
$$
 |F_m(P)| \le C 2^{-m}\left[(1+|P|)^{8}
              \exp[-c\Re((P-A_0)^{\beta_m})]+e^{-c |P|}\right].
                                                                  \tag{U10}
$$
In fact take $S=(1+|P|^2)^{1/2}$ and multiply each block $F_{m,R}$ by a smooth cutoff of $R/(\epsilon S^{\beta_m-1})$, zero up to one and one from two on. Denote this smooth sum by $\mathcal T_m$. By (U9) the omitted terms are at most $C2^{-m} e^{-c|P|R}$ for sufficiently small fixed $\epsilon$, since $(\beta_m-1)(\alpha_m-1)=1$. On the derivative terms of the cutoff, $R$ is also bounded below by $\epsilon S^{\beta_m-1}$. Consequently
$$
 |\mathcal T_m-F_m|\le C2^{-m}e^{-c |P|},\qquad
 |\bar\partial\mathcal T_m|\le C2^{-m}e^{-c |P|^{\beta_m}}.
$$
The function $\mathcal T_m$ vanishes for sufficiently large $|P|$ in each finite test, with no uniformity of that support needed. Multiply by
$$
                (1+P)^{-8}\exp[d(P-A_0)^{\beta_m}]
$$
with sufficiently small fixed $d>0$, using the branch positive on the real ray. Its exponential has modulus one on both edges. The product is bounded by $C2^{-m}$ there by (U8), and its $\bar\partial$ derivative is bounded by $C2^{-m}e^{-c' |P|^{\beta_m}}$. Subtract the Cauchy transform of the derivative extended by zero. It has supremum at most $C2^{-m}$ by local integrability and the uniform integrable majorant. The remainder is holomorphic, continuous to the edges and vertex, and tends to zero at infinity. The maximum principle gives (U10). This step uses the entire sector up to its edges.

For real $(k,l)\ne0$ the transform of the finite pole part in (S2) is
$$
 \frac{\sqrt{k^2+l^2}-ik}{\sqrt2}\sum_m F_m\big(
                a_m(\sqrt{k^2+l^2}+ik)+i\gamma_m l\big).           \tag{U11}
$$
This follows exactly from (S6) and (L3). Write $T=(k^2+l^2)^{1/2}$. We need the contour $k\mapsto k-i d$ with $0\le d\le T^{2-\beta_*}$ up to a fixed scale factor. The functions in (U11) continue by the same formula for $T$ sufficiently large, since the square root has positive real part comparable to $T$ throughout. At $d=0$, putting $P=X+iY$ in (U11), one has
$$
         X=a_m T,\qquad |Y|\le\sqrt{a_m^2+\gamma_m^2}\,T
                                   =\tan(\vartheta_m)X .
$$
Hence the real frequencies can reach the edges of the **untranslated** sector, which is why a direct estimate by (U10) at real frequencies would be invalid.

At the shifted point the expansion, uniform in $m$, is
$$
 X=a_m(T+d)+O(d^2/T),\qquad
 Y=a_m k+\gamma_m l-a_m k d/T+O(d^2/T).
$$
In particular $|a_m k(1-d/T)+\gamma_m l|\le
 \sqrt{a_m^2(1-d/T)^2+\gamma_m^2}\,T\le\tan(\vartheta_m)a_m T$.
Since $a_m$ is bounded below, there exists a fixed $D_2$ such that for $D_2\le d\le C T^{2-\beta_*}$,
$$
     X-A_0-\cot(\vartheta_m)|Y|\ge c d,\qquad
                 \Re((P-A_0)^{\beta_m})\ge c d T^{\beta_m-1}.
$$
For the power bound use the cosine of the multiplied angle, comparable to the original angular margin when the margin is small, with the powers in a compact subset of $(1,2]$. All estimates are for sufficiently large $T$ with fixed $C$. It follows from (U10) that the transform (U11) is bounded by $C e^{-cT}$ at $d\asymp T^{2-\beta_*}$, and bounded by a fixed polynomial in $T$ for all intermediate shifts above $D_2$. These statements hold also after the unit real frequency translations of (S7), uniformly in the directions present, since $\sum 2^{-m}<\infty$.

For smaller $d$ we control (S7) itself. In the whole strip $0\le d\le C T^{2-\beta_*}$ the real part of $\sqrt{(k-i d+b)^2+(l+d')^2}$ is comparable to $T$ for the unit translations $b,d'$, also on fixed small complex neighborhoods of those variables. The proof of (S9) therefore applies word for word with the present weight and exceptional coefficients (U8): the harmonic integral on $a,u\ge0$ decays in $a$ and the factor $e^{-du}$ does not enlarge it. In particular
$$
 |\mathcal A(k-i d)|\le C(1+|y|)^C e^{\Psi(|y|)}=:M_y
$$
for all those shifts after increasing the constant. The exponent of the polynomial covers the present $1/v_*$ weight. On the last line of the contour this smoothed expression is bounded by $C e^{-cT}$ by (U11), for real $y$.

Use exactly the Fourier inversion of square.md §5 with two changes. In (S13) take $S_0\ge C_* T_y$ with the present $T_y=(1+|y|)^{\alpha_*-1}$, and deform to depth $S_0^{2-\beta_*}$ instead of one. In the Taylor cutoff of order $\lfloor S_0\rfloor$, the ratio controlling all the terms is now bounded by $C S_0^{1-\beta_*}\log^{\lambda_0}(e+S_0)$, still tending to zero. The derivative error therefore still beats $e^{-C' S_0}$ for every fixed $C'$. In the inverse kernel, the factor from the shift of the base point costs at most
$$
     \exp[S_0^{2-\beta_*}(|y|+c_*)+8c_* S_0].
$$
Since $|y|\le(S_0/C_*)^{\beta_*-1}$ it is absorbed by the bound on the last line, taking $C_*$ large and $c_*$ small, and by the derivative error in the area term. This proves (S13) for the new scale.

The proof of (S14)–(S15) now applies with the new $T_y$. For detail, the weight ratio again costs at most $C(1+T_y|y-\xi|)^C e^{\Phi(|y-\xi|)}$ since the ratio of $1+|y|$ and $1+|\xi|$ in either direction is at most $1+|y-\xi|$. In the strip integral for the variable kernel take $|y-\xi|\le (1+|\xi|)/2$, on which the scales are comparable. On the complement use again $C(1+|y-\xi|)^{-8}$, since $|y-\xi|\ge1/2$. Thus
$$
 \|q\|_*\asymp\|q\|_{\mathcal H},\qquad
 \sup_{|w|\le c/T_y}|q(y+w)|
          \le C T_y v_*(y)^{-1}\|q\|_{\mathcal H}.                \tag{U12}
$$
These estimates hold for every finite combination, with the same constants for all the retained directions and arbitrarily many nodes.

## 7. Solving the actual wall system

We now use (U12) on the Hilbert closure of the allowed tests. All constants for the inverse estimates were fixed independently of small $r$ by the choice of starts. Use the same fixed integer $m_{\rm wall}$ for the power in (K9), chosen large enough for the estimates below, and then fix the finite initial calibration order $d_0$. As in kelvin.md we are free to choose the compatible coefficients to that finite order. The angular selection thresholds need not be uniform over $r$: after the finite calibrations, choose $r$ sufficiently small, select the tails and keep those fixed throughout the two contractions and final Brouwer step.

Here are the remaining adjustments to square.md §6.

* The proof there of (K4) in the star norm uses only boundedness of dilation for $1/2\le t\le1$, the exponential gap on the other part of the radial integral and the fixed small complex disk at zero. All hold by the same comparison with $T_y=(1+|y|)^{\alpha_*-1}$ and (U12). For complex arguments use $c\min(R,(1+R)^{1-\alpha_*})$ in the inverted variables. Take $\delta_Y=c r/[R(1+R)^{\alpha_*}]$ in (K5). This changes the polynomial losses only, which are absorbed by the same exponentials. Physical displacement bounds, shell estimates and the finite low subtraction are unchanged in order.
* Take as the exact low subspace **all** polynomials through degree two together with $u^2s,s^3$. These last two are already allowed: their degree-four harmonics are even in $u$ and therefore orthogonal to every invariant odd-in-$a$ harmonic. They do not add exceptional moments in (U8). The true real pressure is $Y_1$ through degree two on the low graph. Its homogeneous cubic term is odd in $Y_1$ since the two added tests span precisely the even-in-$u$ degree-four harmonics odd in $a$. The lower regular spherical contribution here is obtained from $au$ times a radial factor and is odd in $u$ in its normal derivative. Thus the wall factor in (K13) is
$$
             Q_p(Y)=Y_1+Y_1 A_{2,p}(Y)+O(|Y|^4)
$$
with $A_{2,p}$ homogeneous quadratic. Use fixed $C^4$ pressure control to bound coefficient differences and the differences of remainders with this fourth-order weight by $C r^{m_{\rm wall}-J}\|p-p'\|_{\mathcal H}$, selecting $J$ before $m_{\rm wall}$. For $Y=r\xi/R^2$ the error multiplier after replacing $Q_p/r$ by $\xi_1/R^2$ in (K13) is bounded by
$$
 C(r^2|\xi_1|^4+r^3|\xi_1|^3) R^{B-5} e^{-2\Psi(R)}
                     \le C' r^2 v_*(\xi)^2 .
$$
Indeed for $R\ge1$ divide by $v_*^2$ to get at most $C R^{-2}(r^2+r^3 T_\xi)$ and use $\alpha_*<3$. At $R<1$ use $B\ge8$. The difference estimate has the same domination. For the low equations away from the graph the tests are of bounded degree at most three and the earlier argument using the remaining exponential applies. The continuity proof uses the continuous fourth-order pressure remainder.

Thus (K10) on the full system still has precisely the small Lipschitz errors needed in §6 of kelvin.md. Each selected pole is the **actual** fixed point functional $r\partial_x\Re U_A$ by §5 of lattice.md. The spectral, imaginary-pressure and complex-prefix coordinates are retained in the finite ball. The positivity on $\mathcal C$ and the strict failed reflected-wall test persist under the small displacement. This completes the construction by the two contractions followed by Brouwer, with all constraints on one true solution. It also explains why the countably many late starts do not assert a joint compact family of solutions if the starts themselves are required to decrease. No fixed finite or infinite analytic system on a different body is inserted for missing earlier indices.
