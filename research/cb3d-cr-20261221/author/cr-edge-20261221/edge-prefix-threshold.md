# A prefix of the actual HE readings that would pay for the full pressure

## HT1. A quantitative threshold

Use the circular right-angle physical room and the readings in (HE.1), with the common actual exterior on the tested member. Allow both walls to vary between experiments. In particular the pressure $P_E$ is always recomputed for the true unit plane and the current full exposed boundary. The two $P_Q$ components come from actual real Dirichlet modes on the entire current chamber at one. Their angular parity is even as in HE.

The following estimates are uniform under these local priors. Use physical units or the fixed scaling of F, with $b>0$ fixed.

* Both sides in the signed real graph chart have a fixed collar around the full circle and uniform real chart bounds as in FC3, including a uniform smooth bound through order eight. On that real collar the graphs extend to a fixed angular strip with bounded first derivatives and uniformly small change of the gradient matrices for small angular shifts. A uniform angular strip with bounded mixed derivatives through order two suffices. The angular condition concerns **real** arm parameters.
* There is a possibly shrinking radius $0<R\le R_0$ such that the signed graph is holomorphic in $|u|<R$ times a fixed angular strip, with $|H|\le C |u|^3$. Assume (E7) and the low-jet conventions of HE, in particular no exterior log through degree six. The two graded test parameters satisfy
$$
                         M R^2\le C_0,\qquad M\ge10,
                                                               \tag{HT.1}
$$
with $M$ even. A larger analytic disk can of course be restricted.
* On the positive face assume the common continuation bounds of FC3 and PD, with the cubic condition on a fixed tangent disk. We use only their consequence that the pressure difference on each meridian extends to a tangent disk with uniform polynomial growth after energy normalization. To propagate to the rest of the open face use uniform analytic charts and separation on compact subfaces, with a connected uniformly covered route as in FC4. We state separately what follows without this last propagation.

Write $L_*\ge1$ for one plus upper bounds on the energy norms of the fields in the physical collars and compact regions used for propagation. No higher derivatives of the modes are charged in $L_*$. Constants below are uniform for fixed margins in these assumptions. The angular and open-face priors apply in particular to the small chart families of HE with sufficiently strong exponential smallness of the coefficients, including the buried chart. For the latter, the cutoff polynomial times the finite Fourier sum in HS7 has fixed angular strip bounds after paying at most a fixed exponential in $M$.

**Theorem HT.** Take all the following actual tests through Fourier frequency $K$ on both real components:
$$
 \begin{array}{ll}
       d_n & (2\le n\le M,\quad n\ \mathrm{even}),\\
       e_n & (6\le n\le M-4,\quad n=2\bmod4).
 \end{array}                                                     \tag{HT.2}
$$
No $e_2$ test is needed. If the indicated Fourier coefficients are zero, put $J=\min(M,K)$. More generally assume for $S\ge1$ that each normalized Fourier coefficient of $d_n$ multiplied by $R^n$, and of $e_n$ multiplied by $R^{n+4}$, has modulus at most
$$
                      L_* R^{-p} C_1^n e^{-S}
                                                               \tag{HT.3}
$$
for fixed $p,C_1$. Here Fourier normalization is the ordinary orthonormal one, and there is no further grade weighting. In that case put $J=\min(M,K,S)$. Then, once $J R$ is sufficiently large, on the full observed face
$$
        \|P_Q-P_E\|_{L^2(\Sigma)}+\sqrt{\Phi}
                                   \le C L_* e^{-c J R}.
                                                               \tag{HT.4}
$$
Without the analytic route through the rest of the face the same bound for the pressure holds on a fixed full circular collar of positive length. The true Robin estimate uses the actual full-face result and the uniform lower dissipative bound in (1).

In particular, inside a uniformly safe family with bounded physical mode and exterior energies, a feasible **prefix** of (HE.1) through $M$ with angular bandwidth $K$ and $\min(M,K)R\to\infty$ would already give vanishing full pressure error. In a smooth converging legal family with the nontrivial separation retained this would give the counterexample by the actual gluing. No relative smallness of all the other log coefficients is added as an assumption. They are controlled by the two specified families through the equation. The high block of HE does not provide the asserted prefix or this angular threshold.

## HT2. Scaled power-log bounds in a fixed angular strip

Use the two physical conjugations by $\sqrt{R_c}$, taking the chamber in the same physical real coordinates as the exterior, without the optional frame sign of K1. Thus matching would mean continuation without a field sign between the two real wedges. With the exterior and chamber first-ray coordinates $p=u$ and $p=-u$ respectively, and $q=a$, put $H_R(s,\theta)=H(Rs,\theta)/R$. Flatten the scaled quadrants by
$$
 \begin{array}{ll}
 E: & (p/R,q/R)=(X+H_R(Y),Y+H_R(X)),\\
 Q: & (p/R,q/R)=(X-H_R(Y),Y+H_R(-X)).
 \end{array}                                                     \tag{HT.5}
$$
Angle arguments are suppressed. Use $r e^{i\phi}=X+iY$, $0<\phi<\pi/2$. In particular $q/R=Y$ on the observed face $X=0$. The scaled operators after multiplication by $r^2$ are of the form (HS.5), with all perturbations starting at relative two and with
$$
                          \|P_j\|\le C^j R^2.
                                                               \tag{HT.6}
$$
The norm here is the coefficient bound on a fixed angle strip. Indeed the height in the scaled chart is $O(R^2 s^3)$ with the corresponding analytic estimates, and the lower order term including the angular second derivative has factor $R^2$. The operators in (HT.5) are carried one to the other by **polynomial reflection** $X\mapsto-X$, with the formal coefficients of their analytic germs. The conormal on $X=0$ multiplied by $Rr$ is a common analytic multiplier times the angular derivative $\partial_\phi$ of the two scaled fields in opposite signs, since $X$ is the entering coordinate in both charts. This follows from the zero trace and the fact that $\partial_X$ there is the scaled physical $\partial_p$. The multiplier has nonzero constant and Taylor coefficient bounds $C^{j+1}$ in a fixed strip. A fixed constant sign or change of unit in these formulas will have no effect.

For clarity the uniform angular field input to the Mellin calculation is justified on the original real collar. Use an angular translation constant on a smaller collar, cut off inside the original one, preserving the real quadrant sides. Solve with the true field as boundary lift on that box and the translation equal to identity at the outer cutoff. For the zero-boundary difference the inverse is bounded by coercivity, choosing the fixed box small so that transverse Poincaré absorbs the mass. A small complex shift retains this estimate by the stated angular chart bounds. For real translations one has the true solution composed with the translation, so holomorphy gives energy bounds in a uniform angular strip. This uses no chamber spectral gap. On the scaled annuli the unweighted energy in log radius and transverse argument, with angular derivative weighted by $R r$, is controlled as in HS4. Values are controlled by Poincaré in $\phi$. Fixed angular derivatives on smaller strips follow by Cauchy.
 Consequently the regular annulus bound (HS.11) holds in these charts with index zero, at most a factor $C L_* R^{-p_0}$ for a fixed $p_0$, and with a radius $h>0$ in scaled units independent of $R$. For the second derivatives in $(\log r,\phi)$ use the zero-side constant Laplacian and absorb the small second-order errors on the annulus as in HS4, using the fixed angular derivative bounds for the other terms.

Use log variable $L=\log(Rr)$ even in the scaled expansion. In both quadrants write
$$
                 V=\sum_{j=2}^M r^j U_j(\phi,\theta,L)+V_{\rm rem}.
                                                               \tag{HT.7}
$$
With the divided log norms of HS3, a fixed smaller angular strip, and $H^2_\phi$ with derivative weights $(1+j)^{-l}$ for $l\le2$, we have
$$
 \begin{split}
      \|U_j\|+\|\partial_\phi U_j|_{\phi=\pi/2}\|
                           &\le C^{j+1} R^{-p_1} L_*,\\
 \|\partial_\phi V_{\rm rem}|_{\phi=\pi/2}\|_{L^2(d\log r)}
       \ \text{on } a/2<r<a
                           &\le C^{M+1}R^{-p_1}L_* a^{M+1/2}
                                               \quad(0<a<h/4).
 \end{split}                                                     \tag{HT.8}
$$
Here $p_1$ is fixed. The estimate for $U_j$ uses a smaller strip **common** to the full list. No power of $M$ occurs in the exponential base.

To verify this use (HS.12)–(HS.16) for the regular field with (HT.6). At a terminal pole $j$ make the computation through that pole, taking $B=1+j$ in (HS.14). For the last remainder take $B=1+M$. A fixed strip loss is shared over at most $B$ steps. Every visited pencil shift now has the extra factor $R^2$. The product of frequency ratios in the proof of (HS.13) costs at most $C^B$, and the remaining factor $B^l$ for $l$ steps becomes $(R^2 B)^l\le C^l$ by (HT.1). Take $h$ small for the geometric negative overshoot tail. The cutoff source on this fixed annulus costs at most $C^B R^{-p_0} L_*$. The circle and vertical contour arguments of HS4 give (HT.8), allowing fixed powers of $B$ in the base. The zero side expansion starts at degree two since the regular solution has finite energy, there is no zero-degree pole and no pole at one.
 Translation from $\log r$ to $L$ on the finite polynomials costs at most $R^{-1/A}$ in the divided norm, since $\partial_L$ has norm at most $1/A$. The same analytic estimates apply at the other endpoint $\phi=0$. Products with the analytic conormal factor preserve (HT.8), taking Taylor series through the required order and estimating the higher products by a geometric tail on a smaller annulus. At each fixed divided log coefficient the factor $Rr$ on the physical pressure gives precisely the weights $R^n$ and $R^{n+4}$ in HT1.

Combining (HT.8) with (HT.2) or (HT.3), the full angular functions of those weighted measurements have bounds
$$
                          C^{j+1}\mathcal E,\qquad
         \mathcal E=R^{-p_2} L_* e^{-c_2 J}
                                                               \tag{HT.9}
$$
on a smaller fixed angular strip, where $j$ denotes the field degree and $c_2>0$ is small and fixed. For exact zeros this is the exponential Fourier tail on a smaller strip. For (HT.3) use only frequencies through $\lfloor c_3 J\rfloor$ with a fixed sufficiently small $c_3>0$, so their strip growth is paid by the error bound. The remaining frequencies are again a tail on the fixed strip. Increase $p_2$ to cover all preceding fixed powers of $1/R$.

## HT3. Controlling every exterior log and an approximate polynomial reflection

We spell out the graded induction used here. At an integer degree $j$, let
$$
               \mathcal D_j=\partial_\phi^2+(j+\partial_L)^2 .
$$
Exterior coefficients have exchange symmetry about $\phi=\pi/4$. In the symmetric space $\mathcal D_j$ with zero side traces has a free sine only for $j=2\bmod4$. For the chamber it has one at each positive even $j$. We use the inverse of HS3 on polynomial logs with the zero constant choice on a kernel. Its weighted value norm costs $C/j$ times its $L^2_\phi$ source, and the endpoint derivative costs $C$ by the sine-series argument at (HS.17). In the presence of a free sine one can therefore prescribe the ordinary constant of the endpoint derivative instead, adding its difference divided by $\pm j$ times the sine.
Here is a useful bookkeeping observation. Include the endpoint derivative divided by $j$ in the unknown norm for a degree. In a recurrence through any terminal $m\le M$, distribute a fixed available strip loss proportionally to $j/m$ across all the grades. For a shift by $l\ge2$ of (HS.5) the cost including pencil inversion at $j$ is at most
$$
                         C^l R^2(1+m)^2/j .
                                                               \tag{HT.10}
$$
This follows from (HT.6), the two derivative weights and Cauchy estimates for $\theta$ on strips spaced by a constant times $1/m$. An earlier endpoint derivative multiplied by the analytic conormal series to prescribe a new derivative costs only $C^{l+1}$ at its shift $l\ge1$, by the ratio $(j-l)/j$. Along an increasing sequence of shifts the product of (HT.10) costs at most $C^m$, since $R^2(1+m)$ is bounded and the remaining ratios $(1+m)/j$ at distinct $j$ multiply to at most $C^m$ by the factorial estimate. The number of paths is at most exponential, including choices between the two shift types. Consequently source contributions of size $C^{j+1}\mathcal E$ at each stage give the same kind of estimate for the solution with an enlarged fixed base. Fixed polynomial factors in $j$ in an independent source are absorbed. Running this argument for each terminal $m$ gives a common smaller angular strip. A fixed number of such entire recursions can successively narrow the strip by fixed margins.

Apply the observation first to $Z_j=\partial_L U^E_j$. It solves
$$
         \mathcal D_j Z_j=
            -\sum_{l\ge2}P_l(\phi,\theta,j-l+\partial_L,
                         \partial_\phi,\partial_\theta) Z_{j-l}
                                                               \tag{HT.11}
$$
with zero sides. The polynomial index starts at two, with missing terms taken zero. At a free index the ordinary endpoint derivative of $Z_j$ is exactly the first log coefficient of the endpoint derivative of $U_j^E$. Use (HT.9) for $e_{j-4}$ and the analytic multiplier of the conormal to prescribe it, subtracting the first-log terms at lower indices. For $j=2,6$ the first log vanishes by the low compatibility. This proves
$$
                            \|Z_j\|\le C^{j+1}\mathcal E .
                                                               \tag{HT.12}
$$
In particular all the **higher** powers of the exterior log are controlled. Only a first-log datum was used at a free grade. This does not hold merely by counting the powers.
For comparison build ordinary homogeneous polynomials $V_j^*$ of degree $j$ in $X,Y$ recursively. On $r=1$ solve the ordinary exterior equation at grade $j$ against the lower **polynomial** terms using initial value zero and initial $\phi$ derivative $\partial_\phi U^E_j(0,\theta,0)$ at $\phi=0$. This gives a polynomial. Indeed before multiplication by $r^2$ the terms of degree $j-2$ from the lower degrees in the analytic Cartesian chart are homogeneous polynomials of degree $j-2$. On the circle they involve frequencies at most $j-2$ of the parity of $j$. There is no frequency $j$ in the forcing. The two homogeneous solutions have that frequency, and the initial conditions select their coefficients. No condition is imposed at the opposite endpoint in this construction.

Subtract this polynomial from the ordinary coefficient $U^E_j(\phi,\theta,0)$. The difference has zero Cauchy data at the first endpoint for the angular ODE. Apart from the lower shifted differences, its source consists of the terms in (HT.11) and the pencil involving positive log coefficients of $U^E$. These are bounded by $C^{j+1}\mathcal E$ on a smaller strip by (HT.12), including the at most two $L$ differentiations and the fixed spatial derivatives. Here the phrase “terms in (HT.11)” refers to the same lower differential operators acting at $L=0$ on the nonconstant part of $U^E_{j-l}$, not to a replacement of $U^E$ by $Z$. The angular initial-value solution with forcing $F$ is
$$
                    \int_0^\phi \frac{\sin(j(\phi-v))}{j}
                                               F(v)\,dv .
$$
Its weighted norm and divided endpoint derivative cost $C/j$ times $\|F\|_2$. The same observation (HT.10) now gives
$$
                  \|U^E_j-V_j^*|_{r=1}\|\le C^{j+1}\mathcal E
                                                               \tag{HT.13}
$$
in the full divided norm, using (HT.12) for the missing nonconstant part. The bounds include both endpoint values (with a fixed polynomial cost if needed) and derivatives. In particular $V_j^*$ has exactly zero trace on $Y=0$ on either side of zero, and only a small error on $X=0$. This polynomial construction avoids any assumption of physical continuation of a log-bearing exterior through the missing sector.

## HT4. The full chamber comparison

In the chamber set
$$
             B_j(\phi,\theta,L)= U^Q_j(\phi,\theta,L)
                              - V_j^*(-X,Y,\theta)|_{r=1}.
$$
The reflected polynomials solve the chamber equation through the given degree by (HT.5). Thus $B_j$ obeys the homogeneous graded recurrence of the form (HT.11) with the chamber operator. Its first side value is zero and its other value is bounded by $C^{j+1}\mathcal E$, independent of $L$, by (HT.13). Lift the latter by a linear function of $\phi$. The resulting source cost at the same grade is bounded by the size of the data times $C(1+j)^2$ and the lifted endpoint derivative is also bounded. These are independent sources from the exterior calculation, so this costs only a change of base.

At even $j$ the ordinary endpoint derivative at $\phi=\pi/2$ can be prescribed from $d_j$. Indeed on the reflected polynomial the angular derivative there is the **negative** of the derivative on the original polynomial. The two physically signed conormal multipliers are opposite, so the physical pressure comparison to the reflected polynomial is exactly the comparison to the exterior polynomial derivative. In using this observation we are comparing the derivative of the polynomial times the analytic multiplier of the zero-trace fields. The polynomial itself can have a small nonzero trace on $X=0$ and is not being used as a genuine zero-side field. The resulting error from replacing the exterior coefficients is controlled by (HT.13). Subtract the lower terms of the multiplier acting on the earlier chamber differences and use (HT.9). Thus the same recursion estimate proves
$$
                             \|B_j\|\le C^{j+1}\mathcal E .
                                                               \tag{HT.14}
$$
Odd grades have no angular kernel and require no reading. Equations (HT.12)–(HT.14) show that **all** coefficients of the pressure difference after multiplying by $Rr$ through field degree $M$, in the divided log norms, are bounded by $C^{j+1}\mathcal E$. In particular a finite projection argument has not silently deleted the powers of the log or the products mixing the angular frequencies.

## HT5. Cost at the actual face

Fix a sufficiently small constant $a>0$. For each real meridian the estimates just proved and (HT.8) give
$$
      \|D\|_{L^2(0<q<a R,\;d\log q)}
                       \le C L_* R^{-p_3} e^{-c_4 J},
                   \qquad D=P_Q-P_E.                           \tag{HT.15}
$$
To see this, at $q=Rr$ the log evaluation costs $(Rr)^{-1/A}$, and division by $Rr$ still leaves the integrable positive power $r^{1-1/A}$ from the first terms. Sum the finite series geometrically. For the remainder sum (HT.8) on dyadic annuli up to $a$, paying another $1/(Rr)$, and take $a$ small so the result is bounded by $C L_* R^{-p_3}e^{-cM}$. The fixed powers in (HT.15) can be absorbed into a smaller exponential rate for large $J R$, since $1/R\le J$ then.

Here are details transferring from this real interval. Let $G(q)$ be either meridian component of $D$ multiplied by $q^{p_4}/(C L_*)$, with constants so that its modulus is at most one on the fixed disk $|q-h|<h$ by FC3. To pass there from signed chart derivatives to the true conormal, the common multiplier is holomorphic and bounded on a smaller tangent disk. Indeed the positive cubic bound and the margins of the larger disk give first derivatives $O(|q|^3/\Re q)=O(|q|)$ by Cauchy, including the angular derivative on the available strip. Thus the squared normalizing factor differs from one by $O(|q|^2)$ and has its chosen analytic square root. Any fixed conjugating factor in the ring collar is also analytic and nonvanishing there. This gives the same bound for the physical version of $D$. On a subset of $[a R/2,a R]$ of relative length at least $1/2$ its modulus is at most $e^{-c_5 J}$ by (HT.15). Take a compact subset still of relative length at least $1/3$. The map $\mu=h/q-1/2$ takes the disk to $\Re\mu>0$. The image of the compact subset has the form $R^{-1}S$ with $S$ in a fixed positive compact interval and length bounded below by a fixed positive constant. Use the positive harmonic function
$$
                  b_S(\mu)=\int_S
                            \log\left|\frac{\mu+t/R}{\mu-t/R}\right|dt
$$
off that slit. It is continuous up to the slit, bounded there uniformly by integrability of the logarithm after scaling, vanishes on the imaginary axis and tends to zero at infinity. The minimum principle for the nonnegative superharmonic function $-\log|G|$ gives
$$
                          -\log|G|\ge c_6 J b_S .
$$
Use bounded truncations and then the limit, or the same slit comparison as in A §5. On the real segment $a R\le q\le h$, the variable $\mu$ is positive and at most each $t/R$ in that integral. Thus $b_S(\mu)\ge c_7 R/q$ by $\log((1+x)/(1-x))\ge2x$ for $0\le x<1$ and the length bound. Hence
$$
               |D(q,\theta)|\le C L_* q^{-p_4}
                                            e^{-c_8 J R/q}
$$
on that whole segment. For $J R$ large this is at most $C L_* e^{-c_9 J R}$. Combined with (HT.15) this proves the collar estimate in $L^2$ and also a uniform smallness estimate on a fixed compact open part of the collar. Use the analytic propagation through compact subfaces of FC4 with the stipulated common margins to reach the rest of the face. Throughout, the two sides use their own real fields. The bound on the actual Robin loss follows from the imaginary part comparison with the chamber modes as in FC5. This proves (HT.4).

This criterion requires simultaneous control of the low and high readings. For example with $R=c M^{-\sigma}$ and $1/2<\sigma<1$, a sufficient range in (HT.2) is $K/M^\sigma\to\infty$. The proof used no angular resolution proportional to $M$ itself. Conversely the small positive power of angular frequency in HE cannot simply be substituted for this range. The estimate is sufficient only. It does not give a necessary frequency threshold for a matched room.
