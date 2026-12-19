Run_id: 20261219T040731Z_c76a1c6bd3bc. Statement: Consider two materials as in Lemma 1 on the same axis, $\overline A\subset B$, irradiated by the same specified unit plane, and suppose their complete complex far fields agree. For the case of exactly one lower axial Dirichlet eigenvalue on the shell (counted with multiplicity), take as frozen hypotheses that both pressures are nowhere zero, their phases are strictly monotone on the ordered meridians and their spans have sum less than $2\pi$. Under these hypotheses the following obstructions hold for either real rank of the real shell-mode far transform.
* If each wall admits both determinant signs of Lemma 1 via its own complex rows, the one-lower case is impossible. This includes the paired sphere tests of Lemma 2.
* If either wall alone belongs to the four-lobe class of Lemma 4, the one-lower case is impossible, with the other wall unrestricted subject to the above physical hypotheses. For these fixed four-lobe bodies both determinant signs are also realized by Lemma 1 rows at nearby frequencies apart from a discrete set, equivalently at nearby uniform dilations at fixed frequency apart from a discrete set. No such exception affects the one-wall exclusion.. Proof:
# Lemma 1. Real rows and complex combinations

## statement
Use a nonempty smooth bounded connected rotational material with compact connected embedded one-sided complete wall and connected exterior, meeting the z-axis in open material. Take the sole plane $p=e^{ikz}$ at $k>0$, Dirichlet total $U$, outgoing scattered wave, material-outward normal $\nu$, $b=\nu_z$, and $q=\partial_\nu^+ U$. Work on the axial wall space with full surface measure $d\sigma$, i.e. $|\partial D|dt$ for normalized cumulative area t from south to north. Write $S=C+iJ$ for the single layer with kernel $e^{ik|x-y|}/(4\pi|x-y|)$ and its trace. Put
\[
 M=H+iL=2(\partial_\nu^- S-ikb S),\qquad T=H-I
\]
with H and L the real and imaginary kernels (including the jump in H). A dagger denotes the real Hilbert adjoint, extended linearly. The transpose $M^{\rm tr}=H^\dagger+iL^\dagger$ uses bilinear integration. Let $x+iy$ be q times any unit phase and $d_q=x\wedge y$ where $(x\wedge y)(t,t')=x(t)y(t')-y(t)x(t')$. Brackets on two-point functions integrate bilinearly over $t<t'$ against $d\sigma\,d\sigma'$. For all smooth real test rows $w,u,v$,
\[
 \langle d_q,H^\dagger w\wedge L^\dagger w\rangle
    =|\int w Lq\,d\sigma|^2,\qquad
 \langle d_q,H^\dagger u\wedge H^\dagger v-L^\dagger u\wedge L^\dagger v\rangle=0. \tag{11-12}
\]
If additionally for one phase $Tx=x$, $Ty=-y$ (the calibrated rank-one reflection hypothesis), then $(\wedge^2T)d_q=-d_q$ and
\[
 \langle d_q,u\wedge v+T^\dagger u\wedge T^\dagger v\rangle=0. \tag{13}
\]
For $F=M^{\rm tr}(u+iv)$, write $d_F=\Re F\wedge\Im F$. Then $\langle d_q,d_F\rangle\ge0$. If the pressure is nowhere zero and has strictly monotone phase with span at most $\pi$, there cannot be two such F with $d_F/(t'-t)$ strictly positive and strictly negative respectively throughout the open triangle.

## proof
The zero extension of U equals $p-Sq$ by the distributional source on the wall and uniqueness of an entire outgoing solution. Thus $Mq=0$ since the interior field $Sq=p$ satisfies $\partial_\nu p=ikb p$. This specifies where the plane is used. A general added wave G leaves $2(\partial_\nu-ikb)G$. Now $Hx=Ly,\ Hy=-Lx$. By symmetry of the product of two alternating forms, the pairing of $x\wedge y$ with $a\wedge b'$ equals $(\int ax)(\int b'y)-(\int ay)(\int b'x)$ using full wall integrals. For the first row this gives $(\int w Ly)^2+(\int w Lx)^2$, and for the second the two determinants coincide because $(Ly,-Lx)$ has the same determinant as $(Lx,Ly)$. The same formula with the reflection gives (13). The identity is unchanged under a constant phase on q since that rotates the two columns with determinant one.

For a complex row the exact expansion is
\[
 d_F= H^\dagger u\wedge L^\dagger u + H^\dagger v\wedge L^\dagger v
     +H^\dagger u\wedge H^\dagger v + L^\dagger u\wedge L^\dagger v .
\]
In particular the last sign is plus, from $-L^\dagger v\wedge L^\dagger u$. The last two terms together are not the difference in (12). For nonnegativity use the separate identity
\[
 4\langle d_q,d_F\rangle=|\int\bar q F|^2-|\int qF|^2,
\]
by expansion, and the second square vanishes. This is the same square difference as in the frozen cross-wall ordered calculation, here applied to a same-wall transpose including the identity. It gives no contradiction without a sign input. A strictly monotone phase of span at most $\pi$ makes $d_q$ strictly of its orientation sign on the open triangle. One of the two indicated determinants would give a strictly negative pairing.

# Lemma 2. Finite low rows on the sphere

## statement
On a sphere centered at the origin use $X=kR$, $\mu=2t-1$, $P_l$ the Legendre polynomials, $j_l,y_l$ the spherical Bessel functions, $h_l=j_l+i y_l$. At any positive root of $j_2$, the test (13) with $u=1,v=t$ divided by $t'-t$ is identically
\[
 \frac{4(X^2+3)}{X^4+3X^2+9}.
\]
In contrast, the kernel in (12) with those same rows vanishes identically there. For all sufficiently large X with $j_1j_2j_3\ne0$, there are two complex rows from the span of $P_0,P_1,P_2$ whose images F in Lemma 1 have opposite strict determinant signs, with $|d_F|/(t'-t)$ bounded below by a positive number depending on X. This applies, for instance, to all sufficiently large positive integer multiples of $\pi$.

## proof
The interior layer on $P_l$ at radius $r<R$ is $ik R^2 h_l(X)j_l(kr)P_l$, by continuity and the unit negative normal jump using $j_l y_l'-j_l' y_l=1/X^2$. Thus for a polynomial w,
\[
 (M^{\rm tr} w)_l=2X^2h_l(X)\{i j_l'(X) w_l+j_l(X)(\mu w)_l\},
\]
where coefficients are Legendre expansion coefficients, by symmetry of the radial multipliers and moving the multiplication to w. Put $A_l=-2X^2 j_l' y_l$, $D_l=2X^2 j_l^2$. At a root of $j_2$ one gets
\[
 T^\dagger 1=A_0-1+D_1\mu,\qquad
 T^\dagger\mu=D_0/3+(A_1-1)\mu.
\]
With $a=X^2,\ G=a^2+3a+9$, the recurrence gives $j_1=Xj_0/3$, $j_0^2=9/G$, $y_0=(a-3)j_0/(3X)$, $y_1=-(2a+3)j_0/(3a)$, so $(A_0,A_1,D_0,D_1)=(2a(a-3),2(2a+3),18a,2a^2)/G$. The normalized kernel equals $1+(A_0-1)(A_1-1)-D_0 D_1/3$ as claimed.

Normalize the bilinear moments of q by $m(f)=\int q f/\int q$. Then
\[
 m(P_l)=i^l h_0/h_l.
\]
Indeed the plane has degree l radial coefficient $(2l+1)i^l j_l(kr)$, the outgoing correction replaces that radial Bessel function by $j_l(kr)-j_l(X)h_l(kr)/h_l(X)$ in the total, and the Wronskian and Legendre norm give the formula and nonzero denominator. In particular $m(\mu)=-1/(1+i/X)$ has positive imaginary part. At $j_2=0$, both H and L transpose rows for $1,t$ are affine, so the kernel in (12) is a constant times $t'-t$. Its pairing must vanish while $\langle d_q,1\wedge t\rangle=|\int q|^2\Im m(t)>0$, proving the vanishing.

When $j_1j_2j_3\ne0$, $M^{\rm tr}$ on degree at most two has three independent images by their successive nonzero leading coefficients from multiplication by $\mu$. Thus its image is the full complex space of degree at most three with $m(F)=0$, by dimension and $Mq=0$. The Bessel recurrence shows the nonvanishing condition at all sufficiently large $X=n\pi$. Set $r=1+\mu$, $\zeta=i/X$. By the explicit outgoing recurrence,
\[
 m(r)=\frac{\zeta}{1+\zeta},\qquad
 m(r^3)=2-\frac{18/5}{1+\zeta}+\frac{2}{1+3\zeta+3\zeta^2}
  -\frac{2/5}{1+6\zeta+15\zeta^2+15\zeta^3}
       =6\zeta^3+O(|\zeta|^4).
\]
One image is $F_+=r-m(r)$ with determinant divided by $r'-r$ equal to $\Im m(r)>0$. For the other take
\[
 F_-=r^3+c r+C_0,\qquad c=(3+i)/X^2,\quad
 C_0=-m(r^3)-c m(r)=(1+3i)/X^3+O(X^{-4}).
\]
For $r<r'$ the determinant divided by $r'-r$ is
\[
 -(\Im c)\,rr'(r+r')-(\Im C_0)(r^2+rr'+r'^2)+\Im(\bar C_0 c).
\]
The first two terms are nonpositive for sufficiently large X and the last is $-8/X^5+O(X^{-6})$. This is uniform up to both endpoints and the diagonal. No truncation of an unknown density is used. The reflection calculation only rules out a short reflected pair of columns at the indicated radii. The last calculation works for either real rank.

# Lemma 3. Range of the two-sign test at a fixed wall

## statement
For every fixed wall as in Lemma 1 there is a discrete exceptional set of positive k (finite on compact intervals) outside which the following holds for either $\epsilon=\pm1$. There is a smooth complex row $w$ such that $F=M^{\rm tr}w$ satisfies
\[
               \epsilon\,d_F(t,t')\ge c(t'-t)\quad(t<t')
\]
for some $c>0$ if and only if $\epsilon\,d_q$ is strictly positive somewhere on the ordered triangle. The implication from a row to a pressure sign requires no frequency exception. These are signs at some ordered pairs and need not hold throughout for the pressure.

## proof
The operator $M(k)$ on complex axial $L^2$ is the identity plus an entire compact family. In fact the real normal jump for $2\partial_\nu^- S$ gives the identity. On the smooth compact two-dimensional surface, $\nu(x)\cdot(x-y)=O(|x-y|^2)$ and the remaining kernels have size $O(1/|x-y|)$ locally uniformly for complex k. The near-diagonal cut at distance h costs $O(h)$ in operator norm by the two Schur integral bounds, and the off-diagonal cut gives analytic compact operators. Both $M-I$ and its transpose gain one Sobolev derivative on smooth walls. To specify the standard pseudodifferential estimate used here, in local coordinates with difference z the cutoff kernels have form $|z|^{-1}$ times a smooth function of base point, $|z|$ and $z/|z|$, smooth to radius zero by the quadratic normal cancellation and the embedding. On a dyadic annulus of radius h the Fourier transform in z after $\beta$ frequency derivatives is bounded by $C_N h^{1+|\beta|}(1+h|\xi|)^{-N}$ by scaling and integration by parts, also after any base derivatives. Summing yields order $-1$ symbol estimates and the usual Sobolev mapping theorem applies. In particular kernel elements and solutions for smooth right sides are smooth by iteration.

At $k=0$ the interior layer of any null vector is harmonic with zero Neumann data and so constant by connectedness. The map to this constant is injective by exterior decaying Dirichlet uniqueness, continuity and the jump. The nullity is one since $M(0)$ is the norm limit of singular operators $M(k)$ at real positive k. Indeed q is nonzero by boundary Cauchy uniqueness and the nondecaying incident wave. As $M(0)$ has index zero, a fixed rank-one operator taking a normalized kernel vector to a cokernel basis vector and killing the orthogonal complement makes the sum invertible at zero. By analytic Fredholm this sum stays invertible outside a discrete set. There the kernel of M has dimension at most one, hence is exactly $\mathbb Cq$ for real positive k. By Fredholm duality the range of $M^{\rm tr}$ consists of all functions with $\int qF=0$ in the bilinear pairing, with smooth solutions for smooth F. This reasoning does not discard material Dirichlet resonances in the proof of the nullity bound, although the discrete exceptional set could include them.

For the necessity, if $\epsilon d_q\le0$ everywhere and is strictly negative somewhere, the strict row contradicts Lemma 1. If $d_q$ vanishes identically, q is a constant phase times a real function. This last case is impossible at positive k. Indeed if $q=\theta h$ with $|\theta|=1$ and h real, the imaginary part of $S h=\bar\theta p$ in the material gives $J h=\Im(\bar\theta p)$ there. The left side extends to an entire solution since $\sin(k|x-y|)/|x-y|$ is entire in the real spatial variables after removing the diagonal value by continuity. Equality extends everywhere, contradicting decay of $J h$ along the unbounded axis. This proves necessity.

For sufficiency first take the positive sign. Pick interior points $t_1<t_3$ where q is nonzero with phase increment $\delta\in(0,\pi)$ modulo $2\pi$. Take $0<\eta<\min(\delta/4,\pi/8)$ and $t_2$ between them sufficiently close to $t_1$ that the local phase increment to $t_2$ has absolute value less than $\eta/2$. Choose a smooth strictly increasing $\phi$ with derivative bounded below by a positive constant, span less than $\pi$, and prescribed values $0,2\eta,\pi-\delta+\eta$ at the three points. If needed decrease $\eta$ first so $\eta<\pi-\delta$. Such a function is obtained by integrating a small positive constant plus two nonnegative interior bumps with adjusted integrals. The arguments of $q e^{i\phi}$ relative to its first value at these points are $0$, a number in $(3\eta/2,5\eta/2)$, and $\pi+\eta$. All three circular gaps are less than $\pi$. Thus the positive cone of the three values is the plane. This property persists for their averages with narrow nonnegative smooth unit-mass bumps. Add nonnegative multiples of these bumps to the constant 1 to form a smooth $a\ge1$ so that $\int q a e^{i\phi}=0$. The function $F=a e^{i\phi}$ has the required lower bound because $\sin s/s$ has positive minimum for $0\le s\le{\rm span}(\phi)<\pi$. For the negative sign use the same construction with $\bar q$ and conjugate the resulting target. Both targets are in the range by the bilinear Fredholm conclusion for q. Smoothness in t gives smooth axial rows on the surface, since near either pole t or $1-t$ equals $\rho^2$ times a smooth positive function of $\rho^2$ in the horizontal radius $\rho$. The area element is $2\pi\rho$ times meridian arclength. This use of the range characterizes when a sign can be achieved and alone gives no universal sign violation.

# Lemma 4. Ordered patches on a connected family of four lobes

## statement
Fix any $k>0$ and integer $m\ge0$. Set $z_j=j(7\pi/8+2\pi m)/k$, $j=0,1,2,3$, and let K be the union of four closed balls of radius a centered at $z_j e_z$. Use connected smooth axial materials D containing their open interiors, with $\bar D$ contained in K together with the radius-h neighborhood of the axial segment from the first to the last center. Require that four fixed small equatorial bands of the respective spheres occur in order on the wall from south to north, with the wall in fixed small neighborhoods of the bands agreeing exactly with the spheres. Assume the legality conditions of Lemma 1. For sufficiently small a, then sufficiently small h depending on a, there are four nonnegative smooth test functions supported on the bands, one per band, with pressure integrals $I_j$ satisfying
\[
  (-1)^j\Re I_j>0,\qquad
  \Im(\bar I_0 I_1)>0,\qquad \Im(\bar I_0 I_2)<0.             \tag{B}
\]
These properties hold for every such material. The family is nonempty, can have longitudinal folds, and requires no uniform derivative estimates in the connecting regions.

## proof
First scatter from the disjoint balls. On the j-th sphere use unit surface coordinates $\theta$ and the scaled pressure $\sigma_j(\theta)=a q_j(z_j e_z+a\theta)$. The zero-extension identity on all four walls gives the following trace equations at $x_i=z_i e_z+a\theta$:
\[
 \sum_j\int_{S^2}\frac{a e^{ik|x_i-z_j e_z-a\omega|}}{4\pi|x_i-z_j e_z-a\omega|}
             \sigma_j(\omega)\,d\omega=p(x_i).
\]
The operator from four copies of $L^2(S^2)$ to four copies of $H^1(S^2)$ differs by $O(a)$ from the direct sum of unit Laplace single layers. Indeed the separated kernels and their first observation derivatives are $O(a)$, and on a diagonal block the difference kernel is $(e^{ika r}-1)/(4\pi r)$, $r=|\theta-\omega|$, with size $O(a)$ and weak tangential derivative $O(a^2)$. The Laplace blocks are isomorphisms in these spaces by their spherical harmonic multipliers $1/(2l+1)$, obtained by matching interior and decaying exterior harmonic powers and the jump. Perturbation of the inverse gives $\sigma_j\to e^{ikz_j}$ in $L^2$, since the right sides converge in $H^1$ to these constants and the constant multiplier is 1. Choose fixed smooth axial unit-integral nonnegative weights in unit equatorial bands, e.g. supported on $|\theta_z|<1/8$. On each actual band use that weight divided by a as the test function, giving integrals tending to $e^{ikz_j}$. These limiting values satisfy (B) strictly, so fix a sufficiently small for strictness.

Here is the passage to the connected bodies at fixed a. As $h\to0$ the zero-extended totals converge weakly in $H^1$ on a common enclosing ball to the zero-extended disjoint-ball total. We include the stability argument because shrinking axial connectors need not lie in small parallel neighborhoods of K. Take a sphere of radius R enclosing all bodies with a fixed free collar and use its outgoing Dirichlet-to-Neumann operator $\Lambda$. For $H^1$ tests v on the ball vanishing in D, the equation for the extended total is
\[
 \int (\nabla U\cdot\nabla\bar v-k^2 U\bar v)
       -\langle \Lambda U,v\rangle_{\partial B_R}
   =\langle\partial_r p-\Lambda p,v\rangle_{\partial B_R}.
\]
Boundary pairings conjugate the second trace. The spherical eigenvalues $k h_l'(kR)/h_l(kR)$ are finite by the Wronskian, with asymptotic $-(l+1)/R+O(1)$ by fixed-argument large-order spherical Hankel asymptotics. Thus $\Lambda:H^{1/2}\to H^{-1/2}$ is bounded and its real form is bounded above by a constant times the squared $L^2$ trace norm. The trace inequality gives coercivity of the real part of the displayed left form after adding a common constant times the squared volume $L^2$ norm.

Any weak $H^1$ limit vanishes in the four open balls. Smooth tests vanishing near K can be made admissible at arbitrarily small $H^1$ cost by multiplying by a cutoff vanishing for $\rho\le2h$, equal to 1 for $\rho\ge\sqrt h$, and affine in $\log\rho$ in between. Its gradient has squared integral $O(1/|\log h|)$ because the three-dimensional radial factor is $\rho$. At the outer sphere trace convergence follows from strong $H^1$ convergence of these tests on the ball. Density for the smooth limiting spheres gives the limit variational equation for all tests vanishing in the four balls. Attaching the outgoing solution outside the enclosing sphere yields uniqueness by the ordinary exterior Dirichlet theorem, also for the disjoint union with connected exterior. If the norms diverged on any sequence, divide first by the $H^1$ norms and apply the same argument to a weakly convergent subsequence with zero limiting right side. Its limit is zero, so strong volume $L^2$ convergence and the coercivity estimate tested on the normalized totals contradict unit norm. Boundedness and the limit equation now prove the asserted convergence.

In particular $q\,dS=(\Delta+k^2)U$ converges distributionally to the pressure measure of the four spheres in the enclosing ball. Each weight has a fixed smooth ambient extension supported in the indicated neighborhood, so the four integrals converge to the ones already proved strict. A sequence argument gives the assertion for all sufficiently small h. Neither pressure traces on moving connectors nor derivatives of those traces are compared.

To construct examples, connect adjacent spherical caps by straight thin axial cylinders of radius $h/4$, rounding their intersections outward within $\rho<h/2$, with h sufficiently small compared with a. In a meridian this rounding can use a smooth maximum of the cylindrical and spherical radii as functions of height near each intersection, equal to their maximum outside an arbitrarily small transition and above it inside. The generating arc is simple from lower to upper pole, smooth and horizontal at the two poles, and its surface bounds a connected material with connected exterior. In straight connecting regions separated from K one may introduce arbitrarily many smooth height reversals within $0<\rho<h/2$. For instance on a small subarc make $\rho$ strictly increasing with the original height parameter on a smaller interval, then vary the height by a small supported oscillation there with derivative below $-1$ somewhere. Keep the altered heights within that smaller interval and the rest of the curve unchanged outside the subarc, with the radius adjustment tapered off smoothly. Strict radial increase prevents self-intersection there and interpolation of these changes gives an isotopy. These shapes preserve all required bands and their order. 

# Theorem. Two-sign certificates and a one-material exclusion for either real rank

## statement
Consider two materials as in Lemma 1 on the same axis, $\overline A\subset B$, irradiated by the same specified unit plane, and suppose their complete complex far fields agree. For the case of exactly one lower axial Dirichlet eigenvalue on the shell (counted with multiplicity), take as frozen hypotheses that both pressures are nowhere zero, their phases are strictly monotone on the ordered meridians and their spans have sum less than $2\pi$. Under these hypotheses the following obstructions hold for either real rank of the real shell-mode far transform.
* If each wall admits both determinant signs of Lemma 1 via its own complex rows, the one-lower case is impossible. This includes the paired sphere tests of Lemma 2.
* If either wall alone belongs to the four-lobe class of Lemma 4, the one-lower case is impossible, with the other wall unrestricted subject to the above physical hypotheses. For these fixed four-lobe bodies both determinant signs are also realized by Lemma 1 rows at nearby frequencies apart from a discrete set, equivalently at nearby uniform dilations at fixed frequency apart from a discrete set. No such exception affects the one-wall exclusion.

## proof
The span sum forces a short wall, so the first assertion follows from Lemma 1, without identifying it in advance. For Lemma 4 the first four inequalities in (B) imply there are four ordered band points with strictly alternating signs of $\Re q$, by nonnegativity of the weights. There are thus at least three distinct zeros between them. If a nonvanishing pressure has strictly monotone phase, three distinct real-part zeros require a phase span at least $2\pi$, impossible here. This needs no information as to which wall is short. Furthermore each imaginary product in (B) is an integral of $d_q$ against nonnegative weights on disjoint ordered bands. Thus both pointwise signs occur. The strict inequalities persist for a fixed smooth material when k varies slightly. Indeed the enclosing-ball variational operator in Lemma 4 is invertible by coercivity up to a compact term and uniqueness, and depends continuously on k in norm by the same spherical asymptotics locally uniform on positive compact frequency intervals (the high-order remainder divided by $1+l$ goes uniformly to zero). Hence totals depend continuously in $H^1$, which suffices for the fixed ambient tests. Lemma 3 now supplies both row signs off its discrete set. Dilation by a positive factor s transports the problem to frequency sk on the undilated body, preserving signs by positive scaling of pressures and area, and conjugating M under pullback by the scaling of the layer and normal derivative. This establishes the fixed-frequency assertion. The arguments require neither existence of any matching example nor any assertion that the constructed materials realize a prescribed shell spectrum.


Use AGENTS.md to verify the above proof for the statement.