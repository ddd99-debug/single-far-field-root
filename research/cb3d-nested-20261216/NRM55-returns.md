# NRM55-5. A full alternative between shell winding and a forced physical exterior return band

Assume an actual nested match. Write $z=d\cdot X$, $H=U-p$, $h=|H|$, $s=\bar p H=w-1$, $j=\Im(\bar H\nabla H)$, and
\[
 a_*=\min_{\partial A} z,\qquad b_*=\min_{\partial B} z,\qquad
 a_*>b_*,\qquad P=\Im F(d)>0 .
\]
Use the true three-dimensional flux including the $2\pi$ factor. Each wall has $H=-p$, so the residual stays nonzero on a full collar of both walls.

Here is a necessary alternative for **every** such match, with no a priori phase assumption. The first case is separated first. In its absence one of the other two must hold.

1. Some closed curve in the open shell avoiding $H=0$ has nonzero winding of $s$ about 0.
2. Every such winding is zero. There is then an integer $n$ of relative phase between the two complete walls, defined below, and
   \[
             2\pi n>k(a_*-b_*),\qquad
             k^2\int_\Omega |U|^2\,d^3X>2\pi n\,P.                  \tag{1}
   \]
3. Every such winding is zero and $2\pi n\le k(a_*-b_*)$. At **every** lowest point of $B$ one has $j\cdot\nu_B<0$. There exists $\delta>0$ such that arbitrarily close to the lowest set of $B$ there are open intervals of genuine regular meridian current lines of positive flux which reach $B$ from its own exterior, having departed $B$ at points higher by at least $\delta$. Along every such return, closing by a wall path, the phase winding of $H$ is an integer $\ell$ with
   \[
               2\pi\ell>k(z_{\rm departure}-z_{\rm arrival})
                             \ge k\delta>0 .                         \tag{2}
   \]
   In particular each such simple meridian loop closed by an appropriate wall arc encloses a true exterior residual zero. All those zeros are in a bounded region by NRM55-1. An isolated vortex without a returning band at this location is not sufficient.

In both cases 1 and 2, every direction of $s$ is attained in the open shell with modulus bounded below by a fixed positive number independent of direction. Thus if the shell misses even one nonzero phase ray of $s$, the physical exterior returns of case 3 are necessary. In particular the following entire class of matches is excluded: the shell misses a ray, and the outer exterior admits no such positive-winding return band approaching the lowest wall set. The absence of an exterior phase vortex, or failure of $j\cdot\nu_B<0$ at even one lowest point, suffices for this latter obstruction. The result treats both topologies of the original question. It does not assert that no exterior vortex can occur; the true single-body examples NLE24-3 preclude such an inference.

## 1. Flux and lifts on the actual nonzero components

The real conserved current $j$ is smooth up to each true wall, with
\[
          j\cdot\nu_D=k(\nu_D)_z-\Im(\bar p q_D),\qquad
          \int_{\partial D} j\cdot\nu_D\,dS=P,\qquad D=A,B.
                                                                    \tag{3}
\]
The first equality follows by differentiating $H=U-p$ at the zero wall of $U$. The second follows from flux to the genuine outgoing end or from the forward formula, and nontransparency gives $P>0$.

In the nonzero part $\Omega^*=\Omega\cap\{h>0\}$ the two wall collars lie in the same connected component. Indeed each collar is connected by the complete connected wall property. In the component touching $B$, test $\operatorname{div}j=0$ by a cutoff $\chi(h/\epsilon)$ equal to 0 at $h\le\epsilon$ and 1 at $h\ge2\epsilon$, extending by zero in any other component. This is a smooth test across the omitted zeros because it vanishes on a neighborhood of them. Use a boundary integration by parts. Since $|j|\le h|\nabla H|$ and $|\nabla h|\le|\nabla H|$, the internal error is bounded by $C\int_{\epsilon<h<2\epsilon}|\nabla H|^2\,d^3X\to0$. Without the collar of $A$ the remaining net flux would be $P$, impossible. This proves the connectivity assertion without treating a zero set as a smooth separating surface.

In the absence of case 1, the criterion by integrals of $d\arg s$ on closed paths gives a smooth real lift $\psi$ of the phase of $s$ on each component. Put $\phi=\psi+kz$. Then $H=h e^{i\phi}$ and $\operatorname{div}(h^2\nabla\phi)=0$ there. The lift extends to each collar and
\[
             \psi|_{\partial D}=\pi+2\pi n_D
\]
for integers $n_D$ since each wall is connected. The integer $n=n_B-n_A$ is independent of the additive choice by the component statement.

We record explicitly the minimum principle in the presence of possible zeros. In any component whose true wall boundary has phase at least $T$, test the weighted equation with
\[
                  \chi(h/\epsilon)\min(M,(T-\phi)_+)
\]
for fixed $M>0$, extended by zero off that component. There is no boundary term on the true walls. The cutoff error is at most $CM\int_{\epsilon<h<2\epsilon}|\nabla H|^2\to0$. Thus
$\int_{\{T-M<\phi<T\}}h^2|\nabla\phi|^2=0$
in that component. There is no need to assume a bounded lift at its zero ends. Letting $M$ grow gives the lower bound, since a nonempty open phase sublevel with identically zero phase derivative would force $H$ to have constant phase on a ball. Real analytic continuation would give zero current throughout the connected $G_A$, contradicting (3). The bound is strict in the interior by the strong minimum principle on ordinary balls. The same argument with an arbitrary $T$ shows that no additional component with no true wall can carry a single-valued phase. This observation does not remove possible zeros or phase periods in case 1.

## 2. The phase increment and exact shell action

In the two liftable cases one has
\[
 D_\Omega(1)=k^2\int_\Omega |U|^2\,d^3X-
                     \int_\Omega|\nabla h|^2\,d^3X
             = 2\pi n P.                                            \tag{4}
\]
For the first equality, test the Dirichlet equation by $\bar U$ and use $\int_\Omega\Im(\bar U U_z)=0$ by integrating the conserved current of $U$ against $z$. This gives $\frac12\int|\nabla w|^2=k^2\int|U|^2$. For the second, off the zero set,
\[
       \tfrac12|\nabla w|^2-|\nabla h|^2
                      = j\cdot\nabla\psi-\tfrac14\Delta h^2 .
\]
The Laplacian integrates to zero. In fact the normal derivative of $h^2$ on a wall into its own exterior is $-2\Re(\bar p q_D)$, so the two integrals have the same value by equality of the complex forward coefficient. The integrand $j\cdot\nabla\psi$ is integrable by $|j||\nabla\psi|\le |\nabla H|^2+kh|\nabla H|$. Test its divergence identity with the lift truncated to $[-M,M]$ and the same cutoff as in §1. First let $\epsilon\downarrow0$, controlling the error by the preceding estimate with factor $M$. Then let $M\to\infty$ by dominated convergence. The only terms are the constant wall phase times the flux in (3), giving (4). The residual modulus is not constant on any open set by analytic continuation and decay. Thus the second inequality in (1) follows from (4). The same computation shows $|2\pi nP|<k^2\int|U|^2$; equality at the negative endpoint would require $|\nabla h|=|\nabla s|$ a.e., hence constant phase of $s$ on a ball. The demodulated equation would then give $\partial_z s=0$ there and everywhere in $G_A$, incompatible with a nontrivial decaying residual.

If $2\pi n>k(a_*-b_*)$, the lift along any path between the collars, joined to the true wall endpoints, passes through all intermediate phases between $\pi+2\pi n_A$ and $\pi+2\pi n_B$. A fixed such path is compact off $h=0$, so every direction except possibly the common endpoint direction is reached in the open shell with uniformly positive modulus. For the negative real direction of $s$ itself use NCM36-01: every sufficiently small real positive value $w<1$ is attained in the open shell, giving that direction with modulus at least $1/2$ by choosing $w$ small. Case 1 gives all directions directly on a fixed compact loop.

## 3. From a low phase minimum to genuine exterior returns

Suppose now $2\pi n\le k(a_*-b_*)$. The least wall value of the lifted $\phi$ is reached at all points of $B$ with $z=b_*$. The weighted minimum principle gives a strict interior bound there. The Hopf boundary lemma on the smooth collar where $h=1$ at the wall yields
\[
                       \partial_{\nu_B}\phi<0 .
\]
Here $\nu_B$ is precisely the outward normal of the shell on that part. This holds at axis points too by using the three-dimensional collar. Thus by compactness there exists $\delta>0$ such that $j\cdot\nu_B<0$ on every wall point with $z<b_*+2\delta$. This sign is with respect to the actual exterior current, since the matched $U$ is smooth across the wall of $B$. Open subarcs of positive radius with $z<b_*+\delta$ occur arbitrarily close to the lowest set, also if the minimum is a pole.

Use in the true exterior of $B$ the meridian stream function
\[
             dS=\rho(j_z\,d\rho-j_\rho\,dz).
\]
If $B$ meets the axis this is an ordinary real-valued primitive. If $B$ is toroidal take $S$ modulo $L=P/(2\pi)$, since integration around its generating loop gives period of magnitude $L$ by (3). These are the two elementary meridian topologies for a legal connected axial body with its full connected boundary. The axis values are constant on each free piece. Normalize using the lower free axis and the remote semicircles as in N176a. On large spheres, as a function of polar angle increasing from top to bottom,
\[
       \partial_\vartheta S=R^2\sin\vartheta\,\Im(\bar H\partial_R H)
                 =k\sin\vartheta |f(\cos\vartheta)|^2+O(1/R).
\]
The limiting change from top to bottom is $L$ and the limiting profile is strictly increasing except at finitely many critical angles. This follows from nontriviality and analyticity of the pure coefficient. There is convergence of both the values and their first derivatives along that semicircle, using the lower-axis normalization on a lift of it.

Take an ordinary arc in the indicated low patch of $B$. Its $S$ derivative has magnitude $\rho|j\cdot\nu_B|>0$, so it carries an open interval of labels. Remove the null sets of critical values of $S$ in the exterior and of its wall restriction by Sard on compact exhaustions, the axis values, and the critical values and endpoints of the limiting profile. For each remaining label, at a sufficiently large radius the large semicircle has at most one corresponding point, and any such crossing is an **exit** for the oriented current. This follows by the strict limiting derivative at the unique possible point and uniform separation elsewhere. For the circle-valued case use one period and exclude the endpoint label.

The ordinary level component through the chosen arrival point in the truncated meridian is a compact regular one-dimensional manifold with boundary, detached from the axis. Its other endpoint cannot be the distant circle: that would give two forward exits on one oriented interval. Hence the other endpoint is a wall departure, with $j\cdot\nu_B>0$, at height at least $b_*+2\delta$. The entire open trajectory is exterior to $B$ with no zero of $H$ or of the current. Transversality and compactness give a smooth family of such trajectories for nearby labels, possibly shrinking the arc. Its three-dimensional flux is $2\pi$ times the label length on a local lift, so is strictly positive. This proves actual return on a band, with no assumption about closed interior streamline components elsewhere.

Along each return the phase of $H$ increases strictly, since the oriented tangent is proportional to $j=h^2\nabla\phi$. Between its endpoints the increase is $k(z_{\rm arrival}-z_{\rm departure})+2\pi\ell$ for some integer $\ell$. This proves (2). Close the embedded meridian trajectory by a simple wall arc between those points. The phase on the wall is exactly $kz+\pi$ modulo $2\pi$, so the loop has nonzero winding. In the toroidal case either simple closing arc gives the same winding because the wall itself has zero phase period. Extend $H$ continuously by $-p$ on the closed material. This introduces no zeros. If no exterior zero occurred inside the loop, the nonvanishing extension to its Jordan region would contradict its nonzero boundary winding. This proves the final assertion of case 3.

The proof uses the exact incident plane at both walls and the outgoing end to determine the orientation and number of remote crossings. In a mixed experiment the limiting derivative of $S$ is instead $k\sin\vartheta(|a_+|^2-|a_-|^2)$; it need not give the single-exit conclusion. We do not infer that every mixed example necessarily fails this particular test, only that its key endpoint argument is not provided by the mixed hypotheses.