# The real wall and one complex contact select the same high-moment polarization

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\), and suppose the reference \(H\) has strictly convex closure with strictly positive principal curvatures. No analytic regularity is assumed. Put \(U=(U_H,\overline{U_H})^t\), \(q=\partial_\nu U\) with the normal pointing out of the material. For \(n\in S^2\) let \(y(n)\) denote the unique supporting point, and use tangent-plane frequencies \(p\in n^\perp,\ r=|p|,\ \mu=\sqrt{r^2-k^2}\) at \(r\ge r_0>2k+2\). Form
\[
 C(n,p)=\int_{\partial H}q(x)e^{(\mu n+i p)\cdot(x-y(n))}\,dS_x,\qquad
 M_j^2=1+\int_{S^2}\int_{r\ge r_0}r^{2j}|C(n,p)|^2\,dp\,dn .
\]
These are the two evanescent spectra of the one given experiment. A frame is \((n,v)\), \(v\) any real unit tangent at the support point. Complete it by \(u=n\times v\), and in coordinates \(X,Y,z\) along \(n,v,u\) from the supporting point use \(a=X+iY,\ b=X-iY\).

Here an available complex contact means a point \(a=z=0,\ \Re b>0\) with the following properties. Continue the two actual fields together from the physical side, using \(\Re a,\Re b>0,\ z\) real and their local holomorphic germs. Take the smooth limits from that side. At the point the pair vanishes with \(R=\partial_b U\ne0\). For one constant linear component simple in \(b\), its nearby zero in \(b\) is common on the adjacent open side. Explicitly we require that on a fixed small parameter neighborhood this simple root persists and is common for \(\Re a>0,\ z\) real, also for all nearby real frames. This condition is local in the frame bundle; it makes no assertion from two point values alone. We do not require a second complex contact on the ruling.

Take \(\sigma=64,\ B=24\). Suppose
\[
               \sup_{m>B}\left(\frac{M_m}{((m-B)!)^\sigma}\right)^{1/(m-B)}
                      =\infty .                                        \tag{1}
\]
Along successive increasing records of this quotient with the displayed root, take any weak limit on the compact frame bundle of the positive matrix measures obtained by integrating
\[
                    M_m^{-2} r^{2m} C(n,p)C(n,p)^*\,dp\,dn              \tag{2}
\]
over radii, retaining \(v=p/r\). Their limiting trace has mass one. Almost everywhere for that trace measure the range of the matrix density is contained in the line of \(q(y(n))\) whenever \(q(y(n))\ne0\), and in the line of **each** available contact vector \(R\). In particular every frame where one available \(R\) and the real conormal vector are independent has a neighborhood of zero limiting measure. So does any frame where the real wall is analytic in a neighborhood of the support point.

Consequently if these two kinds of neighborhoods cover all frames, the entire regular part of the real wall (\(q\ne0\)) must be Gevrey of order 64. In fact the physical field has boundary derivative bounds of that order on the whole exterior collar. In particular for a nowhere critical wall with any failure of this Gevrey regularity, there is at least one nonanalytic supporting point and tangent direction where every available root, if present, has precisely the projective phase of the true conormal. This is a necessary condition for proposed common sheets of a rival. It is not a proof that such contacts cover the frame bundle, and does not decide the original conjecture.

## Proof

### 1. Norms and bookkeeping for the record sequence

Write \(d\gamma=dn\,dv\) for frame volume (circle measure on the fibers). The boundary is smooth and compact. The two scalar fields on the exterior equal the two opposite incident planes minus the outgoing and incoming single layers of the respective conormals. This follows from the Green representation, or extending the total by zero and using the distributional surface source and whole-space radiation uniqueness. The sign of both layers is the same. For all \(j\) the moments are finite: away from the supporting point the exponential decays uniformly on the complement of any fixed support chart. On that chart in tangent coordinates, differentiate the exponent in direction \(p/r\). Its imaginary part has derivative \(r\), and every positive-order derivative of the exponent is \(O_l(r)\) at fixed order \(l\). Arbitrarily many integrations by parts give rapid decay uniformly in frames, also after fixed frequency differentiations.

On a record \(m\) tending to infinity write \(H_*= (M_m/((m-B)!)^\sigma)^{1/(m-B)}\ge1\), and
\[
 w_j=H_*^{(j-B)_+}\big((j-B)_+!\big)^\sigma .
\]
Then \(w_m=M_m\), \(M_j\le Cw_j\) for \(0\le j\le m\), with only finitely many fixed low orders needing \(C\). Notation for real noninteger moments uses the same defining integral; in particular \(M_{m-1/2}\le\sqrt{M_m M_{m-1}}\). Constants below are independent of the records. Terms bounded by \(C^{j+1}(j!)^s\) at any fixed \(s<\sigma\) are bounded by a constant times \(w_j\), and are negligible compared with \(w_m\) even multiplied by fixed powers of \(m\) at order \(m\).

We specify a useful product estimate. For \(0\le d\le1\) integral put \(A_j=(1+j)^6 w_{j+d}/j!\) for \(j\ge1\) and \(B_l=(1+l)^6 w_{l+10}/l!\). For any fixed \(K\), the sum
\[
      \sum_{1\le l\le j/2} K B_l A_{j-l}
                      \le C_K j^{1-\sigma} A_j.                       \tag{3}
\]
Indeed the powers of \(H_*\) in each ratio are at most one, and the corresponding unpowered factorial ratio is bounded by \(C/\binom jl\). For the latter, \((j-B+d)!/(j-l-B+d)!\) is comparable from below to \(j!/(j-l)!\) since \(j-l\ge j/2\), with truncations at zero costing only fixed constants, and \((l+10-B)_+!\le l!\). Thus the sum is bounded relative to \(A_j\) by \(C_K\sum(1+l)^6\binom jl^{1-\sigma}\), of order \(j^{1-\sigma}\) by separating \(l=1\) and using \(\binom j2\) for the rest. Exactly the same estimate holds with \(A_j\) only defined through \(j=m-1\) for \(d=1\). No value \(M_j\) beyond the record is used.

For ordered products of positive indices with sum \(j\), put a largest index first and use \(A\) there and \(B_l\) on each other index, allowing fixed geometric factors \(K^{\#\text{indices}}\). Their sum is \(O(A_j)\), and for at least two indices it is \(O(j^{1-\sigma}A_j)\). Moving the largest to the front by a cyclic shift costs at most the number of factors, absorbed geometrically. Each subsequent index is no larger than the preceding sum. Thus the upper bound generated by starting with \(K A_j\) and recursively adding \(K\sum_{l\le j/2} B_l\) times the preceding bound at \(j-l\) has the asserted estimates by (3), induction for large \(j\), and fixed finite starting orders. Finally at total \(j=m\) with \(d=1\), if there are at least two indices, one may bound the sum by \(C B_1 A_{m-1}\), using the formal weights also at \(m+1\) solely for comparison. Indeed separate \(l=1\) in the final recursion; for \(2\le l\le m/2\), \(B_l A_{m-l}/A_{m-1}\le C(1+l)^6\binom{m-1}{l-1}^{1-\sigma}\) times at most a fixed polynomial in \(l\) by the same comparison with \(l-1\). Here \((l+10-B)_+!\le(l-1)!\). This last version uses no \(H_*\) loss.

### 2. Tangent planes measure the energy of real directional derivatives

Denote differentiation along a real unit vector \(e\) by \(D_e\), with the vector held fixed. For a fixed sufficiently small exterior collar \(\mathcal C\), we have for \(1\le j\le m+1\)
\[
 \|D_e^j U\|_{L^2(\mathcal C\times S^2_e)}\le C w_{j-1}.              \tag{4}
\]
Here and below integration over \(e\) is included in such a norm. We need also the reverse comparison at order \(m+1\). On the tangent plane at \(y(n)\), the high-frequency part of \(D_e^j U\) has tangential Fourier representation, with inverse convention using \(e^{-ip\cdot t}\),
\[
 -\frac{1}{(2\pi)^2}\int e^{-ip\cdot t}
     (-\mu n\cdot e-i p\cdot e)^j\,\frac{\chi(r) C(n,p)}{2\mu}\,dp . \tag{5}
\]
Take a fixed smooth Gevrey-2 high cutoff \(\chi=1\) on \(r\ge r_0\), supported above \(k+1\). Such cutoffs follow, for instance, by integrating and rescaling the bump \(\exp(-1/x-1/(1-x))\) on \((0,1)\) extended by zero (Cauchy disks of radius a small constant times endpoint distance give the derivative bounds). Formula (5) is the two-dimensional Fourier transform of the layer in the open supporting half-space and its smooth limit: the normal ODE for the free kernel gives \(e^{-\mu |X|}/(2\mu)\) for evanescent waves, from the decaying solutions with unit derivative jump in magnitude. Below threshold use the outgoing or incoming continuation of the square root, by first giving the wave number a small imaginary part of the appropriate sign and taking limits. The singularity at \(r=k\) is integrable. The bounded-frequency portion and the incident terms are \(O(C^{j+1})\) on bounded sets. For the high portion note
\[
 |\mu n\cdot e+i p\cdot e|\le r,\qquad
 \int_{S^2}|\mu n\cdot e+i p\cdot e|^{2j}\,de
                       \ge c r^{2j}/\sqrt j\quad(r\ge j+r_0).
\]
For the second bound integrate over \(|u\cdot e|\le 1/(2\sqrt j)\), using \(\mu^2=r^2-k^2\).

Tangent plane integration in \(n,t\) has density
\[
                 \int_{S^2}\delta(n\cdot x-h(n))\,dn ,
            \qquad h(n)=n\cdot y(n),
\]
in space. In a small open exterior collar this is bounded above and below by positive constants. Indeed for \(x=y(n_0)+s n_0\), \(s>0\) small, all zeros are near \(n_0\) by strict convexity, with \(|n-n_0|=O(\sqrt{s})\). The function has its maximum \(s\) there and uniformly negative definite Hessian, since the inverse Gauss map derivative is positive definite on the tangent plane. In polar coordinates at that maximum each ray has a single near zero of radial derivative comparable in magnitude to its distance from the center. The planar radial Jacobian cancels this magnitude. This proves the density statement by coarea, with the surface itself negligible. It gives (4) by (5) and Plancherel.

We detail the reverse use to avoid an estimate on infinite planes for the incident wave. The \(L^2\) norm of (5) outside a fixed large ball is bounded by \(C^{j+1}(j!)^4\) uniformly in \(n,e\). To see this insert the wall integral before taking the inverse transform. For one source the frequency factor apart from its tangential oscillation is
\[
   \frac{\chi(r)}{2\mu}(-\mu n\cdot e-i p\cdot e)^j
                     \exp(-\mu\, n\cdot(y(n)-x_{\rm source})).
\]
On complex disks of radius \(c r\) about each real high frequency the uncut factors have bound \(C^{j+1} r^{j-1}\), since \(\Re\mu>0\). Taking \(j+3\) derivatives by Cauchy, with the cutoff differentiated only on its fixed transition region, bounds their \(L^1\) norm by \(C^{j+1}(j!)^4\). Integration by parts along the tangential displacement now gives the bound with additional decay of order \(j+3\) in that distance. This argument is valid distributionally before restricting off the source projection, or by a high cutoff sent to infinity after differentiation. On bounded plane portions outside the collar the full derivatives are \(O(C^{j+1}j!)\) by interior analyticity, so the same bound holds for the high portion there after increasing constants. The same observation applies if \(n\) ranges over a compact set of supports with local real analytic continuation of the physical field, using compactness and uniqueness of the tangencies.

It follows at record order that any smooth bounded row \(P(n)\) on the support sphere satisfies
\[
 \left(\int r^{2m}|P(n)C(n,p)|^2\,dp\,dn\right)^{1/2}
 \le C m^{1/4}\left(\|P(n)D_e^{m+1}U\|_{\text{planes in }\mathcal C}
                          + C_1^{m+1}((m+1)!)^4\right).              \tag{6}
\]
The norm uses \(dn\,dt\,de\); integrals of the spectra in moment estimates always start at \(r_0\). Frequencies below \(m+1+r_0\) contribute at most \(C^{m+1}m!\) by \(M_0\). In this plane norm one may replace \(P(n)\) by \(P(n_x)\), at the normal of the nearest wall point, at a cost of at most
\[
                       C \sqrt{w_m w_{m-1}} .                         \tag{7}
\]
In fact the difference is \(O(\sqrt s)\). We have \(\|s D_e^{m+1}U\|_2\le C w_{m-1}\) on this collar. Apply the interior weighted energy inequality to \(D_e^m U\) with cutoff \(s\) times a fixed smooth outer cutoff equal to one on the collar, using (4) on a slightly larger collar. This follows by integrating its Helmholtz equation against the conjugate times the squared cutoff and absorbing the cross term. The cutoff vanishes on the wall. Cauchy–Schwarz with (4) proves (7).

### 3. Polarization at the real wall

Work on a wall chart where a scalar component \(U_1\) in a fixed basis has nonzero conormal. Let \(P\) be any smooth row supported inside that chart with \(P q=0\) there. Use the same row evaluated at the closest point on the collar, and a radial cutoff further away. We prove
\[
                 \|P\nabla D_e^m U\|_{L^2(dx\,de)}=o(m^{-1}M_m).     \tag{8}
\]
This only concerns a fixed chart, with all constants allowed to depend on it. We keep the angular variable because estimates of all Cartesian tensors by their largest component could cost an exponential factor in the order.

Here are elementary polynomial facts used in the proof. A homogeneous degree \(j\) polynomial restricted to the sphere has degrees \(j,j-2,\ldots\) in spherical harmonics. Its angular supremum is bounded by \(C(j+1)\) times its \(L^2\) norm by the addition formula, and its angular gradient in \(L^2\) by \(C(j+1)\) times that norm. Its ambient polynomial gradient on the sphere has the same \(L^2\) bound by homogeneity. In particular \(\|\nabla_x D_e^j U\|_2\le C\|D_e^{j+1} U\|_2\), by differentiating in the polynomial variable at degree \(j+1\) and dividing by \(j+1\). This repeats for any fixed number of extra derivatives. Mixed real derivatives with \(l\) copies of a unit normal and \(j-l\) of a perpendicular unit vector have bound \(C^{1+l}\sup_e|D_e^j U|\). Indeed the homogeneous polynomial at \(e+t\nu\) has the desired coefficient times \(\binom jl\). On \(|t|\le 1/4\), writing it as \((1+t^2)^{j/2}\) times the trigonometric polynomial evaluated at \(\arctan t\) gives a bound \(\exp(Cj|t|)\) times the real supremum by the Laurent polynomial maximum principle. Cauchy's formula at radius \(l/(4j)\) and \(\binom jl\ge(j/l)^l\) give the assertion. These bounds also apply to the corresponding spatial derivatives before evaluation in a smooth moving frame. Differentiating that frame once costs at most another factor \(C(j+1)\), by the product rule with at most one direction changed (or differentiate the rotation of the polynomial).

For a homogeneous polynomial \(R_j\) denote by \(R_j^{\rm ev}\) its even part under reflection of \(e\) across the tangent plane, in a fixed orthonormal frame with last axis \(\nu\). It can be reconstructed linearly from its equatorial values and the polynomial Laplacian \(\Delta_e R_j\). Indeed the lower harmonics are obtained by dividing the coefficients of \(\Delta_e R_j\) by \(j(j+1)-l(l+1)\) at degrees \(l\le j-2\). Subtract their trace on the equator. The remaining even degree-\(j\) harmonic is determined by its equator Fourier coefficients with \(|l|\le j,\ j-l\) even. The inverse has norm bounded by an absolute constant from circle to sphere in \(L^2\). To check, for the normalized spherical harmonic of azimuthal index \(l\) the squared absolute value at the equator in this parity is
\[
 \frac{2j+1}{4\pi}\,
     \frac{\binom{2a}a\binom{2b}b}{4^{a+b}},\qquad
        a=(j+|l|)/2,\quad b=(j-|l|)/2 ,
\]
by the associated Legendre formula at zero. It is bounded below since \(\binom{2a}a4^{-a}\ge c/\sqrt{1+a}\). Odd harmonics vanish on the equator. Thus the reconstruction in a fixed frame costs at most \(C(j+1)^2\) in the sum of the two input norms by the angular supremum bound. It also makes sense projecting arbitrary input onto the indicated modes. One spatial derivative in moving coordinates costs at most another \(C(j+1)\) from rotations, apart from derivatives of the data.

We apply this to \(R_j=P D_e^j U\) on the real wall, for \(j=m,m+1\). The Laplacian data there have the immediate extension
\[
                  -k^2 j(j-1) P D_e^{j-2} U .
\]
For equator data take a real tangent unit \(t\). At a wall point \(x\) write the curve of the wall in the normal section as \(x+s t+h(s)\nu\), with \(h(0)=h'(0)=0\). At this point write \(q_1=\partial_\nu U_1\). All series here are formal Taylor series, with each order using just finite jets. Set
\[
 L(s,z)=-\frac1{q_1}\sum_{r\ge2}\frac{D_{st+z\nu}^{r}U_1(x)}{r!},
 \qquad V(s,z)=P(x)U(x+s t+z\nu).
\]
The wall equations give \(h=L(s,h)\) and \(V(s,h)=0\). Lagrange inversion therefore gives
\[
 P D_t^j U=-j!\sum_{h_0\ge1}\frac1{h_0}
                 [s^j z^{h_0-1}]\big(V_z(s,z)L(s,z)^{h_0}\big).       \tag{9}
\]
For example this follows by solving \(h=\lambda L(s,h)\), expanding in \(\lambda\) by the ordinary formal Lagrange formula and setting \(\lambda=1\) degree by degree. The constant term of \(V_z\) is zero because \(Pq=0\). Extend the right side to the collar by using exactly the same jets of orders at least two there, with \(q_1\) and frame pulled from the foot point. Omit the zero term of \(V_z\) in this extension. All expressions can be supported in the chart by the row \(P\) and smooth cutoffs equal to one where required.

We give explicit bounds for (9). Each product has \(h_0+1\ge2\) factors of orders \(r_i=l_i+1\), \(l_i\ge1\), \(\sum l_i=j-1\). The sum of normal counts is \(h_0\) including the derivative in \(V_z\). Expansion, including the mixed derivative bounds above, costs at most
\[
            j!\,C^{h_0+1}(1+j)^{h_0-1}\prod_i(1+l_i)/l_i!
\]
apart from the sizes of the pure directional derivatives. Indeed the \(z\)-counts can be distributed in at most \(4^{h_0+1}\) ways. Charge one factor \(1+j\) per assigned \(z\) in the \(h_0-1\) extra normal counts. For \(V_z\) the differentiation contributes \(r_i/r_i!=1/l_i!\), and for the other factors \(1/r_i!\le1/l_i!\). This avoids a constant to the power of the largest derivative order.

For \(j=m\), take a largest factor in \(H^1\) on the collar, placing the others and their first derivatives in \(L^\infty\). By (4), the angular estimates and the fixed Sobolev embedding \(H^2\subset L^\infty\) in three dimensions, the first costs at most \(C(1+l_i)^3 w_{l_i+1}\), the others \(C(1+l_i)^3 w_{l_i+3}\). In detail for order \(r_i\), up to three spatial differentiations in fixed directions use (4) through \(w_{r_i+2}\); angular supremum can be taken before the Sobolev estimate by the polynomial bound or after using Hilbert-valued Sobolev embedding. For \(j=m+1\) take the largest factor instead in \(L^2\) on the boundary using its \(H^1\) norm from the volume, so the same \(w_{l_i+1}\) is sufficient. All remaining indices satisfy \(l_i\le(j-1)/2\). Differentiation of the smooth low coefficients and the choice of differentiated factors cost at most a fixed geometric factor in the number of factors.

Here is a precise way to absorb the extra \(j\) powers in this use of (3). In a term with \(h_0\) added indices, start with the largest \(l_*\) and add those indices successively. This works in every ordering with the largest first. At the \(a\)-th partial sum \(N\) we have \(N\ge l_*\) and \(N\ge a\), hence \(N^2\ge a l_*\). Since \((h_0+1)l_*\ge j-1\), the product of \(N^2\) over these steps is at least \((c j)^{h_0}\). This absorbs \((1+j)^{h_0-1}\) in every ordering at geometric cost by multiplying each recursion step of (3) by \(N^2\). Its relative bound is now \(C N^{3-\sigma}\), still summably small at high orders. The last-step estimate at \(j-1=m\) costs an extra \(m^2\). This proves, including the factorial \(j!\), that the extended equator data for \(j=m\) have \(H^1\) norm at most \(C m^{10-\sigma} w_m\), and those for \(j=m+1\) have boundary \(L^2\) norm at most \(C m^{10} w_m\): in the first case use \(m! A_{m-1}\,m^{3-\sigma}\), in the second \((m+1)! m^2 B_1 A_{m-1}\) with \(d=1\). These are angular \(L^2\) estimates, obtained even by taking the pointwise angular supremum in the product bounds.

Apply the even reconstruction, using the Laplacian data bounded from (4) and the same trace estimate. We obtain an extension \(E_m\) of \(R_m^{\rm ev}\) with
\[
       \|E_m\|_{H^1_x L^2_e}\le C m^{16-\sigma} w_m,\qquad
       \|R_{m+1}^{\rm ev}\|_{L^2(\partial H\times S^2)}
                                     \le C m^{16} w_m .              \tag{10}
\]
For the first Laplacian term \(w_{m-2}\) suffices with the displayed powers, and for the second \(w_{m-1}\) suffices. The extended even part may use projection of the extended equator expression onto the permitted Fourier modes off the wall. Nothing requires that expression to equal the physical equator away from the wall.

Integrate the Helmholtz equation for \(D_e^m U\) by parts with matrix weight \(P^*P\), also integrating over \(e\). The interior error terms besides the energy in (8) are bounded by \(C w_{m-1}(w_m+w_{m-1})\) by (4). In the boundary pairing between \(R_m\) and \(P\partial_\nu D_e^m U\), even and odd parts pair separately. The even term is bounded by \(C\|E_m\|_{H^1_x L^2_e}w_m\), using the volume Green identity with \(P^*E_m\) as test function supported in the outer collar. The odd part of the second factor equals
\[
                  (m+1)^{-1}\nu\cdot\partial_e R_{m+1}^{\rm ev},
\]
so its norm is bounded by the second estimate of (10). The first factor has trace norm at most \(C\sqrt{w_{m-1}w_m}\) by the multiplicative trace inequality, obtained by integrating its squared modulus on normal intervals with a cutoff. Thus the squared energy is at most \(C(m^{16-\sigma}+m^{16-\sigma/2})w_m^2\). This proves (8). Taking the collar narrower if needed, (6)–(8) imply
\[
                 \|r^m P(n) C(n,p)\|_{L^2(dp\,dn)}=o(M_m).            \tag{11}
\]
All such local rows are allowed, so (11) gives the real-wall line assertion in every noncritical chart.

### 4. A single available root gives a second linear constraint

We give the full spectral argument. It uses continuous, recentered tangential frequencies, with the frame chosen anew at the output. We first collect two estimates on the spectra. In the following estimates one can insert a fixed high cutoff above \(r_0\); changes on fixed bounded frequency sets contribute only geometric bounds in the order. For any integer \(j\ge0\) with the indicated moments available,
\[
 \begin{split}
 \sup r^j |C(n,p)| &\le C\big(M_{j+2}+C_0^{j+1}j!\big),\\
 \|r^m\nabla_p C\|_{L^2(dp\,dn)}
                     &\le C\big(M_{m-1/2}+C_0^{m+1}(m!)^2\big).
 \end{split}                                                        \tag{12}
\]
To see this set \(\zeta=\mu n+ip\) on the complex quadric \(\zeta^2=-k^2\). It has real dimension four. At a point of radius \(r\) use orthonormal complex tangent coordinates and the holomorphic implicit graph for the quadric in a ball of radius \(c r\), with uniformly bounded first derivatives by scaling (the gradient has size comparable with \(r\)). The induced Euclidean volume is comparable with \(r^2\,dp\,dn\). Indeed at fixed \(r\) the frame is scaled in all three rotation directions by factors comparable to \(r\) since the real and imaginary vectors are perpendicular and both comparable in length to \(r\); radial motion is perpendicular and of comparable length to the radius increment. In these coordinates the spectrum with the center \(y(n)\) **held fixed** is holomorphic. On balls of size \(D\le c\sqrt r\), its modulus differs from the modulus of the recentered spectrum by a factor between 1 and \(\exp(C D^2/r)\). This follows from the quadratic support gap \(n'\cdot(y(n')-y(n))=O(|n'-n|^2)\) and \(|n'-n|\le C D/r\). For a \(p\) derivative at fixed \(n\) the center is fixed as required. Use holomorphic mean-value and derivative bounds on such balls. With fixed unit size the pointwise estimate loses at most a factor \(C r\) from the volume comparison; \(r^j\) changes by a bounded factor for \(r\ge C(j+1)\). Below this threshold the real bound suffices. For the derivative squared take size \(c\sqrt r\), costing \(C/r\) times the average of \(|C|^2\). On \(r\ge C(m+1)^2\) the weight \(r^{2m}\) changes by a bounded factor on these balls. Integrating the averages costs a fixed constant by Fubini: any ball covering a point has comparable radius to the prescribed ball there, its center is in a fixed enlargement, and both the volume densities and ball volumes are comparable. Below this threshold use the elementary bounded derivative from the surface formula, giving a term bounded by \(C_0^{m+1}(m!)^2\). This proves (12).

Fix a frame with an available contact. In a constant invertible basis choose the first component simple, and take a fixed small positively oriented circle \(\gamma\) in the open right \(b\)-plane around the root. Shrink the frame patch. The first component on the circle stays bounded away from zero and has just one simple zero inside, and on \(a=it,\ z\) real in a small rectangle about zero we have
\[
                  \frac{1}{2\pi i}\int_\gamma U_2/U_1\,db=0 .         \tag{13}
\]
Indeed this holds on the adjacent open side by the common-root assumption and passes to the smooth limits. We use this basis for both \(U,C\) on the patch.

On this rectangle the two fields are, modulo uniformly analytic functions in \(t,z\), the Fourier integrals of
\[
 D(\lambda,\xi;b)=-\frac{\chi_1(\lambda,\xi)}{8\pi^2\lambda}
       e^{-b\theta} C(n,p'),\quad
 \theta=(\xi^2-k^2)/(4\lambda),\qquad
 p'=(\lambda-\theta)v-\xi u,                                         \tag{14}
\]
with synthesis \(e^{-i\lambda t+i\xi z}\,d\lambda\,d\xi\). Take a smooth cutoff zero below a large fixed positive \(\lambda\) and outside \(|\xi|\le c_0\lambda\), one for larger \(\lambda\) and \(|\xi|\le c_0\lambda/2\), with \(c_0>0\) small, and first derivatives \(O(1/\lambda)\). To check the integral, for a source put \(A=a-a_x,\ B'=b-b_x,\ Z=z-z_x,\ Q=AB'+Z^2\). For \(\Re A,\Re B'>0\) and \(Z\) real,
\[
 \frac1{8\pi^2}\int_{\lambda_0}^\infty \int_{\mathbb R}
 e^{-\lambda A-B'(\xi^2-k^2)/(4\lambda)+i\xi Z}\,\frac{d\xi\,d\lambda}{\lambda}
                =\frac{\cos(k\sqrt Q)}{4\pi\sqrt Q}+\mathcal H .
\]
Here \(\mathcal H\) is holomorphic in \(A,Z\) and \(\Re B'>0\). Integrate the Gaussian first to obtain \(\sqrt\pi/(4\pi^2\sqrt{B'})\) times the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B'+k^2B'/(4\lambda))\). On expanding the second exponential the order \(j\) integral with \(s=Q/B'\) is
\[
        \Gamma(1/2-j)s^{j-1/2}
          -\sum_{l\ge0}\frac{(-s)^l\lambda_0^{l+1/2-j}}{l!(l+1/2-j)} .
\]
This follows by integration by parts from the Gaussian formula at \(j=0\). The double remainder series converges normally by the half-integer denominators, and \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives the cosine. The branch is \(\sqrt{B'}\sqrt{Q/B'}\) using the right half-plane roots, agreeing at the physical real end. The sine divided by the radius is entire in \(Q\). The source factor after integration over the wall gives the spectrum in (14) since \(\lambda+\theta=\sqrt{|p'|^2-k^2}\) for large \(\lambda\). Terms removed outside the cone are uniformly analytic by the real Gaussian bound \(\exp(-c\xi^2/\lambda)\) there. The rapid decrease established in Section 1 gives all smooth limits and differentiations, including in \(b\) on compact subsets of its half-plane.

We use the following direct consequences. For \(0\le j\le m\), let \(D_j=\lambda^j D\), extended by zero. Uniformly for each real \(\xi\) and \(b\in\gamma\), in the measure \(d\lambda\,d\gamma_{\rm fr}\) where \(d\gamma_{\rm fr}\) denotes frame volume, we have
\[
 \begin{split}
        \|(1+|\lambda|)^{3/2}D_j\|_2 &\le C w_j,\\
        \|(1+|\lambda|)^{3/2}\nabla_{\lambda,\xi}D_m\|_2
                        &\le C\big(\sqrt{w_{m-1}w_m}+m w_{m-1}
                                         +C_0^{m+1}(m!)^2\big).
 \end{split}                                                        \tag{15}
\]
Indeed \(|p'|^2=(\lambda+\theta)^2+k^2\ge\lambda^2\) by expansion. At fixed \(\xi\) on the cone, \(\lambda\mapsto |p'|\) has derivative bounded above and below by positive constants, and \(v\mapsto p'/|p'|\) is just a circle rotation depending on \(\lambda,\xi\). The derivatives of \(p'\) are bounded, and the multipliers outside \(C\) after factoring out \(\lambda^{j-1}\) are bounded. In the differentiated case their derivatives apart from the power are \(O(\lambda^{-1/2})\) by the Gaussian. Now use (12) and \(M_{m-1/2}\le\sqrt{M_m M_{m-1}}\). In particular the second bound is \(o(M_m)\). Also, for \(l\le m/2\), on the real rectangle
\[
       \|\partial_t^l U\|_{C^6(t,z)}\le C w_{l+10}.                  \tag{16}
\]
This uses (12) for the supremum in (14) with exponent \(l+8\), since the six derivatives cost at most \(C\lambda^6\), the cone has width \(O(\lambda)\), and the integrable remaining power is \(\lambda^{-2}\). The analytic remainder has the required bound.

For a compactly supported \(C^6\) coefficient \(G(t,z)\) in the rectangle, allowed to vary with frame and \(b\), its Fourier transform in these two variables is bounded by \(C\|G\|_{C^6}(1+|\tau|+|\eta|)^{-6}\). We use the convention that inversion has no constant. Convolution evaluated at \((L,0)\), \(L\) large and positive, now gives
\[
 \|L^{3/2}\widehat{G\,\partial_t^j U}(L,0)\|_{L^2(dL\,d\gamma_{\rm fr})}
                      \le C \sup\|G\|_{C^6} w_j,\quad j\le m ,          \tag{17}
\]
where the frame norm is restricted to the patch. Indeed use Minkowski with (15) at \(\lambda=L-\tau,\xi=-\eta\) and \(L^{3/2}\le(1+|\lambda|)^{3/2}(1+|\tau|)^{3/2}\). The analytic remainder is bounded by integration by parts six times with cost \(C^{j+1}(j+6)!\). Moreover for \(j=m\) we can replace the transformed expression by
\[
                  (-i)^m G(0,0)\,D_m(L,0;b)                            \tag{18}
\]
with weighted error \(o(M_m)\) for uniformly bounded \(C^6\) coefficients. Use the segment from \((L,0)\) to \((L-\tau,-\eta)\) and the derivative estimate in (15) at each point. The additional cost \((|\tau|+|\eta|)\) is integrable with the same shift weights and Fourier bound. This extraction does not require a Fourier decay assumption on the coefficient beyond those six derivatives.

Differentiate (13) \(m\) times in \(t\), multiply by a fixed smooth cutoff supported inside the rectangle and equal to one near the origin, and Fourier transform at \((L,0)\). In the differentiated quotient the principal term is the linear row
\[
                        (-U_2/U_1^2,\ 1/U_1)\,\partial_t^m U .
\]
All other terms have at least two factors of positive derivative orders \(l_i\) summing to \(m\). More explicitly expand the quotient at \(U(t,z;b)\) in the increments \(U(t+s,z;b)-U(t,z;b)\) and extract \(m![s^m]\). The coefficients, including the cutoff, have \(C^6\) norms bounded by a geometric constant to the number of factors because the denominator is uniformly separated from zero on the circle. Apply (17) to a largest factor, with the others in the coefficient estimated by (16). The \(C^6\) product norm costs at most another geometric factor. By (3) with \(d=0\), the total weighted norm of these multiple terms is at most \(C m^{7-\sigma}w_m\), including \(m!\). Thus only the principal term remains up to \(o(M_m)\).

Use (18) for that term and integrate over \(b\) on the circle. The output frequency is
\(p'=(L+k^2/(4L))v\). The row acting on this spectrum, ignoring a fixed scalar and the common power \(L^{m-1}\), is
\[
 \frac1{2\pi i}\int_\gamma
  e^{b k^2/(4L)}\left(-\frac{U_2(0,0;b)}{U_1(0,0;b)^2},
                            \frac1{U_1(0,0;b)}\right)\,db .
\]
Here \(0,0\) refer to \(t,z\). Omitting the exponential costs \(O(1/L)\) in the row and hence \(o(M_m)\) in the weighted estimate by the moment of order \(m-1\). By the residue theorem the remaining row is
\[
                   \ell(n,v)=\frac{1}{R_1}\left(-\frac{R_2}{R_1},1\right).
\]
It kills precisely the common root's projective direction in this component basis. We obtain
\[
               \int_{\rm patch}\int_{r_0}^\infty
                         r^{2m+1} |\ell(n,v)C(n,rv)|^2\,dr\,d\gamma_{\rm fr}
                                     =o(M_m^2).                       \tag{19}
\]
Indeed for \(L\ge m+r_0\) the powers of \(r=L+k^2/(4L)\) and \(L\) differ by bounded factors, and the derivative of the substitution is bounded away from zero. The smaller frequencies have contribution bounded in norm by \(C^{m+1}m!\). Changing the field basis back gives the same annihilator conclusion. No small separation scale between two different roots has been used.

### 5. The limiting measures and regularity consequence

The trace masses in (2) tend to one by definition of \(M_m\). On the compact frame bundle extract weak limits entrywise. They are positive matrix measures with positive semidefinite matrix densities of trace one with respect to their trace measures. Equations (11) and (19), tested on compactly supported subpatches, give the asserted line constraints by positivity and continuity of the testing rows. Even for an arbitrary collection of available roots the assertion follows using countably many local charts in the frame and complex root variables: each simple root has a neighborhood in that product where it is the unique such root for its chosen scalar component, and second countability gives a countable subcover. Analytic wall neighborhoods contribute zero by the plane estimate of Section 2 and analytic Dirichlet regularity. If the indicated alternatives cover the bundle, the nonzero limiting mass is impossible, so (1) fails.

In that case \(M_j\le C^{j+1}(j!)^{64}\) at all orders. The plane argument (4) and the fixed spatial Sobolev estimates of Section 3 give the same type of bounds on the closed exterior collar for pure directional derivatives, since shifts by finitely many orders and polynomial factors are absorbed in the geometric constant. Polarization of symmetric multilinear forms costs at most \(j^j/j!\le e^j\), so these are full Cartesian Gevrey bounds. At nonzero conormal the implicit wall graph has the same Gevrey order, using its one-sided jets. For clarity this last statement requires no two-sided extension theorem. At each point in a smaller graph chart use a real component with fixed transverse derivative bounded away from zero. Differentiate its zero trace formally, solve for the transverse displacement in the formal implicit equation, and majorize the Taylor coefficients of order \(j\) after division by \((j!)^{63}\). This reduces to the ordinary analytic implicit majorant with geometric coefficients: for a composition of order \(l\) with positive input degrees \(j_i\) summing to \(j\), \(l!\prod j_i!\le j!\), by the multinomial count or maximizing the product at \(j-l+1,1,\dots,1\). The linear transverse term is moved to the left before the recursion. Summing absolute coefficients in the two tangential variables only changes geometric constants. The convergent scalar implicit majorant therefore bounds the normalized coefficients geometrically, uniformly in the chart. This proves the claimed regularity.

