# NLF55-7. A countertest retaining the exact incident and outgoing data and the physical single-high orders

**This is a failed implication test. Its constructed total does not satisfy the Helmholtz equation. It is not a NO example.** We give it to identify which part of the proposed pole argument is still missing.

Take any prescribed $k>0$ and incident direction as the $z$ axis. Take also any positive integer $m$. On the two annuli of NLF55-5 we can arrange simultaneously the following.

1. The actual real geometric bodies are nonempty bounded smooth solid bodies of revolution, strictly nested, with connected materials, full boundaries and exteriors. A common smooth axisymmetric pair of conjugate fields vanishes on both walls, with nonzero transverse derivatives on both. Its plus member has exactly the incident $e^{ikz}$, a Sommerfeld outgoing perturbation and one common nonzero far coefficient. Its exterior expansion agrees through the first $2m$ inverse radial powers with that of a genuine finite outgoing multipole added to this plane.
2. In the product over the exterior of the unit continuum the cosine has the true separate sign changes, unweighted diagonal regularity, real interchange and conjugation symmetries. The entire sine is the actual sine transform of the chosen multipole source with a nonzero smooth angular density. For one argument in a bounded subset separated from the omitted disk and the other large, the nonplane factors have order at most one half in the large argument, with the same order for any fixed number of transverse derivatives. They even have bounded ordinary compact-test limits at the low circle. The simultaneous zeros follow the two full analytic annuli with their actual determinations. Thus the signed contour frequencies, half-order tests, and pure mark identities coexist in this example.
3. The failure of the field equation is explicit and unavoidable for the choice below. In particular we do not assert any layer identity imposing the pressure of one of these walls as the multipole source, nor any implication such as the optical theorem that would require the equation. The model keeps a single-valued product chart on this chosen continuum. We do not assert that its chart is a maximal continuation surface.

## 1. A genuine compact outgoing source satisfying the finite compatibility requirements

Use $x=z+i\rho$, $y=z-i\rho$, $r=\sqrt{xy}$, $X=1/x$, $Y=1/y$ as in NLF55-5. On the real meridian $r$ is the positive physical radius. For a complex polynomial $D$ put
\[
   V^0=D(\partial_z)\frac{e^{ikr}}{r}=C^0+S,\qquad
   C^0=D(\partial_z)\frac{\cos(kr)}r,\qquad
   S=iD(\partial_z)\frac{\sin(kr)}r .                              \tag{1}
\]
The derivative keeps $\rho$ fixed. Away from the origin this is an actual outgoing homogeneous solution. Its far coefficient is $D(ik\omega_z)$ in the normalization $e^{ikr}/r$. The sine is entire in $x,y$ and $C^0$ changes sign once around either axis of the punctured bidisk.

We choose $D$ so that
\[
                    P(x,y)=e^{ik(x+y)/2}+S(x,y)                    \tag{2}
\]
vanishes to any required finite jet order at every meeting in NLF55-5, including those on the closed boundary. Add the physical origin as one more complex interpolation point, for the value alone. In particular $P(0,0)=0$ in the physical variables, forcing a nonzero sine and nonzero polynomial $D$. The bidisk origin is different, corresponding to the remote end.

Here is the exact interpolation argument. With normalized angular measure on the sphere one has
\[
  \frac{\sin(kr)}r
     = k\int_{\mathbb S^2} e^{ik(\omega_z z+\omega_1\rho)}
                                                          \frac{d\omega}{4\pi}.
\]
This follows by rotation at real points and continuation to the entire series. A finite collection of complex $x,y$ jets therefore tests the smooth polynomial density $d(\omega_z)=ikD(ik\omega_z)$ against a finite list of continuous functions $v_\ell(u)$ of $u=\omega_z\in[-1,1]$, obtained by averaging the differentiated exponential over azimuth. For $u=1$ their values are exactly the corresponding jets of the prescribed incident. There is a polynomial $d$ with
\[
                 \int_{-1}^1 v_\ell(u)d(u)\frac{du}2=-v_\ell(1)
                    \quad\text{for every listed jet } \ell .
\]
Indeed any linear functional annihilating the finite-dimensional image of the polynomial-density map gives a continuous linear combination of the $v_\ell$ whose integrals against every polynomial vanish. Polynomial density, applied also to approximate the complex conjugate of the combination, makes the combination identically zero. Its value at 1 therefore vanishes. The displayed target lies in the image by finite-dimensional linear algebra. This gives the required $D$ since $k>0$. No equality of the entire angular density with a point mass has been used or claimed.

## 2. A sign-compatible cosine correction

On each annulus let $h^2=XY$ be the determination in NLF55-5, positive at the real middle. Put $d_m=2m+1$. Prescribe the data
\[
              F\big|_{\mathcal A}
                    =-\frac{C^0}{h^{d_m}}-\frac{P}{h^{d_m}},        \tag{3}
\]
using $r=1/h$ on each branch. Since $d_m$ is odd, $C^0/h^{d_m}$ is a single-valued holomorphic function in a neighborhood of every meeting, even if the determinations disagree. The other term vanishes to the required order on every branch by (2), once the finite interpolation orders are taken above the largest order of a product of other branch factors. Those finite orders depend only on the geometry. Thus (3) satisfies the hypotheses of NLF55-6. It is symmetric by (1) and the annulus involutions. Take a symmetric holomorphic extension $F$ smooth up to the closed bidisk. With the symmetric defining function $p$ of that note we may still replace $F$ by $F+\lambda p$ for any complex constant $\lambda$.

Define on the true signed real exterior of the unit disk and on the product with compatible determinations
\[
        U_+= e^{ikz}+V^0+(XY)^{d_m/2} F(X,Y), \qquad
        U_-=\overline{U_+}\ \text{on the real meridian},             \tag{4}
\]
taking the analytic conjugate extension in the second formula. Symmetry under $X,Y$ interchange makes the real fields smooth axisymmetric across the real axis away from the origin. In detail the local analytic expansion in $\rho$ there has only even powers. The continuations of the cosine part $C^0+(XY)^{d_m/2} F$ have precisely the common ambiguity of sign. In the conventions using $P-W$ for the total, take $W=-C^0-(XY)^{d_m/2}F$. In particular the exact two-sign plane and sine identities hold on both annuli by (3). Conjugation preserves the parametrized curves and their prescribed positive real determinations. The adjustment by $p$ does not disturb any zero on those curves.

At either real middle the complex gradient of $p$ is nonzero. Its restriction to the real meridian therefore has nonzero normal derivative. Indeed the tangent derivative vanishes and a holomorphic differential annihilating both real meridian directions vanishes, since these two directions span the complexified tangent space there. Multiplication by $r^{-d_m}$ keeps that derivative nonzero. At each point the exceptional value of $\lambda$ making the complex normal derivative of $U_+$ vanish is thus a smooth function of the point, independent of the choice of normal orientation. The two compact smooth curves of such exceptional values have planar area zero, by parametrization and bounded derivative. Choose $\lambda$ avoiding them and the at most one value giving $F(0,0)=0$, since $p(0,0)\ne0$ in the bidisk. Use the resulting $F$ in (4). On the two real walls both conjugate derivatives are nonzero. The retained complex zero branches containing those regular real arcs are exactly the respective analytic annuli locally and by continuation, since each annulus is a connected closed embedded analytic curve in the open bidisk. Possible additional off-wall zeros are not needed.

## 3. Actual end and exact defect

As $r\to\infty$ on the real sphere the correction equals
\[
              r^{-d_m}F(0,0)+O(r^{-d_m-1}).
\]
The remainder estimates differentiate radially and in angular charts, by the analytic expansion of the symmetric $F$ at the bidisk origin and $|X|=|Y|=1/r$ on real spheres. Smoothness at the poles follows also by regrouping the symmetric Taylor series in $X+Y=2z/r^2$ and $XY=r^{-2}$. Thus the correction satisfies the Sommerfeld condition with zero far coefficient. It leaves the prescribed incident exactly unchanged, with no extra incident belt or limiting argument. Both geometric exteriors see the same function. On the other hand
\[
          (\Delta+k^2)U_+
               =k^2 r^{-d_m}F(0,0)+O(r^{-d_m-1})\ne0
\]
at all sufficiently large radii. The error cannot be described as a homogeneous nonradiating exterior solution.

For one large complex argument and the other bounded in the physical exterior, the squared radius is their product. Formula (1), or its differentiated elementary expressions, gives the exponential $\exp(C\sqrt{|q|})$ up to polynomials for the nonplane part when $q$ is large. The correction has only power decay there by the smooth bidisk extension, and all fixed derivatives obey the same required upper order. In particular for the geometric bounded marks in NOP54-7 the actual sine and cosine expressions admit the shifted angular half-order bounds, by compactness on $M_*$ or by the contour estimates. The ordinary survival law uses the two disjoint ordinary supports, full ties and the common positive expansion furnished by NLF55-5. The plane term still has order one.

This construction shows why a proof from just the switched moments, the two actual sign identities, single-high growth, common zero arcs, genuine compact-source **sine**, and the far-end Sommerfeld expansion through any prescribed finite order would lose essential information. The missing requirement is the homogeneous mixed equation for the **whole** cosine and its connection to that very sine as the outgoing compact source. In the original problem it cannot be dropped. The new calculation is a countertest of the proposed inference, not a construction in the original class.
