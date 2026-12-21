# A nonzero signed normal defect on the actual moving-face rooms

## NS1. Statement

Take the fixed exterior, local pair and pressure nonvanishing selection of MV1–MV2. Use RA with the corrected projected trials RV, and the radial experiment RX on these same initially prepared finite rooms. No additional measurement is imposed on a remote part of the chamber or on an extra wall. We calculate the first local component of the true reentrant field transverse to the actual pressure after the real normal displacement is eliminated. The incident wave stays exactly $e^{iz_{\rm phys}}$.

The variables in this proof are the **physical** length variables of RP2 and RX, $u=(\rho-b-x_{\rm phys})/\sqrt2$, $v=(\rho-b+x_{\rm phys})/\sqrt2$, arclength $\sigma=b\theta$, and the signed wall $u=B(v,\sigma)$. Write $G=G_*=2a_2^*$ from RA2, so the leading Taylor polynomial of $\sqrt{\rho/b}\,Z$ is $-Guv$. Define
$$
          \mathcal L=1+\frac1{4b^2}+\partial_\sigma^2,\qquad
                    \omega=\Im(\bar G G').
$$
In particular $\Im(\bar G\mathcal L G)=\omega'$ is nonzero on some angular intervals by the simple-zero property of $\omega$. The ray $v=B(u,\sigma)$, $u>0$, is the reference exposed face $\Sigma$. Use $n$ from the room into the true exterior. The letter $S$ in the defect calculation means the signed scalar of (MV.1). The symbol $t$ below is reserved for the **buried** motion parameter of RX, not the normal coordinate of MV. We write $y(P,\xi)=Y_D(P+\xi n(P))$.

**Theorem NS.** There is a choice of the MV sequence for which $S$ is not identically zero on any sufficiently late finite member. In fact the normal defect takes both signs. The reference geometry still has the complete doublet, both actual phases and every reentrant jet exact, and enjoys the full volume approximation required in MV. The two normal-minimum faces are the genuine ones in (MV.1). On this selection their displacement therefore does not produce a zero wall.

More precisely use a nonzero real annular profile $L$ of RX2, with finitely many additional homogeneous moments specified below. For $u=\eta x$, let $P_{\eta x,\sigma}$ denote the point on the reference exposed graph. There is a fixed real smooth function $\mathcal W(x)$, not identically zero on $x>0$, such that on compact subintervals of $x>0$ and around the whole circle,
$$
        S(P_{\eta x,\sigma})
          =-t\eta^3\frac{\omega'(\sigma)}{|G(\sigma)|}
                                \mathcal W(x)+o(t\eta^3).          \tag{NS.1}
$$
The estimate holds uniformly for $\eta^{11B_*/10}\le t\le\eta^{B_*}$ at a fixed set of sufficiently large finite choices of the RX orders and exponent $B_*$, with $\eta=a^D$. Here $B_*$ is the exponent called $B$ in RX, unrelated to the signed graph. To obtain the smallness in **every** fixed order and power of $a$ of MV one makes the diagonal choices in NS6. No uniform lower bound on $S$ independent of the member is asserted.

## NS2. A second term of the reentrant response

We first compute the derivative on an initial member before reentrant restoration, at $t=0$ in the retuned annular direction $L(r/\eta)$ of RX. Use the RP2 chart
$$
        u=X+B(V,\sigma),\qquad v=V+B(X,\sigma),
           \qquad X=r\sin\phi,\quad V=-r\cos\phi ,
                      \quad 0<\phi<\alpha=3\pi/2 .
$$
The normal observation is at $\phi=\pi/2,\ r=u$. Write $F(x)=-x L(x)$ and $P(x,\phi)=P_{\alpha,1}(x,\phi)$ of RX3, the harmonic function with both side values $F$. Use $x=r/\eta$ and dimensionless transverse Cartesian variables
$$
                     (z_1,z_2)=(X,V)/\eta
                                    =(x\sin\phi,-x\cos\phi).
$$
A tilde on a field means multiplication by $\sqrt{\rho/b}$ in physical coordinates. The equation before flattening is
$$
              \left(\Delta_{u,v}+1+\frac1{4\rho^2}
                                   +\frac{b^2}{\rho^2}\partial_\sigma^2
                  \right)\widetilde Y_D=0 .
$$
In particular the angular derivative term remains at the same relative order as the constant potential after transverse scaling.

By the local mode comparison in RX4 with the volume input of MV2, the base field agrees with the smooth local chamber comparison to $O(a^\infty)$ in all fixed orders at the working patch. This uses ordinary wall estimates in balls of radius comparable to $\eta=a^D$, disjoint from the interface. The signed jet of that comparison is the prescribed one. On $I$ at $v=-r$ its conjugated $u$ derivative is
$$
                 rG-\frac{r^3}{12}\mathcal L G+O(r^4).
$$
This is the regular quadratic contribution in (RP.3), or follows by the shift-two polynomial correction. The prescribed cubic wall shift contributes no term of order three to this derivative. Indeed the side-correcting cosine of frequency four has zero derivative on the straight ray, and the graph slope affects the normal factor only at relative order four. The conormal and the $u$ derivative differ here only by a multiplicative $1+O(r^4)$ with the indicated leading orientation. The corresponding reference conormal on $\Sigma$ has the opposite sign,
$$
             \partial_n\widetilde Z(P_{\eta x,\sigma})
                =-\eta x G+\frac{\eta^3 x^3}{12}\mathcal L G
                                         +O(\eta^4).                \tag{NS.2}
$$
For example in physical unflattened coordinates the particular correction to $-Guv$ at degree four is $(\mathcal L G)uv(u^2+v^2)/12$. The only remaining degree-four correction is the multiple of $\Re(u+iv)^4$ required to cancel both displaced traces, since a fourth sine is forbidden by mirror symmetry. This verifies both signs. Differentiating the true zero boundary condition under the graph motion gives the following side data for the conjugated Eulerian derivative on both buried rays:
$$
                    \eta G F(x)-\frac{\eta^3}{12}
                                      \mathcal L G\,x^2F(x)
                                   +O(\eta^4).                     \tag{NS.3}
$$
The error obeys this bound after any needed fixed number of derivatives in the rescaled ray variable and $\sigma$, and is supported at $1<x<2$. The remote spectral correction is treated separately.

In the rescaled chart multiply the operator by $\eta^2$. Its terms through relative order two are
$$
             \Delta_z+\eta^2\big(\mathcal L+\mathcal K\big),
       \qquad
     \mathcal K=-3B_3\left\{\partial_{z_1}
                (x^2\partial_{z_2})+\partial_{z_2}
                (x^2\partial_{z_1})\right\},\qquad B_3=1/(4b^2).  \tag{NS.4}
$$
To verify this, the transverse Jacobian has diagonal entries one and off-diagonal entries $B'(V),B'(X)$, denoting derivatives in the graph argument. Its determinant is $1+O(r^4)$ and the off-diagonal entries of the inverse metric are $-3B_3(X^2+V^2)+O(r^3)$. The diagonal entries are $1+O(r^4)$. The first angularly varying graph coefficient cannot enter before degree six. The conjugated angular coefficient differs from one by $O(r)$ and the scalar potential from its edge value by $O(r)$. These give the claimed orders, including the first-derivative terms in the divergence. In particular $\mathcal K$ is real and acts only on the transverse variables, with degree zero under radial dilation.

Choose real functions $J,R$ on this infinite sector by
$$
  \begin{array}{lll}
     \Delta_z J=-\mathcal K P,& J|_{\phi=0,\alpha}=0,\\
     \Delta_z R=-P,& R|_{\phi=0,\alpha}=-x^2F(x)/12 .
  \end{array}
$$
Decay conditions ensuring uniqueness are given in NS3. The derivative approximation, before a real radial cutoff at $r\asymp a$, is
$$
                  \eta G P+\eta^3\{GJ+(\mathcal L G)R\}.          \tag{NS.5}
$$
It has both side terms of (NS.3), and the first and third powers in the scaled differential equation cancel by (NS.4). In particular all effects of the first nontrivial flattening terms are included in a component parallel to $G$. They will not create a transverse signal.

## NS3. The transverse multiplier

Define
$$
                 W=R+\frac{x^2}{12}P,\qquad
                 \mathcal W(x)=W(x,\pi/2).
$$
Then $W$ has zero data on both sides and
$$
                \Delta_z W=\tfrac13(x\partial_x-2)P .             \tag{NS.6}
$$
Indeed $\Delta_z(x^2P)=4P+4x\partial_x P$. We construct $P,J,W$ with bounds $O(x^{12})$ at zero and $O(x^{-12})$ at infinity, including the necessary fixed derivatives in $\log x$ and $\phi$. More decay may be imposed in the same way.

Use $y=\log x$ and
$$
        \widehat F(z)=\int_\mathbb R e^{-zy}F(e^y)\,dy,\qquad
       A_z(\phi)=\frac{\cos(z(\phi-\alpha/2))}{\cos(z\alpha/2)} .
$$
In this paragraph $z$ in the transform is a scalar frequency. On the imaginary line the transform of $P$ is $A_z(\phi)\widehat F(z)$ by the two boundary values. In the transform of $e^{-2y}W$ the equation for the zero-side angular inverse is
$$
          \big(\partial_\phi^2+(z+2)^2\big)\widehat{e^{-2y}W}
                          =\tfrac13(z-2) A_z(\phi)\widehat F(z).
$$
Thus the solution is
$$
        \widehat{e^{-2y}W}(z,\phi)=
           \frac{z-2}{12(z+1)}
                         (A_z(\phi)-A_{z+2}(\phi))\widehat F(z).   \tag{NS.7}
$$
At first use nonexceptional $z$. The equation for $e^{-2y}J$ uses the same zero-side inverse with right side $-\mathcal K(z,\phi,\partial_\phi)A_z(\phi)\widehat F(z)$, where $x\partial_x$ is replaced by $z$. This is a finite differential expression with smooth angular coefficients because $\mathcal K$ is homogeneous of degree zero.

For a direct construction impose the extra moment conditions
$$
           \widehat F^{(j)}(z)=0\quad(j=0,1,2)
$$
at each point in $[-20,20]$ of the two grids $z\in(2/3)\mathbb Z$, $z+2\in(2/3)\mathbb Z$, and at $-1$. They are finitely many real linear conditions on $L$, compatible with (RX.4)–(RX.5) by taking a sufficiently large finite collection of disjoint bumps. The resulting $L$ is still nonzero. The Dirichlet inverse of $\partial_\phi^2+(z+2)^2$ on $(0,\alpha)$ has simple poles at $z+2=\pm j\pi/\alpha$, $j\ge1$, by the sine basis. The poles of $A_z$ are also simple. Thus after imposing these conditions all the relevant transforms are holomorphic for $|\Re z|<20$. They decay faster than every power of $|\Im z|$ on each smaller strip with any fixed $\phi$ derivatives. Indeed the ratio in $A_z$ and its derivatives have polynomial growth there at large imaginary part. The angular inverse at large imaginary part has polynomial estimates by the sine expansion in $L^2$ and then its ordinary differential equation for higher derivatives. The compactly supported smooth input in $y$ gives arbitrary power decay by integration by parts. Invert on the imaginary line and shift to $\Re z=\pm 16$. This proves the stated decay including the factor $x^2$ in $J,W$ and $R$. The functions are real by conjugation. Uniqueness with such decay follows from uniqueness for the finite strip-energy homogeneous Dirichlet equation for the differences. These estimates justify all transforms in (NS.6)–(NS.7), including at any removable frequencies.

At the actual observation ray,
$$
  A_z(\pi/2)-A_{z+2}(\pi/2)
       =\frac{\cos(z\pi/4)}{\cos(3z\pi/4)}
          +\frac{\sin(z\pi/4)}{\sin(3z\pi/4)} .
$$
Near zero this has limit $4/3$. The multiplier in (NS.7) therefore has limit $-2/9$ at that ray. Although the finite moment constraints make $\widehat F$ vanish at zero, this entire transform is not identically zero since $L$ is nonzero. Consequently (NS.7) cannot vanish identically on the imaginary line at $\phi=\pi/2$. Thus $\mathcal W$ is not identically zero. In particular some fixed compact radial subinterval has $|\mathcal W|$ bounded below by a positive number.

## NS4. Error estimate for the true derivative

We show that the approximation in (NS.5) leaves an $o(\eta^3)$ error in the actual conjugated derivative at the observation points, uniformly on any fixed compact subinterval of $0<x<\infty$. Only the finite initial rooms of MV2 are used. The central perturbation is the direct one of RX2, and the remote correction is small by (RX.4). Take the model cutoff of RX4, equal to one near $r\le a/16$ and zero for $r>a/8$. Subtract (NS.5) with this cutoff, after dividing by the conjugating factor for the original physical equation. Also subtract a lift of the remaining error in (NS.3) supported on the annulus near the rays, costing $O(\eta^4)$ in energy by scaling. The lift can be kept strictly away from the observation subcone. The difference now has zero Dirichlet sides and is outgoing.

We give bounds in the energy dual used in (RA.5), so no global estimate uniform in the thin passages is implicit here. The uncropped model after multiplication by the scaled operator has residual of order $\eta^4$ times functions uniformly integrable in the needed weighted sense in $x,\phi,\sigma$. More explicitly (NS.4) and cancellation in (NS.5) leave at most
$$
 C\eta^4 (1+x)^6
    \sum_{T=P,J,R}\ \sum_{i+j\le 2}
                   |(x\partial_x)^i\partial_\phi^j T|              \tag{NS.8}
$$
on the core, with additional fixed smooth angular factors absorbed in $C$. Indeed the omitted second transverse coefficients are $O(\eta^3 x^3)$, their scaled first derivatives $O(\eta^3 x^2)$, and first angular and potential errors are at most $O(\eta^3 x)$ in the scaled equation. The shift-$\eta^2$ terms applied to the order-three parts cost $\eta^5$ with at most the displayed polynomial factors. Mixed graph terms have still higher order. The derivatives on the profiles in unweighted transverse variables cost at most the displayed cylindrical derivatives divided by $x$ or $x^2$, already compensated by the positive powers in the coefficients. This proves (NS.8) on the entire uncut part, with the same estimate for any needed fixed derivatives on compact $x$ subintervals.

The physical equation has the inverse factor $\eta^{-2}$ from scaling, and transverse volume has factor $\eta^2$. In testing the residual against an energy test of unit (RA.4) norm, its scaled transverse $L^2$ norm with weight $dx/x\,d\phi\,d\sigma$ is bounded by side Poincaré and the local energy estimate, because $dx/x=dr/r$. Therefore (NS.8) with the decay of NS3 gives $O(\eta^4)$ in the required dual norm, using Cauchy–Schwarz with weight $x^3dx$ for the residual. The cutoff transition contributes at most $C\eta(\eta/a)^{12}$ in the energy dual by the same scaling and decay, also $O(\eta^4)$ for $D>2$. The lifted data give the same energy bound. The chart factors and smooth conjugation have bounded first derivatives here. The additional remote retuning contributes $O(\eta^P)$ by (RA.7), (RX.4), taken with $P$ sufficiently large. We obtain local energy $O(\eta^4)$ for the difference after the subtractions.

On a tube of radius $C_0\eta$ the difference after lifting has $L^2$ norm $O(\eta^5)$ by side Poincaré, with any fixed $C_0$. The observation points lie inside this tube a distance comparable to $\eta$ from both buried walls. Use interior balls of radius $c\eta$ there avoiding the lift. Upon scaling all three dimensions by $\eta$ the $L^2$ norm of the difference on such a ball is $O(\eta^{7/2})$, and the local scaled source is $O(\eta^4)$ by (NS.8). The interior $H^2$ estimate and embedding into continuous functions give pointwise error $O(\eta^{7/2})$. The same reasoning with one more local derivative gives polynomial bounds for the normal derivative. This establishes
$$
     \dot{\widetilde Y}_D(P_{\eta x,\sigma})
     =\eta G P(x,\pi/2)+\eta^3\{GJ(x,\pi/2)+
                          (\mathcal L G) R(x,\pi/2)\}+o(\eta^3)   \tag{NS.9}
$$
for the true initial derivative in the retuned direction. The angular component of the incident wave has never been varied.

## NS5. The restored physical scalar

Fix the compact $x$ intervals of interest. In evaluating the path at $P_{\eta x,\sigma}$ we may take the material chart for the central displacements identically fixed on a conic neighborhood of the observation ray. For example, taper each displacement in the straightened sector angle close to its own side. The derivative of this cutoff costs $O(1/r)$, canceled by the bound by $r$ times the $C^1$ norm of the displacement, which vanishes at the rim. One can take it constant near the side and equal to zero outside a fixed narrow sector. Smoothness at the rim follows from flatness of each displacement, and the same bounds apply to variations. Taper off also at the outer end of the chart as in RA4. This leaves interior balls of radius $c\eta$ at the observation points fixed, with a sufficiently small fixed $c$ depending on the compact interval. The retuning map is unchanged by this interior choice.

Use (RA.5)–(RA.7) and the $C^1$ cost in RX5. The true retuned field on the segment before restoration has second derivative in $t$ bounded by $C\eta^{-2}$ in (RA.4) by the form estimates and the chart cost $C\eta^{-1}$. The restoration changes the field by at most $C\eta^{4B_*/3}$ in that norm. On the fixed interior balls these differences solve the homogeneous physical equation. The local energy bound and interior estimates therefore give, for fixed derivatives through order three in these balls after shrinking them,
$$
             Y(t)=Y(0)_{\rm in}
                     +t\dot Y(0)_{\rm in}
                     +O\!\left(\eta^{-C_0}
                            (t^2+\eta^{4B_*/3})\right).            \tag{NS.10}
$$
Here $Y(0)_{\rm in}$ is the initial total before restoration, the dot its annular derivative, and the left side **includes** restoration. A fixed power $C_0$ suffices, for instance $10$, by the $L^2$ estimate scaled from a three-dimensional ball and the two inverse powers above. Fixed low derivatives of the first two terms without the factor $t$ are likewise bounded by $O(\eta^{-C_0})$. These estimates persist with tildes. Take $D>4$ and $B_*$ sufficiently large in RX5, after the low derivative orders have been fixed. Thus the last error is $o(t\eta^{10})$ even at the lower end of the interval. The initial value and normal derivative on the reference graph are $0$ and $\partial_n Z$, respectively, up to $O(a^\infty)$, by the volume approximation, RA3 and interior estimates as in MV. Equivalently, on the ball of radius $c\eta$ the near-rim chamber comparison and the smooth continuation of $Z$ have the same jets to all orders, and the continuation has equation error flat at the rim. The volume errors and all cutoff estimates absorb any fixed power of $\eta^{-1}$. At fixed $D,B_*$ these initial errors are smaller than any prescribed power of $t$.

Now at $\xi=0$ write $y_0=y(P,0)$ and $q_0=y_\xi(P,0)$ for the restored field at parameter $t$. The bounds are $y_0=O(t\eta)$, $q_0=\partial_n Z+O(t\eta^{-C_0})$, and $|q_0|\asymp\eta$. On $|\xi|\le C_1 t$ for arbitrary fixed $C_1$, we have
$$
    \partial_\xi\Re(\bar y_\xi y)
             =|y_\xi|^2+\Re(\bar y_{\xi\xi}y)\ \ge c_2\eta^2
$$
for sufficiently small $a$, since the second derivative of the field costs at most $C\eta^{-C_0}$. The initial stationarity error is $O(t\eta^2)$. Choosing $C_1$ large gives a unique minimum there, of height $\tau=O(t)$, which agrees with the MV branch whenever that branch is used. In the imaginary determinant the linear term $\Im(\bar q_0 q_0 \tau)$ vanishes. Indeed Taylor expansion at the center gives
$$
         \Im(\bar y_\xi(P,\tau)y(P,\tau))
                 =\Im(\bar q_0 y_0)+O(t^2\eta^{-2C_0}).
$$
The last error is $o(t\eta^4)$ for the choices above. Also $|y_\xi(P,\tau)|=(1+o(1))\eta x |G|$.

At the center the exact relation
$$
        \Im(\overline{\partial_n\widetilde Y}\,\widetilde Y)
                      =(\rho/b)\Im(\bar q_0y_0)
$$
holds because the derivative of the real conjugating factor contributes a real term. Here $\rho/b=1+O(\eta)$. By (NS.2), (NS.9), (NS.10) the tilde determinant is
$$
 \begin{split}
 &t\,\Im\!\left[
    \left(-\eta x\bar G+\frac{\eta^3x^3}{12}
                     \overline{\mathcal L G}\right)
    \left(\eta G P+\eta^3(GJ+(\mathcal L G)R)\right)
        \right]_{\phi=\pi/2}+o(t\eta^4)\\
 &\hspace{25mm}
           =-t\eta^4 x\,\omega'(\sigma)
                        \big[R+x^2P/12\big]_{\phi=\pi/2}
                                 +o(t\eta^4).
 \end{split}
$$
This proves (NS.1). In particular the leading real normal displacement eliminates the larger parallel response of order $t\eta$, leaving a genuinely transverse term two powers later.


## NS6. The cost on the entire face

We give the global size as well. Use MV3 through a fixed low order on the path, with sufficient fixed powers in its smallness estimates so that
$$
    \sup_\Sigma\left(
           \frac{|q_0-\partial_n Z|}{d}
                       +\frac{|\tau|}{d}\right)=o(\eta^2),
                 \qquad \sup |y_{\xi\xi}|\le C.                   \tag{NS.11}
$$
Here and below a ratio with $d$ is only evaluated off the rim. To see the order of choices directly, in the MV3 interpolation take fixed higher estimates sufficient for $C^2$ control, using the exact reentrant jets and the common finite low-order graph chart through the orders needed for these estimates. Their bounds are polynomial in $a^{-1}$, by MV2–MV3. They use only these fixed orders, not the higher rows of the restoration. The local physical $L^2$ difference from $Z^e$ on the comparison regions is at most $O(a^\infty)+O(t\eta^{-1}+\eta^{4B_*/3})$ by (RA.4)–(RA.7) and the chart changes. Thus the fixed interpolation costs a power of $a^{-1}$ and takes a fixed positive power of this small quantity. The estimates away from the rim cost only a fixed power of $a^{-1}$ as well. Increase the initial low orders to include the fixed chart orders, take $B_*$ sufficiently large for that exponent and choose $D$ large as in RX5. This gives even $o(\eta^5)$ for the $C^2$ error. At the rim use the exact vanishing jets and Taylor integration, and away from it use $d\gtrsim a$. Then (MV.5) gives (NS.11). This argument only requires fixed finite powers for a fixed path selection. The diagonal below gives the full all-orders statement.

Let $\widehat q_Z=(\partial_n Z)/|\partial_n Z|$. By (MV.5) also $d|\tau|\le C|y_0|$. On writing $y(P,\tau)=y_0+\tau y_\xi(P,\tau)+O(\tau^2)$, we obtain from (NS.11)
$$
             |S-\Im(\overline{\widehat q_Z} y_0)|
                                \le o(\eta^2)\,|y_0|              \tag{NS.12}
$$
uniformly on the face. In this estimate the unit conormal at the actual minimum differs from $\widehat q_Z$ by $o(\eta^2)$. Also $\tau^2\le o(\eta^2)|y_0|$, as needed.

The energy estimate in NS4 before restriction to interior balls gives an $O(\eta^4)$ error in the **entire** reference trace of the derivative by (RA.4). The lift there avoids the trace and the remote term has been included. The Taylor remainder in (NS.10) on the entire trace costs $O(t^2\eta^{-2}+\eta^{4B_*/3})$ in $L^2$, since the displacements are fixed at the reference face and the trace is bounded in (RA.4). Consequently $\|y_0\|_2=O(t\eta^{3/2})$ by the scaled $L^2$ norm of (NS.5), also consistent with (RX.2). In (NS.12) we may now replace $\widetilde y_0$ by $t$ times (NS.5) with cutoff, at total $L^2$ error $o(t\eta^{7/2})$ after returning to $y_0$ by the real factor. The unit direction of $\partial_n\widetilde Z$ is the same as that of $\partial_n Z$ on the reference face. Dividing (NS.2) by its norm after taking the imaginary product with (NS.5) gives
$$
         \left\| S+t\eta^3\frac{\omega'(\sigma)}{|G(\sigma)|}
                                   \mathcal W(u/\eta)\right\|_2
                                 =o(t\eta^{7/2}).                 \tag{NS.13}
$$
The model on the left is set equal to zero outside any fixed small reference rim patch. Indeed on this patch $|\partial_n\widetilde Z|\asymp u$ and its expansion error is $O(u^4)$. The resulting unit-direction errors are bounded by $Cu^3$. The conjugating factor differs from one by $O(u)$ and multiplies an already transverse term. Thus errors after the product and division are bounded by $Ct\eta^4(1+x)^5\sum_{T=P,J,R}|T(x,\pi/2)|$ on the model support, integrable with the required margin by NS3. Removing the cutoff from the transverse term costs $o(t\eta^{7/2})$ since $a/\eta\to\infty$.

With the choice of the arclength variable $\sigma$, the surface measure at the rim has leading factor $du\,d\sigma$. We conclude
$$
 \begin{split}
     \|S\|_2^2
       &= (c_L+o(1))\, t^2\eta^7,\\
     c_L&=\left(\int_0^{2\pi b}
                         \frac{|\omega'|^2}{|G|^2}\,d\sigma\right)
                         \left(\int_0^\infty|\mathcal W(x)|^2dx\right)>0 .
 \end{split}                                                       \tag{NS.14}
$$
The derivative $\omega'$ takes both signs because $\omega$ is nonconstant and periodic. Taking a fixed radial interval where $\mathcal W$ is bounded away from zero and angular intervals of each sign gives the asserted opposite signs of $S$ by (NS.1). By (MV.2), on each of these finite members even the infimum of the true recalculated $\Phi$ over the admissible exposed height neighborhood has size comparable to $c_L t^2\eta^7$. This is a gain of four powers of $\eta$ over the unshifted size in (RX.2) for fixed orders.

Finally, to obtain the sequence in NS1, choose at step $j$ the low chart orders, $B_*$ and $D$ sufficiently large for the preceding estimates and for the above use of MV2–MV3 with orders and powers through $j$, including the height neighborhood in MV1. The motion $t h_\eta$ has cost $C_j t\eta^{-j}$ through order $j$, and the restoration can protect those same orders. For each such **fixed** selection choose $a$ sufficiently small that the all-power estimates then requested hold, and the little-oh errors in the two sign intervals and (NS.14) are as small as desired compared with their own positive constants, uniformly along that finite path. Take one member from each path, or retain the paths. The profile and $c_L$ may vary across this diagonal. The reference doublet and the exact jet agreement survive by RX5 throughout. The proofs of MV2–MV3 apply with the same all-order conclusions by this diagonal choice. No matching assertion or lower bound uniform over other buried motions follows from these local calculations.
