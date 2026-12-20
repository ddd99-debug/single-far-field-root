# Actual pressure on a whole latitude band — two infinite tests on the same finite body

Author proof, HM §§3–6. No formalization or terminal claim. The local pressure derivative used in §6 is proved in [mirror-sparse.md](mirror-sparse.md), (B3)–(B4). All directions and observations refer to the single $p=e^{iz}$, $k=1$. Constants below are allowed to depend on the resulting **one** body.

## 1. Scope and thresholds

There are globally real analytic bodies with the stated HM topology, $JA=A$, $B=MA$, no infinitesimal rigid motion tangent to any open patch, preserving any prescribed finite number of the compatible outer-circle jets in §2, with the following properties.

* In the actual comparison of (5), one explicit sequence of full-face tests gives
\[
 |\langle\beta,\psi_j\rangle|\ge c e^{-\delta_j N_j},\qquad
 \|T^*\psi_j\|_{L^2(I)}\le C e^{-\sigma_j N_j},\qquad
 \|\psi_j\|_{\mathcal Y^*}\le C N_j^{-1/2}.                         \tag{C1}
\]
Here $\mathcal Y=(\widetilde H^{1/2}(\Sigma))^*$ is the weak normal trace target, the tilde denotes zero extension to the chamber boundary, and the test is supported in a fixed compact subpatch. In the analytic version $N_j=N_0 6^j$, $\delta_j=\delta(1+2^{-j})$, $\sigma_j=(\delta_{j-1}+\delta_j)/2$, with $N_0$ sufficiently large and $\delta>0$ sufficiently small. In particular
\[
 \inf_{\|a\|_2\le M_0}\|Ta-\beta\|_{\mathcal Y}
 \ \ge c\exp\{-C[\log(2+M_0)]^{\log 6/\log 3}\}.                 \tag{C2}
\]
This excludes **all** chamber inputs, regardless of resonance or return. Only $\Sigma$ near the chosen band is involved. The same argument on that band applies to modifications elsewhere retaining its exposure, the required clearance and the interface bounds in §4. It uses the new actual pressure for each geometry.
* At the same analytic body there is no smooth real velocity anywhere on the whole wall whose true shape derivative cancels (8) on any visible aperture. No size restriction on the velocity is needed. This second assertion uses the actual $q_A$ of the constructed body. We do not impose independent real controls on the two rays.
* A smooth version allows all formal outer-circle jets to be compatible and replaces (C2) by $c_p(2+M_0)^{-p}$ for any preassigned $p>0$ by a choice made when constructing the body. The construction for (C1) is local. This version of the power estimate does not require any analyticity of the rest of the body.

The first assertion is a quantitative nonlinear fixed-shape exclusion. The second is a linear obstruction to steering away from this shape. Neither controls arbitrary nonlinear changes of the distinguished band.

## 2. Real geometry and a compatible rim

Use sphere parameters $\omega=(v,\omega_y,\omega_z)$ with $u=b(\omega_y,\omega_z)$ and $X=(x,u)$. Take any fixed $b>0$, for example $b=100$, and $a=\sqrt{15}/4$. Start with the dimensionless graph
\[
 s(v)=\tau(v+1/4)(v+3/4),\quad \tau=2/\sqrt{15},\quad
 h=v+1/4,\qquad P(v)=\frac{1-v^2-a^2}{2a}.
\]
The sign $v<0$ describes $f$ and $v>0$ describes $g$. At $h=0$ the two functions $s,P$ agree through first order. For any fixed integer $D\ge3$ use
\[
 C(v)=s(v)+(P(v)-s(v))
   \frac{[1-(-2h)^{2D}]^2}{1+K h^{2D}},\qquad
 x_0=b\{ C(v)+\alpha h^{2D}(v+3/4)^2\,\omega_z\}.                \tag{C3}
\]
First increase $K$, then choose nonzero $\alpha$ small. The change of $s$ in $C^1$ tends to zero. Near $h=0$ this follows from $P-s=O(h^2)$ and $|h|\cdot |(1+Kh^{2D})^{-1}{}'|\le 2D$, separating $|h|<\epsilon$ from its complement. The two roots and slopes on $v<0$ are unchanged, and the roots are simple. The jets at $-1/4$ agree with $P$ through order $2D-1$ even after the angular change. The upper rim in $x=0$ thus has $f_r=1$.

On the exact parabolic collar $x=(r^2-a^2 b^2)/(2ab)$ put $t=|X|+x,\ s_*=|X|-x$, $\theta=\arg(z+iy)$. The walls are $s_*=ab$ and $t=ab$, exchanged by $M$. Direct differentiation gives
\[
 \Delta=\frac4{t+s_*}[\partial_t(t\partial_t)+\partial_{s_*}(s_*\partial_{s_*})]
                      +(t s_*)^{-1}\partial_\theta^2.
\]
For each $m\ge0$ use the analytic solution $F_m$ near $ab$ of
\[
 (tF_m')'+(t/4-m^2/(4t))F_m=0,\qquad F_m(ab)=0,\quad F_m'(ab)=1.
\]
Then $F_m(t)F_m(s_*)\cos m\theta$ is an even local Helmholtz solution, $J$-even too, zero on both sheets. In particular $m=0,1$ supply two independent real leading functions. The parabolic collar itself has an unwanted rotation. Only its jets have been used in (C3). These products certify compatibility to the retained orders, not the actual global pressure there.

For small $C^1$ changes here and in §3 the sphere is still smoothly embedded, by a tubular diffeomorphism, preserving connected material and own exterior. The $x$ coordinate on the two fibers retains $g>0$, $f+g>0$, $f<g$ for $r<b$. Indeed $g-f=2\tau b|v|$ initially, so a uniform derivative bound across the fold and compactness elsewhere suffice. The signs of $f$ persist on all three bands because both simple zeros and their derivatives are preserved. The projection fold $r=b$ is regular as a wall since $\partial_v x$ at zero is positive. Each fiber through $r<r_i=b\sqrt7/4$ has the hidden interval $(-f,f)$, the middle annulus has overlapping material, and for $r_o=ba<r<b$ the central gap communicates through the outer circle of projection $r=b$ to infinity. The wings beyond $\pm g$ are also outside. Thus the hidden and visible components and the chamber interfaces are exactly the ones in HM. For example $|I|=7\pi b^2/16$, $|H|=2\int_{r<r_i} f\,du$, $|A\triangle B|=2\int_{r<b}(g-|f|)\,du$, the last two bounded below by fixed positive multiples of $b^3$ using compact subbands. These properties do not invoke any spectral gap, at the rim or away from it.

The fold will stay unchanged by §3. The surface normal there is radial in the projection plane. Tangency of $l+\Omega\times X$ to the whole surface implies
\[
 l_y\omega_y+l_z\omega_z+x(\Omega_z\omega_y-\Omega_y\omega_z)=0
\]
there. The fold $x$ is a constant plus a nonzero multiple of $\omega_z$. Comparing Fourier components of order two gives $\Omega_y=\Omega_z=0$ and then $l_y=l_z=0$. Elsewhere on the graph $l_x$ would equal a signed multiple of $\Omega_x\partial_\theta x$, hence $l_x=0$ by averaging, and $\Omega_x=0$ by the nonconstant fold limit. Global analyticity propagates tangency on any open patch. This proves the claimed stronger absence of rotational subpatches.

## 3. Choosing a direction by the actual pressure, then choosing the tail

First solve the actual Dirichlet exterior problem of (C3) for the single plane. All uses of the pressure here are exact consequences of this solution. On any nonempty open patch its normal derivative $q_0$ cannot be restricted to a fixed real line in $\mathbb C$. Otherwise a real projection of the total would have zero Cauchy data there, and would vanish throughout its own exterior by continuation, impossible at infinity. Thus somewhere on $1/5<v<3/10$, $\omega_y\ne0$, both $q_0$ and the differential of its phase are nonzero. Here and below pressure is composed with $X$.

Choose a unit axis $a_*$ in the $(x,z)$ plane sufficiently close to $e=e_x$ on the **parameter** sphere. Use $t=a_*\cdot\omega$ and angular coordinate $\phi$ with
\[
 \sqrt{1-t^2}\,e^{i\phi}=\omega\cdot m_*+i\omega_y
\]
for a unit $m_*$ perpendicular to $a_*$ in that plane. The open band $1/8<t<3/8$ stays in $0<v<1/2$, an entire exposed set a positive distance from the rim and the fold. Its mirror lies a positive distance inside $G_A$. At the chosen point arrange
\[
 \Im(\bar q_0\langle\nabla\phi,\nabla q_0\rangle_{g_0})\ne0,       \tag{C4}
\]
where $g_0$ is the induced metric. This is possible since $d\phi$ is proportional to $(a_*\times\omega)\cdot d\omega$, and these covectors span the cotangent plane when $\omega_y\ne0$. Use a closed subband strictly inside the displayed band with that point in its interior. Preserve (C4) at the selected point by smallness of the new geometry in $C^8$ and continuity of the actual pressure. No genericity of incident waves has been used. The fold and the rim are protected by
\[
                 A_*(\omega)=v^2(v+1/4)^{2D}(v+3/4)^2.
\]
For even integer $N$ set
\[
 P_N(t)=(1-t^2)^{N/2}\sum_{l=0}^N\frac{(N/2)_l}{l!}t^{2l},
 \qquad H_N=P_N(t)\cos(N\phi),\qquad
 X=X_0+e\,b A_*\sum_{j\ge1}\epsilon_j H_{N_j},\quad
 \epsilon_j=e^{-\delta_j N_j}.                                   \tag{C5}
\]
The symbol $(a)_l$ is the rising factorial. On $|t|\le1$, $0\le P_N\le1$ by the binomial series. On $|t|\le1/2$ the difference $1-P_N$ and each fixed finite number of its derivatives are exponentially small. Indeed the positive tail weighted by $(1/2)^l$ sums to at most $2^{N/2}$ before multiplication by $(1-t^2)^{N/2}$, and the remaining factor $(2t^2)^l$ decays at least like $2^{-l}$. Derivatives cost fixed powers of $N,l$ and a fixed shift of the powers of $t$. The real and imaginary versions of $P_N(t)e^{iN\phi}$ are restrictions of polynomials of degree at most $3N$, bounded by one on the unit sphere. Their $C^m$ norms are $O_m(N^{2m})$. To see this, express each rotation derivative through the trigonometric polynomial on any rotation orbit, bound its Fourier coefficients by its supremum, iterate the $O(N^2)$ derivative bound and use local spanning rotations. In local analytic coordinates formed by two fixed rotations of a base point the holomorphic growth is at most $(6N+1)^2e^{3N(|\Im\zeta_1|+|\Im\zeta_2|)}$. Consequently (C5) is real analytic for $\inf\delta_j>0$ and remains $J$ invariant. For $N_0$ large it is arbitrarily close to (C3) in every fixed finite set of smooth norms.

Write $X_{<j}$ for the preceding terms, $Y=MX$, $Y_{<j}=MX_{<j}$. On the band,
\[
    Y=Y_{<j}+\epsilon_j L\cos(N_j\phi)+O(e^{-\sigma_j N_j}),
             \qquad L=b A_*Me.                                    \tag{C6}
\]
The same error holds in each fixed finite smooth order by taking $\delta$ small. Indeed $\sigma_j<2\delta_j$, the profile error has a fixed exponential gain, and the later $C^m$ tail is $O_m(\epsilon_j^3)$ for all large $j$. Also $(\sigma_j-\delta_j)N_j=\delta N_0 3^j/2$. The preceding graph extends to $|\Im\phi|\le\sigma_j$, uniformly close to the corresponding real graph in $C^8$ by choosing $\delta$ small and then $N_0$ large. In this estimate $\phi$ is translated by an imaginary constant using the global rotation about $a_*$ on the parameter sphere. A preceding term of index $i<j$ has $C^8$ bound $C N_i^{16}\exp[-(\delta_i-\sigma_{i+1})N_i]$, because its pure angular factors are multiplied by $e^{\pm N_i\Im\phi}$. Their sum is arbitrarily small. The baseline has a fixed complex neighborhood by compactness.

## 4. An explicit family of reverse tests

Only the following local interface facts are needed. Let $Z$ in $E$ vanish on $\Sigma$, with $\beta=\partial_n Z$ there, and be the actual filled-body solution. Let $w_-$ depend boundedly on $a\in L^2(I)$ in $H^1(Q_-)$, vanish on $\Sigma$, and have the same-direction trace $Ta=\partial_n w_-$, $n$ pointing from $Q_-$ into $E$. These are the true impedance solutions from (3). For completeness their weak form is the gradient form minus the volume pairing minus $i$ times the aperture pairing, on the subspace of $H^1$ with zero trace off $I$. Relative to the shifted positive gradient form the perturbations are compact by volume and trace compactness. A homogeneous solution has zero trace on $I$ by the imaginary part, hence zero normal trace there too. Cauchy uniqueness and connectedness give zero. This proves the needed boundedness by Fredholm theory, with no constraint on the Dirichlet spectrum. The Helmholtz equation gives the normal trace bound by Green's formula. On a compact band of the smooth wall both pressures are smooth and $\beta$ is not identically zero on any open piece, by the Cauchy and plane argument.

Work near $Y$ on the chosen closed band with a slightly larger open band around it. Choose a smooth real cut-off $\lambda$ on $\Sigma$ supported in this larger band and one near the closed band. For $r_*=\beta-Ta$ define the actual piecewise field $U$ equal to $Z$ on the exterior side, $w_-$ on the chamber side, and put
\[
 S r_*(X)=\int_\Sigma \frac{e^{i|X-Y'|}}{4\pi |X-Y'|}
                              \lambda(Y')r_*(Y')\,dS_{Y'},\qquad
 W=U+S r_*.
\]
Use duality for a weak density. The two Dirichlet traces agree. The distribution $(\Delta+1)U$ has density $\partial_n Z-\partial_n w_-=r_*$ at this wall. The added outgoing layer has the negative source. Hence $W$ is homogeneous on a **fixed open neighborhood** of the closed band and its local $H^1$ norm is $\le C(1+\|a\|)$. The local layer mapping $H^{-1/2}\to H^1$ follows, for example, by solving with the compact $H^{-1}$ source on a ball using the exact exterior DtN and the surface trace inequality. Uniqueness of the outgoing solution identifies this with the displayed fundamental-solution formula. No wall of either physical problem has been replaced by a physical layer.

In the following formulas $S_0 r$ is the trace of $S r$ pulled to $(t,\phi)$ by $Y$, and $S_L r$ the exterior trace of $L\cdot\nabla S r$ there, **including** its jump term. They are bounded respectively in local $H^{1/2}$ and $H^{-1/2}$. For the directional trace combine the weak outward derivative on a local half-neighborhood with tangential derivatives of the trace. On the band we have
\[
 W(Y)=S_0r_*,\qquad L\cdot\nabla W(Y)=(L\cdot n)\beta(Y)+S_Lr_*.
\]
The factor $L\cdot n$ is nonzero there by graph transversality and the choice of band. Choose a smooth test $\mu(t,\phi)$ compactly supported in its interior in $t$ and a trigonometric polynomial in $\phi$, so that
\[
                   \int\mu (L\cdot n)\beta(Y)\,dt\,d\phi\ne0.     \tag{C7}
\]
Existence follows by density. Equivalently run all tests from a fixed countable dense list and use the first with nonzero pairing. The same test is retained for every $j$. Define the linear test functional, with $c_j=\cos N_j\phi$, by
\[
 \langle r,\psi_j\rangle=
        \int\mu c_j S_0 r\,dt\,d\phi
       -\epsilon_j\int\mu c_j^2 S_L r\,dt\,d\phi .                \tag{C8}
\]
This defines the tests on the original $\Sigma$ by the indicated pullbacks, including surface densities in the layer. In sesquilinear convention conjugate the representing test in the integral pairing. By the trace bounds their norms are at most $C(N_j^{-1/2}+\epsilon_j N_j^{1/2})$ by the Fourier shifts of $\mu$. They are supported in $\operatorname{supp}\lambda$. They do not depend on the input or on its budget.

On this fixed fluid neighborhood, $W$ has a holomorphic extension a positive complex distance about the compact band, with sup norm at most $C(1+\|a\|)$. For instance take Green's formula on balls compactly inside that neighborhood. The boundary values and derivatives on these spheres are controlled by interior estimates, and the kernels on a fixed smaller ball extend holomorphically using the square root branch positive on real pairs. Use a finite cover and take $\delta$ smaller than needed for the strip of $Y_{<j}$ in §3 to stay in this neighborhood. The clearance can be chosen initially for (C3), then reduced by a fixed factor for (C5). Thus the periodic composite $W(Y_{<j})$ on the band extends to the entire indicated strip, with the same bound. Taylor expansion about $Y$ using (C6) gives
\[
 W(Y)-\epsilon_j c_j L\cdot\nabla W(Y)
            =W(Y_{<j})+O(e^{-\sigma_j N_j})(1+\|a\|).
\]
Integrate against $\mu c_j$. The first term on the right gives $O(e^{-\sigma_j N_j})(1+\|a\|)$ by shifting the two Fourier contours, with the fixed frequencies of $\mu$ absorbed in the constant. Hence
\[
 \langle\beta-Ta,\psi_j\rangle
  =\epsilon_j\int \mu c_j^2 (L\cdot n)\beta(Y)
                    +O(e^{-\sigma_j N_j})(1+\|a\|).               \tag{C9}
\]
Put $a=0$ to obtain the first estimate of (C1) from (C7), and subtract the identity at $a=0$ from that at any unit input for the adjoint estimate. This computation uses the complete pressure even at resonance. There are no omitted angular orders. Since $(\sigma_j-\delta_j)N_j$ grows as $3^j$, choose the least sufficiently large $j$ for which it exceeds $\log(C'(2+M_0))$ with $C'$ large. Then $N_j\le C[\log(2+M_0)]^{\log 6/\log 3}$, and (C1) gives (C2). The use of the *entire* weak target is legitimate because (C8) acts continuously on that target.

For a changed geometry elsewhere one needs enough clearance on the opposite band for this strip argument. In particular arbitrary hidden-wall changes preserving the bands, $Q_-$ and $E$ preserve the estimate. For general completions with a smaller clearance not fixed in advance, require that the strip of $Y_{<j}$ stay in the stated analytic neighborhoods, or use the vanishing-strip version in §7. The latter condition cannot simply be dropped in the globally analytic version.

## 5. Actual pressure holomorphy for the previous angular profiles

For each preceding graph let $q_{<j}$ be the true pressure pulled to the parameter sphere. It has a holomorphic extension in the angle to $|\Im\phi|\le\sigma_j$ with uniform bound. This needs proof, since the walls are also changing.

Let $R_\zeta$ be rotation by $\zeta$ on the sphere of parameters about $a_*$. Near any real $\zeta=t_0$, the change from $X_{<j}(R_{t_0}\omega)$ to $X_{<j}(R_\zeta\omega)$ is a holomorphic small change in $C^8$, by the last bounds of §3, for $|\Re\zeta-t_0|$ and $\delta$ small. In fixed real tubular coordinates of the preceding wall extend the displacement linearly by a fixed normal cut-off, zero near an enclosing sphere. Uniform collars exist by convergence to a smooth embedding. For real $\zeta$ this ambient map is a diffeomorphism and moves the wall onto itself, just reparametrizing its boundary. Pull the actual outgoing problem back by this map with the same fixed inhomogeneous outer DtN condition. In the weak form the coefficients are the determinant and inverse differentials, using transpose and no complex conjugation on the parameters. They admit the same formulas for complex $\zeta$ and are holomorphic. In a uniform small neighborhood the weak inverse exists by the Neumann series, since the real truncated problems have bounded inverses uniformly for the convergent geometries. The physical incident wave stays fixed and so does the outer source.

Local Dirichlet estimates up to $H^4$ in a smaller collar are uniform there, by the small $C^8$ perturbation of the real equations, or absorption in the real local estimates on nested collars. To spell out the absorption, apply the real estimate to a compactly supported collar cut-off times the solution, moving the coefficient difference times the top derivatives to the right. Their coefficient is arbitrarily small. The terms from the cut-off involve one fewer derivative, controlled inductively on a larger collar, starting at $H^1$. These estimates hold first for weak solutions by the usual tangential difference-quotient argument and recovery of normal derivatives from the elliptic equation. Equivalently solve the close-coefficient Dirichlet equation with a positive shift on a fixed smooth bounded annulus containing the cut-off, with zero data on both boundaries. The shifted real inverse maps $H^{m-2}$ to $H^m\cap H^1_0$ for $2\le m\le 4$, and the small difference is absorbed on these spaces. Uniqueness of the shifted weak problem identifies the cut-off solution. The pressure is obtained by trace, inverse differential and the unit normal from the pulled back chart, using the holomorphic square root of the nondegenerate metric determinant. It is holomorphic with uniform $C^0$ bound. Indeed the shifted inverses and the cut-off right sides are holomorphic by the same induction. On real parameters this value is exactly the pressure at $X_{<j}(R_\zeta\omega)$ by physical uniqueness. The local extensions agree on overlaps. This proves the strip assertion without continuation into the material. The conjugated pressure extends by conjugating at the reflected parameter.

This argument does not say that a true pressure on a general smooth wall is analytic in arbitrary coordinates. It uses the explicit global angular continuation bounds of §3 and the smallness of the preceding profiles in the whole complex strip.

## 6. The real whole-wall cancellation fails on this analytic body

Assume that with a real velocity on the whole wall, $W=U_A+V_h$ solves the one-step projected cancellation. By the visible-plane argument of [mirror-sparse.md](mirror-sparse.md), $W$ is even on $E$, so on the band
\[
             \Im(\bar q W(Y))=0.                                  \tag{C10}
\]
The reflected points $Y$ are in a fixed interior set of $G_A$, and $W(Y_{<j})$ has a uniform strip bound with constant allowed to depend on the velocity, by the ball argument of §4.

Use $\mu(t,\phi)$ as in §4 but now allow **all** real smooth tests of this form. By §5 the old terms $\Im(\bar q_{<j} W(Y_{<j}))$ integrated against $\mu\sin(N_j\phi)$ are $O(e^{-\sigma_j N_j})=o(\epsilon_j)$. The first order pressure expansion is (B3)–(B4) with graph speed $b A_*\cos(N_j\phi)$ in direction $e$. Write
\[
       Q=b A_*(e\cdot\nu)q,\qquad D_\phi=\nabla\phi\cdot\nabla/|\nabla\phi|
\]
on the true band and use the preceding approximants in the expansion. The angular variable here is a coordinate on the parameterized graph with its induced metric. The order-$N_j$ pressure term is in phase, the order-one sine coefficient tends to $D_\phi Q+C_1 Q$ with $C_1$ real. The first order change of $W(Y)$ as a composition is in phase. Its field $W$ is the fixed alleged correction at the **final** geometry, with no unknown derivative in the expansion.

Here are the cutoff and tail details for (B4) on the sphere. Near the test band cut off in $t$ alone, identically one on a larger band and zero outside $|t|<1/2$. Here one may replace $P_{N_j}$ by 1 at exponential accuracy in $C^8$. This gives (B4) by the local construction. The remaining part of the displacement affects the pressure only through a radiating solution with boundary data of the form $B(\omega)(1-\chi(t))P_N(t)\cos(N\phi)$ supported a fixed distance away. The smooth factors $B$ in parameter measure are uniformly bounded through every fixed smooth order. Pair its normal derivative against the central oscillatory test, including any smooth uniformly bounded amplitude, and use the outgoing bilinear Green identity to put the Dirichlet data on the distant side against the pressure for the central test. The identity follows on truncating at infinity since the two outgoing Wronskian terms cancel. On that distant patch the test solution has zero Dirichlet data. All its fixed local pressure derivatives are bounded by $C_m(1+N)$ by the $H^1$ estimate with the central data and the homogeneous local estimates. Integrate by parts four times in the angular variable of the distant patch. The rotation vector field is smooth globally, $|P_N|\le1$ and it is invariant under this rotation. Thus the result is $O(N^{-4}(1+N))=o(1)$ even near the poles. The smooth real factors occurring at the central test here have uniformly bounded derivatives by the fixed-order estimates for the preceding geometries. Quadratic and mixed errors divided by $\epsilon_j$ tend to zero by the $C^8$ estimate of (B3), the polynomial derivative bounds for $H_{N_j}$, and the exponential tail estimates in §3.

Divide the sine-tested (C10) by $\epsilon_j$. The $O(N_j)$ cosine term integrates to zero in the limit by two integrations by parts. The sine-square average gives
\[
             \Im\big(\overline{D_\phi Q+C_1Q}\,W(Y)\big)=0
\]
throughout the band by density. On an open patch where (C4) persists, (C10) gives $W(Y)=\alpha q$ with $\alpha$ real. The new identity forces $\alpha=0$. The composition $W(Y)$ is real analytic on the whole connected band and therefore zero throughout it. Now integrate this complex zero against $\mu\cos(N_j\phi)$, use (C6) and the strip bound for $W(Y_{<j})$, and divide by $\epsilon_j$. This gives $L\cdot\nabla W(Y)=0$ on the same band. Transversality makes these zero Cauchy data. They contradict the actual incident plane on $G_A$ by continuation and radiation. This proves the second claim. In particular even controls on an entire pair of neighboring rays near the rim do not suffice. The missing row comes from the opposite regular face and the phase of the true pressure multiplier.

## 7. Smooth versions and the power budget

For (C1) alone one can restrict the construction to any one full regular exposed latitude band with a smooth parametrization analytic in the angle, giving a positive fixed initial angular strip for the unperturbed parametrization. Add $e\,b\epsilon_j A_*\cos(N_j\phi)$ there with a smooth latitude cut-off equal to one on the test band. Take integers $D_*>1$, $R_*\ge4$,
\[
 N_j=N_0(D_*R_*)^j,\qquad \delta_j=\delta D_*^{-j},\quad
 \sigma_j=\delta_j(1+\vartheta),\quad
 0<\vartheta<D_*-1.
\]
Set $E_j=\delta_j N_j=\delta N_0 R_*^j$ and choose a fixed integer $m_0>\vartheta$. Include the latitude cut-off in $L$, positive on the test band. The preceding complex strip estimate holds since $\delta_i-\sigma_{i+1}=\delta_i[1-(1+\vartheta)/D_*]>0$. To avoid discarding known higher-frequency displacements write
\[
    \Delta_j(\phi)=\sum_{i\ge j}\epsilon_i \cos(N_i\phi),\qquad
                  Y=Y_{<j}+L\Delta_j.
\]
Use the functional
\[
 \langle r,\psi_j\rangle
   =\sum_{m=0}^{m_0}\frac{1}{m!}
       \int\mu c_j(-\Delta_j)^m S_{[L]^m}r,\qquad
 S_{[L]^m}r=(\nabla^m S r)_{\rm ext}(Y)[L,\ldots,L].            \tag{C11}
\]
The vector $L$ is held fixed when taking each derivative at the point. The zeroth term is $S_0$. For smooth densities these are ordinary exterior traces. The maps extend to $\mathcal Y$ into local $H^{1/2-m}$. Indeed start with the trace and weak normal derivative and recover each higher normal derivative from the smooth-coordinate Helmholtz equation using tangential derivatives of order at most two and lower normal derivatives. Differentiation of the coefficients contributes only lower orders. Multiplication by the fixed smooth local factors is bounded. Smooth densities approximate after localization. This justifies each trace even when the separate terms are weak distributions.  For every fixed smooth order $l$, $\|\Delta_j\|_{C^l}\le C_l\epsilon_j N_j^l$ for all large $j$, since $E_{j+1}=R_*E_j$ with $R_*>1$ fixed. Consequently the $m\ge1$ dual costs remain $O(\epsilon_j^m N_j^m)$ even using the integer test norm $H^m$, sufficient for the desired $O(N_j^{-1/2})$ sum. Taylor expand the analytic $W$ about $Y$ to evaluate $W(Y_{<j})$. Integrate against $\mu c_j$ as before. The first-order data term differs from $\epsilon_j\int\mu c_j^2(L\cdot n)\beta$ by $o(\epsilon_j)$ independently of $a$. Each higher data term uses the same test against $(\nabla^m Z)_{\rm ext}(Y)[L,\ldots,L]$. It is $O(\epsilon_j^m)$ on this smooth compact Dirichlet patch and cancels in the subtraction. The analytic Taylor remainder is $O(\epsilon_j^{m_0+1})(1+\|a\|)$. Thus **only** $0<\vartheta<D_*-1$ is needed. Choose for instance $R_*=6$, $\vartheta>6/p$, and integer $D_*>1+\vartheta$. Then (C1) gives the stated power bound. These are actual convergent tests exploiting the full known geometry, not a finite-derivative extrapolation of the next tail. The strip width tends to zero, so every fixed permissible local clearance suffices eventually.
For clarity about this exponent, take the least sufficiently large $j$ with $\vartheta E_j\ge\log(C'(2+M_0))$. For large $M_0$ this gives $E_j\le(R_*/\vartheta)\log(C'(2+M_0))$. The budget lower bound obtained from (C1) is at least $c e^{-E_j}$. This proves the power claim after adjusting the constant on bounded budgets.

## 8. A smooth body retaining every parabolic jet and both obstructions

Here are details for using §7 on a smooth but globally nonanalytic geometry without introducing a rotational subpatch. With $h=v+1/4$ set
\[
 \rho_\epsilon(h)=\exp(-\epsilon^2/h^2),\quad \rho_\epsilon(0)=0,
 \quad
 B_\epsilon(h)=\big[1-\rho_\epsilon(h)/\rho_\epsilon(-1/2)\big]^2.
\]
Replace $C(v)$ in (C3) by $s(v)+(P(v)-s(v))B_\epsilon(h)$, and the anisotropic coefficient $\alpha h^{2D}$ by $\alpha\rho_\epsilon(h)$. The radial change tends to zero in $C^1$ as $\epsilon\downarrow0$ since $P-s=O(h^2)$ near zero, $B_\epsilon$ and $hB_\epsilon'$ are uniformly bounded, and $B_\epsilon$ tends to zero in $C^1$ off any fixed neighborhood of zero. Choose $\epsilon$ small and then $\alpha\ne0$ small. Both inner-circle value and slope are preserved. The subtracted part of the parabolic collar is flat at $h=0$. There is no open axisymmetric patch. On either connected analytic part separated by that circle, tangency of a rigid motion would propagate to that whole part. By its jets at the seam it would be tangent to an open piece of the exact parabolic graph. For this graph, equating
\[
  l_x+\Omega_y z-\Omega_z y=
  [y(l_y+\Omega_z x-\Omega_x z)+z(l_z+\Omega_x y-\Omega_y x)]/(ab)
\]
and inserting $x=(r^2-a^2b^2)/(2ab)$ gives $\Omega_y=\Omega_z=0$ by cubic terms and $l=0$ by the remaining terms. The nonconstant angular coefficient away from the seam precludes $\Omega_x\ne0$ on either part.

To implement the phase selection (C4) use a change of sphere parameters. On the central band it is a small fixed rotation in the $(x,z)$ plane and it is the identity outside a slightly wider band in $0<v<1/2$. Choose the angle as a smooth cut-off in $v$ times a small constant. This gives a diffeomorphism for small constants and commutes with $J$. Use the old latitude and angle of the parameter sphere **before** applying this diffeomorphism. On the central band the resulting metric and phase selection are exactly those of the tilted coordinates in §3. Globally the resulting parametrization is still analytic under angular shifts with a uniform strip in every fixed low smooth order. Indeed on the transition the original analytic parametrization is evaluated only on compact sets away from the seam, and the cut-off does not depend on angle. Elsewhere it is either unchanged or a fixed rotation on the same regular side.

Inside the central band add
\[
                b e\,\chi(t)\sum_{j\ge1}\epsilon_j\cos(N_j\phi)
\]
with the parameters of §7. Take $\chi$ positive and real analytic in the interior of its supporting closed subinterval, flat at both endpoints, zero outside. Place the chosen point and a closed test subband in that interior. Use $L=bMe\chi$ there. This preserves the fold, both circles, their jets and all margins for $N_0$ large. A rigid motion tangent on any open subpatch inside this support gives, for each angle in a smaller interval, a real analytic tangency identity in $t$ extending throughout the interior. At its endpoint all jets of the change vanish, so the unperturbed analytic body would have all jets of tangency zero there on an arc. This contradicts the preceding paragraph. There are no rotational subpatches in the resulting body.

The proof of §5 works unchanged with these global angular shifts, since the preceding sums have uniform $C^8$ strip bounds. In §6 the cut-off is already on the chart. No polar tail edit is needed. The sine test again forces $W(Y)$ to vanish on a nonempty open subpatch. Here the last real analyticity argument on the entire band must be replaced. The function $S(\phi)=\sum_j\epsilon_j\cos(N_j\phi)$ cannot be real analytic on any interval. At every angle $2\pi l/N_k$ all subsequent cosines equal one. In derivative order $m$ even and tending to $E_j$ within two, the terms $i\ge k$ have the same sign and give magnitude at least $e^{-E_j}N_j^m$. The finitely many earlier derivatives cost at most $C N_k^m$. For every fixed $R>0$ the lower bound dominates $m! R^{-m}$ by an unbounded factor since $N_j/E_j\to\infty$. Such angles are dense. Thus on no open subpatch is the physical $x$ graph analytic, because the projection coordinates and the old $x$ graph are analytic there and the coefficient of $S$ is nonzero. If $W$ were nonzero as a solution, its transverse derivative would be nonzero somewhere on the zero subpatch by Cauchy uniqueness. A real projection and the analytic implicit function theorem would then give an analytic graph there, a contradiction. Thus the real affine obstruction and the quantitative range obstruction both apply on this one smooth body with compatible jets to all orders.

The choice of all jets removes a formal finite-order objection. It neither gives convergent regular fields across that seam nor verifies a rim pressure zero in the actual scattering problem. The all-tail objections above use a separated regular face, without interpolating a resonant chamber or assuming shared fields in the hidden component.

