# Only one large root for both phases of one plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the notation and assumptions on a lifted real wall patch in the estimate proved below in the Appendix, with the equation \(F\) real in \(z,r\) and reduced. Then the conclusion at a sufficiently small equivalent-source ball is stronger:
\[
                              n=2m+1.                               \tag{1}
\]
In fact suppose the one measured outgoing germ admits a single-valued continuation to all real points off \(o\), and consider **all** original realizers of that datum. Among the irreducible lifted surfaces of the type in the Appendix carrying such a patch of any of the realizers, there is at most one distinct surface. Here the patch must be on the positive lift. This includes patches on two different parts of the same boundary. We do not conclude that a fixed algebraic surface can have only one bounding real component.

The Appendix gives the full proof of the growth estimate used. The argument below uses two signs of the incident exponent, obtained by conjugating the actual field, without prescribing a second illumination.

## Proof

### Uniform estimates away from the roots

Fix first one surface in the statement, or two in the common continuation assertion. In the first case use the geometric radius in the Appendix, giving punctured real continuation and convergence of (2) there in the notation of the Appendix. In the second case the same convergence follows by expansion at all radii (set the bound in (1) of the Appendix equal to zero). In this case the data are the same at the end and therefore the total obtained by continuation in punctured space agrees on each true fluid off the centre by connectedness after removing a point. Thus in both cases the lifted total in the Appendix vanishes on the real patch of every surface considered. Holomorphic identity on the punctured irreducible lifts gives zero on every such surface for \(r\ne0\).

Use the field itself and the holomorphic reflection of its complex conjugate, meaning the functions \(U(z,r)\) and \(\overline{U(\bar z,\bar r)}\), respectively. Both vanish on those same surfaces. In their expansions for the product by \(r\), the incident terms are \(r p_\sigma e^{\sigma ikd\cdot z}\), \(\sigma=\pm1\), with \(p_+=p_c,p_-=\bar p_c\). Denote the scattered product at \(z=x r^2 v_s+x^{-1}u\) by \(S_\sigma(r)\), keeping the frame and \(x\) fixed. Thus
\[
 S_\sigma(r)=\sum_{\ell\ge0} x^\ell Z_\ell^\sigma(kr)
                       H_\ell^\sigma(v_s+x^{-2}r^{-2}u).
\]
Here \(H_\ell^+=H_\ell,\ H_\ell^-(z)=\overline{H_\ell(\bar z)}\),
\(Z_\ell^+(b)=Z_\ell(b),\ Z_\ell^-(b)=Z_\ell(-b)\), the last identity by the finite Hankel formula. All the estimates in the Appendix for the positive sign apply to the negative sign separately: the signs of \(k\) in the plane and in \(Z_\ell\) change, all coefficients still have zero root growth, and only the unit modulus of the constant incident factor, the possibility of selecting the exponential ray, and bounds using \(|k|\) enter the estimates. In particular no outgoing condition on the conjugate is needed in those estimates.

Use any sufficiently small weighted disk about an eligible null vector, excluding zeros of all finitely many required coefficients for both surfaces and \(d\cdot v=0\). On this same disk the exponential powers \(\gamma=1+2\beta\) in (8) of the Appendix must coincide if there are two surfaces, by the two-sided growth estimate for the same \(M_+(R)\). Thus \(\beta\) is common and a positive integer. The two signs have their own functions \(A_s^\sigma,M_\sigma(R)\) defined just before that estimate. We use \(R=|x|\) and, for each sign, the following estimates on any fixed scale annulus \(c R^\beta\le |r|\le C R^\beta\) with \(0<c<C\):
\[
  \begin{split}
        S_\sigma(r)-A_s^\sigma(x)&=o(M_\sigma(R)),\\
        \partial_r S_\sigma(r)&=o(M_\sigma(R)R^{-\beta}),\\
        S_\sigma(r)-S_\sigma(-r)&=O(M_\sigma(R)R^{-a})
                                      \quad\text{for every }a>0.       \tag{2}
  \end{split}
\]
All are uniform on the smaller disk and for bounded complementary null vectors, with \(2v_s\cdot u=1\). The first follows from the band comparison proving (10) of the Appendix, **before** replacing the scattered sum by minus the plane. Only the scale bounds were used for this comparison with \(A_s\), and the lower growth bound absorbs the low degrees. The second is Cauchy estimation in \(r\) on a slightly enlarged scale annulus, since \(A_s^\sigma\) is independent of \(r\). For the third, the angular argument is even. In the same bands \(N\le\ell\le L\), approximation (9) of the Appendix to the radial factor is even, and its pointwise error costs \(O(e^{-c' N\log R})\) times the band length times \(M_\sigma(R)+e^{o(R^\gamma)}\) by the band bounds. The low degrees are bounded by \(e^{O(N\log R+R^\beta)}\), the high tail by \(O(e^{-R^\gamma})\). These estimates give the last assertion of (2) since \(N=\lfloor R^{\gamma-1/2}\rfloor\) and \(M_\sigma(R)\ge e^{c'' R^\gamma}\).

### Algebraic labels and maximal directions

We give the algebraic details needed to compare even very close roots. Take the finite list of surfaces without repetitions, here of length one or two. For each surface its equation, as a function on the cone, may be taken to define the reduced hypersurface in the application below. As assumed in the statement we count reduced equations.

Over generic frames and \(x\), on \(r\ne0\), all the roots of reduced equations for these distinct surfaces are simple and disjoint. Indeed the map
\[
      (v,u,x,r)\longmapsto (xr^2 v+x^{-1}u,r)
\]
on the null frame variety times \((\mathbb C^*)^2\) is a submersion onto the cone off \(r=0\). At fixed \(r,x\) the complex orthogonal group of determinant one moves the resulting nonisotropic vector through its full two-dimensional quadric, and \(r\) supplies the remaining dimension. The frame variety is smooth irreducible, identified with the complex special orthogonal group by fixing a reference frame and completing using the cross product. Pullbacks of the reduced divisors are generically reduced by the submersion and distinct divisors have no common component. In detail, the inverse images of the singular and pairwise intersection loci have codimension at least two, and locally at every other point of the pullback the defining equation is a coordinate times a unit. Equivalently over the frame function field with \(x\) also generic, the polynomials in \(r\) stripped of powers of \(r\) are squarefree and mutually coprime, by localization and characteristic zero. This also applies to the distinct zero sets alone after taking reduction.

On a generic open set of frames the large roots can be written locally as convergent Laurent series in \(x^{-1/q}\), with \(q\) a common positive integer and with holomorphic coefficients in the frames. To see this directly, exclude zeros of the leading coefficients in \(x\) of the nonzero discriminants and resultants after reduction. On a small simply connected frame neighborhood the roots are then distinct on a full common exterior \(x\)-disk. On its power cover of degree the factorial of the total polynomial degree in \(r\), continuation around the puncture fixes all labels. Polynomial growth and the removable singularity theorem yield the Laurent expansions with locally uniform convergence. The finitely many powers of \(r=0\) do not enter the large labels. The exact change \((v,u)\mapsto(a v,a^{-1}u)\), \(a>0\), substitutes \(ax\) for \(x\), so label neighborhoods may be used all along the compact segment (11) of the Appendix by rescaling, allowing permutations of labels. Leading coefficients nonzero at the central frame remain so uniformly on this segment. We work locally at generic frames and may shrink to avoid zeros of finitely many nonidentically zero leading coefficients.

At a given sign choose the maximizing path in the last part of the Appendix, using the first surface to select the frame and \(x\) on each circle. At those parameters (8) there gives
\[
      |S_\sigma(r_j)|\asymp M_\sigma(R),\qquad
      \frac{r_i}{r_j}
          \exp\{\sigma ik\, d\cdot v_s\,x(r_i^2-r_j^2)\}\longrightarrow1   \tag{3}
\]
for every two large labels on the full list. This uses the common scale and the same \(A_s^\sigma\) for every root. One can include the other surface in the semialgebraic ordering of roots on the path without changing the maximization. The continuity and logarithm argument following (12) of the Appendix thus gives bounded \(x(r_i^2-r_j^2)\) on that path, including pairs from different surfaces.

In fact \(x(r_i^2-r_j^2)\) is bounded on the generic frame neighborhoods as \(x\to\infty\). If some Laurent expansion has a nonzero polar term generically, choose a central frame where its leading coefficient is nonzero. This persists uniformly near its rescaling segment, since the new function is \(a^{-1}\) times the old one at \(ax\). Use a sufficiently small weighted disk and the complement choice in the Appendix, so every smaller-disk frame pair is near that segment. Then for all large \(R\) at least one of the finitely many pairs has diverging modulus along the maximizing path, contrary to simultaneous boundedness. This proves the claim, and all ratios \(r_i/r_j\) approach \(1\) or \(-1\). If distinct labels are identically opposite then (3) already fails at the maximizing choice on such a disk. Identical labels have been excluded by reduction and the submersion argument. Hence for any remaining distinct labels the function
\[
                             D_{ij}=r_i^2/r_j^2-1
\]
is nonzero as a germ and tends to zero. Around a generic frame its absolute value is bounded below by a fixed inverse power of \(|x|\), uniformly when the leading coefficient stays nonzero. These observations about labels apply simultaneously after avoiding the zeros of the finitely many nonzero difference coefficients. A local label that is identically opposite to another remains so in a frame neighborhood by identity, enough for the same contradiction.

### The comparison at relative precision

At the maximizing parameters for sign \(\sigma\), define
\[
             T^\sigma_{ij}=\frac{r_i}{r_j}
                  \exp\{\sigma ik\,d\cdot v_s\,x(r_i^2-r_j^2)\}.
\]
Choose \(\varepsilon=1\) or \(-1\) so \(r_i/(\varepsilon r_j)\to1\). The segment from \(r_i\) to \(\varepsilon r_j\) stays in a fixed enlarged scale annulus for large \(R\), and has length \(O(R^\beta |D_{ij}|)\). By the last two estimates of (2),
\[
   |S_\sigma(r_i)-S_\sigma(r_j)|
              \le o(M_\sigma(R))\,|D_{ij}|+O_a(M_\sigma(R)R^{-a})
\]
for every fixed \(a>0\). Dividing by the second scattered value in modulus, using the exact zeros and (3), gives
\[
                       (T^\sigma_{ij}-1)/D_{ij}\longrightarrow0       \tag{4}
\]
at these maximizing parameters, since \(a\) can be taken larger than the inverse-power exponent for \(D_{ij}\).

The parameters maximizing the two signs need not agree. Nevertheless (4) holds on generic frame neighborhoods, in every argument of \(x\), for each sign. Indeed the exponent is bounded and holomorphic on the local power cover across its puncture by the preceding comparison. The quotient in (4) is meromorphic there. Any nonzero leading term of nonpositive degree in the small parameter, at generic frames, persists on a sufficiently small neighborhood of a rescaling segment: the quotient for the rescaled frame is exactly the quotient at \(ax\), since \(d\cdot v\) scales by \(a\). On a weighted disk sufficiently small for that segment the modulus for at least one pair then stays away from zero on the whole smaller disk at all large radii. This contradicts (4) along the corresponding maximizing path. This argument uses all the labels on the finite cover, so no prescribed choice of an argument for a fractional power is needed. It can be applied on a common neighborhood for the two signs: the finitely many holomorphic coefficients to be tested either vanish identically or are nonzero on a dense open subset. It follows that on a common generic frame the relation (4) holds for both signs along the **same** lifted ray and for the **same** pair of labels.

But then
\[
                   1+D_{ij}=T^+_{ij}T^-_{ij}
                              =(1+o(D_{ij}))(1+o(D_{ij}))
                              =1+o(D_{ij}),
\]
which is impossible. There is at most one distinct large label on the whole list. Each surface contributes at least one, and for a reduced equation contributes \(n-2m\) by the counts and simplicity. This proves the assertions.

## Appendix. Full growth and maximizing estimates

# Integral growth and phase comparison of the large complex roots of a wall

### Estimate

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use one full complex scattered FF4, in coordinates about a proposed centre \(o\). Write \(Q(z)=z\cdot z\) bilinear. Suppose an open part of the real wall off the centre, lifted by the positive root \(r^2=Q(z)\), is a smooth real patch on an irreducible complex algebraic surface in this threefold, given by the following equation in its coordinate ring:
\[
             F(z,r)=r^n+\sum r^p B_{ph}(z)=0.
\]
Here the \(B_{ph}\) are nonzero homogeneous harmonics of degrees \(h\), the indices are nonnegative, \(p+2h<n\), the largest \(h=m\) is positive and occurs only with \(p=0\), and every \(p+h\ge m\). Assume the real patch contains a point regular on the lifted surface. No rotational symmetry is imposed. For null \(v,u\) with \(2v\cdot u=1\) use the monic polynomial in \(r\)
\[
                    F(xr^2 v+x^{-1}u,r),\qquad |x|\to\infty .         \tag{I}
\]
Put \(d_0=n-2m\), \(\beta=m/d_0\).

There is a positive radius depending only on this geometry such that if a compact distribution inside that radius about \(o\) represents the scattered FF4 by its outgoing field, the following statements hold.
1. The outgoing field continues to all of real space off \(o\). One has
\[
      \beta\in\mathbb Z_{>0},\qquad h\le \beta(n-p-2h)
                         \quad\hbox{for every lower term}.             \tag{II}
\]
2. For a generic complex null frame in (I), exactly \(2m\) roots are \(O(|x|^{-1})\). For the others, after division by \(x^\beta\), the limiting roots are contained in one pair \(\{\lambda,-\lambda\}\), \(\lambda\ne0\). Moreover for any two large roots \(r_i,r_j\),
\[
                           r_i^2-r_j^2=O(1/|x|).                      \tag{III}
\]
The scaled offsets \(x(r_j^2-\overline{r^2})\), where the bar here means the arithmetic mean over **all large roots**, have limiting multisets within the two respective sign classes. If \(c_i,c_j\) are any two such limits at that frame and \(s_i,s_j\in\{1,-1\}\) are the respective signs relative to \(\lambda\), then
\[
                      \exp(ik\,d\cdot v\,(c_i-c_j))=s_i s_j.           \tag{IV}
\]
Generic here allows removal of proper algebraic subsets of the frame variety, in particular \(d\cdot v=0\). Limits are multiset limits over all complex directions to infinity.

These are necessary conditions, not a general solution of the inverse problem. The proof uses a local norm on binary forms and compares the actual incident phases at all roots of (I), including the two signs of a lifted radius. No availability of artificial incident columns is required.

### Proof of estimate

### Expansion and local norms

Assume an equivalent source in a ball of radius \(\epsilon\). The notation \(H_\ell\) below is for scattered harmonic coefficients, unrelated to \(B_{ph}\). We give the details of the local harmonic estimate used here.

**Expansion.** Use \(o=0\) in the coordinates and keep the incident factor \(p_c=e^{ikd\cdot o}\). The outgoing wave of a source supported in a ball of radius \(\epsilon\) is smooth outside its closure. With the same FF4, Rellich gives agreement there near infinity with the physical scattered wave. The separated expansion on spheres \(R>\epsilon\) is
\(\sum_{\ell,m} a_{\ell m} h_\ell^{(1)}(kR)Y_{\ell m}(\omega)\)
with area-orthonormal spherical harmonics. Set
\[
 H_\ell(z)=\frac{-i(2\ell-1)!!}{k^{\ell+1}}\sum_m a_{\ell m}\mathcal Y_{\ell m}(z),
 \quad
 Z_\ell(b)=\frac{i b^{\ell+1}h_\ell^{(1)}(b)}{(2\ell-1)!!},
\]
using their solid harmonic extensions and \((-1)!!=1\). The finite Hankel formula gives
\[
 Z_\ell(b)=e^{ib}\sum_{j=0}^{\ell}
            \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-ib)^j}{j!},
\]
with falling factorials and the empty product one. Thus \(Z_\ell(0)=1\) and \(Z_\ell\to1\) locally uniformly on \(\mathbb C\), by domination by the exponential series. Parseval at every \(R>\epsilon\) gives
\[
                  \limsup_\ell\|H_\ell\|_{L^2(S^2)}^{1/\ell}\le\epsilon.       \tag{1}
\]
On the lift \(r^2=Q(z)\), the product of \(r\) and the total field has expansion
\[
 D(z,r)= r p_c e^{ikd\cdot z}
          +\sum_{\ell=0}^\infty Z_\ell(kr)\,r^{-2\ell}H_\ell(z).             \tag{2}
\]
On any fixed compact in \(r\ne0\), this is normally convergent on a neighborhood for all sufficiently small \(\epsilon\) depending only on the compact. In fact, on \(|z|\le M\), harmonic polynomial evaluation costs at most \(C_M^{\ell+1}\) in sphere \(L^2\) norm. The real unit ball bound follows by homogeneity and the addition formula. Polarizing the real homogeneous polynomial costs at most \(\ell^\ell/\ell!\) for mixed unit vectors by the signed polarization formula, and complexification then costs at most \((2M)^\ell\) on the indicated ball. This suffices with (1). The series agrees with the real expansion at positive real radii in its domain, by homogeneity. 

**Controlling a harmonic polynomial from a disk of null directions.** Choose a nonzero null vector \(z_0\) where every nonzero \(B_{ph}\) is nonzero, possible by irreducibility of the null cone and nondivisibility of harmonics. Identify the complex cone using
\[
              V(a,b)= (a^2-b^2,\ i(a^2+b^2),\ 2ab).
\]
One has \(V(p)\cdot V(q)=-2\det(p,q)^2\). This parametrizes the whole cone, as follows by taking square roots of the first two suitable linear combinations and using the third coordinate to choose the signs. Choose a fixed basis \(p_0,p_1\) of \(\mathbb C^2\) with \(V(p_0)=z_0\).

For a small fixed \(R>0\) and \(|s|<R\), put
\[
 h(s)=1-|s|^2/R^2,\quad p_s=h(s)(p_0+s p_1),\quad v_s=V(p_s),\quad
 N_\ell=\max_{|s|\le R}|H_\ell(v_s)|.
\]
The norm is definite: vanishing on an open null disk means vanishing on the cone by homogeneity, hence divisibility by \(Q\). A homogeneous harmonic polynomial divisible by \(Q\) is zero, by applying the Laplacian to \(Q^a B\) with \(a\ge1\) maximal (the coefficient of \(Q^{a-1}B\) is \(2a(2\deg B+2a+1)\)). By the evaluation estimate
\[
                       \limsup_\ell N_\ell^{1/\ell}\le C_0\epsilon            \tag{3}
\]
with a geometry-only constant. Moreover **all** these maxima may be taken on \(|s|\le bR\), with \(b<1\) independent of degree and polynomial. Indeed \(f(s)=H_\ell(V(p_0+s p_1))\) has degree at most \(2\ell\). Its maximum up to \(R\) is at most \(2^{2\ell}\) times its maximum up to \(R/2\), by the exterior maximum principle applied after dividing by \(s^{2\ell}\). On the smaller disk \(h\ge3/4\). Take \(2(1-b^2)<3/4\) and \(b>1/2\), since the weight in \(N_\ell\) is \(h^{2\ell}\).

For each \(|s|\le bR\) choose an independent spinor \(q_s\) so that, writing
\[
 p_s+tq_s=a(t)(p_0+\sigma(t)p_1),\qquad
 \log\frac{|a(t)|}{h(\sigma(t))}=O(|t|^2),                                 \tag{4}
\]
the estimate holds uniformly near zero. Explicitly let \(B=2\partial_s\log h(s)\) with the Wirtinger derivative, and take
\[
                       q_s=h(s)\{B(p_0+s p_1)+p_1\}.
\]
Then \(a(t)=h(s)(1+Bt)\), \(\sigma(t)=s+t/(1+Bt)\), and the linear terms cancel. There is a common positive disk for (4) with \(|\sigma(t)|<R\). Define \(u_s=\lambda_s V(q_s)\), where \(\lambda_s\) makes \(2v_s\cdot u_s=1\). It and all the frames are bounded on the smaller closed disk, since the determinants stay away from zero.

Write
\[
          H_\ell(v_s+y u_s)=\sum_{j=0}^\ell C_{\ell j}(s)y^j.
\]
We claim the uniform estimate
\[
                    |C_{\ell j}(s)|\le C_1^j N_\ell .                        \tag{5}
\]
For this, harmonicity gives the identity
\[
 C_{\ell j}(s)=\lambda_s^j
    \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
                  [t^{2j}]H_\ell(V(p_s+t q_s)).
\]
Indeed it holds for powers \((V(a,b)\cdot z)^\ell\) by the determinant formula. These span the harmonic space: restriction to the cone is injective as proved above, and the resulting powers of binary linear forms of degree \(2\ell\) span all binary forms of that degree by Vandermonde. By (4) the modulus inside the coefficient extraction is at most \(N_\ell\exp(C\ell |t|^2)\). For \(j\ge1\) use a Cauchy circle of radius \(\delta\sqrt{j/\ell}\) with fixed small \(\delta>0\). Its estimate costs at most \((C'\ell/j)^j\), cancelled to within a fixed exponential in \(j\) by \(\binom{2\ell}{2j}\ge\binom{\ell}{j}^2\) and \(\binom{\ell}{j}\ge(\ell/j)^j\). At \(j=0\) the claim is just the definition. This proves (5). The choice of the second null vector in (4) is what permits the use of one small disk instead of control at every projective null direction.

The same proof shows that outside the smaller disk, \(|H_\ell(v_s)|\le q^\ell N_\ell\) for some \(q<1\). We need also \(\|H_\ell\|_{L^\infty(S^2)}\le C^{\ell+1}N_\ell\). Cauchy bounds on \(|s|\le R/2\), where \(h\ge3/4\), bound the coefficients of the binary form in the basis \(p_0,p_1\) by \(C^{\ell+1}N_\ell\). Every real unit vector is the sum of two bounded null vectors, obtained by taking half the vector plus or minus \(i/2\) times a perpendicular real unit vector. These are \(V(p),V(q')\) for bounded spinors by the explicit parametrization. The coefficient identity in (5) for arbitrary \(p,q'\) with multiplier \(\lambda=1\), applied on the unit \(t\)-circle and summed over \(j\), proves the claimed estimate.

Hereafter fix this disk small enough that \(B_{ph}(v_s)\ne0\) for all \(|s|\le bR\). For this choose \(z_0\) with all these evaluations nonzero, using the irreducible cone and nondivisibility by \(Q\). The scalar \(h(s)\) is bounded below on the smaller disk. The letter \(R\) for the fixed disk radius will from now on be replaced by \(R_{\rm disk}\). Below \(R\) tends to infinity and denotes the modulus of \(x\). We first obtain continuation using just one disk. When continuing has been proved we will be free to use arbitrarily small such disks and to require also \(d\cdot v_s\ne0\) on their smaller disks.

### The scales and the access annulus

In (I), use the frames \(v_s,u_s\) just constructed. At \(r=y/x\), multiplication by \(x^m\) gives the limiting polynomial
\[
                     \sum_{p+h=m} y^p B_{ph}(y^2 v_s+u_s)
\]
of degree \(2m\) with leading coefficient \(B_{0m}(v_s)\). Thus there are exactly \(2m\) roots in a disk of sufficiently large fixed radius times \(1/|x|\) by Rouché. The other roots have positive scales \(r\asymp |x|^\alpha\) in the following sense, always using moduli in scale estimates. Form the upper envelope of the lines
\[
                   h+\alpha(p+2h),\qquad n\alpha,\quad \alpha\ge0.
\]
At zero the winning line has slope \(2m\) and is unique, while eventually \(n\alpha\) wins. At each positive break \(\alpha\), if the extreme winning slopes there are \(a_1<a_2\), there are \(a_2-a_1\) roots of that scale. Indeed substitute \(r=x^\alpha y\), choosing any determination, and divide by \(x\) to the power of the envelope value. On bounded annuli of \(y\) the limit is the sum of the winning monomials \(B_{ph}(v_s)y^{p+2h}\), with \(y^n\) if applicable. The other terms from \(x^{-1}u_s\) are smaller by at least a factor \(O(|x|^{-2-2\alpha})\) there. Each winning slope occurs only once. Small and large circles in \(y\), by Rouché, give the count, and the total count exhausts \(n\). All statements are uniform on the smaller closed disk, by the nonvanishing of the extreme coefficients. They remain so for any bounded family of complementary null vectors satisfying \(2v_s\cdot u=1\).

Fix one positive scale \(\alpha\). In what follows use the entire group of that scale, specified by
\[
                     c|x|^\alpha<|r|<C |x|^\alpha
\]
with bounds strictly separated from its limiting roots and all others. An average over this group counting multiplicity of an integrand holomorphic around the individual roots is holomorphic in \(x\) on the large exterior disk if the integrand is, by locally integrating against the logarithmic derivative of (I) on fixed small contours around the selected clusters. Denote the average by brackets. Define
\[
 E_\ell(s,x)=\big\langle Z_\ell(kr) H_\ell(v_s+x^{-2}r^{-2}u_s)\big\rangle,\quad
 B(s,x)=\big\langle-r p_c e^{ikd\cdot (xr^2 v_s+x^{-1}u_s)}\big\rangle .
\]
By homogeneity (2) gives the desired relation
\[
                  \sum_{\ell\ge0} x^\ell E_\ell(s,x)=B(s,x).         \tag{6}
\]
Initially use this only on a fixed large circle and its immediate neighborhood. To justify it, take the targets on a closed annulus \(R_0\le|x|\le 2R_0\), for all the selected roots and frames of the smaller disk, with \(R_0\) sufficiently large in terms of geometry. They form a compact subset on the lifted irreducible surface with \(r\ne0\). In the finite normalization of that punctured algebraic surface take a connected relatively compact open neighborhood of the inverse image and a regular starting patch on the physical positive lift. This is possible by finiteness, connectedness and local irreducibility of the normalization, by joining finitely many relatively compact neighborhoods along paths. Its closure has compact image with \(r\ne0\). Take \(\epsilon\) small enough for normal convergence on a neighborhood of that image by (1). A fixed connector from the fluid side of a small true starting chart to the end avoiding the centre exists by open connectedness with one point removed. Also choose \(\epsilon\) to miss the chart and connector. The source continuation agrees with the physical scatter near the chart, by Rellich and real continuation. The trace of (2) there vanishes and so it vanishes on the complex chart by maximal total reality. Holomorphic identity on the connected normal neighborhood gives its vanishing on the targets. This proves (6) there. The annulus and radius constraints so far depend only on geometry.

### Infinite radius from the finite annulus

For each \(\ell\) with \(N_\ell>0\) put \(h_\ell(s)=H_\ell(v_s)/N_\ell\) and \(e_\ell(s,x)=E_\ell(s,x)/N_\ell-h_\ell(s)\). For zero norm set \(h_\ell=1,e_\ell=0\). On every fixed closed annulus sufficiently far out, uniformly in \(|s|\le bR_{\rm disk}\),
\[
             |e_\ell(s,x)|\le C |x|^{-2-2\alpha}+o(1)
                               \qquad(\ell\to\infty).                 \tag{7}
\]
This follows by (5) and \(Z_\ell\to1\) on compact disks. The constant on the power term can be taken independent of the annulus and experiment, and the tail index for the small error can depend on both. Write \(\mathcal R=1/\limsup N_\ell^{1/\ell}\). By (3) take \(\epsilon\) small enough that \(\mathcal R>8R_0\). Then (6) extends to \(R_0<|x|<\mathcal R\) by (7). Increase the original choice of \(R_0\), before fixing \(\epsilon\), so the first term of (7) on this exterior is below \(1/100\).

Suppose \(\mathcal R<\infty\). For each \(j\) choose \(s_j\) attaining \(|h_j(s_j)|=1\). On taking coefficient \(j\ge L\) in (6) with that frame and dividing by \(h_j(s_j)\), the unknown tail \(N_\ell\), \(\ell\ge L\), solves the linear system with matrix
\[
               I+\left(\frac{[x^{j-\ell}]e_\ell(s_j,x)}{h_j(s_j)}
                                                          \right)_{j,\ell\ge L}.
\]
Here these functions are now held fixed. The forcing consists of the coefficients of \(B\) and finitely many subtracted terms, uniformly bounded on any fixed circle in the exterior. On either space with norm \(\sup_{j\ge L} r^j|N_j|\), \(r=3\mathcal R/4,5\mathcal R/4\), the perturbation has norm below \(1/2\) for large \(L\). Indeed take Cauchy circles of radii \(\mathcal R/4,4\mathcal R\) in (7). After weighting, the entries are bounded by \(1/50\) times \((1/3)^{|j-\ell|}\). The forcing belongs to both spaces. The inverses there give the same tail by uniqueness on the weaker space, contradicting the finite radius. Thus \(N_\ell^{1/\ell}\to0\). By the reverse estimate and (2) the real continuation and the holomorphic continuation on all \(r\ne0\) follow. In particular (2) now vanishes on the entire punctured lifted surface by identity on the normalization, including **every** root under study. The initial \(\epsilon\) is now fixed and no further choice involving \(k,d\) affects it.


### Approximation on a whole circle for every complement

Use a disk as above with \(d\cdot v_s\ne0\) on its smaller disk. Recompute \(N_\ell\) using this disk, so still \(\limsup N_\ell^{1/\ell}=0\). Set
\[
       A_s(x)=\sum_{\ell\ge0} H_\ell(v_s)x^\ell,\qquad
       M(R)=\max_{s,\ |x|=R}|A_s(x)| ,
\]
where the maximum uses the full closed disk. For each positive scale \(\alpha\), put \(\gamma=1+2\alpha\). We prove
\[
 \begin{split}
                    &\exp(cR^\gamma)\le M(R)\le\exp(CR^\gamma),\\
       &A_s(x)+ r p_c e^{ikd\cdot(xr^2 v_s+x^{-1}u)}
                              =o(M(R))                               \tag{8}
 \end{split}
\]
uniformly on the smaller disk, \(|x|=R\), for every root of that scale and **any** bounded complementary null vectors \(u\) with the stated normalization. The constants here and below can depend on the experiment, disk and bound for the complementary vectors. The use of arbitrary \(u\) will be important at multiple roots.

We give estimates for this assertion. Use
\[
                 N=\lfloor R^{\gamma-1/2}\rfloor .
\]
For \(\ell\ge N\), \(|b'|\le C R^\alpha\), we have \(Z_\ell(b')=1+O(R^{2\alpha}/N)\) uniformly. More precisely the multiplier on Taylor coefficients of degrees \(\ell\ge N\) can be replaced by
\[
      \sum_{j=0}^{\lfloor N/4\rfloor}
         \frac{(b')^{2j}}{2^j j!\prod_{a=1}^j(2\ell-2a+1)}
                                                                    \tag{9}
\]
up to a pointwise error at most \(e^{-cN\log R}\). This is Taylor expansion, since \(Z''-2\ell Z'/b'+Z=0\) with \(Z(0)=1\) fixes all coefficients below order \(2\ell+1\), and the exponential bound on the circle of radius \(N\) controls the remainder. On polynomials supported in degrees \(\ge N\) with the sup norm for \(|x|\le R\), the multiplier \(1/(\ell-a)\), \(a<N\) real, has norm at most \(1/(N-a)\). Integrate the polynomial at \(t x\) against \(t^{-a-1}\) from 0 to 1 using the bound \(t^N\) times the norm by the maximum principle. Thus (9) differs from the identity in operator norm by \(O(R^{2\alpha}/N)=o(1)\). Parameters in multipliers are frozen while the operator is applied.

First, in the averaged identity (6) with the special \(u_s\), for \(R/2\le |x|\le 2R\), (5) and (9) give \(|e_\ell|\le C R^{-1/2}\) on the tail. The same Laurent coefficient comparison as in (7) with weight \(R\) therefore absorbs the tail perturbation, using the geometric factors \(2^{-|j-\ell|}\). Since the sequence is already entire, the weighted sup norm is finite. The forcing on \(|x|=R\) is bounded by \(e^{C R^\gamma}\), by the incident exponent and the estimate \(e^{O(N\log R+R^\alpha)}\) for the low degrees from (5), the bound on \(Z_\ell\), and boundedness of \(N_\ell\). It follows that
\[
                   \sup_\ell N_\ell R^\ell\le e^{C R^\gamma}.
\]
Use this also at \(2R\). Summation gives the upper bound in (8), and after choosing \(L=\lceil C_* R^\gamma\rceil\) sufficiently large we may discard \(\ell>L\) with error \(O(e^{-R^\gamma})\) in \(A_s\) and in the exact scattered sum of (2). For the latter with arbitrary \(u=V(q')\) bounded, a bound for the angular factor is needed. Cauchy estimation in the binary identity of (5) gives
\[
 \left|[y^j]H_\ell(v_s+y u)\right|
                  \le (C\ell/j)^j N_\ell\quad (1\le j\le\ell).
\]
Indeed \(|H_\ell(V(p_s+t q'))|\le e^{C\ell |t|}N_\ell\) for \(|t|\) small by the same coordinate chart as in (4), now just using the bounded first derivative of the logarithmic weight on a slightly bigger compact subdisk. Use \(|t|=\delta j/\ell\) and \(\binom{\ell}{j}/\binom{2\ell}{2j}\le (j/\ell)^j\). Take bounded spinors \(q'\) from the quadratic parametrization. Thus the angular factor is at most \(N_\ell e^{C\ell |y|}\), after enlarging constants, where \(y=x^{-2}/r^2=O(R^{-\gamma-1})\). This and the \(Z_\ell\) bound justify the discard using \(2R\), and the same low-degree estimate also holds for arbitrary \(u\).

We next compare the middle band \(N\le\ell\le L\) with its unperturbed polynomial, simultaneously in angle and radial multiplier. Put \(K_R=M(R)+e^{C(N\log R+R^\alpha)}\), taking \(C\) sufficiently large. For fixed \(s\) and a bounded \(q'\), the polynomial
\[
             \sum_{\ell=N}^L H_\ell(V(p_s+t q')) X^\ell
\]
has norm on \(|X|\le R\) at most \(K_R e^{C L|t|}\) for small \(|t|\). Indeed write \(p_s+t q'=a p_{s'}\), with \(|a|\le e^{C|t|}\), \(s'\) in the full disk. At \(s'\) the truncated polynomial has norm at most \(K_R\) by the low and high bounds. Replacing \(X\) by \(a^2 X\) costs at most \(\max(1,|a|^{2L})\) by the exterior polynomial bound. Cauchy's estimate on \(|t|=\delta j/L\) bounds the polynomial coefficient of \(t^{2j}\) by \(K_R(C L/j)^{2j}\). For \(1\le j\le N/2\), pass to the coefficient of \(y^j\) of the angular evaluation by the multiplier
\[
          \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
         =\frac{(2j)!}{4^j j!}
                   \prod_{a=0}^{j-1}\frac{1}{\ell-a-1/2}.
\]
Its norm is bounded by \((Cj/N)^j\). Multiplying by \(|y|^j\) costs in total at most
\[
                  K_R (C L^2 |y|/(Nj))^j .
\]
These terms sum to \(o(K_R)\) since \(L^2 |y|/N=O(R^{-1/2})\). For \(j>N/2\) the single-degree angular estimate suffices, using \(N_\ell R^\ell\le M(R)\) by Cauchy estimation of \(A_s\). The sum is bounded by \(L^2 M(R)\max_{N/2<j\le L}(C L|y|/j)^j=o(M(R))\). For each fixed \(y\), (9) may now be applied to the resulting band polynomial. Its difference from the identity costs \(o(K_R)\), and the pointwise residual coefficients cost at most \(O(L e^{-cN\log R}K_R)\) by Cauchy estimation of that polynomial. Evaluate at \(X=x\) with the true \(y,r\). By the zeros in (2), uniformly on the stated set,
\[
       |A_s(x)+ r p_c e^{ikd\cdot(xr^2 v_s+x^{-1}u)}|
                     \le o(1) M(R)+e^{C(N\log R+R^\alpha)} .          \tag{10}
\]
At any fixed frame one can choose a ray and roots so the real part of the plane exponent is at least \(c R^\gamma\): take a nonzero limiting root \(\lambda\) of the winning polynomial and choose the lifted argument of \(x\) so \(ik\, d\cdot v_s\, \lambda^2 x^\gamma\) is positive real. The rescaled root approximation holds along this determination. Since \(N\log R+R^\alpha=o(R^\gamma)\), (10) proves the lower bound and hence (8). The maximum \(M(R)\) itself is attained on the smaller disk for large \(R\). Indeed outside it the low terms are negligible and the tail is bounded by \(M(R)\sum_{\ell\ge N} q^\ell\) by the strict weight margin.

There cannot be two distinct positive scales by (8) applied to both with the same \(M(R)\). Thus there is only one break, necessarily at \(\alpha=m/(n-2m)=\beta\). The envelope condition is exactly the inequalities of (II). Set \(\gamma=1+2\beta\) from now on.

### A continuous choice at maximum growth

Fix a null frame \(v_0,u_0\) with \(d\cdot v_0\) and all \(B_{ph}(v_0)\) nonzero. Use \(z_0=v_0\) for the weighted disk and choose, in (8), the arbitrary complement
\[
                            u(s)=u_0/(2v_s\cdot u_0).
\]
It is bounded on the smaller disk for small enough disk radius. As the disk radius shrinks to zero, **all** these frame pairs approach the compact set
\[
                 (a v_0,a^{-1}u_0),\qquad (1-b^2)^2\le a\le1 .        \tag{11}
\]
Here \(b\) is the fixed smaller-disk fraction. This use of arbitrary complements avoids differentiating a shrinking weight when comparing limiting directions.

On the smaller disk and \(|x|=R\), maximize the real part of the incident exponent among all large roots for this family of frames. The feasible set is compact, using closed radial inequalities at the fixed scale bounds strictly separated from the roots. All conditions and this real objective are semialgebraic in real and imaginary parts, including the rational powers of \(R\). Choose maximizing \(s(R),x(R),r_1(R)\) continuously for all sufficiently large \(R\), and list all other large roots \(r_j(R)\) at that frame and \(x\), with multiplicities, also continuously there. Indeed use all the polynomial roots as variables with elementary symmetric coefficient equations, fixing which are large and small by the uniform scale bounds. Lexicographic selection on the compact maximizing fibres is semialgebraic by quantifier elimination over the reals. A semialgebraic function of one real variable is piecewise continuous with finitely many pieces, and the bounded coordinates \(s(R),x(R)/R,r_j(R)/R^\beta\) have limits by monotonicity on a final interval. These are the usual Tarski–Seidenberg and one-variable monotonicity theorems (see e.g. Theorem 2.12 at https://www.math.ens.psl.eu/~odegaay/Freiburg.pdf for the latter).

At this maximizer the first incident term in (8) has modulus comparable to \(M(R)\). Indeed at an attaining point of \(M(R)\) all large roots give that modulus to relative error \(o(1)\), the exponential modulus was maximized, and the moduli of the prefactors are uniformly comparable on the one scale. The reverse bound follows directly from (8). Therefore (8) implies at the maximizing choice
\[
       \frac{r_j(R)}{r_1(R)}
              \exp\{ik\,d\cdot v_{s(R)}\,x(R)(r_j(R)^2-r_1(R)^2)\}
                          \longrightarrow 1.                           \tag{12}
\]
The prefactor has a finite nonzero limit. The exponent in braces must have a finite limit too: its exponential is eventually in a small disk avoiding zero and converges there, and a continuous logarithm differs from the exponent by a constant integral multiple of \(2\pi i\) on that final interval. Thus at these maximizing parameters each difference of squared radii is \(O(1/R)\), and every prefactor ratio tends to \(1\) or \(-1\). This last inference uses \(|r_j|\asymp R^\beta\).

### Passing from maximizing parameters to every generic frame

For clarity we give details of this passage. With a common denominator \(q\) for \(\beta\), let \(t=x^{-1/q}\), \(Y=t^{q\beta}r\). After multiplication by \(t^{q\beta n}\), (I) is monic in \(Y\) with coefficients polynomial in \(t,v,u\), by the envelope inequalities. Its polynomial at zero is
\[
                             Y^{2m} P_v(Y),
\]
where \(P_v\) is monic of degree \(d_0\) with nonzero constant \(B_{0m}(v)\). The nonzero root multiset varies continuously near any frame here. The frame change \((v,u)\mapsto(a v,a^{-1}u)\) is exactly \(x\mapsto ax\) in (I), so scales all nonzero limiting \(Y\)'s by \(a^\beta\) for \(a>0\), for compatible determinations.

All roots of \(P_v\) have the same square. If this fails at any eligible frame, the failure persists in a neighborhood of the compact set (11) by continuity and scaling. Use a disk small enough for all the selected frame pairs to be in this neighborhood, with a uniform separation of some two squared limiting roots by compactness. Take a converging subsequence of the maximizing frames and determinations of \(x/R\). The polynomial at \(t=0\) describes the whole limit multiset, contradicting (12). This proves the assertion. The winding \(t\mapsto e^{2\pi i/q}t\) rotates that limiting multiset by \(e^{2\pi i\beta}\), since \(x\) is unchanged. Hence \(2\beta\) is an integer. Denote the common nonzero square by \(\Lambda(v)\), a polynomial in the coefficients by Newton's identity for the sum of squares divided by \(d_0\). Locally choose \(\lambda=\sqrt{\Lambda(v)}\). The two groups near \(\lambda,-\lambda\) are separated from zero and each other, with constant counts locally, allowing one empty group.

Consider now
\[
   c_j(t)=t^{-q\gamma}(Y_j^2-\mu(t)),\qquad
              \mu(t)=d_0^{-1}\sum_{\text{large}} Y_j^2 .
\]
These numbers are precisely \(x(r_j^2-\overline{r^2})\). Their elementary symmetric functions over all large roots are meromorphic in \(t\) at zero with uniformly bounded possible pole orders, and with coefficients holomorphic locally in the frames. Indeed the symmetric functions in the unscaled roots of the separated group, here meaning the \(Y_j\)'s before division by the power of \(t\), are holomorphic by power-sum contour integrals with the logarithmic derivative. Subtracting the mean and dividing by the displayed powers gives the assertion. The same statements hold inside either sign group with the chosen local square root.

No symmetric function over the whole large group has a pole. Otherwise choose the highest pole order for that function over the eligible frames, at a frame where the corresponding coefficient does not vanish. Its nonvanishing persists along (11) by the exact change \(x\mapsto ax\): the offsets are then multiplied by \(a^{-1}\) after that substitution. It persists uniformly in a small neighborhood of (11), with all higher polar coefficients identically zero. Thus that function would diverge at every frame in the associated sufficiently small disk as \(t\to0\), contradicting bounded offsets at the maximizing choices by (12). The argument is uniform because the lower coefficients and analytic remainder are bounded near this compact set by the same fixed separating contours locally and a finite cover. Consequently all offsets are bounded locally uniformly by the monic root bound. This proves (III) and removes the possible poles inside either sign group as well. The two limiting multisets of offsets are therefore continuous in frames with the local labeling, since their monic polynomials have continuous limiting coefficients.

For each fixed determination of the limiting sign labels, (IV) must hold for every pair of limiting offsets. In fact the maximum absolute discrepancy in (IV) over the finite multiset is continuous locally, is unchanged by simultaneously switching the group labels, and is invariant under (11) by the inverse scaling of offsets. If it is positive at some eligible frame, it stays bounded below on a sufficiently small associated disk. Along the maximizing choices pass to a converging subsequence of frames and the finitely many labeled offsets. By (12) and division for two indices, all pairs in that limit satisfy (IV). Multiset continuity includes every pair, giving a contradiction.

Finally, if \(\beta\) is a nonintegral half-integer choose \(q=2\). Replacing \(t\) by \(-t\) leaves \(x\) fixed and sends \(Y\) to \(-Y\) for the identical physical roots. The offsets are unchanged, so the two limiting sign groups are both nonempty and have identical offset multisets. Taking an identical offset from each in (IV) gives \(1=-1\). This proves integrality. Now \(q=1\) suffices and all asserted multiset limits hold without any fractional cover. The proof is complete.

