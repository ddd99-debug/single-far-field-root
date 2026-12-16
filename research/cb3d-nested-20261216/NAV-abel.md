# NAV. Complementary Abel traces, a real toroidal seam, and translated residual moments

These are partial calculations for strict axial nesting. The notation for the complex height $\xi$, signed section $K$, $p=e^{ikz}$ and prescribed radiation is N90. The full outgoing far field has convention $s=e^{ikr}F(\hat x)/(4\pi r)+O(r^{-2})$. Smooth added axial angular density $h$ in the incident wave $I=p+Hh$ is used solely as a countertest. Its added axis germ is $l(\xi)=2\pi\int_{-1}^1 e^{ik\mu\xi}h(\mu)d\mu$. Let $q$ be the actual pressure for that full incidence. Write $S^\pm$ for the signed free-space single layers with kernels $e^{\pm ikr}/(4\pi r)$. Thus $I=S^+q$ inside the material, and $U=I-S^+q$ in the exterior.

At infinity let $\delta_s^2=(\xi-z_s)^2+\rho_s^2$ and choose $\delta_s=\xi-z_s+O(1/\xi)$. Define
\[
 E^\pm_q(\xi)=\frac12\int_\Gamma \rho_s q_s\,\frac{e^{\pm ik\delta_s}}{\delta_s}\,ds,\qquad
 X=-E_q^+,\quad Y=E_q^- .
\]
The meridian integral uses the entire positive-radius generating curve. The two continued total axial germs are $a=I+X,\ b=I+Y$, and the two residual germs after subtraction of the prescribed plane only are $v_1=X+l,\ v_2=Y+l$. At infinity
\[
 X=e^{ik\xi}\sum_{j\ge1} x_j\xi^{-j},\qquad
 Y=e^{-ik\xi}\sum_{j\ge1} y_j\xi^{-j}
\]
with convergent series. Denote by $\mathcal C$ the integral $1/(2\pi i)$ times a positively oriented large-circle integral with differential $d\xi$, thus extracting the coefficient of $\xi^{-1}$. When one factor is translated by $t$, use a circle sufficiently large for both marked germs. These expressions are entire in complex $t$ by choosing a common large circle on each compact set.

## 1. The missing interior contribution for a solid torus

For clarity assume both meridian variables use the order $(\rho,z)$. Suppose the body misses its axis. In the positive half-meridian attach a smooth simple seam $\ell$ from a point $s_0$ of its boundary to the axis, through the fluid and transverse at both ends. One can use a horizontal segment from a point of minimum positive radius. In the cut exterior, for $\xi$ in the open positive signed disk $K_+$, use the root $\delta_X^2=(\xi-z_X)^2+\rho_X^2$ in the **source** variable $X$ with $\delta_X=|X|-\xi\hat X_z+O(|X|^{-1})$ at large distance. It exists because the cut meridian is simply connected and the unique positive-radius source singularity would be inside the material. The root changes sign between the two seam faces, since the winding number about this single simple real-plane zero is odd. Its dependence on $\xi$ is holomorphic on the disk. Set $V_X=e^{ik\delta_X}/\delta_X$ and $J_X=\cos(k\delta_X)/\delta_X$ on the designated side of the seam, with normal $n$ pointing out of the cut domain on that side. Then
\[
 I(\xi)=\frac12\int_\Gamma \rho q V_X\,ds+L(\xi),
 \qquad
 L(\xi)=\int_\ell \rho\{U\,\partial_n J_X-J_X\,\partial_n U\}\,ds .       \tag{1}
\]
Here $U$ and its gradient are the actual fluid values. Green's identity with $U,V_X$ gives $-4\pi I(\xi)$ on a large enclosing sphere. Indeed two outgoing terms have zero Wronskian flux and the incident entire wave gives evaluation at the complex axial point by analytic continuation of the free representation inside the sphere. On the material wall the fluid normal is $-\nu$, giving $+2\pi\int \rho q V_X$. The seam jump of $V_X$ and of its differentiated trace uses $2J_X$, giving $4\pi L$. Any endpoint truncations have vanishing flux by boundedness on each respective side for interior $\xi$, including the cylindrical weight at the axis. This proves (1). It is unchanged by swapping the designated face.

Parametrize the wall once by $s\in(0,L_\Gamma)$ starting at $s_0$. At $\xi=\gamma(t)=z(t)+i\rho(t)$, $0<t<L_\Gamma$, continue the interior source roots of (1) to that point. The two actual total traces, in some order, are
\[
 L(\gamma(t))+\int_0^t \rho q J_X\,ds,\qquad
 L(\gamma(t))+\int_t^{L_\Gamma}\rho q J_X\,ds.                       \tag{2}
\]
In fact the exterior root as a function of source label is continuous at $s_0$ because the observation point is approached from the exterior. The interior source root has opposite end values there. On the two connected open intervals separated by $t$ their ratio is locally constant in $\{\pm1\}$, so each sign occurs on one interval. Taking the difference between (1) and the exterior outgoing layer proves (2), and switching the exterior determination interchanges the answers. The only new singularity inside the wall parameter interval is integrable, bounded by $C_t |s-t|^{-1/2}$ for normal approaches from either side. The seam integral is regular locally at such an observation point. The reflected formulas use the reflected roots and the same physical data, without conjugating the pressure. Formula (2) does not identify determinations after an unmarked circuit.

For two nested tori choose the outer seam first, extend it from the outer wall through the meridian shell to the inner wall, and smooth the join if needed. Such an arc exists in the annular region between the two disks. For $\xi$ in the inner positive disk the exterior-normalized source roots agree on the common outer portion. A physical match makes $U$ and its derivatives there identical. Consequently $L_A-L_B$ is exactly (1) on the added shell portion. If the outer body meets the axis and the inner does not, the inner seam can instead be taken inside the shell to its free axial interval. No claim is made that the extra integral has a sign or vanishes.

## 2. The all-order bilinear pairing is local

For the genuine traces of a fixed body, take two smooth entire axial incident waves of the above type (also linear combinations), with pressures $q,r$ and entire incident functions $I_q,I_r$. For all nonnegative integers $n$,
\[
 \begin{split}
 \mathcal C(a_q \partial_\xi^n b_r)
 &=\frac12\int_\Gamma\rho\left[(-1)^n r\,\partial_z^n I_q-q\,\partial_z^n I_r\right]ds\\
 &=-\frac12\int_\Gamma\rho q\,J_n(r)\,ds,\qquad
 J_n(r)=\partial_z^n S^+r|_{\rm in}-\partial_z^n S^+r|_{\rm out}.         \tag{3}
 \end{split}
\]
For physical data $J_n(r)=\partial_z^n U_r|_{\rm out}$. This uses the whole pressure on both topologies. No analytic continuation of the physical fluid derivative through the wall is required.

Here is the normalization for (3). For any entire axial Helmholtz wave $W$ with axis function $f$,
\[
 \mathcal C(f E^\pm_q)=\frac12\int_\Gamma \rho q W\,ds.                 \tag{4}
\]
For a fixed source the sine quotient is entire in $\xi$, and collapsing the cosine contour onto $[z_s-i\rho_s,z_s+i\rho_s]$ gives
\[
 \frac1\pi\int_{-1}^1 f(z_s+i\rho_s u)
       \frac{\cos(k\rho_s\sqrt{1-u^2})}{\sqrt{1-u^2}}\,du=W(\rho_s,z_s).
\]
The sign is fixed by the exterior root $\delta_s\sim\xi$. This is the regular Abel formula of R1747 II(C) and NAS-1, obtained also by the even axis recurrence and the circular exponential average. At a pole use continuity. The contour at large radius permits the source integral to be interchanged. Apply (4) after expanding $a_q b_r^{(n)}$. The pure entire product integrates to zero. The mixed exterior product $E_q^+\partial_\xi^n E_r^-$ is $O(|\xi|^{-2})$ after cancellation of the exponentials. Integration by parts moves the derivative from $E_r^-$ to $I_q$, proving the first equality.

For the second, move the support of $q$ onto the exterior parallel wall at distance $\varepsilon$, keeping the pushforward of $q\,dS$. The bilinear pairing there with $\partial_z^n S^+ r$ equals $(-1)^n$ times the pairing of $r$ with the corresponding differentiated parallel single layer on the original wall, by symmetry of the kernel. In the limit the first term uses the exterior derivative, the second the interior derivative. To justify the latter limit one may use the ordinary smooth transmission regularity uniformly on parallel surfaces. More explicitly, the layers with pushed smooth densities converge distributionally and locally in $H^1$ to the original layer: after a compact cut-off the surface distributions are bounded and continuous under the parallel motion in $H^{-1}$ by the trace theorem and strong continuity of smooth coordinate changes. The local $H^1$ conclusion follows by the Newton inverse or local elliptic estimates, with smooth convergence on the boundary of a larger ball from the explicit kernels. Flatten a collar of the translated interface by a smooth diffeomorphism equal to the normal translation near the wall. Tangentially differentiating the weak equation gives uniform $H^1$ bounds for each finite tangential derivative by the usual difference quotient energy estimate. In this argument the surface right side has smooth tangential derivatives uniformly bounded in $H^{-1}$, and coefficient commutators contain only lower tangential derivatives of the solution in $H^1$. The elliptic equation on each half then bounds the successive normal derivatives, starting with the second. Sobolev compactness and the known distributional limit give smooth convergence on each closed half-collar in these coordinates. Evaluating at the original wall samples the interior half at depth $\varepsilon$. This proves the limit. Since $S^+q=I_q$ inside, the desired replacement in (3) follows.

In a meridian orthonormal frame at the wall $J_0=0,\ J_1(r)=\nu_z r$. All higher $J_n$ are local differential operators on $r$: in normal coordinates differentiate the Helmholtz equation, which solves for the second normal derivative, starting with the vanishing trace jump and first normal jump $r$. Thus for example $\mathcal C(a_q b_r')=-\frac12\int \rho\nu_z qr\,ds$.

For a body meeting the axis the left side can be integrated directly on the signed wall with the N90 north and south Volterra functions $a_q,b_r$. In this case (3) on that wall extends to *arbitrary* smooth axial loads if $a_q,b_r$ are defined by the Volterra formulas. For detail, the maps into smooth signed boundary functions are continuous. At an interior arc point the endpoint factor is a smooth coefficient times $|t-s|^{-1/2}$. At the starting pole of the short integral, smooth signed arclength coordinates factor $\delta_s^2=(t^2-s^2)$ times a nonzero smooth function even in $s$. The polar density is $s$ times a smooth even function. Substitution $s=tu$ gives the smooth continuation, with the sign of the square root continued from the two reflected arcs and a factor $t$ after cancellation. At the other pole the local long integral has $s\ge |t|$ in distances from that pole and factor $(s^2-t^2)^{-1/2}$. With the same parity use $u=s^2-t^2$, giving a smooth parameter integral against $u^{-1/2}$. These factorizations follow from $\gamma(-s)=\overline{\gamma(s)}$ and smooth divided differences. The remainder away from the poles of the kernel is smooth.

To see density of the genuine pressures, the interior solution $S^+q$ for an arbitrary smooth load is approximable in $C^\infty(\overline D)$ by entire waves. Otherwise separation gives a compact distribution on $\overline D$ annihilating every plane wave but not this solution. Its outgoing potential has zero far field and is supported on $\overline D$ by connectedness of the exterior and Rellich. Pairing its equation with a smooth extension of the interior solution then gives zero, because the Helmholtz operator applied to the extension is flat on $\overline D$. A finite-order distribution supported there annihilates such a function by cutoffs and Taylor estimates. Rotation averaging gives axial approximation; finite averages of individual plane directions about the symmetry axis are entire axial test waves and (4) applies to them. Smooth Dirichlet continuity in the exterior and the single-layer jump recover convergence of the pressures to $q$. The same argument applies independently to $r$. This extension to arbitrary pressures on a signed disk is not needed to assume entire incidence for a general shell eigenmode. The local $J_n$ on the shell still use the actual full Dirichlet jets.

## 3. A translation test on the marked product separates all smooth additional inputs

Assume the scattered far field $F$ for the full illumination is not identically zero. This is necessary in this calculation and automatic for the given pure input. View $F$ as a function of the axial cosine. For any integer $j\ge0$ form the entire functions
\[
     N_j(t)=\mathcal C\{\xi^j v_1(\xi)v_2(\xi+t)\}.                      \tag{5}
\]
Both residuals subtract the fixed $p$. The initial markings at infinity must remain as stated.

The pure outgoing condition $h=0$ implies
\[
   N_0=0,\qquad e^{ikt}N_j(t)\text{ is a polynomial of degree at most }
                j-1\quad(j\ge1).                                       \tag{6}
\]
Conversely, in the class of smooth corrections it suffices to test (6) at $j=0,1$ and at $j=p_0+q_0-1$, where $p_0,q_0$ are the first nonzero indices of the convergent expansions of $X,Y$ respectively. Equivalently after the first two tests one can proceed up to the first nonidentically zero $N_j$. These are exact entire translation tests, not finitely many scalar observations. This condition distinguishes outgoing from incoming, unlike the unshifted product norm by itself.

Indeed the pure implication follows immediately by inserting the two expansions in (5) and expanding $(\xi+t)^{-m}$ in $1/\xi$. Each marked germ is nonzero when $F$ is not identically zero: otherwise the scattered field vanishes on one free real axial half-line and the regular even recurrence and unique continuation imply zero scattering.

For the converse set $G(\mu)=F(-\mu)$, analytic on a neighborhood of $[-1,1]$, as follows from the compact source formula and axial averaging. Write $d\eta=2\pi h(\mu)d\mu$. By (4) on the entire axial wave $e^{ik\mu z}J_0(k\rho\sqrt{1-\mu^2})$,
\[
 \mathcal C(e^{ik\mu\xi}X)=G(\mu)/(4\pi),\qquad
 \mathcal C(e^{ik\mu\xi}Y)=-G(\mu)/(4\pi).
\]
The signs include $F(\hat x)=-\int_{\partial D}q(y)e^{-ik\hat x\cdot y}\,dS_y$. Expanding (5) and dropping the product of two entire corrections gives
\[
 4\pi N_0(t)=\int G(\mu)(e^{ik\mu t}-e^{-ik\mu t})\,d\eta,
\]
\[
 4\pi ik\{N_1(t)-x_1 y_1 e^{-ikt}\}
   =\int [G'(\mu)e^{ik\mu t}-(G'(\mu)-iktG(\mu))e^{-ik\mu t}]\,d\eta.     \tag{7}
\]
For the second equality differentiate the exponential test with respect to $\mu$, shifting the contour variable in the term involving $Y(\xi+t)$ before differentiating. Compact support and the large common contours justify the operations.

Thus $N_0=0$ implies $G(\mu)h(\mu)=G(-\mu)h(-\mu)$. In the second equation integrate the differentiated expression $(G'-iktG)e^{-ik\mu t}$ by parts in $\mu$. The endpoint terms have support in $\{\pm1\}$ in the Fourier variable. The shape test for $N_1$ and uniqueness of Fourier transforms of compact distributions therefore imply, on $-1<\mu<1$,
\[
         G(\mu)h'(\mu)+G'(-\mu)h(-\mu)=0 .
\]
Away from the finitely many zeros of $G(\mu)G(-\mu)$ these two relations say precisely $(h(\mu)/G(-\mu))'=0$. The constants on consecutive subintervals agree: at any interface use the finite nonzero Taylor order of $G(-\mu)$ and the same derivative from both sides of the smooth $h$. Hence $h=C_0 F$. In particular any nonzero smooth correction supported in a single strictly forward belt as in R998 fails the first test already, since a nonzero analytic $G$ cannot vanish on that open support. The elimination of the reverse contribution for general $h$ requires the next step.

The sine kernel identity gives
\[
      X+Y=i\,\frac{k}{8\pi^2}
       \int_{S^2} F(\theta)e^{ik\theta_z\xi}\,d\theta .
\]
Consequently $l=c(X+Y)$ for a constant $c$. In a translated product $(X+Y)(\xi)(X+Y)(\xi+t)$ the entire expression integrates to zero against every $\xi^j$. Direct expansion therefore gives
\[
  N_j(t)=(1+c)\mathcal C(\xi^j X(\xi)Y(\xi+t))
               -c\,\mathcal C(\xi^j Y(\xi)X(\xi+t)).
\]
Both terms vanish below $j_*=p_0+q_0-1$. At $j_*$ the result is exactly
\[
        x_{p_0} y_{q_0}\{(1+c)e^{-ikt}-c e^{ikt}\}.                   \tag{8}
\]
This is nonzero as an entire function. The positive frequency cannot occur in (6), so $c=0$ and $h=0$. It is essential to allow for vanishing individual pole values of the far field. If $F\equiv0$ both marked residuals can be entire and (5) need not distinguish anything.

At a disk wall, for genuine entire-axis illuminations the derivatives of (5) at $t=0$ can be computed on the wall by integrating $\xi^j(a-p)\partial_\xi^n(b-p)$, with the boundary derivative given by differentiation divided by the nonvanishing signed curve derivative. This follows by holomorphic deformation of the contour at each derivative order. At a torus a large marked contour works as stated; a contour pulled down to a slit cannot omit its connecting pieces or their mark changes. The formula for $j=0$ is especially limited. Expanding the subtractions and using (3) and (4) gives
\[
 N_0^{(n)}(0)=-\frac12\int_\Gamma\rho q J_n(q)\,ds
      +\frac{(ik)^n-(-ik)^n}{2}\int_\Gamma \rho q p\,ds .               \tag{9}
\]
For $n=1$ the right side includes the full axial pressure flux with the bilinear product $q^2$, not $|q|^2$. The mixed branch in the translated product cannot be deleted by using just a pair of scattered layer kernels.

## 4. The obstruction still left by these tests

On a true nested match the residual germs near infinity coincide for the two bodies by Rellich and the free axial recurrence. All the functions (5) are therefore the same on the two banks. In a disk shell the first terms of (9) also cancel by the ordinary Green identity applied to the shell field and its actual axial derivative of order $n$, since the entire shell field is zero on both walls. The second terms cancel by testing against $p$. More generally, pairing any two members of the full axial shell eigenspace and using their actual normal jets gives the same cancellation of (3). This calculation requires no smallness or simplicity of the shell eigenvalue.

Hence (9) cannot yield a contradiction merely by transferring the moments from one wall to the other. The marked translation and the toroidal seam make the physical conditions more explicit, but a violation of (6) from simultaneous real zero walls has not been shown. Nor does the construction provide an example of matched pure waves. The status of general strict axial nesting remains open.

## 5. Stronger countercheck for two axis-touching bodies

In fact *all* the polynomial-weighted translation jets transfer across the two disks for *every* axial shell mode, without any incident-field assumption. To be precise let $\phi$ be an arbitrary smooth axial Dirichlet shell mode and let $q_A,q_B$ be its material-normal derivatives. For each wall assign $a_D,b_D$ by the two complementary Volterra integrals in N90 and their signed reflections, even if the mode has no radiation extension. Then
\[
 \frac1{2\pi i}\oint_{\partial K_D}\xi^j(a_D-p)
          \partial_\xi^n(b_D-p)\,d\xi
\]
has the same value for $D=A$ and $D=B$, for all $j,n\ge0$. Here $p$ can be replaced by any fixed entire function, and the two factors may even come from two different shell modes.

Indeed the compact zero extension satisfies $\phi^0=S_B^+q_B-S_A^+q_A$ by the distributional jumps and outgoing uniqueness. Each interior axis trace $I_D$ of $S_D^+q_D$ extends holomorphically through the open signed disk $K_D^\circ$ by the interior-root formula used in N90. This requires no continuation of the physical shell mode across its outer wall. The two interior traces agree in $K_A^\circ$ by identity from the open common real material interval. Likewise $E_{A,+}=E_{B,+}$ and $E_{A,-}=E_{B,-}$ in the outer signed exterior by the two free real ends, with the symbols denoting $E^\pm_{q_D}$ in the initial notation. The annulus $K_B^\circ\setminus K_A$ therefore carries the holomorphic functions
\[
     a=I_B-E_{A,+},\qquad b=I_B+E_{A,-}.
\]
Their two boundary values are exactly $a_D,b_D$ by the same interior/exterior square-root comparison as in N90.

For clarity the layer limits at a pole are continuous. Near a polar endpoint use signed arclength $s$, with $s=0$ at the pole. A nearby argument at normal depth $d$ from the signed curve and base parameter $t$ has the distances to the two source endpoints bounded below by constant multiples of $\sqrt{(s-t)^2+d^2}$ and $\sqrt{(s+t)^2+d^2}$. This follows from the local tubular coordinate diffeomorphism and the signed reflection. After multiplying by $\rho_s=O(s)$, the small-interval integral in modulus is bounded by a constant times $\int_0^\varepsilon s|s^2-t^2|^{-1/2}\,ds=O(\varepsilon)$ for $|t|\le\varepsilon$. On the rest of the curve ordinary convergence applies. At nonpolar points use the integrable square-root bound. The Volterra traces are smooth as shown after (3); hence the holomorphic annular functions extend smoothly from within by smooth harmonic Dirichlet regularity applied to their real and imaginary parts. Their complex derivatives agree with tangential derivatives divided by the signed curve derivative. Cauchy's theorem on the annulus proves the assertion. It also proves the same transfer for every polynomial combination of finitely many such analytic jets.

Thus the new incidence restriction in (6) must come from individual values or from the infinite-end continuation. An argument using only equality of these jets between the two boundaries would be satisfied by nonphysical shell modes as well. No analogous unmarked equality across a toroidal cut is assumed.

The annular proof also gives genuine convergence for the jets in the preceding display. Put $\delta=\operatorname{dist}(K_A,\partial K_B)$. For $|t|<\delta$ the compact union $K_A\cup(K_A-t)$ lies in the open intersection $K_B^\circ\cap(K_B^\circ-t)$. Choose a bounded smooth neighborhood of the union with closure in this intersection, for instance by smoothing a cutoff and taking a regular level. All its boundary components with their induced orientations can be used in (5) with the two annular functions just constructed. Different such choices give the same value: the difference of the two domain indicators has compact support in the intersection away from the compact union, where the integrand is holomorphic. Stokes' formula for that difference yields equality. Equivalently one may insert a third common smaller neighborhood and use ordinary Stokes on the differences. Any given choice persists for small variations of $t$. The resulting function is holomorphic on $|t|<\delta$, with precisely the above derivatives at zero. This does not imply continuation through all complex translations, and does not depend on real analyticity of either wall.

For an explicit check of the nonzero-scattering qualification, take concentric balls of radii $\pi/k$ and $2\pi/k$ and the shell mode $\phi(r)=\sin(kr)/(kr)$. Each pressure layer equals the zero extension of the corresponding regular interior eigenfunction. Both exterior layers vanish, and both signed total traces are the same entire function $\sin(k\xi)/(k\xi)$. Every test (5) with the formal subtraction of $p$ vanishes identically, so all the shape equalities in (6) hold. There is no prescribed-plane extension of this mode, since that extension would have zero scattering and fail the zero-wall condition. This is a check on the use of (6) for bare shell modes, not a physical matched pair.
