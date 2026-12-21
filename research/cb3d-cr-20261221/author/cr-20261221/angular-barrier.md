# The local price of a two-phase failure beyond all Taylor orders

## WC1. A barrier at an actual negative collar

Use the circular single-room reflection geometry of the question. Fix the entire envelope and its outgoing solution for the prescribed unit wave. Put $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Use transverse polar coordinates
$$
                  -u=r\cos\beta,\qquad a=r\sin\beta .
$$
Thus the negative arm of $A$ is tangent to $\beta=0$, the open interface $\Sigma$ to $\beta=\pi/2$, and the sector beyond that interface up to $\beta=3\pi/4$ belongs to the true exterior away from an arbitrarily small change of angles at the ends. Take a fixed small tube $V$ about the entire edge, with any smaller tube available for the argument.

Assume the actual physical $Z$ has homogeneous Helmholtz continuation in the real punctured collar
$$
       0<r<r_c,\qquad -\epsilon<\beta<3\pi/4+\epsilon
                                                                    \tag{WC.1}
$$
for all $\theta$, agreeing with the exterior field there on the open exterior. Write $Z^c$ for it. It can be complex and need have no bound here as $r\downarrow0$. Require the following genuine failure. For every sufficiently small $R$ there is a point $(r,\theta)$ with $|\log(r/R)|<1/2$ such that
$$
         \min_{|\beta|\le\epsilon/2}
                       |Z^c(r,\beta,\theta)|>0 .                  \tag{WC.2}
$$
We can always reduce $\epsilon$ when both requirements hold. Below we derive these conditions for a nonanalytic but all-orders compatible exterior using B, M, N, and for selected examples by a transform calculation.

Allow **any** completions with this same envelope and the circular one-room hypotheses, with a common signed collar in $V$ and a common $C^{1,1}$ bound on the signed graph $a=H(u,\theta)$ there. This includes a common tubular neighborhood on the fluid side with no other parts of the boundary. The fixed positive wall has $H(0)=H_u(0)=0$, as does the buried side. No uniformity of higher derivatives of the completions, spectral gaps, passage widths or the rest of the buried geometry is required. Take any of the following choices:
   
* $w=v_1+i v_2$, $e=\sqrt{\Phi}$ for the two Robin problems of the question, with common upper bound on $\|C\|$ and positive lower bound on the dissipative part.
* $w$ any complex Dirichlet mode of the room at one, including any linear combination, and $e=\|\partial_\nu w-q\|_{L^2(\Sigma)}$.
* $w=U_A|_Q$ and $e=\|U_A|_\Sigma\|_{L^2(\Sigma)}$ on the actual material.

**Theorem WC.** With $L=2+\|w\|_{L^2(V\cap Q)}$, for **every** $\gamma>0$ there is a constant $c_\gamma>0$ such that
$$
                         e\ \ge\ c_\gamma L^{-\gamma}.             \tag{WC.3}
$$
Consequently the required mass grows faster than every power of the reciprocal error, even inside any such fixed tube. No lower bound independent of the mass is claimed. The evidence is two-phase, without a claim for each single projection. The well-resolved fixed finite annulus used at one exponent can be extremely small. It is not changed as the error tends to zero.

## WC2. Repair and the actual observed region

We use $e\le1$. In a smaller tube there is a genuine solution $W$ in the fluid of $A$, with zero values on its physical wall, for which
$$
    \|W\|_{L^2}\le C L,\qquad
           \|W-Z\|_{L^2\ {\rm on\ the\ exterior\ portion}}\le C e .
                                                                    \tag{WC.4}
$$
The constants are uniform. We supply details so only the displayed wall assumptions are needed.

For the first two choices put $w$ and $Z$ on opposite sides of $\Sigma$. In the direction $\nu$ out of $Q$ the value and derivative jumps $j_0,j_1$, room minus exterior, have combined $L^2$ norm at most $C e$. For the Robin problem use the individual trace bounds from the imaginary part of the tested equations, then the derivative jump $-C(\gamma v_1+i\gamma v_2)$, with the operator applied on the **entire** face before restriction. For a mode this is the definition of $e$ with zero value jump. One can use a single small cap around the entire circle. Start in $(u,a-H(u,\theta))$ with the upper half of a small transverse disk times the circle, rounded at its two artificial corners retaining a smaller flat base and an inner half disk. Use the indicated graph chart to map it into the physical fluid. This gives smooth caps $P$ of uniform $C^{1,1}$ character. The first Dirichlet level exceeds two by taking the transverse diameter small, using the one-dimensional Poincaré inequality along vertical segments after zero extension. The cylindrical density is bounded above and below. The smaller common fluid-side tube lies in these caps up to the physical wall.

For $f\in L^2(P)$ let $(-\Delta-1)\psi=f$ with zero boundary values. Its $H^2$ norm is bounded by $C\|f\|_2$ uniformly: use the Dirichlet energy bound, flatten the boundary with the uniform charts, estimate first tangential difference quotients in energy by the Lipschitz coefficient bounds, and recover the second normal derivative by the equation. Thus the traces of $\psi,\nabla\psi$ on the cut have the required $L^2$ bounds, by extension in the fixed-size boundary charts and the trace estimate on the fixed smooth cut. Define an $L^2$ correction by bilinear transposition
$$
            \int_P D f
                  =\int_{\Sigma\cap P}(j_1\psi-j_0\partial_\nu\psi).
$$
Its norm is $O(e)$. Subtract it from the piecewise field. Testing with smooth functions of zero trace supported away from the artificial boundary gives the homogeneous equation in the cap with zero values on the physical patch by Green's formula. This testing is allowed by the weak mixed equations, extending tests by zero past the artificial boundary. For the term integrating onto the test, the value on the buried side is zero. There is no line distribution. For the boundary estimate, multiply the corrected field by a smooth cutoff supported off the artificial boundary. Its transposition equation has zero boundary and right side bounded in $H^{-1}$ by a constant times its original $L^2$ bound, by the commutator with the cutoff. The energy inverse gives this cut-off field by testing with the Dirichlet inverse of smooth data. Thus it is in $H^1$ with zero wall trace, and ordinary smaller-patch estimates give $H^2$ with the stated uniform geometry. We have (WC.4).

For the last choice use $W=U_A$ and the exterior Poisson bound on the fixed envelope with datum $U_A|_\Sigma$ extended by zero on $M\Sigma$. It is an energy trace because it is the trace of the actual field on the exterior side. The exterior difference is outgoing. The transposition proof in DP2, included with this argument, gives the bound on bounded sets, using only the fixed right-angle envelope for this application. Thus (WC.4) holds in this case too.

In (WC.1) on the fluid side of the individual wall set $D_0=W-Z^c$. It is homogeneous even across $\Sigma$. On every fixed closed radial annulus of the smaller tube, in the angular region needed below, its $L^2$ and smaller-patch $H^1$ bounds are $C_{\rm ann} L$ up to the buried wall by (WC.4) and the fixed continuation. In the angular band from $5\pi/8$ through $7\pi/10$ the bounds are $C_{\rm ann} e$ by interior estimates on the exterior. One takes the original radius small enough so the indicated closed band is strictly inside the exterior sector.

## WC3. A three-dimensional boundary estimate

The goal is to give the observed band bounded positive weight while giving the two artificial radial boundaries arbitrarily large **negative** weight. Work on
$$
       |\ell|<T+2,\quad \ell=\log(r/R),\qquad
                    \beta_0(r,\theta)<\beta<3\pi/4 ,
$$
where $\beta_0$ is the actual buried graph. Choose $T$ finite but as large as needed first, $R>0$ small afterwards, and keep the annulus fixed. The graph exists by the small first derivative and the implicit equation
$$
                r\sin\beta_0=H(-r\cos\beta_0,\theta).
$$
Uniformly, $|\beta_0|\le C r$. As a function constant in $\beta$, $\beta_0$ has Euclidean gradient $O(1)$ and Hessian $O(1/r)$. Indeed the first derivatives of $H$ in $(u,\theta)$ are $O(r)$ by the common bound and vanishing at zero. In the implicit equation the divisor is comparable with $r$, the two first derivatives of the root in $(r,\theta)$ are bounded, and its second derivatives are $O(1/r)$ by a further differentiation. The orthonormal meridian polar connection adds a term $O(1/r)$ and the azimuthal metric radius $\rho$ stays bounded below.

Take $\chi(\beta)=(e^{20\beta}-1)/20$, $P=\chi'(\beta)$. Choose $D>0$ arbitrary. Use a nonnegative smooth penalty $p(\ell)$ zero on $[-1,1]$, with $|p'|+|p''|\le1/100$, and
$$
                  p\ge D+H_0+2\quad (T\le|\ell|\le T+2),
$$
where $H_0$ exceeds the maximum of $\chi(\beta)-\chi(\beta_0)$ on the indicated angles for $|\beta_0|<1/100$. This is possible by increasing $T$, for example by smoothing a piecewise linear function. Put
$$
            f=\chi(\beta)-\chi(\beta_0(r,\theta))-p(\ell).
$$
We have $f\le0$ on the graph, where $\partial_n f<0$ for the outward normal of the region, since the gradient of the difference points inwards with size comparable to $P/r$ there and the penalty has derivative at most $1/(100r)$.

Here is a direct Carleman estimate, with ordinary Euclidean volume and derivatives:
$$
 \tau^3\int e^{2\tau f}|z|^2
       \le C_{\rm ann}\int e^{2\tau f}|(\Delta+1)z|^2
                        \quad(\tau\ge\tau_{\rm ann}).             \tag{WC.5}
$$
Use $H^2$ functions supported off the artificial boundaries and zero on the graph. Constants may depend on the fixed annulus but are uniform in the buried walls. To check the geometry, set $G=\nabla f$, $K=\nabla^2 f$ and $h=(20+6)P/r^2$. In the orthonormal meridian polar frame followed by the azimuthal vector, upon reducing the upper radius,
$$
 \left|\,rG/P-(0,1,0)\,\right|\le 1/20,\qquad
 \left\|\frac{r^2}{P}K-
 \begin{pmatrix}0&-1&0\\-1&20&0\\0&0&0\end{pmatrix}\right\|\le1/10 .
                                                                    \tag{WC.6}
$$
Indeed the meridian block for $\chi$ is exact. Its remaining entry comes from the cylindrical connection of size $O(P/r)$, and the graph term has the bounds above. The penalty contributes at most $1/100$ before division by $P$ to the scaled meridian block, with entries $p''-p'$ and $p'$, and a bounded multiple of $r/100$ to the remaining scaled entry. We have $P\ge e^{-1/5}$ for the small angle allowance. These inequalities imply, for a fixed $c>0$,
$$
 \begin{split}
  4K+2(h-\Delta f)\,\mathrm{Id}&\ \ge c P r^{-2}\,\mathrm{Id},\\
  4K(G,G)-2(h-\Delta f)|G|^2&\ \ge c P r^{-2}|G|^2.
 \end{split}                                                       \tag{WC.7}
$$
For example $(h-\Delta f)r^2/P$ lies between 5 and 7, the normalized Hessian is bounded below by $-2\,\mathrm{Id}$ and its quotient in the gradient direction exceeds 15.

Set $v=e^{\tau f}z$, $A=\Delta+\tau^2|G|^2$, $B=-2\tau G\cdot\nabla$. Integration by parts gives
$$
 \begin{split}
 2\Re(Av,Bv)={}&-2\tau\int_{\partial}\partial_n f\,|\partial_n v|^2\\
  &+\tau\int (4K-2\Delta f\,\mathrm{Id})(\nabla v,\nabla\bar v)\\
  &+\tau^3\int [4K(G,G)+2\Delta f |G|^2]|v|^2 .
 \end{split}
$$
The boundary term is nonnegative. Use
$\|Av\|^2\ge-2\tau\Re(Av,hv)-\tau^2\|hv\|^2$
and integrate the mixed term by parts too. This adds $2\tau h$ to the gradient coefficient and $-2\tau^3 h|G|^2$ to the mass coefficient inside the integrals, up to terms bounded by $C_{\rm ann}\tau\int|v||\nabla v|$ and the displayed square cost. Only $\nabla h$ is needed, with no third derivative of the graph. By (WC.7) and compact annular bounds, $\|(A+B)v\|^2$ controls $\tau\|\nabla v\|^2+\tau^3\|v\|^2$ for large $\tau$. The omitted part of the conjugated operator is multiplication by $1-\tau\Delta f$ and is absorbed by increasing this threshold. This proves (WC.5).

## WC4. Handling the actual nonzero boundary value

Choose a cutoff $\eta$ in $\ell,\beta$ equal to one for $|\ell|\le T,\ \beta\le 5\pi/8$, with derivatives supported in the two radial strips $T\le|\ell|\le T+1$ or the angular band $5\pi/8\le\beta\le7\pi/10$ on the region. Its support avoids the artificial boundaries. Use in (WC.5)
$$
         z=\eta\,[D_0+\zeta(\tau(\beta-\beta_0)) Z^c]
$$
with a smooth cutoff $\zeta$ equal to one at zero and zero above one. Indeed $D_0=-Z^c$ on the wall since $W$ has zero trace. The thin lift has derivatives through order two bounded by $C_{\rm ann}\tau^2$, support volume $O_{\rm ann}(1/\tau)$ and $e^{\tau f}\le C_{\rm ann}$ on that support. Its **squared** contribution on the right is at most $C_{\rm ann}\tau^3$. The commutator contributions involving $D_0$ use $f\le-D$ on the radial strips and $f\le H_0$ in the observed angular band. By (WC.4) and the estimates following it, this yields
$$
       \int e^{2\tau f}|\eta D_0|^2
          \le C_{\rm ann}
             \left[1+\tau^{-3}\left(e^{-2\tau D}L^2+
                                     e^{2\tau H_0}e^2\right)\right].
                                                                    \tag{WC.8}
$$
Here exponentials use Euler's number and the final $e^2$ denotes the squared data error. The lift on the left was removed by the triangle inequality. The use of a plateau in $\ell$ is important. On $|\ell|<1$ the weight on the entire actual wall is zero, and $f\ge c(\beta-\beta_0)$ up to the observed band.

If (WC.3) fails at a fixed $\gamma>0$, take $e L^\gamma\to0$, so $e\to0$. Choose $D$ with $D\gamma>2H_0$ and then the fixed annulus above with (WC.2). Use
$$
                \tau=\frac{\log(1/e)}{2H_0}.
$$
Zero errors can be replaced by arbitrarily small positive upper bounds with the same limit property. Since eventually $L\le e^{-1/\gamma}$ in terms of the error, the right side of (WC.8) stays bounded. Thus $W$ has a uniform $L^2$ bound on the fixed smaller annulus in the fluid, right up to the moving wall. On every part there with $\beta-\beta_0\ge d>0$ below the observed band, $D_0$ tends to zero in $L^2$ exponentially in $\tau$.

Fix the point $(r,\theta)$ of (WC.2) and take a converging subsequence of the actual wall angles there with limit $\beta_* \in[-\epsilon/2,\epsilon/2]$. At the point with angle $\beta_*+d$ for any small fixed $d>0$, the interior estimates give $D_0\to0$ pointwise by the preceding decay, using a smaller ball where the angular distance is at least $d/2$ for late members. The uniform $L^2$ bound and zero wall values of the homogeneous $W$ give a uniform $C^{0,1/4}$ bound up to the nearby physical walls by the local $H^2$ bound and Sobolev embedding on the uniform charts. In particular $|Z^c(r,\beta_*+d,\theta)|\le C_{\rm ann}d^{1/4}$ by passage to the limit. Sending $d$ down to zero contradicts (WC.2). This proves (WC.3).

The proof only needed the real continuation in (WC.1) and absence of a common zero on one angular segment in each of the prescribed radial ranges. Even the latter may be relaxed to a sequence of such radii tending to zero, since $R$ can be taken on that sequence after the choice of $T$. We have not assumed any smooth extension of the unknown physical fields through a moving physical wall.

