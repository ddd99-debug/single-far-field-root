# Nonlinear removal of the entire first reentrant coefficient by a real buried wall

## RP1. What is removed

Use the one-room circular mirror setup of [flow-glue.md](flow-glue.md), the fixed envelope $O$ and the unit incident $e^{iz_{\rm phys}}$. Let $D=A\cap MA$ and let $Y$ be its actual total outgoing Dirichlet field. Its exterior is $G_A\cup G_{MA}$, connected, with angle $\alpha=3\pi/2$ around the crossing circle, and $Y$ is mirror even. These facts and the relation to the actual pressure problem are in K1 of [flow-core.md](flow-core.md). Let $\nu=\pi/\alpha=2/3$. A match forces the entire first singular coefficient $a(\sigma)$ of $Y$ at degree $\nu$ to vanish by F1–F3 of [flow-corner.md](flow-corner.md). We prove a converse control result for this one obstruction, with no projection left on the circle. Removing it is **not sufficient for a match**. This distinction matters since there are further fractional coefficients and the actual open-face equations.

Use $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$, $\sigma=b\theta$ arclength on the rim of radius $b$, and
$$
            u=(\rho-b-x)/\sqrt2,\qquad v=(\rho-b+x)/\sqrt2 .
$$
Here $v$ is solely a transverse coordinate. The buried wall of $A$ is $u=B(v,\sigma)$ for $v<0$, extended by its true exposed arm for $v>0$. Require $B=O(v^3)$, with no imposed rotational symmetry. We vary this graph by adding a real function $h(-v,\sigma)$ supported on $v<0$ in a fixed short collar, with zero jets at zero. Each finite step will be supported at positive distance from zero. We move the mirror buried wall by reflection. The exposed arms are fixed.

Use the conjugations $\widetilde Y=\sqrt{\rho/b}\,Y$, $\widetilde W_\psi=\sqrt{\rho/b}\,W_\psi$, with $W_\psi$ the singular outgoing test of F4, leading coefficient $\psi(\sigma)$ at degree $-\nu$. The choice of the singular representative after conjugation is made precise in RP2. We identify a complex scalar with a real pair and write
$$
    [z,w]=\Im(\bar z w),\qquad
         \mathcal L=1+1/(4b^2)+\partial_\sigma^2 .
$$
In addition to $a$, define complex functions $G,C$ from degrees $2,10/3$ of $\widetilde Y$. Their normalizations are given in (RP.2). Write $\mathcal B\psi$ for the regular coefficient at degree $\nu$ of $\widetilde W_\psi$.

Our fixed low-order tests on these data are the following.

1. $|G|$ is bounded away from zero. The real function $\omega=[G,G']$, prime denoting $\partial_\sigma$, has a nonempty set of zeros and all are simple.
2. On each component $J_i$ between consecutive zeros form the readings
$$
      \ell_i(f)=\int_{J_i}|\omega|^{-4/9} f\,d\sigma .
$$
Require the finite list of real functionals
$$
        k\longmapsto \ell_i\big([G,\mathcal B(G k)+C k]\big)
                      \quad(k\ \text{real smooth})                \tag{RP.1}
$$
to be linearly independent over $\mathbb R$. Equivalently a fixed finite set of real profiles $k_j$ gives a nonsingular square matrix. In RP4 we prove this condition automatically when $C=0$, using outgoing flux, even though the weights in the readings are singular. Thus the condition persists near such data and can also be imposed directly. In particular the second test holds at any actual match satisfying the first test.

**Full first-coefficient control.** Under these open tests, for a sufficiently small starting $\|a\|_2$ there are genuine smooth changes of the buried wall making $a$ identically zero on the whole circle. They can be confined to an arbitrarily chosen fixed collar. More precisely, fix a safe chart with strict margins in the tests, including fixed profiles in (RP.1), and sufficiently many finite bounds for the estimates below. The initial threshold may depend on these bounds, the chart and the margins. A finite number of orders suffices to prescribe these bounds. All fixed $C^m$ motion costs of the selected steps are summable, including ordinary transverse derivatives. By decreasing the threshold one can make the total motion as small as desired through any **prescribed finite** order, choosing the finite bounds accordingly. No prior compactness in every smooth norm of subsequent states is needed. The limit is a legal asymmetric one-room geometry with the same envelope. The only changes to the physical experiment are the actual graph changes. In particular no incoming field, edge data or auxiliary source is added to $Y$.

All statements are local with the specified margins. They do not exhibit a finite starting member under its own threshold or a nonzero lower bound on the size of that neighborhood independent of degenerating geometry. A further consequence at small actual pressure loss is given at the end. We give details of the regularity and the iteration since finite-list real submersion, by itself, would not imply this assertion.

## RP2. Expansions and their angular estimates

Use the wedge chart
$$
       u=X+B(V,\sigma),\qquad v=V+B(X,\sigma),\qquad
               X=r\sin\phi,\quad V=-r\cos\phi,\quad 0<\phi<\alpha .
$$
The chart is invertible in a uniform small tube. Its sides are the actual buried faces, $r=-v$ on $I$. Reflection sends $\phi$ to $\alpha-\phi$. In the physical transverse variables the conjugated equation is
$$
       \left(\Delta_{u,v}+1+\frac{1}{4\rho^2}
                     +\frac{b^2}{\rho^2}\partial_\sigma^2\right)
                                  \widetilde Y=0,
$$
and the same for $\widetilde W_\psi$. The potential and angular coefficient depend on $u,v$ alone. Write $N$ for the outward material normal on $\partial D$ and set $q=\partial_N\widetilde Y$, $q_\psi=\partial_N\widetilde W_\psi$ on $I$. Use the leading terms of the expansions
$$
 \begin{split}
   \widetilde Y
        &= a r^\nu\sin(\nu\phi)+G r^2\sin(2\phi)/2+\cdots
                       +(3/10)C r^{10/3}\sin(10\phi/3)+\cdots,\\
   \widetilde W_\psi
        &= \psi r^{-\nu}\sin(\nu\phi)
                    +(\mathcal B\psi) r^\nu\sin(\nu\phi)+\cdots .
 \end{split}                                                       \tag{RP.2}
$$
Any omitted terms before degree $10/3$ in the first line are forced corrections to the $a$ term. The degree $2$ and $10/3$ terms shown are homogeneous free terms. In particular these definitions make sense also at $a\ne0$.

Fix a small constant $\delta>0$, for example $1/12$. The estimates needed in the sequel are
$$
 \begin{split}
    q&= r\left(G+r^{4/3}C-\tfrac1{12}r^2\mathcal L G
                   +O(r^{2+\delta})\right)
                        + O\big(r^{\nu-1}\|a\|_{C^d}\big),\\
    q_\psi&=\nu r^{-\nu-1}
           \left(\psi+r^{4/3}\mathcal B\psi
                    -\tfrac34 r^2\mathcal L\psi
                    +O(r^{2+\delta}\|\psi\|_{C^d})\right).
 \end{split}                                                       \tag{RP.3}
$$
Here and below $d$ may be increased a fixed finite number of times. These pointwise bounds use only a fixed finite prior. They concern real spatial derivatives, with complex multiplication when fields occur in a bilinear formula.

We specify the estimates at higher angular orders. In a fixed smooth reference chart write $w(y,\sigma)$ for the current change of $B(-y,\sigma)$, $y>0$. Set
$$
       X_m(w)=\max_{i\le j_0,\,j\le m}
                      \|\partial_y^i\partial_\sigma^j w\|_\infty
$$
for a fixed sufficiently large $j_0$. Only boundedly many transverse derivatives are used to estimate any number of angular derivatives. The following form of the estimates will suffice. Let $R\ge1$, and suppose $X_j(w)\le A_j R^j$ at the needed orders and that the fixed finite low bounds hold. Then
$$
 \begin{split}
    \|a\|_{C^m}+\|G\|_{C^m}+\|C\|_{C^m}
                     &\le K_m R^{m+d},\\
    \|\mathcal B\psi\|_{C^m}
                     &\le K_m L R^{m+d}
           \quad\text{if }\|\psi\|_{C^j}\le L A'_j R^j .
 \end{split}                                                       \tag{RP.4}
$$
For the derivative of $a$ under actual graph changes $h$ there is the same estimate
$$
       \|da[h]\|_{C^m}\le K_m L R^{m+d}
                         \quad\text{if }X_j(h)\le L A'_j R^j .    \tag{RP.5}
$$
The constants use only the $A_j,A'_j$ through $m+d$ after increasing $d$, with the fixed low bounds always allowed. Derivatives of order one and two at a **fixed** angular output order have the ordinary finite norm bounds, in particular
$$
       \|d^2a[h,h]\|_{L^2}\le K X_d(h)^2 .                          \tag{RP.6}
$$
They are uniform on the chart with the stated low bounds. We give the proof in detail.

**Pullback and tangential differentiation.** Use the ordinary truncated outgoing exterior form on $G_D$ with a sphere outside the whole construction. Its zero-wall inverse is bounded by exterior uniqueness and Fredholm solvability as in F4. Use the wedge chart near the seam for the pullback and taper to the fixed exterior away from it. In detail on transverse Cartesian variables one can add $w(-V,\sigma)$ to $u$ for $V<0$ and $w(-X,\sigma)$ to $v$ for $X<0$, with the zero extensions on the other signs and a radial cutoff equal to one on a tube larger than the support on the rays. The change is smooth, mirror symmetric and small in $C^1$, hence invertible, fixes the outer truncation, and maps the actual boundaries as prescribed. We use this map for $D$. For the physical single material use its own smooth chart on the two arms with its own normal taper or the graph in $u,v$ near $I$. Smallness and flat joining keep the positives fixed, the original strict half-space signs near the rim by the nonzero first transverse slopes, and the safe margins away from the rim by compactness. One can equivalently taper the change in $u$ on this single material at distance proportional to $|v|$ from the ray using flatness at the joining point. The pulled coefficients of the outgoing form depend smoothly by matrix inversion and multiplication on the first derivatives of the map, so the inverse stays bounded and the first and second variations exist.

For $\widetilde W_\psi$ use a cutoff singular part $\chi(r)r^{-\nu}\sin(\nu\phi)\psi$ in this chart with $\chi=1$ near zero. Divide by $\sqrt{\rho/b}$ for the original field. The difference from the singular part of F4 is $H^1$ up to the edge and has zero side values. Indeed the coordinate change is identity to first order in the transverse variables, and the difference is $O(r^{1-\nu})$ with transverse derivative $O(r^{-\nu})$. Thus the outgoing test is the same by uniqueness. After conjugation the equation of the cutoff term has ordinary $L^2$ residual of norm at most $K\|\psi\|_{H^2}$. To see this, use flat transverse harmonicity, the $O(r^2)$ error in transverse second order coefficients from the chart, $O(r)$ in transverse first order, and bounded longitudinal terms. The mixed second order terms are $O(r^3)$ in Cartesian transverse coordinates. Thus the residual is $O(r^{-\nu})$ times the first two angular derivatives and the function itself, and the cutoff transition is smooth. Subtract this residual by the outgoing zero-wall inverse. This argument also applies differentiated in the graph or the angle with fixed extra orders for the vanishing (use Taylor division at zero). In the finite-energy weak formulation the residual is initially evaluated on interior tests and extended to the zero-wall energy space by density.

One can differentiate the pulled inverse solution in the angle in a smaller tube by the flow of a vector field equal to $\partial_\sigma$ there and cut off in $r$ before leaving the chart. It is tangent to both sides and zero at the outer sphere. Namely pull the same equation back by this flow on the fixed domain. The resulting inverse and right sides are differentiable in the energy formulation. The derivative of the solution in the smaller tube is the required distributional angular derivative. A coefficient differentiated $j$ times uses boundedly many fixed extra transverse orders and angular orders up to $j$ plus one for the first derivatives of $w$. We explain the growth bookkeeping to avoid a loss proportional to $j$ in the exponent. For $j\ge1$, the $j$ angular derivatives of the first spatial derivatives of $w$ cost $O_j(R^{j+1})$ by the displayed hypothesis. In products of many such derivatives one uses interpolation with the **fixed low bound**. The following interpolation gives the fixed total loss.

For an estimate through angular order $m$ choose $m'=m+d_1$ as the total angular order needed including the fixed number of additional steps below. Take a fixed block of transverse and angular derivatives of $w$ containing the derivatives in the maps, operator coefficients, angular flow, scaled estimates and Taylor divisions below. Let $d_2$ cover its angular order, and take $j_0$ larger than its transverse order. This block is bounded independently of $R$ by the low bounds. Through $m'$ more angular derivatives it is bounded by $K_{m'}R^{m'+d_2}$. By the elementary one-variable derivative interpolation on the circle its additional derivatives of orders $j\le m'$ cost $K_{m'}R_*^j$ with $R_*=R^{1+d_2/m'}$. For instance use a fixed finite-difference stencil of order $m'$ at step $R_*^{-1}$ times a small constant and the Taylor remainder. Thus all products with total additional angular order $j$ cost this same power. Smooth compositions and inversions with fixed margins obey the same bound by the chain rule. One occurrence of a block of $h$ or $\psi$ uses at most the extra factor $L R^{d_2}$. This also applies in the fixed cutoff regions. It follows by induction from the differentiated inverse equation that the local energy norms of the angular derivatives of the regular field and the energy correction to the singular field have these bounds through $m'$. For the derivative under $h$ differentiate the same pulled equation once in $h$ first. Only one such block occurs. These estimates leave at most a **fixed** additive exponent in (RP.4)–(RP.5).

**Finite expansion in transverse powers.** In the cylinder $t=-\log r$ multiply the conjugated equation by $r^2$. It becomes
$$
   (\partial_t^2+\partial_\phi^2)F
           =r^2\mathcal P(t,\phi,\sigma,\partial_t,\partial_\phi,
                                               \partial_\sigma)F , \tag{RP.7}
$$
where $F$ denotes either conjugated field and the operator on the right is of order at most two with bounded coefficients expandable to any needed fixed finite order in $r$. This follows from the Cartesian coefficient orders just used, including the smooth angular potential. The coefficients and remainders permit every fixed number of angular differentiations with the bookkeeping above. The side values are zero. For an energy field the cylinder norms of $F,\partial_t F,\partial_\phi F,r\partial_\sigma F$ are bounded in $L^2(dt\,d\phi\,d\sigma)$ by physical energy using the Dirichlet angular Poincaré inequality. This holds also for the regular remainder after the cutoff singular field, with the bounds just proved on the $\sigma$ derivatives.

Here is the finite induction justifying the expansions and the bounds on remainders used in (RP.3). On a half cylinder use the notation weight $\lambda$ for square integrability after multiplication by $e^{\lambda t}$, with the fixed number of derivatives under consideration. Cut off at a finite $t$ when inverting the flat left side. If an energy remainder has right hand side of strictly positive weight $\lambda$ avoiding the symmetric Dirichlet frequencies, it is the sum of the homogeneous modes below that weight and a remainder of weight $\lambda$. This assertion holds with $\sigma$ as parameter in $L^2$ and after differentiation in it. For the proof expand in Dirichlet sines, keeping the mirror-even modes of frequencies $(2j+1)\nu$, $j\ge0$. On the full line the inverse on weight $\lambda$ for each frequency $\mu$ has multiplier
$$
                ((i\xi-\lambda)^2-\mu^2)^{-1}
$$
on the weighted function. Its absolute value times $1+\xi^2+\mu^2$ is uniformly bounded for this fixed weight. The finite cutoff errors use only ordinary strip norms. The difference on the right half cylinder solves the homogeneous flat equation. The growing branch is excluded by energy, and only finitely many decaying branches have exponent below $\lambda$. On a later half cylinder the weighted norm through two derivatives of the faster branches is bounded by the unweighted norm on a preceding unit strip by integration of their exponentials. This also bounds the coefficients of the finitely many extracted modes. For a forcing term of an explicit power $r^p$ one first solves $(\partial_\phi^2+p^2)$ for its angular coefficient with zero side values, whenever $p$ is not a symmetric frequency. Here the only forced powers needed through degree $4$ for the regular field are $\nu+2,\nu+3,4$, and through relative order $2$ for the singular field only $2-\nu$. None is a symmetric frequency. Extra powers beyond the desired weight can be left in the weighted remainder.

For clarity the derivatives used in repeating this argument are available with fixed losses. At the initial weight zero the energy bounds give higher local strip norms of the energy fields by ordinary Dirichlet elliptic estimates on enlarged unit strips, viewing $\sigma$ derivatives on the right when needed. Indeed the transverse second order terms of (RP.7) may first be placed on the left, giving a uniformly elliptic two-dimensional equation with smooth bounded coefficients. The mixed terms use one transverse derivative of an angular derivative and the pure $\sigma$ terms use two angular derivatives. Local $H^2$ follows by the usual difference-quotient boundary estimate for the zero sides. Higher strip orders follow successively by this estimate and the equation, with each increase requiring only a fixed finite number of extra $\sigma$ derivatives and lower transverse orders of right side terms. When differentiating in $\sigma$, the same-order transverse terms with lower angular order are already bounded by induction on angular order. The inhomogeneous term from the singular part after subtraction starts at $r^{2-\nu}$ in (RP.7). Summing on overlapping strips proves the initial weight bounds. At a later weight obtained from the flat inverse the analogous higher strip estimates use the flat equation and right side already known at that weight from the preceding step. One may take finitely many extra starting derivatives and decrease the count at each step. The estimates commute with the pulled graph derivative, using the differentiated equation with known right sides containing one coefficient variation. All these operations respect the product bounds above. The number of steps, extra transverse orders and extra angular orders in this argument is fixed independently of $m$.

For $\widetilde Y$ start with a weight strictly between $\nu$ and $2$, say $3/2$. From (RP.7) the remainder after extracting the leading mode then produces a right side of weight $7/2$. Extract through that weight after subtracting the explicit degree $\nu+2$ forcing solution. The free exponents $2$ and $10/3$ are now included. The next weight $4+\delta$ is below $14/3$ and the right side through this weight adds just the degree $\nu+3$ and $4$ corrections. For $\widetilde W_\psi$ first subtract the cutoff singular term, then take weight $1$ to recover the regular coefficient at $\nu$. Subtracting the forced correction at $2-\nu$ gives a remainder of weight $2-\nu+\delta$. These weights avoid the stated frequencies. The coefficients and remainders are bounded as asserted by the estimates above, using strip Sobolev embedding with extra finite derivatives for the pointwise conormal bounds. The expansion algorithm also proves smooth dependence at the fixed orders in (RP.6). All inverses on the cylinder used here are for fixed coefficients and fixed weights, while the angular and graph derivatives of the input are controlled by the pulled estimates. This proves (RP.2), (RP.4)–(RP.6).

**Calculation of the conormals.** It is convenient to read off particular solutions in $u,v$ before flattening, denoting their polar variables by $\widehat r,\widehat\phi$ with the same orientations. The degree-two term is $-uvG$. Its degree-four correction is
$$
        \frac{uv(u^2+v^2)}{12}\mathcal L G
                     +B_3(u^4-6u^2v^2+v^4)G,\qquad B_3=[v^3]B .
$$
Indeed its Laplacian cancels the degree-two longitudinal term and its two traces cancel those of $-uvG$ through degree four. There is no free symmetric frequency at four. For the singular test the leading term in these coordinates is $\widehat r^{-\nu}\sin(\nu\widehat\phi)\psi$. Its correction at $2-\nu$ is
$$
       \widehat r^{2-\nu}
        \left(-\frac{\sin(\nu\widehat\phi)}{4(1-\nu)}\mathcal L\psi
                      +\nu B_3\cos((2-\nu)\widehat\phi)\psi\right).
$$
The Laplacian checks the first term, and the correction to the first side angle is $-B_3 r^2+O(r^3)$. Since $(2-\nu)\alpha=2\pi$, the second term cancels both side traces. It has zero angular derivative at both flat sides. These expressions composed with the flattening give exactly the forced terms by uniqueness at their orders. The free $10/3$ and regular $\nu$ modes here can equally use the unflattened angles to their first orders.

On $I$ the physical normal has leading term $\partial_u$ with relative correction $O(r^4)$ in that component, $O(r^2)$ in $\partial_v$, and $O(r^3)$ in $\partial_\sigma$. For the leading singular mode the angular shift affects its normal derivative only at relative order $O(r^4)$ because the flat derivative is a cosine and the radial contribution has the extra sine factor. Its $\partial_v$ derivative there is $O(r^{1-\nu})$ before the $O(r^2)$ normal factor. The harmonic corrections at degree four and $2-\nu$ have vanishing normal derivative on the limiting side. Evaluation at $u=B(-r,\sigma)$ gives (RP.3), with the $a$ term and its first two forced corrections included in the last error of the first line. The signs use the material normal pointing into the fluid.

## RP3. Bounds on the regular coefficient of the outgoing test

We will need the following estimates, including the off-diagonal bound. Complex conjugation of data is denoted by a bar.
$$
 \begin{split}
     \|\mathcal B\psi\|_2&\le K\|\psi\|_{H^2},\\
     \|1_J\mathcal B\psi\|_2&\le K_{J,J'}\|\psi\|_2
               \quad(\operatorname{supp}\psi\subset J',\
                            \operatorname{dist}(J,J')>0),\\
     \mathcal B^{\mathsf t}&=\mathcal B,\qquad
       \mathcal B_I=(\mathcal B-\overline{\mathcal B})/(2i)
                             \text{ is bounded on }L^2,\\
     \int_\Gamma \bar\psi\,\mathcal B_I\psi\,d\sigma
                     &=\frac1{16\pi^3}\|F_{W_\psi}\|_{L^2(S^2)}^2>0
                                \quad(0\ne\psi\in L^2).
 \end{split}                                                       \tag{RP.8}
$$
Here $\overline{\mathcal B}\psi=\overline{\mathcal B\bar\psi}$, the transpose is bilinear on smooth tests, and the last line includes the $L^2$ extension. We prove these estimates to justify use of angular densities which need not have one square-integrable derivative.

First
$$
                \|W_\psi\|_{L^2(G_D\cap B_R)}
                     +\|F_{W_\psi}\|_2\le K_R\|\psi\|_2             \tag{RP.9}
$$
for a fixed large ball $B_R$. Use a tangential Fourier multiplier given by a decaying integral so that no ordinary $\sigma$ derivative is charged to $\psi$. Define
$$
        f(t)=\Gamma(\nu)^{-1}\int_0^\infty
                         z^{\nu-1}\exp(-z-t^2/(4z))\,dz .
$$
Here $\Gamma(\nu)$ denotes the gamma integral. Then $f(0)=1$, and
$$
                t^2 f''+(1-2\nu)t f'-t^2 f=0 .
$$
This follows by differentiating and integrating the derivative of $z^{\nu-1}\exp(-z-t^2/(4z))$. For $0<t<1$, $|f(t)-1|+|tf'(t)|\le K t^{2\nu}$ by splitting at $z=t^2$ and using $0<\nu<1$. For $t\ge1$ the function and its fixed scaled derivatives decay exponentially by $z+t^2/(4z)\ge t$ and retaining part of the exponential to bound the powers in the integrals.

For Fourier components $\psi_n e^{in\sigma/b}$ take the cutoff field
$$
       S_\psi=\chi(r)r^{-\nu}\sin(\nu\phi)
           \sum_{n\in\mathbb Z}\psi_n e^{in\sigma/b} f(\lambda_n r),
                   \qquad \lambda_n=(1+n^2/b^2)^{1/2}.
$$
This is written after conjugation. Off the cutoff transition it solves the product equation with transverse Laplacian plus $\partial_\sigma^2-1$. The sum of its $L^2$ norm and that of $r\nabla S_\psi$ in physical volume is bounded by $K\|\psi\|_2$, by orthogonality and $\nu<1$. In the chart the principal divergence coefficients of the actual conjugated equation differ from the product ones by $O(r)$, and the potential is bounded. Indeed before flattening the conjugated equation is in divergence form with $\sigma$ coefficient independent of $\sigma$. After flattening one uses the ordinary volume Jacobian of the chart. This gives a residual of size $K\|\psi\|_2$ in the dual zero-wall energy norm, including the smooth cutoff terms. The outgoing correction has the corresponding energy and far-field bounds. For smooth $\psi$, the difference from the original singular part is of finite energy and has zero side traces by the estimate at small $t$. This proves (RP.9) and defines $W_\psi$ continuously for every $L^2$ input. The construction gives a homogeneous exterior solution away from the edge. If $\psi\ne0$ this solution cannot have zero far field. Indeed vanishing would force $W_\psi=0$ by Rellich and continuation. Then $S_\psi$ would have finite energy. A single nonzero Fourier coefficient contradicts this by its transverse angular energy at zero.

For smooth inputs Green's identity for two singular tests gives $\mathcal B^{\mathsf t}=\mathcal B$, and the flux identity gives
$$
                \pi\Im\int_\Gamma\bar\psi\,\mathcal B\psi
                              =\|F_{W_\psi}\|_2^2/(16\pi^2).
$$
To see the endpoint constants, cut the wedge at radius $r$. The two leading degrees $-\nu,\nu$ give the Wronskian factor $2\nu\int_0^\alpha\sin^2(\nu\phi)\,d\phi=\pi$. Equal degrees cancel in the bilinear Wronskian and the outgoing bilinear sphere term vanishes. The real flux uses $\Im(\overline W_\psi\partial_r W_\psi)$ in the increasing radial direction to equal the outgoing flux. The conjugation removes the cylindrical density and has no skew derivative term. Transverse coefficient errors are $O(r^2)$ after flattening and longitudinal mixed coefficients are $O(r^3)$, giving errors tending to zero even against the leading pair. The other terms from RP2 start at relative order two and $2-2\nu>0$. This verifies the identities, also consistent with (U6) of [flow-rank.md](flow-rank.md). Complex polarization and (RP.9) prove the $L^2$ bound and strict positivity for $\mathcal B_I$ in (RP.8).

For the first estimate of (RP.8), subtract the cutoff singular term of RP2 from $W_\psi$. The remainder is an outgoing energy solution with zero side traces and ordinary $L^2$ source of norm at most $K\|\psi\|_{H^2}$. Its first coefficient is $\mathcal B\psi$. Pair its equation with $W_\eta$ by Green's identity for smooth $\eta$. The edge term is $\pi\int\eta\,\mathcal B\psi$ by the same Wronskian, and the volume pairing is bounded by $K\|\eta\|_2\|\psi\|_{H^2}$ by (RP.9). This proves the estimate. For separated angular sets cut $W_\psi$ off near the edge in an angular neighborhood of $J$ avoiding $J'$, equal to one near $J$ and at small radii. For smooth $\psi$ supported in $J'$ this field has finite energy there since its leading singular term vanishes in that neighborhood. Caccioppoli with zero side traces and a slightly enlarged cutoff bounds its energy by $K\|\psi\|_2$ using (RP.9). The source of the cut field is just the commutator with the cutoff, bounded in $L^2$ by the same quantity since the angular cutoff is smooth in the ambient tube. The preceding Green pairing thus gives the off-diagonal estimate. This proves (RP.8).

## RP4. Why the angular critical points still permit two real controls

We first show that (RP.1) is automatic at $C=0$. Suppose a real linear combination annihilates all the $k$ and put
$$
             f=\sum_i d_i 1_{J_i}|\omega|^{-4/9}
$$
with these real coefficients. This is in $L^2$ since the zeros are simple. The assumption says
$$
          \Im \int \bar G f\,\mathcal B(Gk)=0
                                      \quad(k\text{ real smooth}). \tag{RP.10}
$$
If $f$ were smooth one could take $k=f$ in (RP.10) and use outgoing flux. We prove this limiting step despite the singularities.

Take $k=f_\epsilon$ obtained by smooth cutoffs setting $f$ to zero within angular distance $\epsilon$ of the zeros, unchanged beyond $2\epsilon$. Then $f_\epsilon\to f$ in $L^2$. The imaginary operator $\mathcal B_I$ is bounded on $L^2$ by RP3. For the real operator $\mathcal B_R=(\mathcal B+\overline{\mathcal B})/2$ we show
$$
                    \Im\int\bar G(f-f_\epsilon)
                                \mathcal B_R(G f_\epsilon)\to0 .   \tag{RP.11}
$$
Treat each zero separately in the first factor. The input away from that zero in the second factor costs $o(1)$ by the off-diagonal estimate. For the part near it multiply $G$ by a constant unit phase so $G$ at that zero is positive real. This leaves (RP.11) unchanged. In the local angular coordinate $t$ centered there write $G=A+iB_*$. The condition $\omega=0$ there implies $B_*=O(t^2)$. Include a fixed cutoff in the second factor. The local bounds are
$$
 \begin{split}
    \|A(f-f_\epsilon)\|_2 &\le C\epsilon^{1/18},&
    \|B_*(f-f_\epsilon)\|_2&\le C\epsilon^{2+1/18},\\
    \|A f_\epsilon\|_{H^2}&\le C\epsilon^{-2+1/18},&
    \|B_* f_\epsilon\|_{H^2}&\le C .
 \end{split}
$$
Indeed $f$ has derivatives of order $j$ bounded on the two punctured sides by $C_j |t|^{-4/9-j}$, and the cutoff derivatives have the corresponding inverse powers on their transition. For the last estimate the second derivative near zero is bounded by $C|t|^{-4/9}$ in absolute value. Using the first estimate of (RP.8), both real cross terms comprising the imaginary part in (RP.11) tend to zero. This proves (RP.11). The integral with $f_\epsilon$ in both factors for $\mathcal B_R$ is real by symmetry. Passing to the limit in (RP.10) gives
$$
                    \int \overline{G f}\,\mathcal B_I(G f)=0 .
$$
By (RP.8), $G f=0$ and therefore every $d_i=0$. This proves (RP.1) at $C=0$, including its assertion of finite smooth profile choices by ordinary finite-dimensional linear algebra.

At a physical match $Y$ agrees with the smooth physical $U_A$ up to this rim on the $A$ fluid side by K1 and F3. Its expansion there has no fractional powers through every finite order. Thus $a=C=0$ by (RP.2), comparing along fixed interior rays. At each matching geometry satisfying the first low-order test the second one is therefore automatic. The nonsingularity for fixed profiles is open since after changing variables to fixed intervals the weights have integrable, fixed singular order and continuous remaining factors, and the coefficients depend continuously on the finite chart norms by RP2.

We now solve the limiting linear equation which will be used on the full circle. For real functions $h_0,h_1,h_2$ put
$$
 \begin{split}
     T(h_0,h_1,h_2)={}&G h_0+\mathcal B(G h_1)+C h_1\\
             &-\tfrac1{12}(\mathcal L G) h_2
                         -\tfrac34\mathcal L(G h_2).
 \end{split}                                                       \tag{RP.12}
$$
For any prescribed smooth complex $F$ the equation $T(h_0,h_1,h_2)=F$ has a real smooth linear choice of solution. In fact choose $h_1$ in the span of the finitely many profiles of (RP.1) so that
$$
                    f=-\tfrac23[G,F-\mathcal B(Gh_1)-C h_1]
                                 \quad\text{has all }\ell_i(f)=0 .
$$
Taking the bracket with $G$ of the last two terms of (RP.12) gives
$$
        -\tfrac32\omega h_2'-\tfrac56\omega' h_2 .
$$
This uses $[G,G'']=\omega'$. It remains to solve
$$
                      \omega h_2'+\tfrac59\omega'h_2=f.           \tag{RP.13}
$$
On each interval use
$$
    h_2(\sigma)=|\omega(\sigma)|^{-5/9}
       \int_{\sigma_i}^{\sigma}\operatorname{sgn}\omega\,
                                      |\omega|^{-4/9}f\,d\sigma',
$$
where $\sigma_i$ is its left endpoint and the integrand is evaluated at $\sigma'$. The zero integral on the entire interval permits using the right endpoint instead. Near any zero in a coordinate $t$ with $\omega=t v_0(t)$, $v_0$ real nonzero, both sides give the single expression
$$
      h_2(t)= |v_0(t)|^{-5/9}\int_0^1
              \operatorname{sgn}(v_0(zt))\, z^{-4/9}
                          |v_0(zt)|^{-4/9} f(zt)\,dz .
$$
This is smooth, with the sign fixed by the nonzero $v_0$. Finally the remaining residual is parallel to $G$. Divide its scalar product with $G$ by $|G|^2$ for $h_0$. This proves the assertion, including all directions at the critical angular points.

Denote this solution map by $R_0 F$. On fixed finite orders it has the estimates
$$
        \|R_0 F\|_{C^m}\le K_m\|F\|_{C^{m+d}},
                                                                    \tag{RP.14}
$$
using sufficiently many fixed finite bounds on the geometry. For the growing-order argument use instead
$$
        \|R_0 F\|_{C^m}\le K_m L R^{m+d}
               \quad\text{if }\|F\|_{C^j}\le L A'_j R^j
                          \text{ and }X_j(w)\le A_j R^j .          \tag{RP.15}
$$
Here and below norms of triples mean sums and $d$ is enlarged by a fixed number as needed. Indeed the coefficients of $h_1$ cost at most $K\|F\|_\infty$ and its basis functions are fixed. Apply (RP.4) first to $G$, then to $\mathcal B(G k_j)$, allowing a fixed extra power at each operation. Derivatives of $v_0=\omega/t$ are bounded by derivatives of $\omega$ one order higher, using Taylor division. All smooth scalar compositions on bounded sets with denominators bounded away from zero have the indicated bounds. Explicitly, a coefficient bounded through order zero and with order $m$ bounded by $K_m R^{m+d'}$ costs at most $K'_m R^{j(1+d'/m)}$ at each $j\le m$ for $m\ge1$ by the interpolation used in RP2. Products of derivatives of total order at most $m$ in a composition thus cost at most $K''_m R^{m+d'}$. Products of a fixed number of such functions, or with the linear input, require at most a fixed additional exponent. In the integral formula through a zero the rescaling by $z$ costs at most one and the singular weight is integrable. Away from the zeros use (RP.13) or its integral directly. Compact margins between consecutive simple zeros are fixed. This proves both estimates with a derivative loss independent of $m$.

## RP5. The actual differential and three radial profiles

For $j\in\mathcal J=\{0,4/3,2\}$ choose smooth real compactly supported profiles $H_j$ on $(1,2)$ with
$$
           \int_1^2 t^{-\nu+i}H_j(t)\,dt=\delta_{ij}
                                      \quad(i,j\in\mathcal J) .
$$
They exist by inverting the Gram matrix of these independent real powers against a nonzero nonnegative interior bump. For a real angular triple $h=(h_0,h_1,h_2)$ index its entries in the increasing order of $\mathcal J$, writing $h_{[j]}$ for the corresponding entry. At scale $s$ define a **graph** increment
$$
        (\mathcal H_s h)(r,\sigma)=
            -\frac{\pi}{2\nu}
             \sum_{j\in\mathcal J}s^{\nu-1-j} H_j(r/s) h_{[j]}(\sigma).
                                                                    \tag{RP.16}
$$
In particular $X_m(\mathcal H_s h)\le K_m s^{-j_0-3}\|h\|_{C^m}$. No rapid oscillations are needed in the transverse direction inside this annulus. Let $T_s h=da[\mathcal H_s h]$ be the derivative at the current wall. Then (RP.12) gives its leading angular action, with a quantitative low norm estimate. There exist fixed $\gamma>0$ and finite $D_1$ and $d_1$ such that
$$
       \|(T_s-T)h\|_2
             \le K\big(s^\gamma+s^{-D_1}\|a\|_{C^{d_1}}^{3/4}\big)
                         \|h\|_{C^{d_1}}                          \tag{RP.17}
$$
for all small $s$ and $\|a\|_{C^{d_1}}\le1$, under fixed sufficiently high finite bounds. This smallness on $a$ will be checked during the construction. In addition, under the hypotheses on $w$ in (RP.4), if $\|h\|_{C^j}\le L A'_j R^j$ then
$$
                  \|T_s h\|_{C^m}
                     \le K_m s^{-D_1}L R^{m+d} .                  \tag{RP.18}
$$
This is just (RP.5) and (RP.16) with $D_1\ge j_0+3$. The transverse exponent is independent of the angular order.

We verify (RP.17). By (F6) the actual graph derivative paired bilinearly with a smooth complex $\psi$ is
$$
           \int_\Gamma \psi\,T_s h
                =-\frac2\pi\int(\mathcal H_s h) q\,q_\psi\,dr\,d\sigma.
                                                                    \tag{RP.19}
$$
Indeed the graph displacement along $\partial_u$ has normal projection $N\cdot\partial_u$ and $(N\cdot\partial_u)dS=(\rho/b)\,dr\,d\sigma$ on the buried graph. This density is exactly canceled by the two conjugated normal derivatives since both fields have zero side traces. The factor two uses symmetry of the true $Y$, the outgoing test and the reflected control. The leading coefficient in (RP.2) agrees with (F1) by the identity to first order of the coordinates, or by inserting the expansion there in the leading projected formula.

Substitute (RP.3) into (RP.19). The product after removal of $\nu r^{-\nu}$ has terms at degrees $0,4/3,2$ given by
$$
      G\psi,\qquad G\mathcal B\psi+C\psi,\qquad
                   -(\mathcal L G)\psi/12-3G\mathcal L\psi/4 .
$$
The moments in (RP.16) isolate these columns, and transpose symmetry of $\mathcal B,\mathcal L$ gives precisely (RP.12). Terms from the $O(r^{2+\delta})$ errors and products of two positive degrees not listed cost at most $K s^\delta\|\psi\|_{C^d}\|h\|_\infty$. The $a$ part costs at most $K s^{-4}\|a\|_{C^d}\|\psi\|_{C^d}\|h\|_\infty$, since the unscaled product is bounded by $K r^{-2}\|a\|_{C^d}\|\psi\|_{C^d}$ and the worst scaling in (RP.16) costs $s^{-7/3}$. This gives an $H^{-d-1}$ bound on the difference. By (RP.18) and (RP.4), for each fixed large $K_0$ one also has the $H^{K_0}$ bound
$$
                         K s^{-j_0-3}\|h\|_{C^{K_0+d}}
$$
under sufficiently many fixed finite bounds, taking $R=1$ in these estimates. Interpolate to $L^2$, with high norm exponent $(d+1)/(K_0+d+1)$ by ordinary Fourier Hölder. Choose $K_0$ so large that this exponent is less than $1/4$ and $\delta(1-\text{exponent})-(j_0+3)\text{exponent}>0$. This proves (RP.17) after increasing the fixed integers. No loss in (RP.17) or (RP.18) depends on how many angular frequencies are to be restored.

## RP6. An angular selection rule and arbitrary-order estimates on the same steps

We now show how to use (RP.17) without imposing a fixed angular cutoff on the output. In this part $N\ge2$ is a real frequency bound, distinct from the unit normal of RP2. Frequencies are the integers in $e^{in\sigma/b}$. The integers in each cutoff can be rounded down. Choose a large fixed positive integer $\kappa_*$ and set
$$
                           s=N^{-\kappa_*}.
$$
Fix a further large number $\Lambda$ and allow all triples $h$ of real trigonometric polynomials with angular frequencies $|n|\le N$ and
$$
                           \|h\|_\infty\le N^{-\Lambda}.           \tag{RP.20}
$$
Among these triples minimize
$$
               \|a(w+\mathcal H_s h)\|_2+\|h\|_\infty^2 .           \tag{RP.21}
$$
This is one real finite-dimensional compact selection on the true nonlinear experiment, taking a **full** output norm. The minimum exists by continuity. All trials fit in the chart with the prescribed low-order margins by (RP.16), the polynomial frequency bound and the choice of $\Lambda$ below. No minimization over a set of putative completions is involved.

We prove the following estimate. Assume the fixed low bounds, write $e=\|a(w)\|_2$, and suppose
$$
                     X_j(w)\le A_j N^{2j/3},\qquad
                              e\le N^{-\lambda}.                 \tag{RP.22}
$$
Each assertion at a fixed order will need only finitely many $A_j$. The constants $\kappa_*,\Lambda,\lambda,p$ will be fixed with $\lambda>2p+4$. For every fixed $L>0$ the same minimizer satisfies
$$
          \|a(w+\mathcal H_s h)\|_2+\|h\|_\infty^2
                     \le K_L\big(N^p e^2+N^{-L}\big) .            \tag{RP.23}
$$
This holds for sufficiently large $N$ using fixed bounds and constants depending on $L$. In particular the selection itself will not have to know which higher norms or $L$ will later be used.

**Angular estimates for one linear correction.** Say a quantity has bounds at exponent $\beta<1$ if for each required fixed $j$ its $C^j$ norm is at most $K_j N^{\beta j+P}$, with finite $P$ independent of $j$. We always take $2/3\le\beta<1$. For example $a(w)$ has these bounds at $2/3$ by (RP.4), (RP.22). For such a smooth $F$ and any fixed $m,L'$,
$$
                 \|F\|_{C^m}\le K_m N^{m+2}\|F\|_2
                                            +K_{L',m} N^{-L'} .   \tag{RP.24}
$$
Indeed the terms with $|n|\le N$ satisfy this by Cauchy–Schwarz. The tail is bounded by $K_j N^{m+1-j+\beta j+P}$ using $j>m+1$ integrations by parts and summation. Taking $j$ sufficiently large proves the estimate. For the same reason the tail beyond $N^{\beta'}$ is smaller than any prescribed fixed inverse power in any fixed $C^m$ when $\beta'>\beta$, since its bound is $K_j N^{\beta'(m+1-j)+\beta j+P}$.

At the fixed current state, given $F$ with such bounds choose
$$
                  h_F=\Pi_{\le N^{\beta'}} R_0 F ,
                         \qquad \beta<\beta'<1 ,
$$
where $\Pi$ is sharp Fourier truncation. By (RP.15) the untruncated choice has the same type of bounds at exponent $\beta$, using $R=N^\beta$, $L$ in that estimate of size $N^P$, and increasing the fixed excess exponent. Thus for fixed $L'$ its discarded tail is $O(N^{-L'})$ in all needed low orders. In particular, for one fixed $q_*>0$ independent of $\beta,\beta',P,L'$,
$$
 \begin{split}
     \|h_F\|_{C^{d_1}}&\le K N^{q_*}\|F\|_2+K_{L'}N^{-L'},\\
     \|F-T h_F\|_2&\le K_{L'}N^{-L'} .
 \end{split}                                                       \tag{RP.25}
$$
Use (RP.14), (RP.24) for the first estimate and (RP.8), (RP.12) for the second. Increase $q_*$ so that $\|a\|_{C^{d_1}}\le K N^{q_*}e+K_{L'}N^{-L'}$ as well. In these assertions only the tail constants and thresholds need depend on the number of fixed angular orders used. For $\lambda>q_*+1$ this verifies the smallness required in (RP.17).

Choose $\kappa_*$ with $\kappa_*\gamma>q_*+4$. Require
$$
             \tfrac34(\lambda-q_*)>\kappa_*D_1+q_*+4 .
$$
Then (RP.17), (RP.25) give
$$
              \|F-T_s h_F\|_2
                    \le N^{-1}\|F\|_2+K_{L'}N^{-L'}               \tag{RP.26}
$$
for all sufficiently large $N$. Here any intermediate inverse power used in the discarded tails or the bound on $a$ can be increased before fixing the final $L'$. All constants are uniform on the fixed bounds at these finite orders. The new residual $F-T_s h_F$ has bounds at exponent $\beta'$ with a fixed finite excess, by (RP.18). In detail, the frequency cutoff gives the input $C^j$ bound by $K_j N^{\beta' j+P'}$ with a fixed excess $P'$ from its sup norm and a possible extra mode count. Use $R=N^{\beta'}$ in (RP.18) and absorb $s^{-D_1}$ and the fixed derivative losses in the new excess. This step uses the fact that the support exponent of $s$ in that estimate does **not** grow with angular order.

**Using this correction repeatedly on one linearization.** To prove (RP.23) for fixed $L$, take an integer $L'>L+2$ and $m_*$ larger than $L'+1$. Pick
$$
             2/3=\beta_0<\beta_1<\cdots<\beta_{m_*}<1 .
$$
Start with $F_0=-a(w)$. At each substep use $\beta_i,\beta_{i+1}$ in (RP.26) and put $F_{i+1}=F_i-T_s h_{F_i}$. The geometry, scale and **same** linearization stay fixed. The preceding estimates apply at every substep by finite induction. They use finitely many required orders even if the exponents are close. Thus the sum $h^*=\sum_{i=0}^{m_*-1} h_{F_i}$ has frequencies at most $N$ and satisfies
$$
 \begin{split}
           \|a(w)+T_s h^*\|_2&\le K_{L'} N^{-L'},\\
           \|h^*\|_\infty&\le K_{L'}(N^{q_*}e+N^{-L'+q_*}) .
 \end{split}                                                       \tag{RP.27}
$$
The constants may grow with $L'$ but $q_*$ is fixed. We may take $L'$ as large as necessary.

Fix the finite set of **low** orders used for (RP.14), (RP.17), the test margins, the quadratic estimate (RP.6), and the chart safety. Call their maximum $m_0$, increasing it to cover $j_0,d$. Choose $\Lambda>\kappa_*(j_0+3)+m_0+5$ so that (RP.20) preserves these margins on each trial at sufficiently large $N$. Then require $\lambda>\Lambda+q_*+2$, and $L'$ sufficiently large to ensure (RP.20) for $h^*$ by (RP.27). The ordinary frequency estimate and (RP.16) give
$$
          X_d(\mathcal H_s h^*)\le K N^{\kappa_*(j_0+3)+d+1}
                                                    \|h^*\|_\infty.
$$
Increase $j_0$ if needed **before** these choices for the fixed radial norms used in (RP.6). By Taylor's formula for the actual nonlinear field coefficient, (RP.6) and (RP.27) give (RP.23) for the trial, and hence the minimizer. For instance take
$$
               p=2\big(\kappa_*(j_0+3)+d+q_*+2\big)
$$
and require $\lambda>2p+4$ in addition. In choosing $L'$ use this fixed exponent to absorb the remaining powers in the Taylor and trial costs. The higher derivatives used for the Fourier tails enter only via the growing bounds at exponent $2/3$ in (RP.22). Thus they do not require enlarging $\Lambda$ or $\lambda$ in response to $L'$.

## RP7. Infinite angular resolution and payment in all ordinary orders

Let $N_{j+1}=N_j^{3/2}$, $s_j=N_j^{-\kappa_*}$. Take $w_0=0$ in the reference chart. At step $j$ use the real minimizing triple in (RP.20)–(RP.21) with $w=w_j$ and $N=N_j$, and put
$$
                       w_{j+1}=w_j+\mathcal H_{s_j}h_j.
$$
No linear substep of RP6 changes a material. Each selected increment is implemented on the actual buried face with the current outgoing exterior problem recomputed. If $a$ becomes zero the iteration can stop. Take $N_0$ sufficiently large that the annuli are inside the chosen collar and all test and chart bounds hold initially with margin.

For each fixed $k$ the crude trial constraint, Fourier estimates and (RP.16) give
$$
        X_k(w_j)
             \le C_k\sum_{i<j} N_i^{\kappa_*(j_0+3)+k+1-\Lambda}
             \le A_k N_j^{2k/3} .                                \tag{RP.28}
$$
For the last inequality factor $N_{j-1}^k=N_j^{2k/3}$ out of the sum, leaving a summable negative power independent of $k$. The constants in this rough angular estimate are available for any smooth initial chart, using no improvement from the gains. Through the fixed low orders all changes and all trial segments are small by making $N_0$ sufficiently large. If particular low orders require more than $j_0$ ordinary transverse derivatives, take $\Lambda>\kappa_*(\max(j_0,m_0)+3)+m_0+5$ in the choices above, using the direct cost $C_k s^{-k-3}$ of those derivatives in (RP.16). These margins therefore persist by induction. Only finitely many orders are needed for this step.

Let $e_j=\|a(w_j)\|_2$. First use (RP.23) with one fixed $L>2\lambda+4$ to ensure $e_j\le N_j^{-\lambda}$ for all $j$. Indeed this holds at the start when $e_0\le N_0^{-\lambda}$, and (RP.28) verifies the other bounds of (RP.22) at each stage. Thus
$$
           e_{j+1}+\|h_j\|_\infty^2
                  \le K_L (N_j^{p-2\lambda}+N_j^{-L})
                  \le N_j^{-3\lambda/2}=N_{j+1}^{-\lambda}
$$
for $N_0$ sufficiently large by $\lambda>2p+4$. This only requires the finite starting bounds used in (RP.23) for that one $L$. The trial margins and the initial smallness threshold can be fixed using those bounds.

Now apply (RP.23) with **every fixed** $L$ on this same sequence. Its constants and sufficiently late starting indices can depend on $L$ since (RP.28) is already available and all states satisfy the low bounds and $e_j\le N_j^{-\lambda}$. If $e_j=O(N_j^{-q})$ for some $q\ge\lambda$, take $L>2q$ and obtain
$$
       e_{j+1}=O\big(N_{j+1}^{-(2q-p)/(3/2)}\big),\qquad
            \|h_j\|_\infty=O(N_j^{p/2-q}).
$$
The iteration of $q\mapsto(2q-p)/(3/2)$ tends to infinity since $q>2p$. Hence the selected $\|h_j\|_\infty$ decays faster than every fixed power of $N_j^{-1}$. No uniform decay constants in the order are needed. By (RP.16) and elementary differentiation of the angular polynomials,
$$
            \|\mathcal H_{s_j} h_j\|_{C^k}
                 \le C_k N_j^{\kappa_*(k+3)+k+1}\|h_j\|_\infty .        \tag{RP.29}
$$
These are now summable for every fixed $k$, including ordinary derivatives across the rim after zero extension. The same holds for the tapered ambient realizations, costing at most a further fixed power of $1/s_j$ at each order if used. The limit $w_\infty$ is smooth and has all derivatives zero at the rim. It is in the safe chart, so it preserves the joining, topology, nonempty room, positive asymmetry and all requirements on the two physical materials. The field coefficient is continuous there by RP2, hence $a(w_\infty)=0$ on the complete circle. This proves the asserted restoration.

For a cost with a prescribed finite order $k$ and $0<\epsilon<1$, one may first enlarge $\lambda$ so
$$
                       \kappa_*(k+3)+k+1+p/2<\epsilon\lambda .
$$
For small $e_0>0$ take $N_0=e_0^{-1/\lambda}$ with all required finite bounds fixed. The initial use of (RP.23) through $L>2\lambda+4$ gives $\|h_j\|_\infty\le C N_j^{p/2-\lambda}$. Summing (RP.29) gives
$$
                \sum_j\|\mathcal H_{s_j}h_j\|_{C^k}
                                  \le C_{k,\epsilon}e_0^{1-\epsilon}.
                                                                    \tag{RP.30}
$$
This is for one sequence chosen with these specified finite parameters. That sequence also has all the smooth sums just proved.

## RP8. What the physical pressure loss supplies

For compact smooth families with nondegenerate charts the starting loss $\tau=\sqrt\Phi$ of the original pressure experiment gives
$$
                    \|a\|_2+\|C\|_2
                           \le K_\epsilon\tau^{1-\epsilon}
                                  \qquad(0<\epsilon<1) .           \tag{RP.31}
$$
For this statement take the fixed impedance $i\,\mathrm{Id}$, or the coercive prescriptions in K1 with its stated uniformity. In fact $\|\gamma_\Sigma Y\|_2\le K\tau$ by (K2). We give the extraction since (RP.31) concerns the entire angular functions. For every fixed nonintegral weight avoiding the finite indicial exponents and their integer shifts, (RP.7) gives expansions to that weight with powers and finite log polynomials and bounds in the corresponding strip norms uniformly on the family. To continue the RP2 induction, raise the weight by less than two at each step, avoiding the countable exceptional exponents. Taylor expand the smooth coefficients through more than the finite required order. Each known power forcing with its polynomial in $\log r$ is inverted on the Dirichlet sines. On the complement of a possible resonant sine invert $\partial_\phi^2+p^2$ successively down the polynomial degrees. In the resonant component solve $Q''+2p Q'=P$ in polynomials, with the free constant extracted by the flat inverse argument, since $p>0$. All the strip estimates then use only finite orders for each fixed target weight, as in RP2. Use enough orders for the trace on the fixed ray $\phi=\pi/2$, which is exactly $\Sigma$ in our chart for the true extension. At the two specified degrees the coefficients there are $a\sin(\nu\pi/2)$ and $(3/10)C\sin(5\pi/3)$, with nonzero constants and no other terms at those degrees. The conjugation is included in taking this trace.

Take an annulus $t<r<2t$ and substitute $r=t x$. Its scaled $L^2(dx\,d\sigma)$ norm on the ray is at most $K\tau t^{-1/2}$. At any fixed large weight $P$ as above the remainder is $O(t^P)$ there by the strip bounds. Use duality on the finite list of distinct powers of $x$ times powers of $\log x$ on $(1,2)$. They are independent by the elementary exponential polynomial identity after taking $\log x$. At the two selected degrees there are no logs and the constants are nonzero, so
$$
          \|a\|_2+\|C\|_2
                   \le K_P t^{-10/3}(\tau t^{-1/2}+t^P).
$$
Take $t=\tau^\zeta$ with $0<\zeta<\epsilon/(10/3+1/2)$, then $P$ sufficiently large to prove (RP.31). Only finite prior orders depending on $\epsilon$ are used for this estimate.

Consequently, under the margins of RP1 and the finite bounds needed for (RP.30)–(RP.31), arbitrarily small actual losses permit this full first-coefficient restoration with total $C^k$ motion bounded by $K_{k,\epsilon}\tau^{1-\epsilon}$ for any prescribed fixed $k\ge1$ and $\epsilon>0$ after choosing the two losses of exponent smaller. On the fixed envelope the near-identity motion has a $C^1$ realization controlled by its graph $C^1$ norm, with the shrinking taper as in RP2 using vanishing at the rim. The pulled Robin forms on the same room differ in operator norm by at most a constant times that movement. Hence by the uniform inverse and the unchanged right side, the new $\sqrt\Phi$ is at most $K'_{k,\epsilon}\tau^{1-\epsilon}$. This is an upper bound and **does not imply monotone descent**.

On a compact smooth family approaching a true zero with the stated strict margins on $G$ and its direction critical points, (RP.1) follows at the limit by RP4 and then in a neighborhood by continuity. This gives the applicability of the test there. It cannot be used to infer the existence of such a family. The mechanism supplies a true correction of one entire singular coefficient under finite assumptions, beyond finitely many angular readings. Its proof uses the original field of the intersection with its own outgoing condition and real geometry throughout. It neither controls all remaining degrees nor proves a common zero surface. Status of the CB construction remains OPEN.
