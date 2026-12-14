# Characteristic plane traces and unbounded angular orders at a moving axial end

## Statement

Let \(k>0\), let \(d\) be a prescribed unit vector, and use real orthonormal axes with third axis \(d\). The material \(A\) is nonempty, bounded, open and path connected in three dimensions. It has a compact connected smooth embedded one-sided complete boundary and connected full exterior. Its total field at the one incident plane \(e^{ikx_3}\) vanishes on that boundary. The scattered field is outgoing with leading term \(e^{ikr}F(\theta)/(4\pi r)\). No genus restriction is imposed. The origin can be translated to the point on any proposed axis parallel to \(d\) at height zero.

Use both physical signs, the total and its conjugate. Their literal complex continuations on marked charts are
\[
 V_\epsilon=e^{\epsilon ik Z_3}-
    \int_{\partial A}\frac{e^{\epsilon ik r_y}}{r_y}\,d\mu_\epsilon(y),
 \qquad \epsilon=\pm1,\qquad r_y^2=(Z-y)^2 .
\]
Here \(\mu_+\) is the true conormal into the fluid times surface measure divided by \(4\pi\), and \(\mu_-=\overline{\mu_+}\). All complex squares are bilinear. Choose a disk of offsets \(b\ne0\) missing the projection \(q=y_1+iy_2\) of the closed solid. The square root of \(b-q\) is required to have a continuous determination over that solid on this disk. Choose either such marking, common to the two signs. Write
\[
 a=Z_1-iZ_2=t^2,\qquad c=Z_1+iZ_2=b-u^2,\qquad Z_3=tu,\qquad
 r_y=t\sqrt{b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2}.
\]
For large complex \(t\) on each bounded \(u\)-set use the indicated leading root. Fix either branch \(g=\sqrt b\) on the disk, independently of the source marking. The following functions on the **fixed** characteristic plane \(c=0\) will be used even for a **moving** graph. Put
\[
   L=\epsilon ik t g,\qquad Y=u/g,\qquad
   h_{\epsilon,n}(b)=[L^n]V_\epsilon(L,b,1),\qquad n\in\mathbb Z.     \tag{1}
\]
Brackets mean the Laurent coefficient on a full exterior annulus with the other displayed parameters fixed.

**A.** For either sign alone the total cannot vanish on the fixed plane in the above parametrization for all large \(t\) and all \(b\) in an open subdisk. This assertion works on a trapped marking too.

**B.** Suppose there is a common graph for the two actual signs
\[
     u=\gamma(t^{-1/h},b),\qquad \gamma(0,b)=g(b),\qquad
                   h\ge1 \text{ an integer},                         \tag{2}
\]
holomorphic near the zero parameter and an open subdisk, on which both totals vanish for all large \(t\) on that cover. The graph is unrestricted beyond these conditions. Then every function (1) continues on the universal cover of \(b\ne0\). The family of traces cannot all be meromorphic at zero on a common finite cover with a common bound on pole order. More precisely, suppose on that universal cover all traces for both signs have a common period \(2\pi i H\) in \(\log b\), \(H\) a positive integer. On writing \(b=z^H\), there must be **unbounded positive integers** \(m\) for which some trace (1) has nonzero Laurent coefficient at \(z^{-Hm}\). This uses only the integer powers in \(b\). Allow arbitrary noninteger powers on this cover and essential singularities. In particular, if every trace is individually meromorphic there, their pole orders cannot be uniformly bounded.

The proof obtains a one-sided angular obstruction for each missing integer power, with no assumption of meromorphic continuation at the traveling singularity of the radial Borel transform. It does not show that every candidate pair produces a graph or exclude arbitrary singular or multivalued traces. General CB uniqueness remains open.

## Proof

### Angular transport

We often omit the sign. Put \(A_n(b,Y)=[L^n]V(L,b,Y)\). On compact parts of the disk these coefficients are entire in \(Y\). Indeed the large circle for their calculation may be taken successively larger for larger bounded sets of \(Y\). Green's formula applied to the zero extension of the total gives the conormal representation in the statement.

Put \(D=b\partial_b\) at fixed \(L,Y\) and \(D_L=L\partial_L\). In \(T=\epsilon ik t,b,u\) the Helmholtz equation is
\[
 [2(T\partial_T+1+u\partial_u)\partial_b+\partial_u^2-T^2]V=0
\]
by direct substitution in \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2\). The old \(b\) derivative becomes \(b^{-1}(D+(D_L-Y\partial_Y)/2)\). Multiplication by \(b\) gives
\[
 \big[(1-Y^2)\partial_Y^2-2Y\partial_Y+
 D_L(D_L+1)-L^2+2(D_L+1+Y\partial_Y)D\big]V=0 .
\]
Hence \(a_{n,j}=[(Y-1)^j]A_n(b,Y)\) obeys
\[
  2(j+1)(D-j-1)a_{n,j+1}
     =a_{n-2,j}-(n+j+1)(n-j+2D)a_{n,j}.                           \tag{3}
\]
All \(n\) occur, including the negative tail. In particular only **positive** Euler exponents are resonant in advancing this recurrence.

At fixed \(L,b,Y\), the target coordinates are
\[
       a=-L^2/(k^2 b),\qquad c=b(1-Y^2),\qquad Z_3=L Y/(\epsilon ik).
\]
The replacement \((L,Y)\mapsto(-L,-Y)\) leaves the target unchanged and reverses all roots. The result of summing the two values of the same sign is the entire function of physical coordinates
\[
 R_\epsilon(Z)=2e^{\epsilon ik Z_3}
        -2\epsilon i\int_{\partial A}\frac{\sin(k r_y)}{r_y}\,d\mu_\epsilon(y)
      =2e^{\epsilon ik Z_3}
        +\int_{S^2} f_\epsilon(\theta)e^{ik\theta\cdot Z}\,d\sigma(\theta).
                                                                    \tag{4}
\]
Here spherical averaging of the plane gives \(\sin(kr)/(kr)\). Thus \(f_+=ik F/(8\pi^2)\) and \(f_-(\theta)=\overline{f_+(-\theta)}\), since \(F(\theta)=-4\pi\int e^{-ik\theta\cdot y}d\mu_+(y)\). In particular
\[
 [L^n]R_\epsilon=A_n(b,Y)+(-1)^n A_n(b,-Y).                        \tag{5}
\]
The left side is single valued for all \(b\ne0\) and entire in \(Y\). The opposite argument on the right is important.

### The fixed plane

If (1) vanishes for all \(n\) for one sign, (3) makes \(a_{n,j}\) a polynomial in \(b\) of degree at most \(j\) with zero constant. This follows by induction for all integers \(n\) at once. The homogeneous term added at step \(j+1\) is a constant times \(b^{j+1}\), and the known polynomial on the right has degree at most \(j\). On every smaller offset disk the polynomial norms have \(j\)-th roots tending to zero for fixed \(n\), by entire dependence on \(Y\). The same holds on every compact \(b\)-set, by expanding the polynomials about the center of the smaller disk and applying Cauchy's estimate there, which costs at most a fixed exponential in \(j\). Thus (5) has zero constant Laurent coefficient in \(b\), for every \(n\).

At \(Y=1\) this would give
\[
  0=[b^0] R_\epsilon
    =2e^L+\int_{S^2} f_\epsilon(\theta)
                 e^{\theta_3 L/\epsilon}\,d\sigma(\theta)
\]
for every \(L\), by (4) and the fact that \(c=0\). Coefficient extractions commute on finite product circles. The integral tends to zero on the imaginary \(L\) axis at infinity by integration over latitudes and the Riemann–Lebesgue lemma. This contradicts the plane term and proves A.

### Entire angular dependence along offset paths

We use the single-sign calculation reproduced in the appendix below. Its variables \(T,\zeta,X\) are \(\epsilon ikt,u/T,T^2\). Its functions \(C\) and \(J_s\), with \(s\ge0\) an integer index, are formed from the scattered source integral, without the incident plane. Equations (5), (7), (17) there and the paragraph following (17) give, under (2) with center \(P=0\), continuation along every compact path in \(b\ne0\) of
\[
    \partial_\zeta^v J_s(b,0),\qquad
    |\partial_\zeta^v J_s(b,0)|\le C_\eta B^{s+1}\eta^v(v!)^2
                     \quad (\eta>0).                                \tag{6}
\]
Here \(B\) may depend on the path and its small neighborhoods but is independent of \(v,\eta\). In fact in the estimate after the jump in the appendix the paths for the \(K\) transform are fixed, the initial bound \(B^{s+1}\) comes from one fixed large circle and the integrations of \(\partial_b J_s=sJ_{s-1}\) raise this base by at most the path length. Equivalently use the binomial theorem on these integrations. At the initial offset the \(J_s\) are jointly holomorphic on one fixed tilt disk with geometric bounds in \(s\), so the initial derivative bounds there have the same property. The calculation applies on the original open subdisk, using the indicated branch and one graph, without a hypothesis about the type of an entire transverse function after continuation.

We need the whole fixed-\(u\) Laurent coefficient along the path, not just its individual derivatives. For the cosine part of the potential its \(T^n\) coefficient is
\[
  \epsilon ik
    \sum_{j\ge0,\ n+j+1=2m}
               \frac{u^j}{j!}\partial_\zeta^j C_m(b,0).             \tag{7}
\]
This is first obtained by Taylor expansion in \(u\) on a sufficiently large contour. There are only finitely many terms with \(m<0\). They continue by the identity \(C_{-m}=\partial_\zeta^{2m}C_m\) for \(m>0\) in the appendix. For \(m\ge0\) substitute its formula for \(C_m\). Up to a fixed constant the absolute bounds at indices \(j,l\), with \(l\ge0\), are
\[
 \frac{|u|^j}{j!}\binom{m+2l}{l}
 \frac{C_\eta B^{m+2l+1}\eta^{j+2l}((j+2l)!)^2}
      {4^{m+2l}((m+2l)!)^2}.
\]
For \(j\ge m\) use \((j+2l)!\le 2^{j+2l}(m+2l)!(j-m)!\). Since \(j-2m=-n-1\) is fixed, \(((j-m)!)^2/j!\) grows at most polynomially for fixed \(n\), by the binomial formula and a fixed factorial shift. For \(j<m\) the factorial ratio before squaring is at most one. Thus an arbitrarily large fixed \(u\)-disk is allowed by taking \(\eta\) small enough, with normal convergence. This argument works for each required finite derivative when treating a negative \(m\). The sine and incident terms are entire in the physical coordinates. Substitution of \(u=gY,\ T=L/g\) now proves that each \(A_n\) continues jointly, entire in \(Y\), along all offset paths on the universal cover. In particular the trace (1) has the claimed continuation. The argument does not sum the continued series in \(L\).

### Recovering a missing angular order

Assume the period in B, and work with \(b=z^H\). For a single sign and integer \(m\ge1\) suppose
\[
                [z^{-Hm}] h_{\epsilon,n}=0
                           \quad\hbox{for every } n.                \tag{8}
\]
The functions need only be single valued and holomorphic on the punctured \(z\)-plane, with no assertion at the origin. Recurrence (3) gives
\[
     a_{n,j}(z)=p_{n,j}(z)+\log z\,q_{n,j}(z)
\]
with \(p_{n,j}\) holomorphic on the punctured plane and \(q_{n,j}\) a polynomial in the powers \(z^H,\ldots,z^{Hj}\), zero for \(j=0\). Moreover \(p_{n,j}\) has no term of degree \(-Hm\). Indeed \(D=H^{-1}z\partial_z\). Inversion of \(D-j-1\) in the ordinary Laurent series divides by the exponents divided by \(H\) minus \(j+1\), except at the one resonant power \(z^{H(j+1)}\), which produces a logarithm. None of the prior logarithmic powers resonates. Their inversion, or application of \(D\), only produces terms at their own positive exponents, with and without a logarithm. The homogeneous integration constant multiplies the new positive power. These Laurent operations converge on compact annuli and prove the assertions by induction.

For each fixed \(n\), on a fixed circle around zero use one full turn of the \(z\) argument and the next turn. The difference of the two values divided by \(2\pi i\) gives \(q_{n,j}\). Thus the norms of both \(p_{n,j}\) and \(q_{n,j}\) there have \(j\)-th roots tending to zero by the full angular continuation just proved. Their Taylor series in \(Y-1\) sum normally for all bounded \(Y\), uniformly on the circle and compact annuli by the same proof. This is why continuation of the angular coefficient was established before summing the recurrence. In (5) the total logarithmic coefficient is zero by single valuedness. The regular part consequently gives
\[
                    [b^{-m}]R_\epsilon=0
                         \quad\hbox{for all } L,Y.                  \tag{9}
\]
Indeed this holds first for every \(L\)-coefficient by (8), and the left side of (5) comes from an entire function in \(L\) at every fixed \(b\ne0,Y\).

For \(L\ne0,\ Y^2\ne1\) varying \(b\) runs along a complex transverse rotation with \(a\) proportional to \(1/b\) and \(c\) proportional to \(b\). In particular for each real circle of positive transverse radius in physical space, take \(L=\epsilon ik|Z|,\ Y=Z_3/|Z|\). Then \(b\) runs around a circle as the physical azimuth increases and its argument increases by the same angle. Thus (9) deletes Fourier order \(-m\) of \(R_\epsilon\) about the axis. It deletes the same order of \(f_\epsilon\) by injectivity and rotation covariance of the spherical plane integral. Injectivity follows by Fourier transformation of the finite measure on the sphere of radius \(k\).

If the positive integers detected in B were bounded, (4) and the two signs would leave just finitely many azimuthal orders of \(F\).

### Consequence of a finite angular spectrum for a genuine material

We give the needed physical argument. Write \(s\) for the genuine outgoing scattered field. Rotation about the axis preserves the Helmholtz equation and outgoing expansions. Outside a large ball take the finite angular decomposition \(s=\sum_{j\in J}s_j\) from that of the far field by rotation and outgoing uniqueness, retaining only nonzero modes. The set \(J\) is nonempty since otherwise the nonvanishing incident plane would have zero wall trace. In the whole connected own exterior take the same components by applying the Lagrange polynomials for the eigenvalues \(ij,\ j\in J\), of the infinitesimal rotation operator to \(s\). The identities for their sum and their infinitesimal rotations continue by real analyticity. Thus on every exterior orbit segment the rotated scattered value is \(A_x(w)=\sum_{j\in J}s_j(x)w^j\), with \(w=e^{i\phi}\) for rotation angle \(\phi\). This remains true by limits at the wall, and the incident plane \(p\) is invariant.

If the rotation field is transverse to the wall somewhere, a small patch sweeps an open set of fluid from which some rotation along such a segment reaches the wall. If just one mode is present this makes \(|s|=1\) on an open set, impossible by real analyticity and decay. Otherwise put \(C_x(w)=\sum_{j\in J}\bar s_j(x)w^{-j}\) and \(l=\max J-\min J>0\). On the swept open set the polynomial \(w^l(A_x C_x-1)\) and the Laurent polynomial \(p(x)+A_x\) have a common nonzero root. Clear the latter's negative powers by a fixed power of \(w\), using a polynomial degree bound attained generically. Their polynomial resultant vanishes throughout the connected exterior by real analyticity. In taking the resultant the first polynomial has generic degree \(2l\) and generic nonzero constant term by the two extreme modes, so this technical restriction presents no problem on an open patch.

Choose a real direction \(\theta\) off the axis with both extreme far modes nonzero. This is possible by real analyticity. On \(x=\theta/v\) for small positive \(v\),
\[
               s_j(x)=v e^{ik/v} b_j(v)
\]
with all \(b_j\) holomorphic near zero and the extreme ones nonzero there by the compact source formula. In the first polynomial the phases cancel, using \(b_j^\sharp(v)=\overline{b_j(\bar v)}\) for the reflected factors. The leading and constant coefficients are \(v^2\) times analytic units. Divide the other polynomial by \(e^{ik/v}\), so its Laurent expression before clearing is
\[
                  e^{ik(\theta_3-1)/v}+v\sum b_j(v)w^j .
\]
The resultant identity extends to the punctured \(v\)-disk. Every root of the first polynomial is nonzero there and both the root and its reciprocal are \(O(|v|^{-2})\) by the polynomial root bound. Along a ray where the displayed exponential grows exponentially in \(1/|v|\), the second polynomial has no such root. This contradicts the zero resultant since the first polynomial retains its full degree.

The rotation field is therefore everywhere tangent. Its complete flow preserves the compact wall and the material side, and uniqueness of the exterior solution makes the true conormal rotation invariant.

### Excluding the graph in this last case

Let \(R\) be the largest transverse radius of the closed material. If a clear offset had \(|b|<R\), rotation of a point attaining \(R\) would give a material-closure loop on which \(b-q\) has winding one, contrary to the chosen square root. Equality \(|b|=R\) is excluded by clearance. Hence \(|b|>R\).

Fix such a \(b\), and follow (2) with \(|t|\) large. The variable \(u\) is bounded. Carry out the complex transverse rotation
\[
                 (a,c)\longmapsto(\lambda a,c/\lambda)
\]
from \(\lambda=1\) to \(1/|t|\) along positive reals. The squared distances differ from \(t^2 b\) by at most \(|t|^2 R+O(|t|)\) along this path. This follows from the terms \(-\lambda a q-(c/\lambda)\bar q-2tu y_3+|y|^2\). There is a uniform root margin and the marking agrees with one of the two central choices, simultaneously over the connected source. Both field values are constant along the path by rotation invariance on the unit circle and holomorphic continuation. At its end \(r_y=\sigma t g+O(1)\) uniformly for a common \(\sigma=\pm1\). Hence the product of the moduli of the two potential integrals is \(O(|t|^{-2})\), whereas the incident product is exactly one. This contradicts (2) and proves B.

### Appendix with the single-sign continuation calculation

The following calculation is included in full to supply (6). Its statement, notation, equation numbers and internal appendix are local to it. In the application the center is zero. Its symbol \(Y\) is unrelated to the normalized angular variable used above.

# A real line integral for the full radial continuation and its axial obstructions

## Statement

Fix \(k>0\) and a prescribed real unit direction \(d\), and use orthonormal axes with third axis \(d\). The physical experiment on a nonempty bounded connected open sound-soft material with compact connected smooth embedded one-sided complete boundary and connected own exterior has total \(e^{ikd\cdot Z}+s\) with zero trace, satisfying Helmholtz in the entire own exterior. The outgoing field has convention \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\). No genus or joint-exterior restriction is made.

Fix either sign \(\epsilon=\pm1\). On the real exterior and then on specified complex determinations, write the total or its physical conjugate as
\[
     e^{\epsilon ik Z_3}-S,\qquad
     S=\int \frac{e^{\epsilon ik r_y}}{r_y}\,d\mu(y),
          \qquad r_y^2=(Z-y)^2 .
\]
Squares in complex space are bilinear. For the plus sign one may use the actual exterior normal derivative on the wall times area divided by \(4\pi\), normal from material into fluid, and for the minus sign its conjugate. This is Green's formula for the zero extension. One can equally use a compact smooth volume representation in the closed material by extending the correction smoothly inside, applying \(-\Delta-k^2\), and using radiation uniqueness. All the local integral arguments work for finite complex measures of compact support.

Use
\[
 a=Z_1-iZ_2=t^2,\quad Z_3=tu,\quad c=Z_1+iZ_2=b-u^2,\quad
 T=\epsilon ikt,\quad \zeta=u/T,\quad X=T^2,\qquad q=y_1+i y_2 .
\]
Set
\[
 G_y=b-q-2\epsilon ik y_3\zeta-k^2\bar q\zeta^2,\quad
 B_y=-k^2\bar q,\quad H_y=-k^2(|y|^2-b\bar q).
\]
Work initially near a pair \((b_*,\zeta_*)\) where \(G_y\) misses zero on the compact source and has a continuous choice of square root over that source. These are real line parameters in the sense that \(G_y=0\) in real \(y\) specifies a line. Indeed its linear part is a nonzero complex null covector, so its real and imaginary parts have equal nonzero lengths and are orthogonal. Use the determination \(r_y=t\sqrt{G_y+H_y/X}\) from that choice at large \(|t|\), including both \(t\) and \(-t\) at fixed \(\zeta,b\). Write
\[
 \mathcal L(b,\zeta)=
   \int\frac{\cosh\sqrt{-B_yG_y}}{\sqrt{G_y}}\,d\mu(y).                \tag{1}
\]
The numerator uses the entire series in \(-B_yG_y\). In a frame centered on a clear axial line the value at \(b=\zeta=0\) uses precisely the real cylindrical wave
\(\cos(k|q|)/\sqrt{-q}\) on the chosen determination. This is a pairing with the actual source in real space.

**Exact continuation.** Along any finite piecewise smooth path in \(b\) at fixed \(\zeta_*\), (1) continues as a holomorphic germ in both variables if and only if the full marked radial correction continues over that path. Radial continuation means compatible holomorphic determinations for all sufficiently large \(|T|\) in successive base neighborhoods, single valued in \(T\) on each exterior annulus, with compactwise bounds \(C e^{M |T|}\). It is enough for a continued correction to be holomorphic there, with the two markings related by \(T\mapsto-T\) as at the start. The growth bound then also holds. Constants and the lower cutoff may depend on the compact path. We give direct inverse formulas. The continued scalar keeps the part changing sign under reversal of the distance roots, which the entire sine wave alone does not retain.

**Restriction from a zero sheet.** Now use \(\zeta_*=0\), \(b\) in a disk missing the projection by \(q\) of the closed material, and the above physical setup. Suppose, on the chosen determination, for this one sign, a zero graph on a finite cover is given for all large complex \(t\) by
\[
          u=\gamma(t^{-1/h},b),\qquad h\in\mathbb N,\qquad
          g(b)=\gamma(0,b)\ne0,\qquad g(b)^2=b-P,                    \tag{2}
\]
with \(P\) constant. We need only a graph holomorphic through zero in the first variable for each fixed \(b\), allowing the germ and its radius to depend on \(b\). Then **every**
\[
                    \partial_\zeta^j\mathcal L(b,0),\qquad j\ge0,     \tag{3}
\]
continues along every finite piecewise smooth path from the disk in \(\mathbb C\setminus\{P\}\). The same conclusion holds for every fixed Laurent coefficient of the part \(t\int\cos(k r_y)/r_y\,d\mu(y)\) at infinity and each fixed tilt derivative of that coefficient. These are statements on paths, allowing monodromy. Thus a second singular offset even in one such germ prevents the indicated graph. This includes paths out of a bounded complementary component of the projection. The assertion concerns continuation of the initial germs, without identifying them with separately chosen roots at the other end.

There is a further alternative for the whole family. Write
\[
 S(T,b,u)=\sum_{m\in\mathbb Z} c_m(b,u) T^m,\qquad
 \mathcal F(\lambda,b,u)=\sum_{m\ge0}m!\,c_m(b,u)\lambda^{-m-1}.
\]
The first expansion here is at **fixed \(u\)**. For each initial \(b\), the latter transform continues with entire \(u\) along all \(\lambda\)-paths from large modulus avoiding \(0,\pm g(b)\), with local holomorphic parameter margins. If along all those paths the continued transform has locally uniform finite exponential type in \(u\), then the full marked radial correction continues at zero tilt with joint neighborhoods along every offset path avoiding \(P\). Thus any failure of such continuation requires loss of the finite exponential type somewhere, even though all the individual tests (3) continue. Finite type means a bound \(C e^{M|u|}\) locally on the continued charts, with no universal \(C,M\) required.

The last conclusion is conditional on the type bound. Neither convergence of the tilted Taylor series after arbitrary continuation nor the existence of (2) for a competing wall is assumed as a fact about the general problem. This does not resolve the original uniqueness question.

## Proof

### The change of radial variable

Write \(D=\partial_\zeta^2\), and in formulas using both \(T\) and \(\zeta\) remember \(u=T\zeta\). Introduce the even function of \(T\)
\[
 C(X,b,\zeta)=t\int\frac{\cos(k r_y)}{r_y}\,d\mu(y)
   =\frac{T}{2\epsilon ik}\big(S(T,b,T\zeta)-S(-T,b,-T\zeta)\big).
\]
The sum instead of the difference gives \(2i\epsilon\int\sin(k r_y)/r_y\,d\mu(y)\) before multiplying by the prefactor. This sum is entire in the physical coordinates and has bounds \(C_K e^{M_K|T|}\) on compact base sets at large \(|T|\), since \(r_y^2=t^2(G_y+H_y/X)\). Thus \(C\) suffices to restore the marked field.

For a complex variable \(Y\), form the entire function
\[
 f(Y,G)=\frac{\cosh\sqrt{YG}}{\sqrt G},\qquad
 B(Y,b,\zeta)=\int f(Y-B_y,G_y)\,d\mu(y)
             =\sum_{n\ge0} B_n(b,\zeta)Y^n .                         \tag{4}
\]
Here entire refers to \(Y\). In the initial charts \(B\) has compactwise bounds \(C_1 e^{C_2\sqrt{|Y|}}\). Directly from the series, \(4 f_{YG}=f\) and \(Y f_Y=G f_G+f/2\). In particular
\[
         B_0=\mathcal L,\quad
         J_n=4^n(n!)^2 B_n,\quad \partial_b J_n=nJ_{n-1}\quad(n\ge1).
                                                                        \tag{5}
\]
On compact base neighborhoods \(|J_n|\le C A^n\), by Cauchy with radius of order \(n^2\).

The following identity is an ordinary convergent expansion in differential operators on the tilt only:
\[
 C(X,b,\zeta)=\sum_{n\ge0}(X+D/X)^n B_n(b,\zeta).                       \tag{6}
\]
To prove it, work with one \(y\) and write \(G=G_y,\ \beta=B_y,\ H=H_y\). We have \(G_{\zeta\zeta}=2\beta\) and \(G_\zeta^2=4(\beta G+H)\). With an independent small parameter \(v\), set
\[
 M(X,v)=f\left(\frac{X-\beta}{1-\beta v},\,G+vH\right).
\]
Then \(M_v=D M_X\). Indeed with arguments \(Y,G'\) on the right, the latter expression is
\((\beta f/2+(\beta G+H)f_{G'})/(1-\beta v)\), which also follows on differentiating in \(v\) by the homogeneity of \(f\). The \(v\)-series at zero is therefore
\(\sum_{l\ge0} v^l D^l\partial_X^l f(X-\beta,G)/l!\).
At \(v=1/X\) this gives \(f(X,G+H/X)\), the integrand of \(C\) with the selected root. Expanding the initial value in \(X\) gives (6). The Taylor radius in \(v\) is bounded below uniformly for each compact base set with a root margin, independently of \(X\).

For clarity on absolute convergence, on a smaller tilt disk with fixed margin \(r\) the term with \(n=m+l\) and \(l\) occurrences of \(D/X\) is bounded by
\[
 C A_1^{m+l}\frac{|X|^{m-l}(2l)!r^{-2l}}{(m+l)!\,m!\,l!}
 \ \le\ C\frac{(A_1|X|)^m}{(m!)^2}
             \left(\frac{4A_1}{r^2|X|}\right)^l .
\]
This gives normal convergence, permits the integrations and rearrangements for large \(|X|\), and yields a bound \(C'e^{C''\sqrt{|X|}}\). It applies unchanged whenever the compactwise geometric bounds on \(J_n\) hold.

Write \(C_m=[X^m]C\), where the Laurent expansion is at fixed tilt. For \(m\ge0\) formula (6) gives
\[
 C_m=\sum_{l\ge0}\binom{m+2l}{l} D^l B_{m+2l},\qquad
 C_{-m}=D^m C_m\quad(m>0).                                           \tag{7}
\]
Its inverse is
\[
 B_n=\sum_{l\ge0}(-1)^l d_{nl} D^l C_{n+2l},\qquad
 d_{00}=1,\qquad d_{nl}=\frac{n+2l}{n+l}\binom{n+l}{l}\quad(n+l>0). \tag{8}
\]
For finite polynomials this follows by writing \(X^m+(D/X)^m\), \(m\ge1\), as a polynomial in \(Y=X+D/X\). Starting with \(2,Y\), the recurrence is \(P_{m+1}=Y P_m-D P_{m-1}\), giving coefficient \((-1)^l d_{m-2l,l}D^l\) of \(Y^{m-2l}\). The constant Laurent term is used just once. For the infinite sums substitute (7) in (8). At total derivative \(D^s\) only \(B_{n+2s}\) enters, with the sum of absolute combinatorial weights at most \(C^{n+s+1}\). Its contribution is bounded by a constant times \(C_3^{n+s+1}(2s)!/((n+2s)!)^2\) after a fixed tilt shrink. This justifies the same algebra. In particular
\[
                  \mathcal L=C_0+2\sum_{l\ge1}(-1)^lD^l C_{2l}.          \tag{9}
\]

### Exact domains in the offset variable

If \(\mathcal L\) continues on a path with joint neighborhoods, the initial \(J_n\) continue by (5) and ordinary integration along the path. A common smaller tilt disk exists by compactness. More explicitly the generating function \(K\) near large \(|p|\) obeys
\[
 K(b,p,\zeta)=\sum_{n\ge0}\frac{J_n(b,\zeta)}{(b-p)^{n+1}},
       \qquad \partial_b K=\frac{\partial_b\mathcal L(b,\zeta)}{b-p}.   \tag{10}
\]
Differentiation here fixes \(p\). The integral of the right side continues \(K\) uniformly near infinity along any compact path where \(\mathcal L\) continues. The series at infinity in \((b-p)^{-1}\) still starts with order one. Its first coefficient is \(\mathcal L\), by (10) and the initial value. The other coefficients satisfy (5) and have compactwise geometric bounds by Cauchy, also on slightly extended path charts. This gives the assertions about \(J_n\), then (6) restores the required high radial branch.

Conversely with the radial growth bound the \(C_m\) for \(m\ge0\) are bounded by \(C A^m/(m!)^2\) on every compact base set by the large-circle Cauchy estimate. Equation (9) converges normally there after taking a tilt margin, so it continues \(\mathcal L\).

Here is also the growth justification if the marked radial branch initially continues only holomorphically. In the coordinates in the statement the Helmholtz equation for \(C\) reads
\[
              4X C_{Xb}=(X-X^{-1}D)C .                               \tag{11}
\]
For example \(S\) at fixed \(T,b,u\) satisfies
\(2(T\partial_T+1+u\partial_u)\partial_b S+S_{uu}-T^2 S=0\)
by the coordinate change from \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2\). Use \(u=T\zeta\) and multiply by \(T\), then take the even part. For a compact continued path there is a common tilt disk and a common high radial threshold by a finite chain of overlap charts. Take \(X_0\) sufficiently large positive above that threshold. Integrate (11) in \(X\) from \(X_0\) and in \(b\) from the starting point, using the two known traces. Use paths winding a bounded amount on the circle of radius \(X_0\), then moving out radially. With \(L\) their length and \(I=\int |dX|/|X|^2\), we have \(L\le C|X|\) and \(I\le C/X_0\). Use a fixed upper length \(D_0\) for the offset paths including small endpoint extensions. The sum of the two initial traces minus the corner has sup norm along these paths bounded by \(A e^{M\sqrt{|X|}}\) on a slightly smaller tilt disk, by the original radial estimate at the initial offset and compactness at \(X_0\).

The resulting iterated integral series has, relative to this bound, the following majorant for the terms with \(j\) ordinary and \(l\) differentiated integrations:
\[
   \frac{(D_0/4)^{j+l}}{(j+l)!}\frac{L^j I^l}{j!l!}
                           \frac{(2l)!}{r^{2l}},
\]
where \(r\) is a remaining tilt margin. This follows from the ordered integration simplices, summed over all orders of the two types, and Cauchy's estimate on the initial traces. The bound sums to \(O(e^{C\sqrt{|X|}})\) for \(X_0\) sufficiently large, since \((j+l)!\ge j!l!\). The remainders on each finite radial path tend to zero by the very same bounds applied to the continued unknown, which has finite sup on that compact set with the tilt margin. This proves the asserted estimate. It concerns \(C\), and the other part of the correction was already entire with the required bounds. The proof of the exact continuation assertion is complete.

### Selecting a joint graph

Only the pointwise version of (2) is needed. We allow a different choice of germ at each \(b\), with the fixed positive integer \(h\) and the fixed \(P\) in (2). We do not differentiate pointwise choices. First we prove that **every** relatively compact open subdisk contains a smaller open disk carrying some jointly holomorphic graph with the same square condition. Later we transfer continuation to the entire starting disk.

Put \(w=t^{-1/h}\) and denote the signed total by \(Q(w,b,u)\). On the closure of a still smaller disk of offsets and every fixed bounded \(u\)-disk this is holomorphic with a margin for \(0<|w|<\rho\), by the leading-root formula. Fix a bound \(M\) larger than all \(|b-P|^{1/2}+1\) there and take this domain with \(|u|\le M+1\). If \(Q\) is identically zero there we can simply choose a local square root of \(b-P\) as joint graph. Otherwise it stays nonidentically zero on open subdomains by the identity theorem.

Cover the closed offset disk by the countably many sets of \(b\) admitting a holomorphic graph on \(|w|<s\), bounded by \(M\), satisfying the zero equation off zero and the prescribed square at zero, for \(s\) decreasing to zero below \(\rho\). These sets are closed by Montel's theorem and passage to the limit. Baire's theorem gives an interior offset disk \(B_0\) for a common \(s\). At some \(0<|w_0|<s/6\) and \(b_0\in B_0\) the function \(Q(w_0,b_0,\cdot)\) is not identically zero. Choose a circle in \(u\) of radius between \(M\) and \(M+1\) missing its zeros. The enclosed roots, with multiplicities, form the roots of a monic polynomial holomorphic in \((w,b)\) locally, by contour integration of the power sums using \(Q_u/Q\) and Newton's identities. Perturb \((w_0,b_0)\) within this neighborhood to a point of maximal number of distinct enclosed roots, still obeying the strict inequalities. On shrinking to a product disk, these distinct roots are finitely many holomorphic functions. Indeed each separate small root circle keeps its multiplicity and cannot split by maximality, so its enclosed root is the power sum of degree one divided by the multiplicity. Use \(w_0,b_0\) henceforth for the perturbed point.

Each admissible graph near \(w_0\) is one of these functions. On a closed smaller \(b\)-disk the set admitting a graph coinciding with a particular function there as a \(w\)-germ is closed, again by normal families and the identity theorem on the common small \(w\)-disk. Some one function works throughout a nonempty open disk of \(b\)'s. Its Taylor coefficients in \(w-w_0\) are holomorphic in \(b\), and bounded by \(M(2/s)^j\) at degree \(j\), by the individual bounded extensions on \(|w|<s\). Their normally convergent series on \(|w-w_0|<s/2\) gives the required joint extension through zero. It has the required square at zero since each individual extension is unique for that germ.

On each selected joint graph the appendix proves the stated continuation of \(\mathcal F\). To see why this suffices at an arbitrary starting offset \(b_*\), take its prescribed path at \(p=b_*-\lambda^2\), starting sufficiently far out, avoiding \(P,b_*\). Choose a small disk about \(b_*\) with closure in the starting region and disjoint from the compact \(p\)-path. The initial transform is available over the whole disk at the initial \(p\) with the chosen square root. Choose a joint-graph subdisk inside it by the preceding argument. At one offset there, the same \(p\)-path lifts via \(\lambda=\sqrt{b-p}\) to a path avoiding zero and both roots of \(b-P\). Thus the transform continues there with entire transverse dependence. The second continuation fact for (5) of the appendix transfers that continuation back to \(b_*\) with a margin, since the equation and its initial data do not involve the chosen graph. This proves the required assertion for all initial offsets. In particular none of the derivatives of the graph used in the appendix are applied to arbitrary pointwise selections.

### The transform information supplied by a graph

Assume (2). For each initial \(b\), the germ \(\mathcal F\) at large \(\lambda\) continues with entire \(u\) along every finite piecewise smooth path avoiding \(0,\pm g(b)\), including an open margin in \(b\) and near the path. The proof of this input is included in the appendix. It is the part of the earlier axial graph argument that uses one actual sign and does not pass to the entire sine wave.

We will recover the individual tilt derivatives in (10) directly from that transform. This step keeps the selected determination even on a trapped chart. Write \(z=(b-p)^{-1}=\lambda^{-2}\) and
\[
 A_j(z,u)=\sum_{m\ge1}(2m-1)!\,c_{2m-1-j}(b,u) z^m .
\]
For fixed \(j\), this germ continues from small \(z\) along paths avoiding \(0,1/(b-P)\), with entire \(u\). Indeed use the even part in \(\lambda\) of \((-\partial_\lambda)^j\mathcal F\) and add the missing finite polynomial from \(2m-1-j<0\). The coefficients of negative index are entire in \(u\) by the original large-circle formula. The starting \(z\)-disk can be chosen independent of every fixed bound on \(u\), by the exponential estimate at fixed \(u\) in the appendix. Both lifts in \(\lambda\) continue on the indicated paths.

At \(\zeta=0\), by coefficient extraction on a sufficiently large common circle,
\[
        \partial_\zeta^j C_m(b,0)=(\epsilon ik)^{-1}
                              \partial_u^j c_{2m-1-j}(b,0).         \tag{12}
\]
Denote by \(A_{jl}\) the function obtained by removing the terms of degrees at most \(l\) of \(A_j\) and dividing by \(z^l\). On positive degree series introduce the multiplier
\[
      M_l z^n =\frac{n!}{\Gamma(n+l+1/2)}z^n .
\]
In particular \(M_0=(z\partial_z+1/2)M_1\). The inverse (8) and (12) give the following identity of germs:
\[
\begin{split}
 \partial_\zeta^j K(b,p,0)
   ={}& z\,\partial_\zeta^j\mathcal L(b,0)\\
      &+\frac{2\sqrt{\pi}\,z}{\epsilon ik}
        \sum_{l\ge0}\frac{(-1)^l}{4^l l!}(z\partial_z+2l)
                 M_l\!\left[\partial_u^{2l+j} A_{jl}(z,0)\right].   \tag{13}
\end{split}
\]
Indeed for \(n\ge1\) the coefficient multiplying \(\partial_u^{2l+j}c_{2n+2l-1-j}\) apart from the common sign and scale uses
\[
 \frac{4^n(n!)^2 d_{nl}}{(2n+2l-1)!}
          =\frac{2\sqrt\pi(n+2l)n!}{4^l l!\,\Gamma(n+l+1/2)} .
\]
Here and below an evaluation at zero after a derivative in an argument means to take that derivative first.

For \(l\ge1\) the beta integral gives
\[
 M_l H(z)=\frac{1}{\Gamma(l-1/2)}
      \int_0^z (1-w/z)^{l-3/2} H(w)\,\frac{dw}{z}.                   \tag{14}
\]
On compact continuation paths starting at a nonzero small \(z\) and avoiding the two points indicated above, this integral continues by moving the integration arc along with its endpoint. We give details to account for paths with self-intersections. Start with a short straight segment from zero. Transport its terminal point along the path by a smooth spatial vector field equal to the path velocity in a small disk about that point and zero away from a slightly larger disk disjoint from the forbidden points. Integrate piece by piece in path time. The finite length and positive minimum distances give bounded spatial derivatives integrated in time. The resulting maps and their inverses are uniformly Lipschitz, and their images of the segment are simple arcs fixing the start. Local variations of the endpoint use a fixed initial subarc with a terminal straight connector inside a small disk free of earlier pieces. Branches of the power and determinations of the germs are transported from the starting segment. These formulas are holomorphic locally by the integral on the fixed part and a linear parameter on the terminal segment, and agree on overlaps by deformation, since the endpoint exponent is greater than \(-1\). They implement continuation also for repeated traversals. The arcs have bounded lengths, and distance to the terminal point controls the singular integrable factor of order at worst \(-1/2\) by the inverse Lipschitz bound. The compact families involved lie in finitely many local continuation charts of the input germs. To see this for the variable arcs, lift the paths from the initial point along each arc, subdividing any single arc into finitely many overlapping disks of its continuation. The same disks work on nearby arcs by continuity, giving the finite covering in the path parameter. The initial segment near zero stays fixed.

For every fixed \(R>0\) on this family, with small endpoint margins,
\[
           \sup_{|u|\le R}|A_{jl}(w,u)|\le C_{j,R} A^{l+1},          \tag{15}
\]
where \(A\) is independent of \(R\) and \(l\). Use Cauchy's estimate in a fixed small starting disk for the divided Taylor tail near zero. Elsewhere divide the continued function minus its initial polynomial by \(w^l\), using a uniform lower bound for \(|w|\) there. The radius used for the initial Taylor coefficients is independent of \(R\). Equation (14) costs at most \(C^{l+1}/\Gamma(l-1/2)\) times the bound on the arcs, and the extra \(z\)-derivatives are harmless by Cauchy on slightly larger terminal charts. The \(l=0\) case follows from \(M_1\). Thus for \(l\ge1\) the absolute bounds in (13), up to a constant depending on \(j,R\), are
\[
          \frac{C^{l+1}(1+l)(2l+j)!}{4^l l!\,\Gamma(l-1/2)\,R^{2l+j}}.
\]
For each fixed \(j\) they sum on taking \(R\) large, by the factorial ratio or the ratio test. This proves normal convergence, both initially and along every such continued path. In particular the left side of (13) continues in \(p\) away from \(b,P\), with entire path histories allowed. We used \(\mathcal L\) here only at the initial \(b\).

### Extracting the actual offset obstruction

Choose two distinct nearby points \(b_0,b_1\) in the original disk. Put \(L_j(b)=\partial_\zeta^j\mathcal L(b,0)\) initially there. By (10), for large \(p\)
\[
 \partial_\zeta^j K(b_1,p,0)-\partial_\zeta^j K(b_0,p,0)
                =\int_{b_0}^{b_1}\frac{L_j'(v)}{v-p}\,dv .             \tag{16}
\]
Take a path from infinity to a small punctured neighborhood of \(b_0\) avoiding \(P\) and the straight segment of integration. On winding once positively about \(b_0\) in this neighborhood the first term on the left has no change by (13) since \(b_0\ne b_1,P\). On the right the change is \(-2\pi i L_j'(p)\), as follows by subtracting \(L_j'(p)\) in the numerator and integrating the constant part. Therefore the change of the **second** \(K\) germ without its preceding minus sign is \(2\pi i L_j'(p)\). Both the before and after germs of this term continue along every path avoiding \(b_0,P\). No assumption of a finite singular part or a single-valued continuation at \(P\) is needed.

For a given piecewise smooth offset path avoiding \(P\), choose \(b_0\) in the original disk off that path, possible by its zero area. Start the jump identity near \(b_0\), then join to the start of the path inside the original disk avoiding \(b_0\). The difference therefore continues \(L_j'\) along the whole path in question. Integrating with its original constant gives (3). Formula (10) or (5) with each fixed tilt derivative now continues all the \(J_n\) with bounds \(C_j A^n\), with \(A\) independent of \(j\) on each compact path by using one fixed large \(p\)-circle in (10).

### Uniform bounds for summing the Laurent coefficients

We give the dependence on \(j\) explicitly, because unsummed derivative continuation need not mean joint holomorphy. On every compact chart chain used in (13), for any \(\eta>0\) there are constants such that
\[
    |\partial_\zeta^j K(b,p,0)|\le C_\eta\,\eta^j(j!)^2.                \tag{17}
\]
If the entire dependence of the continued \(\mathcal F\) has locally uniform finite exponential type, the right side can be replaced by \(C^{j+1}j!\).

To see this split \(A_j\) into the part from differentiation of \(\mathcal F\) and the finite polynomial from negative \(c\) indices. For the first part the constant \(C_{j,R}\) in (15) can be taken to be \(C_R C^{j+1}j!\) by Cauchy in \(\lambda\) on the compact continuation charts, including a fixed initial circle. Indeed all radii in \(\lambda\) are independent of \(R\) because of joint entire dependence on \(u\) there. Derivation in \(u\) costs at most \((2l+j)! R^{-2l-j}\). Use \((2l+j)!\le 2^{2l+j}(2l)!\,j!\) and take \(R\) arbitrarily large in the summation following (15). This gives (17). In the finite-type case we can instead take \(C_R=C e^{CR}\), and the \(u\)-derivative cost including this factor is at most \(C_1^{2l+j+1}\) by taking radius \(1+2l+j\). This gives the stronger estimate.

For the polynomial, only \(l<m\) and \(2m\le j\) occur. For these terms the initial integral and Cauchy on \(|T|=K_0 j,\ |u|\le j\), where \(K_0\) is a sufficiently large fixed constant, give
\[
 (2m-1)!\,|\partial_u^{2l+j} c_{2m-1-j}(b,0)|
 \le C^{j+1} (2m-1)!(2l+j)!\,j^{1-2m-2l}
 \le C_1^{j+1} j! .
\]
Indeed \(u/T\) stays in the initial small tilt disk, and the field bound there is \(e^{O(j)}\). For the last inequality bound \((2m-1)!\le j^{2m-1}\) and \((2l+j)!/j!\le(2j)^{2l}\). The finitely many powers and multiplicities on any compact \(z\)-set cost at most a further exponential in \(j\). The same estimates for (14) and (13) now give the stronger bound for this part even without the type assumption. The initial \(z L_j(b)\) already obeys the stronger bound.

Taking the jump and integrating in (16) retains these estimates for \(L_j\) along the offset path. In making these estimates all the paths, lifts and small chart margins can be chosen independently of \(j\). This follows directly from (13) on the fixed paths of the two germs, using arbitrarily large \(R\) on those same charts. The same bounds then hold for the continuing \(\partial_\zeta^j J_n(b,0)\) with an additional factor \(C_2^{n+1}\), by (10) and the initial Cauchy bounds for \(K\) near infinity. Thus for each fixed \(j,m\), \(m\ge0\), (7) continues \(\partial_\zeta^j C_m(b,0)\) by a normally convergent series: the \(l\)-th bound uses \(\eta^{2l+j}((2l+j)!)^2/((m+2l)!)^2\) times at most a geometric factor in \(l\) independent of \(\eta\), and \(\eta\) can be sufficiently small. Negative indices follow from the second identity in (7).

Finally the stronger bound \(C^{j+1}j!\), when available, gives joint holomorphic continuation of (1) on a tilt disk by its Taylor series along the offset path. The exact continuation result above applies. This proves the claims subject only to the following included transform argument.

## Appendix. Continuation of the fixed-height transform from a graph

This part reproduces the needed local argument from the earlier work on one measured axis (R2324), with the projected center left at \(P\). Numbering and symbols in the appendix are local. Its \(F\) is \(\mathcal F\) above, not the measured pattern. Its \(p=b-\lambda^2\) is an offset, and the incident function on the graph is exactly \(\exp(T\gamma)\) in its rescaled variable. The determination used in this appendix has \(r_y^2/t^2=b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2\), in agreement with the main proof. The formula for \(G\) in the graph notation of the earlier proof means the original graph function in (2), unrelated to \(G_y\). The appendix is entirely about one sign.

Throughout this appendix work on one selected graph holomorphic jointly in the cover parameter and offset on a product neighborhood through zero, as proved in the main text. We denote this choice by \(G\) before rescaling.

### Transformation of the equation

For either sign \(\epsilon\), put \(T=\epsilon ikt\), write \(\gamma(T^{-1/h},b)=G(t^{-1/h},b)\) by this constant rescaling, and let \(S(T,b,u)\) be the negative of its potential term. For every relatively compact smaller parameter disk and each bounded \(u\)-disk it is holomorphic for all sufficiently large \(|T|\). Formula (2) gives
\[
                     |S|\le C_R e^{M|T|}\quad (|u|\le R)
\]
there with the **same** \(M\) for all finite \(R\) since the leading root does not depend on \(u\). All expansions below are at complex infinity in a full annulus. Write
\[
 S=\sum_{n\in\mathbb Z} c_n(b,u)T^n,\qquad
 F(\lambda,b,u)=\sum_{n\ge0} n!\,c_n(b,u)\lambda^{-n-1}.
\]
The coefficients are entire in \(u\) by the contour formula using successively larger circles, and \(F\) is holomorphic for \(|\lambda|>M+1\), entire in \(u\) there. Indeed choose radii \(n/M\) at large \(n\) with \(M>0\), and use Stirling's bound. Negative coefficients satisfy \(|c_{-n}|\le C_R A_R^n\) on compact sets by one fixed circle.

The equation \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2=0\), applied to the potential, gives
\[
             2(T\partial_T+1+u\partial_u)\partial_b S
                    +\partial_u^2 S-T^2 S=0 .
\]
For example \(2t^2\partial_a=t\partial_t-u\partial_u-2u^2\partial_b\) at fixed \(c,Z_3\) and \(t\partial_{Z_3}=\partial_u+2u\partial_b\) at fixed \(a,c\). On transforming this equation the operator on \(F\) is
\[
           -2\lambda\partial_\lambda\partial_b
            +2u\partial_u\partial_b+\partial_u^2-\partial_\lambda^2 .
\]
Its right side is \(c_{-1}/\lambda^2+c_{-2}/\lambda\), since these two terms also enter the nonnegative powers of \(T^2 S\). Set
\[
       p=b-\lambda^2,\qquad r=u/\lambda,\qquad
       H(p,b,r)=\lambda F(\lambda,b,u),\quad E=r\partial_r .
\]
All continuations use the continuously chosen \(\lambda\ne0\). Direct differentiation gives
\[
 4(b-p)H_{pb}+(2+4E)H_b+
        \frac{\partial_r^2-(E+1)(E+2)}{b-p}H=J,                        \tag{5}
\]
with \(J=\lambda(c_{-1}/\lambda^2+c_{-2}/\lambda)\) evaluated at \(u=\lambda r\). For example before multiplication by \(\lambda\), in \((\lambda,p,r)\) coordinates the operator is \((2\lambda\partial_\lambda+2)\partial_p-(\partial_\lambda-r\partial_r/\lambda)^2+\lambda^{-2}\partial_r^2\). In particular (5) has only the mixed second derivative in the two variables \(p,b\), and has polynomial coefficients of degree at most the order of differentiation in \(r\).


### A calculus on finite covers

For any Laurent germ \(L\) with the same type of bounds as \(S\) write \(L_m^*=\mathcal B[T^{-m}L]\), \(m\ge0\), where \(\mathcal B\) is the nonnegative coefficient transform above. With \(\ell_n=[T^n]L\), we have
\[
    \partial_\lambda L_m^*=-L_{m-1}^*+\ell_{m-1}/\lambda\quad (m\ge1).
\]
The last term accounts for the deleted constant coefficient. From a sufficiently large starting value of \(\lambda\), all \(L_m^*\) continue along every finite piecewise smooth continuation path for \(L_0^*\) off zero. On compact charts along the path with the corresponding parameter neighborhoods they satisfy
\[
                            |L_m^*|\le C A^m/m!.
\]
Indeed at the start use \(|\ell_j|\le C D^j/j!\) for \(j\ge0\), \(|\lambda|>D\), and \(n!/(n+m)!\le1/m!\) in the series. On the path, integrate the recurrence and sum using the binomial theorem, since \(j\) ordered integrations cost at most length to the power \(j\) divided by \(j!\). This also applies to the residues since \(|\ell_{l-1}|\le C D^{l-1}/(l-1)!\) and their contributions use \(m-l+1\) integrations for \(1\le l\le m\). In particular, restarting at \(\lambda_0\) anywhere on the path, the only part depending on the new values of \(L_0^*\) for \(m\ge1\) is
\[
       \frac{(-1)^m}{(m-1)!}\int_{\lambda_0}^\lambda
                          (\lambda-\mu)^{m-1} L_0^*(\mu)\,d\mu.       \tag{6}
\]
Here \(b,u\) are fixed and the starting point can depend holomorphically on \(b\). The known terms use only residues and earlier initial values multiplied by the corresponding divided powers. These estimates are locally uniform, also for any fixed finite number of derivatives on smaller charts.

Split any germ on the \(h\)-fold cover into
\[
                       \sum_{j=0}^{h-1} T^{-j/h} L_j(T)
\]
with integer Laurent germs \(L_j\), using the finite root-of-unity projection. For \(S\) only component zero is needed. Set
\[
 \eta(T,b)=\gamma(T^{-1/h},b)-g(b),\quad
 W(T,b,u)=S(T,b,u+\eta(T,b)).
\]
Both \(W\) and its components have the required bounds on every fixed \(u\)-disk, with a possible fixed increase of \(M\). Write \(F^j=\mathcal B[W_j]\). A continuation of \(F\) gives one of all \(F^j\), and conversely a continuation of the full vector gives one of \(F\), locally along paths off \(\lambda=0\) on common parameter neighborhoods. Indeed expand the shift in divided \(u\)-derivatives. In a given component each term uses
\[
                \frac{a(b)}{l!}\partial_u^l L_m^* ,
    \qquad l\le hm+h-1,\qquad |a|\le C^{m+1},
\]
because \(\eta\) starts at degree one in \(T^{-1/h}\), its powers have geometric coefficient bounds, and the input index lies in \(0,\ldots,h-1\). The transformation can be done termwise first at large \(\lambda\) by expanding at large \(T\) on circles and using the factorial estimates just proved for the resulting series. On continuation use the same factorial estimates, with Cauchy's bound for the divided derivatives on a **fixed** smaller \(u\)-disk. The inverse is given by replacing \(\eta\) with \(-\eta\) and retaining component zero. These assertions use ordinary analytic identity along the paths. They do not estimate a variable number of derivatives as a bounded operator on a disk without shrinking it. When a path and its small base neighborhoods have all \(u\)-values available, the statements hold on every compact \(u\)-set. For local continuation the inverse construction is needed only with the paths at fixed \(b,u\) for (6), including a small open margin around them.

### Singularity of the known trace

The value of \(W\) at \(u=g(b)\) is exactly
\[
                   e^{Tg(b)}\,e^{T\eta(T,b)}.                                      \tag{7}
\]
The components of the second factor have subexponential growth, since \(T\eta=O(|T|^{1-1/h})\) (bounded when \(h=1\)). Write one component as \(L^++L^-\) in nonnegative and negative powers of \(T\). The nonnegative part is entire of exponential type zero by Laurent splitting at a large circle. Thus
\[
          \mathcal B[e^{Tg}L^+](\lambda)
                   =(\mathcal B L^+)(\lambda-g).
\]
This follows directly from the binomial series at infinity. The right side is holomorphic off \(g\) and cannot be holomorphic through \(g\) unless \(L^+\) is identically zero. The transform of \(e^{Tg} L^-\) is a sum with geometrically bounded coefficients of the primitives (6) and known terms for \(L=e^{Tg}\), \(m\ge1\), \(L_0^*=1/(\lambda-g)\). It continues along every path off \(0,g\). When \(g\ne0\) it grows at most logarithmically on a full slit neighborhood of \(g\) on any such branch. In fact use paths ending by one radial approach and a bounded angular turn there. The integral of \(1/|\mu-g|\) along these paths is \(O(1+|\log|\lambda-g||)\); bounded lengths give summability by the factorial kernels, and the initial and residue terms are regular there. These assertions hold with locally holomorphic dependence on \(b\) along paths avoiding the two exceptional values.

### Continuing all transverse values

We give two continuation facts for (5) to make the size of the domains in the proof precise.

First, whenever we have continued \(H\) locally along a path with a connected open set of \(r\)-values in successive overlapping charts, we still have an entire function of \(r\) on each resulting base neighborhood, shrinking it if needed. Here we start with an entire function of \(r\) on a nonempty open base. To see this on a new polydisk take the Taylor coefficients in \(r\) at a fixed point of the \(r\)-disk. On compact base subsets their moduli are bounded by \(C^{n+1}\), and on an initial smaller base ball the \(n\)-th roots tend uniformly to zero by Cauchy on arbitrarily large circles. This property propagates through overlapping base balls by the three-circles inequality on complex rays from a center, then taking the supremum. The series thus gives a joint entire extension in the \(r\)-variable. Identity on overlaps and (5) persist. This argument is for continuations in charts, with possible monodromy along paths retained.

Second, suppose \(p\) moves along a finite piecewise smooth path disjoint from the closure of a small disk \(B\) in the \(b\)-plane, the initial datum along \(p=p_i\) is known throughout this disk, and continuation has taken place along a prefix of the path at one \(b=b_0\in B\) with entire dependence in \(r\). Then it is available on that prefix throughout \(B\), with the same dependence. To prove this it suffices to work over compact subpaths with analytic neighborhoods and smaller concentric disks containing \(b_0\). Solve (5) by integrating in \(p\) from \(p_i\) and in \(b\) from \(b_0\), prescribing the two known traces, which agree at their intersection. Use a thin chain of parameter neighborhoods with the chosen path history if the path self-intersects. After division by \(4(b-p)\), the term involving \(H_b\) is integrated by parts in \(b\), leaving a single integral in \(p\) with an operator of degree at most one in \(E\) evaluated at the current \(b\), known terms from \(b_0\), and double integrals having \(r\)-order at most two. There is no unknown \(b\)- or \(p\)-derivative left.

Here are convergence details. Use coefficient norm \(\sum |a_j|R^j\) in \(r\) at any fixed \(R\ge1\). Each integral operator preserves the space of polynomials of degree at most \(n\). On these polynomials the respective norm bounds on the integrands are \(C(n+1)\) and \(C(n+1)^2\). For \(l\) single and \(m\) double integrations, the nested simplices contribute at most
\[
                 \frac{L^{l+m} D_B^m}{(l+m)!\,m!},
\]
where \(L\) bounds lengths along the path including small neighborhoods and \(D_B\) bounds the straight segments from \(b_0\). There are at most \(2^{l+m}\) orders. The sum of these estimates with the operator bounds is at most \(C'\exp(C'(n+1))\), using \((l+m)!\ge l!\,m!\). Expand the known data including integrated \(J\) and traces by monomials. Their coefficient norms decrease faster than each geometric rate on compact base sets. Thus the iterations converge normally with all finite \(R\), giving the asserted solution by holomorphic integration. This solution agrees with the old germs by uniqueness near the initial corner: the equation and the two traces prescribe the Taylor coefficients recursively in total \(p,b\) order, as functions of \(r\). Equality continues along the prefix. In particular the radius in \(b\) does not have to shrink when the available prefix increases toward a possible obstruction.

### Continuing in the \(p\)-direction from the trace

Fix any \(b_0\) in the offset disk and write \(g_0=g(b_0)\). Take any finite piecewise smooth path of \(\lambda\) from a sufficiently large point, with
\[
                          \lambda\notin\{0,g_0,-g_0\}.               \tag{8}
\]
In particular \(2\lambda^2g'(b_0)-g_0=(\lambda^2-b_0+P)/g_0\ne0\) on the whole path. Use the induced path \(p=b_0-\lambda^2\) and a small \(B\) about \(b_0\) as in the preceding paragraph, with \(\lambda=\sqrt{b-p}\) chosen throughout along the path. Take its initial modulus large enough for the initial data. The transformed trace surface is
\[
             r=\frac{g(b)}{\sqrt{b-p}},\qquad b=B_*(p,r)
\]
locally near the path over \(b_0\). The inverse exists by the nonvanishing just imposed.

We show that \(H\) continues along the whole path, including its endpoint. Suppose the first obstruction is at such a point, where the vector of transformed traces continues locally at \(b_0\) by the path. On every compact prefix up to there, that vector is holomorphic for \(b\) in a fixed small neighborhood of \(b_0\), after shrinking for that compact portion including the alleged obstruction. By the two continuation facts we can restart (5) at \(p=p_0\) on the path arbitrarily close before the obstruction, with the full \(b\)-disk and entire \(r\). The shift calculus then also supplies all \(F^j\) with their primitives up to this restart point, locally uniformly on every compact \(u\)-set. The domains of all these known data can be kept fixed even if their norms grow.

### Local crossing with the shifted equation

Write \(D_T=T\partial_T\). Instead of applying a possibly high order trace operator to the unknown in a shrinking neighborhood, use the shifted equation itself. It reads
\[
 2(D_T+1+u\partial_u+B_1\partial_u)
                      (\partial_b-\eta_b\partial_u)W
        +\partial_u^2W-T^2W=0,\qquad B_1=\eta-D_T\eta .                \tag{9}
\]
Relative to the original operator, the new terms are
\[
 2 B_1 W_{ub}-2\eta_b D_T W_u
      -2(D_T\eta_b+\eta_b)W_u-2\eta_b(u+B_1)W_{uu}.
\]
Their coefficients start in strictly positive degree in \(T^{-1/h}\) and are holomorphic there with geometric bounds. In the component equations for \(W_j\) the original operator contributes also \(-2(j/h)\partial_b W_j\) from \(D_T\). This is only first order.

Use the transforms \(F^j\) and \(H^j=\lambda F^j\), with \(p,b,r\) as before. In a new term of positive degree \(l\), input component \(i\) gives output \(j\) with \(i+l=hm+j\). Use the \(m\)-th primitive of \(F^i\) including residues, as in (6). The transformations of the derivatives \(\partial_b,\partial_u\) at fixed \(\lambda\) are by differentiation, and that of \(T^{-m}D_T W_i\) is \((-\lambda\partial_\lambda-1+m)(W_i)_m^*\). A factor \(T^{-i/h}\) differentiated in \(D_T W_u\) gives an additional scalar \(-i/h\) in this formula, with \(i\) here the integer index. Consequently:

* For \(m=0\) all additional second derivatives outside the original operator involve **strictly lower** input index \(i<j\). They use at most one \(p\)-derivative since the pairs are \(\partial_u\partial_b,\partial_u\partial_\lambda,\partial_u^2\).
* For \(m\ge1\) the corresponding terms are operators of order at most two on (6) plus known terms. In coordinates \(p,b,r\) they involve at most one \(p\)-derivative. All coefficients on fixed local charts are bounded by \(C^{m+1}\), absorbing the factor \(m\), and there are boundedly many terms per \(m\) for fixed \(h\).

The original principal part is (5) componentwise, including known Laurent residues computed from each \(W_j\). All the transformation identities hold at large \(\lambda\) and then on the available prefix by the factorial bound and analytic identity.

To cross the putative obstruction, use
\[
 x=p-p_0,\quad z=b-B_*(p,r),\quad y=r-r_0,\qquad
 r_0=g_0/\sqrt{b_0-p_0}.
\]
Write \(h_j(x,z,y)=H^j(p,b,r)\), reserving \(h\) without an index for the ramification degree. We have \(\partial_b=\partial_z\) at fixed \(p,r\), \(\partial_p=\partial_x-(\partial_pB_*)\partial_z\) at fixed \(b,r\), and the old \(\partial_r\) uses only \(\partial_z,\partial_y\). After division by \(4(b-p)\), the left side to solve for is \(\partial_x\partial_z h_j\). Its right side has the following terms:

1. known functions, and order at most two operators in \(z,y\) on \(h_j\), together with possible first derivatives in \(x\) from the component shift \(-2(j/h)\partial_b\) in the old \(\lambda,b,u\) variables;
2. order at most two operators with at most one \(x\)-derivative on lower indices;
3. the preceding \(m\ge1\) terms with (6), again with at most one \(x\)-derivative.

The data on \(x=0\) are known by the restart, and those on \(z=0\) are exactly \(\lambda\) times the transformed traces of the exponential, since \(u=g(b)\) there. They agree at the corner. Integrate this equation on straight segments in \(x,z\) from zero, adding the two data and subtracting their corner.

For details of convergence, use
\[
        \delta=\rho-N|x|-|z|-|y|,\qquad
        \|f\|=\sup_{\delta>0}\delta|f(x,z,y)|
\]
on the holomorphic functions of finite norm, a Banach space. Take small fixed \(\rho\le1\) with a margin in all known charts, then large \(N\). Cauchy's estimates give \(C\|f\|\delta^{-3}\) for up to two \(z,y\) derivatives, \(CN\|f\|\delta^{-2}\) for one \(x\)-derivative alone and \(CN\|f\|\delta^{-3}\) for one \(x\)-derivative with one \(z,y\) derivative. Double integration of a bound \(\delta^{-3}\) costs at most \(1/(2N\delta)\), since the margin at earlier points increases by \(N\) times the remaining \(x\)-length plus the remaining \(z\)-length. Since \(\delta^{-2}\le\rho\delta^{-3}\), the terms of type 1 on the unknown have norm at most \(C/N+C\rho\), and type 2 has norm bounded independently of \(N\). The constants do not increase on shrinking \(\rho\) in a fixed larger coefficient chart.

For type 3 consider the unknown primitive (6) itself as a function on the diamond. At fixed \(b,u\) integrate over \(p'=p_0+\theta x\), \(0\le\theta\le1\), using \(\mu=\sqrt{b-p'}\). Then \(r'=u/\mu,\ z'=b-B_*(p',r')\) satisfy
\[
       |z'-z|+|r'-r|\le C l,\qquad
       |\lambda-\mu|\le C l,\quad |d\mu|\le C |x|\,d\theta,\qquad
       l=(1-\theta)|x| .
\]
Thus the earlier margin is at least \(\delta+(N-C)l\). The primitive, including the factor \(1/\mu\) for \(F^i\), has norm at most
\[
                  C^{m+1}(\rho/N)^m\|h_i\|/m!.
\]
It is holomorphic there by path integration. Cauchy's bounds applied **to this primitive** and the same double integration therefore make the sum of all type 3 operator norms \(O(\rho/N)\). The known parts and their derivatives converge normally on the chart with margin by the estimates for the history in (6).

Use the vector norm \(\max_j \sigma^j\|h_j\|\), with fixed \(0<\sigma<1\) small so that all type 2 terms together have norm below \(1/4\) by strict triangularity. Then shrink \(\rho\) and increase \(N\) so types 1 and 3 together have norm below \(1/2\), allowing the fixed factor \(\sigma^{1-h}\) for the latter. The integral equation is a contraction with known part of finite norm. The solution agrees with the old germs on a smaller diamond by the same uniqueness there. All chosen domain sizes depend on coefficient bounds and available domains, independently of the sizes of the known data.

On a smaller diamond the inverse shift now continues \(F\): for nearby endpoints keep \(b,u\) fixed along the last portion of (6), with the preceding margin estimate and then a fixed small \(u\)-disk for Cauchy bounds on compact subdiamonds. Earlier paths have entire \(u\) available. Thus the factorial estimates in the shift calculus apply. The equation for \(H\) in (5) is preserved by identity. Its continuation has all \(r\)-values by the first continuation fact, and the full disk \(B\) by the second. Taking \(p_0\) close enough before the putative obstruction crosses it, since \(r=g_0/\sqrt{b_0-p}\) varies continuously and the sizes of the diamonds are uniform. This contradiction proves continuation along the entire path.
