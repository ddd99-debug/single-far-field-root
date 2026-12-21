# Two common graphs continue the physical data through the missing sector

## N1. A smaller sector suffices

Use E, A, B and M. We prove the following strengthening of M using the analytic algebra in X.

**Theorem N.** The equivalence in M holds with the wide-sector hypothesis of G2 replaced by (B1) and its full power asymptotics on smaller products. Thus the positive arm need have angular half-width only **strictly larger than $\pi/2$** in $u$, with a fixed complex strip in the circular variable. The true field and its characteristic data then initially need only the corresponding half-width strictly larger than $3\pi/4$. All other assumptions of M remain. Condition 2 is the bounded single-valued extension on the entire punctured disk times a fixed angular strip. Single-valuedness without that boundedness is not asserted to suffice. In particular the first phase has positive degree-two coefficient and the angular Wronskian has a simple real zero. Under these assumptions a positive arm genuinely nonanalytic at the edge rules out every smooth matching completion.

The hypothesis on $u$ approaches the angles of the tangent disk in (NC1). We do not replace the strict inequality by that disk and do not deduce the fixed complex strip from smooth physical matching. The proof needs the two real negative arms to be common on an open collar, as would be necessary in a match. It then continues the characteristic data through a fixed number of additional sectors. This uses the two phases together. The characteristic data of an arbitrary log-free solution on a single given wall are not asserted to extend this far.

Here is a local version. Suppose $W_i,f_i$ in (M1) are initially holomorphic on independent characteristic sectors of half-width
$$
                         T_0>3\pi/4                            \tag{N1}
$$
and for the angle near $\theta_*$ where $c_1\ne0,\ \omega=0,\ \omega'\ne0$. Assume the power asymptotics of (M1)–(M2) and both common negative arms in addition to the exposed arms. Then the data admit an angular neighborhood, possibly smaller, and **full disks** in the two characteristic variables near zero. We prove this first. In the setting of the theorem, angular propagation to the whole edge then follows separately.

We may reduce $T_0$ to $3\pi/4+\sigma$ with $\sigma>0$ small, retaining a fixed margin to the initial sectors. Write $y=\theta-\theta_*$. The angular disks below are in $y$. The required asymptotic and strip bounds follow from B3 and (A6) under the hypotheses of Theorem N. As in M, the components of the actual exterior field are first taken on the real slice and analytically continued.

## N2. Uniform local geometry for further continuation

Consider a ray with argument $\gamma$ between $3\pi/4$ and $5\pi/4+\sigma/4$ along which $f_i$ are already available in an open sector. For $z$ near the ray the two target graphs have
$$
                w\simeq iz,\qquad w\simeq -iz .
$$
For the first use the mark $\arg z-3\pi/2$, for the second $\arg z-\pi/2$. Both $w$ marks stay in the **initial** sectors with a fixed margin on the whole stated range. By the root and identity arguments in M2, $W_1$ and $W_2$ vanish on both graphs, initially near $\gamma=3\pi/4$ and then wherever the continuation has reached. Indeed the first graph starts on the physical negative arm and the second continues from the exposed arm. The same reasoning holds on the lower range by conjugation, or by using the opposite marks. The two graphs are simple for $W_1$. At each, the ratio of $w$ derivatives of component two to component one is
$$
      m_\pm(z)=m\mp\frac{i z^2\omega'}{12b^2 c_1^2}+O(z^3),
                 \qquad m=c_2/c_1,                              \tag{N2}
$$
by the calculation of (M3) on a single sheet. In particular these ratios are distinct for small nonzero $z$ on an angular neighborhood of $y=0$.

Fix $z_0$ on the ray with small radius. Use
$$
 \begin{split}
 a&=\frac{z_0}{2b+z_0},\qquad \varepsilon=a^2,\qquad
 z=z_0\left(1+\frac{\zeta}{1-a\zeta}\right),\qquad
 w=z_0\frac{\eta}{1-a\eta},\\
 U_i(\zeta,\eta,y)&=W_i(z,w,\theta_*+y)/z_0^2 .
 \end{split}                                                    \tag{N3}
$$
Indeed
$$
  2b+z+w=\frac{(2b+z_0)(1-\varepsilon\zeta\eta)}
                    {(1-a\zeta)(1-a\eta)}.
$$
Consequently (M1) yields
$$
 \begin{split}
 \partial_\zeta\partial_\eta U_i
  +\varepsilon (1-\varepsilon\zeta\eta)^{-2}\partial_y^2 U_i
  +\varepsilon V U_i&=0,\\
 V&=\frac{1}{4(1-\varepsilon\zeta\eta)^2}
           +\frac{(2b+z_0)^2}{4(1-a\zeta)^2(1-a\eta)^2}.
 \end{split}                                                     \tag{N4}
$$
Here $z_0=2ba/(1-a)$ when $a$ is used as an independent parameter.

Choose disjoint fixed disks $\mathcal D_\pm$ about $\pm i$ of radius $\rho>0$ sufficiently small depending on the retained sector margin. Their radial segments from zero in $\eta$, and slightly larger disks, remain in the known $w$ sectors in (N3). Thus
$$
            G_i(\eta,y)=U_i(0,\eta,y)
$$
are known on this set, including limiting values at zero, with uniform bounds for fixed numbers of derivatives on smaller sets. For example the characteristic data have power asymptotics with differentiated estimates on closed subsectors. Formula (M1) and these estimates give the same bounds for fixed derivatives in $\eta$ down to zero. For the first derivative differentiate the endpoint of the second characteristic integral, using bounded angular derivatives on smaller disks. The remainder after polynomial subtraction follows the same way, using the corresponding expansion of $f_i'$.

The leading common geometry gives a decomposition
$$
 \begin{split}
 B_a(\zeta,\eta)&=\tfrac12\left[
     \left(1+\frac{\zeta}{1-a\zeta}\right)^2+
                           \left(\frac{\eta}{1-a\eta}\right)^2\right],\\
 G_i(\eta)&=c_i B_a(0,\eta)+\varepsilon E_i(\eta).
 \end{split}                                                     \tag{N5}
$$
There is no cubic term in (M2). As $z_0\to0$, the $E_i$ with their first $\eta$ derivatives converge uniformly in smaller products to $D_i(0,\eta)$, where the notation $D_i$ in this chapter is for the quartic polynomial
$$
 D_i(\zeta,\eta)=4b^2\left[
 -\tfrac1{24}(L_0 c_i)(1+\zeta)\eta((1+\zeta)^2+\eta^2)
       +h_3 c_i((1+\zeta)^4+\eta^4)\right].                     \tag{N6}
$$
We will use $a,E_i$ as independent nearby parameters in a local analytic map. No analyticity of the actual dependence $E_i$ on $a$ at zero is assumed.

## N3. Unknown characteristic data and exact division

Let $l>0$ be sufficiently small compared with $\rho$ and let $d>0$ be sufficiently small compared with the available angular radius. The choices of $l$ below can be made **independent of how small $d$ is**, for $d$ below a fixed upper bound. Constants controlling the permissible $|a|$ may depend on $d$. Work in $\mathcal B$ of X with $A$ fixed, for example $A=1/16$. Let $\mathcal B_0$ be the closed subspace of functions vanishing on $\zeta=0$ and $\Pi_0 f=f-f(0,y)$.

For unknowns $F,V_0\in\mathcal B_0$ prescribe
$$
 \begin{split}
 H_1(\zeta)&=G_1(0)+F(\zeta),\\
 H_2(\zeta)&=G_2(0)+m F(\zeta)+\varepsilon V_0(\zeta),
                   \qquad U_i(\zeta,0)=H_i(\zeta).
 \end{split}                                                     \tag{N7}
$$
The products here are ordinary. With $\widehat U_i=T_\eta^{-1}U_i$ solve
$$
 \widehat U_i(\eta)=H_i+\int_0^\eta \left[
   T_h^{-1}G_i'(h)
       -\varepsilon\mathcal J_h\big((T_h^{-1}V(\cdot,h))
                                 *_h\widehat U_i(h)\big)\right]dh .
                                                                    \tag{N8}
$$
Here $G_i'$ denotes the $\eta$ derivative. It is constant in the $\zeta$ variable for the operation $T_h^{-1}$. Formula (N8) follows by integrating (N4) in $\zeta$ from zero and conjugating the evolution by $T_\eta$, which solves the angular principal equation. Conversely (N8) constructs actual solutions of (N4) by X6. Differentiation is justified on smaller sets, or first in each triangular coefficient and then by analyticity. The trace at $\zeta=0$ is $G_i$ because $T_\eta$ preserves that trace and the transformed primitive has zero trace.

All operations in (N8) are bounded in $\mathcal B$ by X, uniformly on the disks and their radial segments. For $E_i$ take the supremum norms of the functions and their first derivatives in $\eta$ on the closed slightly enlarged $\eta$ regions with an angular disk of radius $>2e^{4\sqrt A}d$. Use the space of continuous functions with these continuous derivatives, holomorphic on the interiors and with common limiting values at zero. Keep the angular disk and sector margins for (N5). For the known coefficient $V$ in (N4) and the $G_i'$ use X6. Successive substitutions in (N8) converge by the Volterra bound $C^j|\eta|^j/j!$, hence give holomorphic dependence on $F,V_0,a,E_i$ as well as holomorphy in $\eta$ in each disk.

On each disk divide by the first phase using the product in X. Determine $\widehat R_\pm$ holomorphic in $\eta$ with values in $\mathcal B$, continuous on the closed disk, and $r_\pm\in\mathcal B$ independent of $\eta$, by
$$
        \widehat U_2=\widehat U_1 *_\eta \widehat R_\pm+r_\pm .
                                                                    \tag{N9}
$$
This is legitimate near the base point $a=0$, $F=F^*$ with
$$
 F^*=\tfrac12 c_1((1+\zeta)^2-1).
$$
Indeed there $\widehat U_1=\tfrac12 c_1((1+\zeta)^2+\eta^2)$. At $l$ small its multiplication differs by $O(l)$ in operator norm from multiplication by $\tfrac12 c_1(1+\eta^2)$. The latter division with a constant remainder has bounded inverse on the indicated disk algebra. Evaluate at the center for the remainder, then divide the difference, using the boundary norm and the maximum principle. Multiplication by $1/c_1$ is bounded by ordinary multiplication in X since $c_1$ is nonzero on the chosen larger angular neighborhood. The small perturbation and then (X4) give a bounded analytic inverse for (N9) near the base point. Here and below the norm of an ordinary analytic multiplier on fixed larger coordinate disks is uniformly bounded as $l,d$ decrease.

At $a=0$ we have $U_2=m U_1$. The first variations with $a$ alone at zero also obey this proportionality since the only linear geometric change in (N5) is parallel and terms in $T_\eta$, the potential correction and the deformation of multiplication start with $\varepsilon$. Thus the map
$$
     \mathcal C_\pm(F,V_0,a,E_1,E_2)=\varepsilon^{-1}\Pi_0 r_\pm
                                                                    \tag{N10}
$$
is holomorphic including at zero by power series division in $a$. This holds for all nearby values of the other arguments.

For the **actual** $G_i$, if (N10) vanishes then $r_\pm=0$. Indeed at $\zeta=0$ the transformed product is the ordinary product, the two actual $G_i$ have a common simple first-phase root in each disk, and (N9) evaluated there gives $r_\pm(0,y)=0$. This is the only initial compatibility needed for this inference. Applying $T_\eta$ to (N9) now gives $U_2=U_1 R_\pm$ with $R_\pm=T_\eta\widehat R_\pm$ holomorphic in smaller products. The first phase has a simple root in each disk for sufficiently small $|\zeta|$ by closeness to (N5) and the interior bounds of X6. Thus (N10) supplies the actual two common graph identities.

## N4. The two residuals have an invertible derivative

Put $E_i^*(\eta)=D_i(0,\eta)$. We claim $\mathcal C_\pm=0$ at
$$
          (F,V_0,a,E_1,E_2)=(F^*,0,0,E_1^*,E_2^*)
$$
and compute the derivative in the two unknowns there. The calculation can be done in actual functions on smaller products, because the Taylor coefficients in (N10) are already known to be $\mathcal B$-valued and identities of germs determine them.

For checking the value and the derivative at $a=0$ follow the path
$$
  E_i=E_i^*,\quad V_0=0,\qquad
  F=c_1(B_a(\zeta,0)-B_a(0,0))
                +\varepsilon(D_1(\zeta,0)-D_1(0,0)).
$$
Along it
$$
         U_i=c_i B_a+\varepsilon D_i+O(a^3).                  \tag{N11}
$$
Indeed (N7) has the prescribed expansion since $D_2(\zeta,0)=mD_1(\zeta,0)$. The expansion agrees on the other axis by (N5). Substitution in (N4) gives equality through order two in $a$ by (N6) or directly by the differential equation of (M2). The two-axis integral recursion determines these coefficients uniquely. In particular
$$
 D_2-m D_1=-\frac{\omega'}{6 c_1}
                (1+\zeta)\eta\big((1+\zeta)^2+\eta^2\big).
$$
This difference vanishes on both leading roots $\eta=\pm i(1+\zeta)$. Applying $T_\eta$ to (N9) and evaluating at the actual first-phase roots along this path gives
$$
             (T_\eta r_\pm)|_{\text{root}}=U_2|_{\text{root}}.
$$
Since $r_\pm=O(\varepsilon)$, its coefficient at order $\varepsilon$ on the left is unchanged by $T_\eta$ and is independent of $\eta$. By (N11) this coefficient is zero. This proves the claim on the value, and also $r_\pm=O(a^3)$ along the path.

For the derivative let $\delta F=h,\ \delta V_0=v$, both in $\mathcal B_0$. Varying (N4) and (N7) at fixed $a,E_i$ gives
$$
 \begin{split}
 \delta U_1 &= h-\varepsilon\eta J L_* h+O(a^3),\\
 \delta U_2 &= m h+\varepsilon(v-\eta J L_*(m h))+O(a^3),
              \qquad L_*=\partial_y^2+\tfrac14+b^2 .
 \end{split}                                                     \tag{N12}
$$
In fact the variations have zero trace at $\zeta=0$ and the two-axis integral equation gives exactly these orders. By (N11) the derivative ratio at the perturbed first-phase roots, evaluated on the base path, is
$$
 \frac{\partial_\eta U_2}{\partial_\eta U_1}\bigg|_{\text{root}}
     =m\mp i\varepsilon\frac{(1+\zeta)^2\omega'}{3c_1^2}
                                  +O(a^3).
$$
This also follows directly by differentiating $D_2-mD_1$ above. The derivative of $U_2$ evaluated at the moving first-phase root is
$\delta U_2-(\partial_\eta U_2/\partial_\eta U_1)\delta U_1$ there. Differentiating the left side $(T_\eta r_\pm)|_{\text{root}}$ gives $\delta r_\pm$ through order two, because $r_\pm=O(a^3)$ along the path and $\delta r_\pm=O(\varepsilon)$. Thus (N12) gives
$$
 \mathrm d_{F,V_0}\mathcal C_\pm[h,v]
    =v\ \pm i\left[
           \frac{(1+\zeta)^2\omega'}{3c_1^2}\,h
       -(1+\zeta)J\big(m''h+2m'\partial_y h\big)
                     \right].                                   \tag{N13}
$$
Every displayed term has zero $\zeta=0$ trace so the projection in (N10) leaves it unchanged.

The sum in (N13) determines $v$. In the difference, the first multiplier has bounded inverse since $\omega'(\theta_*)\ne0$ and $c_1(\theta_*)\ne0$. Its norm and inverse norm are uniformly bounded for small $l,d$. We have $m'(\theta_*)=0$, so the norm of the multiplier $m'$ in $\mathcal B$ is $O(d)$ and that of $m''$ is $O(1)$ by the larger initial angular disk and (X2). Since $J$ commutes with multiplication by functions of $y$ only, (X3) gives
$$
              \|J(m''h+2m'\partial_y h)\|\le C l\|h\| .
$$
This is the estimate uniform as $d$ decreases. Ordinary multiplication in (X4) has constant independent of $d,l$ directly from its proof at $q=0$. Choose $l$ sufficiently small, depending on the initial coefficients and $\rho$ but independent of subsequent angular reductions. A Neumann series proves invertibility of (N13) on $\mathcal B_0^2$.

It follows by the analytic implicit function theorem that (N10) is solvable for $F,V_0$ near $F^*,0$ for all parameters near the base point. By (N5) this includes the actual initial data for all sufficiently small radii of $z_0$. The neighborhoods may be chosen at each step after $d$ is fixed. In particular the resulting $H_i$ are bounded on $|\zeta|<l/4$, $|y|<d/4$. They have the two common graphs by (N9)–(N10). All these operations kept the full potential and the full angular equation.

## N5. Identification with the physical data and uniform continuation

The data just obtained are new holomorphic functions on a fixed relative disk, constructed using an axis trace of the physical solution. They coincide with the physical germs at its center. To prove this, compare any two analytic-in-$\zeta$ solutions of (N4) with the same $G_i$ on the radial regions, each with two common simple-root graphs near the initial ones. At degree zero in $\zeta$ they agree. If they agree through order $j-1$, $j\ge1$, then the differences at order $j$ are constants $b_i(y)$ in $\eta$, since their $\eta$ derivatives are determined by (N4). The constants are the same on the two regions since each solution has one trace at $\eta=0$. The differences in the first-phase root positions then have coefficient $-b_1/\partial_\eta G_1$ at order $j$. The second-phase equations give
$$
       b_2=\left(\partial_\eta G_2/\partial_\eta G_1\right)b_1
             \quad\hbox{at both initial roots}.
$$
The two ratios are distinct by (N2) for the actual $z_0\ne0$. Thus $b_1=b_2=0$. This proves equality of the analytic germs. In particular it applies to the original solution on any existing neighborhood of the ray. This identification does not require that the original solution already have a norm bound on the larger $\zeta$ disk.

By (N3), (N7) the physical $f_i$ now continue to
$$
              |z-z_0|<\delta |z_0|,\qquad |y|<d/4
                                                                    \tag{N14}
$$
with $|f_i|\le C|z_0|^2$, for some $\delta>0$ independent of the reductions of $d$. For instance one can take a sufficiently small fixed multiple of $l$. Here we used $W_i(z,0)=f_i(z)$ and the normalization by $z_0^2$. Vary $z_0$ along the ray. The disks glue by the identity theorem since any two that overlap also overlap along the ray. Work on the argument covering when there are other earlier marks of the same planar numbers.

All power asymptotics are retained on smaller disks in (N14). To see this, in the scaled coordinate $(z-z_0)/z_0$ an inner disk of some fixed radius belongs to the old sector around the ray. For a truncation $P_M$ of the old power series, $f_i-P_M$ there has size $O_M(|z_0|^{M+1/2})$. On a disk up to, for instance, $3\delta/4$ the bound is $O_M(|z_0|^2)$. The three-circle inequality between these disks gives a bound with exponent at least $2+\nu(M-2)$ on the disk of radius $\delta/2$, for some fixed $\nu>0$. The inner radius and $\nu$ may be chosen independent of $M$ by the fixed-sector asymptotics. Taking $M$ large compared with the desired order proves the original expansion to that order on the new smaller disk. Angular and scaled derivatives follow on further smaller sets by Cauchy estimates. The estimates are uniform in $y$ on a fixed smaller disk.

Reconstruct $W_i$ by (M1) on the enlarged sectors. This is justified by the double integral series on smaller angular disks, using the same two factorials as in X6, with coefficients now $L(s,h)$ independent of the angular variable. The old fields agree by uniqueness in (M1). The joint power expansions follow by inserting the finite series and estimating the remainder using the same convergent construction with smaller disks. In particular the simple-root graphs and their two common identities continue by the argument in N2. The radius permitted in $z,w$ may be reduced at each step.

We may now increase the center angle $\gamma$ by a fixed positive amount below a small multiple of $\delta$, retaining margins on both sides of the ray. The size of this increment is independent of the reductions of $d$, by (N13). The target $\eta$ disks lie inside the initial $w$ sectors with a fixed margin all the way from $3\pi/4$ to $5\pi/4+\sigma/4$. A **finite** number of steps gives half-width greater than $5\pi/4$ on both sides. If using conjugation, the reality of either component on the real slice and symmetry in $z,w$ give the required conjugate relation for its data. There remains some positive angular disk and a sufficiently small common radius after these finitely many reductions.

All the hypotheses used in M2–M5 are now available locally in the angle. Those arguments on a complex disk about $\theta_*$ use only angular Cauchy estimates on smaller disks and the simple zero there. In M2 the $w$-disk for the difference can equivalently be supplied by the iterated integral estimate of X6 instead of the periodic Fourier estimate of (A6). Thus both characteristic jumps vanish on a smaller angular disk. Removable singularities and reconstruction as in M6 prove the claimed local continuation.

## N6. Propagation around the circle

We include the elementary propagation step for the angular variable. Suppose $f(z,\theta)$ is bounded and holomorphic on the original sector in $z$ for all $\theta$ in a fixed strip around the real circle. Suppose that near some real $\theta_0$ it already extends to a full $z$ disk. Take angular radii $d_0<D$ about $\theta_0$, the first in this local disk of continuation and the second strictly inside the original strip. For the Taylor coefficients $a_n(z)$ in $\theta-\theta_0$ one has
$$
 |a_n(z)|\le C d_0^{-n}\quad\hbox{in the full small disk},\qquad
 |a_n(z)|\le C D^{-n}\quad\hbox{in the original small sector}.
$$
Choose two rays strictly in the original sector with the complement between them having aperture $\beta<2\pi$. Call its bisector argument $\gamma_*$. On this complementary sector in $|z|<r_0$ use the harmonic function
$$
       B(z)=\frac{(|z|/r_0)^\alpha
                     \cos(\alpha(\arg z-\gamma_*))}
                    {\cos(\alpha\beta/2)},\qquad 0<\alpha<\pi/\beta .
$$
It is nonnegative and at least one on the outer arc. The maximum principle for $\log|a_n|$ gives
$$
        |a_n(z)|\le C D^{-n}\exp(n\log(D/d_0) B(z)).
$$
The vertex presents no difficulty since the coefficients are already continuous there with the stronger bound by approach in the original sector. Thus on a smaller full disk the coefficients obey $C (D')^{-n}$ for any $d_0<D'<D$. Their series enlarges the angular disk of continuation. Apply this to each $f_i$ and advance the real center by a fixed fraction of an initial strip radius. Only finitely many steps are needed for the circle, with agreement by the identity theorem on the common initial sector.

Finally (M1) reconstructs the true analytic field through the whole edge, and the first-phase implicit function argument in M6 gives the analytic positive graph. For the remaining implications one can start directly from condition 2 as strengthened here. Its full-disk boundedness yields removable characteristic data by Cauchy's integral formula on any smaller angular strip, with value zero at the origin by (N1). Reconstruction by (M1) proves condition 3, without requiring any common negative arm. The implication from 3 to 4 follows by the implicit function theorem as in M6. From 4, Theorem A and the analytic continuation of the positive graph give 1. This proves Theorem N. The result identifies a necessary local property of true matches in the stated class. It neither constructs a globally closing analytic buried surface nor excludes the analytic case in general.
