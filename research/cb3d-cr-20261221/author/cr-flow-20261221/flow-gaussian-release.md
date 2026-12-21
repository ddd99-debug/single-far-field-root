# Removing the hidden degree-two flux and both ends of every fixed profile expansion

## GH1. Physical selection and claims

Use LG1, RC1, OM and the MV2 initial sequence, including the same $G,\omega$, $G_1>0$, the arclength $\sigma$ and the real mirror symmetry. Use $D>4$ in $\eta=a^D$ and choose $t=\eta^{B_*}$ at a sufficiently large fixed power after each finite truncation. No term of the incoming wave $e^{iz_{\rm phys}}$ is altered. We give a different selection of LG profiles, with the ordinary $t\eta^2 P$ correction allowed by RC. The angular strip is not assumed on the final perturbed graph. In these formulas $X,D_1,U$ are the entries of the carrier prescription (RC.2). The mixed entry of the physical tensor is **$rU$**, with $r=\eta x$. This distinction matters.

**Theorem GH.** There are nonzero limiting ordinary and transverse profiles $F,R$ with the entire observation symbol of (OM.8) canceled and a sequence of actual finite motions and exposed heights having (LG.1), (LG.2), including the positive lower bounds at order $t^2\eta^7$ for either input alone throughout the exposed neighborhood. All four profiles $F,R,X,D_1$ and also $U$ are limits in every fixed derivative norm with every fixed power weight at either end. The limiting diagonal entries $X,D_1$ are zero but $U\ne0$. Every finite carrier uses nonnegative diagonal entries and a real oscillation with positive tensor on its mixed support as in RC. In addition:

* For both strip solutions of (LG.5) together, incorporating the extra ordinary term in the boundary value, the limiting profiles decay with **every power** at both ends of the logarithmic strip in $x$, with all fixed derivatives. On the $j$-th finite experiment the corresponding strip solutions have this decay through a prescribed order tending to infinity with $j$. This is exact cancellation of both the increasing and decreasing low harmonics of the two strip solutions at the finite truncation level. It is not an assertion of exact jets of the changed three-dimensional total.
* The physical effective buried input of (RF.1) satisfies the first line of (RF.2) and the second with $\mathcal B=0$ on all smooth angular tests. In fact the order-$\eta^4$ coefficient in that formula is zero at each fixed truncation before taking $\eta\to0$. The degree $-2/3$ coefficient of $Q_j$ in (GT.2) is also zero at every sufficiently late truncation. Neither the nonzero coefficient test of RF nor that of GT1 is retained.

These are genuine removals of specific tests. The estimates are silent on whether the loss falls below (RF.3) by a factor tending to zero. Each fixed compact approximation still has the lower bound of OM, whose coefficient is allowed to depend on that approximation.

We use $P_F$ for the first strip solution, $Q$ for the second, and $P_{\rm add}$ for the real RC correction denoted by $P$ in (RC.3). The complex side input in the second equation of (LG.5) is now
$$
       -x^2(\mathcal L G)F/12+B_c,\qquad
                 B_c=i R/G_1-x G P_{\rm add}.                   \tag{GH.1}
$$
The factor $i$ means the second component in the fixed oriented orthonormal coordinates of RC1. Thus $\Im(\bar G B_c)=R$. Data for the physical effective problem still use the full true pressure $p$ of RC. We use Mellin transforms as in LG, with $y=\log x$. Define the two real grids
$$
      \mathcal S=\{\,2(2k+1)/3:k\in\mathbb Z\,\},\qquad
      \mathcal Z=\{\,4k/3:k\in\mathbb Z\,\}.
$$
They are disjoint, $\mathcal S-2=\mathcal Z$ and neither $-1$ nor $2$ belongs to $\mathcal Z$.

## GH2. Limiting profiles

Let
$$
    f_0(z)=-\tfrac32\cos(3\pi z/4)e^{z^2},\qquad
    p_0(z)=-\frac{\cos(\pi z/2)\cos(\pi z/4)}{2(z+1)}e^{z^2}.
$$
These are the functions $f,p$ of LG2 with the removable value understood. Put
$$
 \begin{split}
    f(z)&=(z+4)\sin(3\pi z/4)\, f_0(z),\\
    \widehat F(z,\sigma)&=\omega^2 f(z),\\
    \widehat{U/x}(z,\sigma)&=\omega\omega'(z-14)
                                  \sin(3\pi z/4)\,p_0(z),\\
    X&=D_1=P_{\rm add}=0 .
 \end{split}                                                       \tag{GH.2}
$$
The inverse transforms are real with the stated parity and all the power decay by the vertical Gaussian bound and contour shifts as in LG2. In particular $\widehat F$ vanishes on both grids and $\widehat{U/x}$ on $\mathcal Z$.

For the scalar $R$ computed by (OM.11) the exact transform is
$$
             \widehat R(z+2,\sigma)=
           \omega^2\omega'(z+4)(z-14)\sin(3\pi z/4)\,p_0(z).
$$
Indeed multiplication by $x^{-2}$ in (OM.11) shifts the radial derivative to $z+4$ on the transforms of the entries divided by $x$. The ordinary transport in (OM.8) is $(z-14)\omega^2\omega'f(z)$. By $p_0=(1+A_z)f_0/(6(z+1))$ and $-m(z)/A_{z+2}=(1+A_z)/(6(z+1))$ of LG2, the two summands of that symbol cancel identically. Both summands are nonzero as meromorphic functions since the angular factor is nonzero somewhere and the scalar transforms are nontrivial. The original coefficient $f_0(-4)$ no longer forces a nonzero moment at $-4$. Moreover the shift relevant to (GT.5) has $f(-8/3)=0$.

This is a limiting prescription only. Treating $(0,U,0)$ as an arbitrary physical tensor independent of scale would not give the claim. We realize the limiting quantities by the real positive constructions in GH4–GH5.

## GH3. Exact pole equations of the two strip solutions

For a finite set of desired powers choose a large real bound $M$, and suppose $\widehat F$ vanishes on $\mathcal S$ through $|z|\le M+8$. These conditions will be arranged for the finite data, and hold identically on that grid for the limiting input. In that range the transform of $P_F$ is $A_z(\phi)\widehat F(z)$ with all poles removed, where
$$
              A_z(\phi)=\frac{\cos(z(\phi-\alpha/2))}
                                      {\cos(z\alpha/2)} ,
                            \qquad \alpha=3\pi/2.
$$
For the transform of $Q$ let $s=z+2$ with $s\in\mathcal S$, $|s|\le M+4$. Thus $z\in\mathcal Z$ and $A_z$ is regular. We calculate the scalar coefficient $\mathcal H_s(\sigma)$ of the residue at $s$, using the residue of $A_s(\phi)$ as the reference multiple. More explicitly the pole term at an argument $s'$ near $s$ is
$(s'-s)^{-1}(-2/\alpha)\sin(s\phi)\,\mathcal H_s$.
The same calculation applies for positive and negative $s$.

The equation for $Q$ becomes the angular zero-side inversion for
$$
   (\partial_\phi^2+(s')^2)\widehat Q(s')
        =-\mathcal L(G\widehat F(z')) A_{z'}(\phi)
                   -G\widehat F(z')\mathcal K(z',\phi,\partial_\phi)
                                                         A_{z'}(\phi),
                            \qquad z'=s'-2,
$$
together with the equal side values from (GH.1). This follows by the degree-zero homogeneity of $\mathcal K$ with $x\partial_x$ replaced by $z'$. Use $A_{s'}$ times the two equal side values for the homogeneous lift. For the first source the zero-side particular term is
$$
      -\frac{\mathcal L(G\widehat F(z'))}{4(z'+1)}
                                             (A_{z'}-A_{s'}).
$$
For the second use the ordinary zero-side sine inverse. It has at most simple poles here. The input and the solution are symmetric, so there are no poles from the even indices. For real $z$ its residue is a real multiple of $G\widehat F(z)$ since $\mathcal K$ is real, acts in the meridians alone and has coefficients independent of $\sigma$. We conclude that for some real number $k_s$ fixed by this angular inversion,
$$
 \begin{split}
   \mathcal H_s={}& i\widehat R(s)/G_1 -G\,\widehat{xP_{\rm add}}(s)
          -\tfrac1{12}(\mathcal L G)\widehat F(z)
          +\frac{\mathcal L(G\widehat F(z))}{4(z+1)}
          + k_s G\widehat F(z),\\
   \Im(\bar G\mathcal H_s)
          ={}&\widehat R(z+2)
               +\frac{2-z}{12(z+1)}\omega'\widehat F(z)
               +\frac{\omega}{2(z+1)}\partial_\sigma\widehat F(z).
 \end{split}                                                       \tag{GH.3}
$$
Here all Mellin arguments in the residue formula are real. If a numerical value of the last scalar is desired, $k_s$ is obtained by projecting $-\mathcal K(z) A_z$ onto the normalized sine at frequency $|s|$, dividing its coefficient by $2s$ and comparing the result to $(-2/\alpha)\sin(s\phi)$. This defines it without any additional continuation hypothesis.

For (GH.2) all terms in (GH.3) are zero since $\widehat F(z)$ and $\widehat R(z+2)$ vanish whenever $z\in\mathcal Z$. Thus all the poles of both limiting profiles are absent. For the finite data below we will first set the second line of (GH.3) to zero, then set its entire first line to zero by using real $P_{\rm add}$. At finite $M$ this calculation requires only vertical lines in a bounded strip. The transform formulas first hold in the ordinary central convergence strip and then give continuation by the explicit angular inverses. The estimates justifying contour shifts are given in GH5.

## GH4. Real finite inputs and cancellations at every prescribed low degree

Take $M=M_j\to\infty$, $M_j\ge 30$. Use the finite lists above. All radial moment prescriptions below can be achieved by corrections supported on a fixed open subinterval of $1<x<2$. Indeed the functions $e^{-z y}$ for the distinct required real values of $z$ are linearly independent on every open interval. A Gram matrix with a smooth nonnegative weight supported there and positive on a smaller interval gives a real smooth compact dual basis. For $\widehat{xP_{\rm add}}$ apply this to $xP_{\rm add}$ and divide by $x$. The same construction treats angular-function moments by multiplying these scalar duals by the required functions of $\sigma$. No common bound on growing Gram matrices is assumed.

First truncate the scalar radial part of $F$ in (GH.2) in $\log x$ and restore exactly its zero moments on the union
$$
      \{z\in\mathcal S:|z|\le M_j+8\}
             \ \cup\ \{s-2:s\in\mathcal S,\ |s|\le M_j+4\}.
$$
Then multiply by $\omega^2$ as in (GH.2). Independently truncate the scalar part of $U/x$ and restore its zero moments on the second set before multiplying by $\omega\omega'$ and recovering $U_j$. Both truncations can be taken so far out that the resulting errors after correction are below $2^{-j}$ through derivatives and exponential weights of order $M_j+20$. This uses the vanishing of the corresponding original moments and the rapid decay of the profiles at every exponential weight in $y$.

Take a smooth nonnegative radial cutoff $\chi_j$ equal to one on a neighborhood of the support of $U_j$ and the correction interval and supported in a larger compact positive annulus. Put
$$
          X_j=D_{1,j}=\varepsilon_j x H(x)\chi_j^2,\qquad
                 H(e^y)=\tfrac1{2\sqrt\pi}e^{-y^2/4},
$$
with $\varepsilon_j>0$ still to be chosen small. Both entries are independent of angle and have smooth compact square roots. Write
$$
     d_j(z)=\widehat{D_{1,j}/x}(z),\qquad b_j(z)=\widehat{X_j/x}(z).
$$
By (OM.11), at the points of the second set where $\widehat{U_j/x}=0$,
$$
               \widehat R_j(z+2)
               =\omega'\left(d_j(z)-\tfrac{z+4}{6}b_j(z)\right).
$$
Add one angle-independent real correction to $F$ after the first truncation so that its moments on this second set become
$$
          \widehat F_j(z)= -\frac{12(z+1)}{2-z}
                         \left(d_j(z)-\tfrac{z+4}{6}b_j(z)\right).
                                                                    \tag{GH.4}
$$
Keep all moments on the first set zero. The disjointness of the sets ensures that these prescriptions can be met. The corrected values are constant in $\sigma$ at exactly the needed arguments. Thus (GH.4) makes the second line of (GH.3) zero for all the selected $s$.

Compute $\mathcal H_s^0$ by its first line with $P_{\rm add}=0$. It is now parallel to $G$. Choose the real correction $P_{{\rm add},j}$ with the moments
$$
         \widehat{xP_{{\rm add},j}}(s)
                = \frac{\Re(\bar G\mathcal H_s^0)}{|G|^2}
                 \qquad(s\in\mathcal S,\ |s|\le M_j+4).
$$
This is possible by the same finite real duals, and it sets every selected $\mathcal H_s$ to zero. The data and the correction have the required angular parity. All changes in (GH.4) and in $P_{{\rm add},j}$ are linear in $\varepsilon_j$ at fixed $j$, because the initial restored moments on the second set are zero and (GH.3) is linear in these quantities. Now choose $\varepsilon_j$ sufficiently small so these changes and the diagonal entries have size below $2^{-j}$ through all the earlier protected derivative and weight orders. This order of choices keeps strict positivity of the diagonal entries wherever the mixed term is required. The resulting $F_j,U_j,R_j$ converge to the indicated limits with all the claimed weighted bounds.

## GH5. Tail bounds and actual implementation

For clarity consider any fixed positive integer $m_0$. For sufficiently late $j$, the zero moments of $F_j$ at the symmetric indicial points beyond $|\Re z|\le m_0+6$ give a holomorphic strip for the first transform formula on that region. The zero residues (GH.3) through $|s|\le M_j+4$ give the same assertion for the second transform through $|\Re s|\le m_0+2$. The symmetric subspace is used throughout to omit the apparent poles at even indices. On each fixed vertical region the input transforms and differences have all inverse-polynomial bounds in imaginary frequency by repeated integration by parts. They converge with those bounds by the weighted smooth convergence just proved. The homogeneous lift factors $A_z$ and their fixed $\phi$ derivatives have polynomial bounds at large imaginary part. For the zero-side angular inverse in the second equation first use the sine basis for an $L^2(d\phi)$ bound at large imaginary part, which costs at most a fixed power of the frequency. The equation gives the same type of estimates for ordinary angular derivatives in $\phi$ through any required fixed order. Smooth derivatives in $\sigma$ obey the same claims by differentiating the explicit inputs. Near removed poles use the bounds on small circles and Cauchy's formula, including for differences. Invert and shift to lines on either side of the strip. This proves, for the limits and for every sufficiently late $j$,
$$
                  P_{F_j},\ Q_j=O_{m_0}(e^{-m_0 |y|})
$$
with all fixed derivatives, and convergence with every fixed such bound. Taking narrower lines if necessary proves decay through the prescribed $M_j$ for each individual truncated pair, allowing constants depending on $j$. There is no uniformity at the growing last order. This argument also proves the asserted rapid decay of the two limiting strip solutions.

For each fixed truncation choose $a$ sufficiently small. Then the physical tensor
$$
           \begin{pmatrix}
             X_j&r U_j\\ r U_j&D_{1,j}
           \end{pmatrix}
$$
is positive on the support of its mixed entry, with the strict margins needed for RC3. Indeed that support is a compact subset of the joint positivity region, the lower diagonal margin is fixed at this $j$, and $r=\eta x$ there tends to zero. The mixed carrier construction by RC3 uses real waves with two opposite mixed Hessian entries. It retains both diagonal margins at this fixed truncation. This is not a construction with a positive definite limiting matrix for a fixed nonzero physical $r$. It is the actual prescription on the shrinking annuli. Use the ordinary real height
$$
           t L_j(x,\sigma)+t\eta^2 P_{{\rm add},j}(x,\sigma),
                      \qquad L_j=-F_j/x .
$$
The carrier supplies its specified real compensating mean separately. All these motions and the carrier are supported on a fixed enlarged annulus at each $j$. By RC with the same fixed finite enlargement convention as in LG, the outgoing model $w=\widetilde W/(t\eta)$ has equal side data
$$
      f_\eta=G F_j+
          \eta^2\left(-x^2(\mathcal L G)F_j/12
                              +iR_j/G_1-xG P_{{\rm add},j}\right)
                         +O_j(\eta^3)                             \tag{GH.5}
$$
in the required scaled norms. This is a consequence of the true pressure (RC.1) and the effective physical datum (RC.3)–(RC.5), with the orientation of the two real components as there. The extra correction contributes its entire leading term in (GH.5), and the rest of it is of still higher order. Outside the moving charts $w$ describes the actual field change with the error in (RC.4), making the prescribed finite accuracy arbitrarily high by the order choices there.

Now use LG4 and LG5 with the present pair of strip profiles. Equation (GH.5) gives exactly the side data needed in those estimates with the correction already included in (GH.1). The bounds through order 20 required for $P_F$ and through $2/3$ for $Q$ hold by the preceding contour proof. For the single-input comparisons, use the same ordinary profile and ordinary correction without the carrier, or the same carrier with its real mean and no ordinary profile. The first profile retains its high decay in each case and the second still has the $2/3$ bound by the sine inverse of LG3. The second profile's higher decay is needed here only for the **combined** finite prescription. The term from $P_{{\rm add},j}$ is a real harmonic profile times $G$, so it has no effect on the transverse symbol in any of these calculations.

Thus (LG.7)–(LG.9) hold for these actual graphs after using the new second profile in (LG.8). The two limiting transverse summands are separately nonzero and have identically zero sum by GH2. This gives the uniform lower bounds for the individual experiments by LG6 on a fixed compact scaled interval, and the vanishing ratio for the joint experiment by the weighted convergence and (LG.9). The unshifted ratio has a positive limit since the harmonic observation of $F$ is nonzero. For each sufficiently large fixed $j$ strict positivity on the full neighborhood holds for the joint perturbation at sufficiently small $a$ by OM and RC, since $F_j$ is nonzero and compactly supported. All orders, smallness and cost choices here are made as in LG6. No pressure or measurement is kept fixed at the displaced envelope. The reference geometric hypotheses and uniform transfer to both true objectives are those of MV4–MV5 and LG4–LG6.

## GH6. The canceled physical flux coefficient and the remaining issue

In the notation of RF the first line of (RF.2) follows from (GH.5) by scaling for each fixed $j$. On the second line insert (GH.5) and integrate by parts in $\sigma$ in the term involving $\mathcal L$. This uses the actual weighted equation for the effective data and the smooth periodic test. At order $\eta^4$ the resulting functional evaluated on $\zeta$ is
$$
       \int\left(4\widehat R_j(-2)
                    -\tfrac23\partial_\sigma
                             (\omega\,\widehat F_j(-4))\right)
                                      \zeta\,d\sigma .             \tag{GH.6}
$$
Indeed the first integral in (RF.2) contributes $4\widehat R_j(-2)-\omega'\widehat F_j(-4)/3$. The second contributes $-(\omega'\widehat F_j(-4)+2\omega\partial_\sigma\widehat F_j(-4))/3$. At $z=-4$, (GH.4) says exactly $\widehat F_j(-4)=6d_j(-4)$, independent of angle, and $\widehat R_j(-2)=\omega'd_j(-4)$. Hence (GH.6) is identically zero. Equivalently it is four times the second line of (GH.3) for $s=-2$. The remainder is $O_j(\eta^5)$ in duality against the $C^2$ norm of $\zeta$. This proves the zero normalized limit also on a diagonal by shrinking $a$ at each $j$. The first line of (RF.2) may be imposed for $L\le j$ at step $j$, and the support condition follows by making $a$ small with the finite input interval fixed. The other physical hypotheses for using the expansion in RF follow from the same RC comparison off the source charts as in its application to LG.

In this construction the leading coefficients in both ends of (GT.2) and the degree-two flux test have been removed by real velocities and moments of their effective data. The remaining physical discrepancy of a fixed truncation still occurs on the input scale by OM. In particular the smallness threshold for the finite carrier can depend on the truncation, through the positive tensor margins, frequency and real geometric costs. This proof supplies no relation making the remaining error of a single finite starting pair decrease to zero under infinitely many such operations.
