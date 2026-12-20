# An actual common-side perturbation cancels the leading two-phase defect

## A nonlinear improvement for the fixed-width loaded guides

This author calculation continues [roots-loaded.md](roots-loaded.md) and [roots-tail.md](roots-tail.md). Their equations are labelled (G) and (T). It concerns the same original CB question, at one fixed positive frequency with prescribed unit incident plane, reduced to frequency one and $d=e_z$. There is no exact counterexample here. We try to correct the leading obstruction found in (T9)–(T10) by changing both long sides **in common** before the proposed shallow end.

The fixed widths $a,b$, fixed additional depth $D=a$, increasing depth $L=2ja+1$ and attenuation $\sigma=2\pi/a$ are chosen as in (T3). Put $\epsilon=e^{-\sigma L}$. In the unmodified loaded construction the actual full far discrepancy can be made of exact order $\epsilon^2$, and the comparison short-end trace has size of order $\epsilon$. At this scale even arbitrary two real cap displacements alone miss a real direction. We give an explicit common monotone widening, of maximum size $O(\epsilon)$, and two $O(\epsilon)$ real end displacements, removing the leading defect in the complete trace. The full physical discrepancy can then be chosen $o(\epsilon^2)$, with the same nonvanishing two-phase chamber excitation and the same exact double level. This improvement uses actual limiting aperture amplitudes and all wide-frequency rows.

## 1. A third real control and its exact first response

Use the coordinates $(x,y,s)$ of the straight comparison, with inward axial depth $s$. Let $\rho$ be a fixed nondecreasing smooth function, zero on $(-\infty,0]$ and one on $[c_0,\infty)$ with $0<c_0<1$ small. Choose $B>D$ and $H>0$ below. For both pockets replace the wide-coordinate inequalities by
\[
                |x|<a/2+\epsilon H\rho(L-s-B).                   \tag{S1}
\]
The narrow walls remain at $y=\pm b/2$. The physical width changes by $2\epsilon H$ near the entrance and returns monotonically to the original width well before the two ends. This makes the pocket single-valued along the radial depth after placement in the sphere. The limiting mouth still has positive width $a$. Write $p_\pm=c_1\psi_1\pm c_2\psi_2$ as in (T3), and $\gamma_n=\sqrt{\lambda_{n1}-1}$ for $n\ge3$. Thus $\gamma_3=\sigma$.

At distances $t=L-s>0$ fixed before the shallow end, the limiting guide field in both pockets equals
\[
              \sum_{k=1}^2 c_k\,\psi_k(x,y)\sin(\beta_k t)/\beta_k .
\]
The exact first response of (S1) at the interior slice $s=L$ in the deep guide, in the limit of the long lengths, is $H\,G_B$, where
\[
 \begin{split}
   G_B&=\sum_{n\ge3} c_{k(n)} g_n(B)\,\psi_{n1},\qquad
            k(n)=1\text{ for odd }n,\quad k(n)=2\text{ for even }n,\\
   g_n(B)&=\frac{4n k(n)\pi^2}{a^3}
            \frac{1-e^{-2\gamma_n D}}{2\gamma_n}
        \int_B^\infty
              \rho(t-B)e^{-\gamma_n t}
                      \frac{\sin(\beta_{k(n)}t)}{\beta_{k(n)}}\,dt .
 \end{split}                                                       \tag{S2}
\]
There are no low modes. To see the sign and location, for a lateral normal displacement $V$ the Eulerian derivative has boundary value $-V\partial_\nu u$. In the transverse projection on $\psi_{nm}$ its scalar equation with operator $-\partial_s^2+\lambda_{nm}-1$ has source $\int_{\partial C}V\partial_\nu u\,\partial_\nu\psi_{nm}$. The two wide faces contribute equal signs exactly when the wide indices have the same parity, with summed derivative factor $4nk\pi^2/a^3$ and the narrow-mode inner product. The Green factor from $s=L-t$ to $s=L$ on a high mode of the deep segment is
\[
   \frac{\sinh(\gamma_n(L-t))\sinh(\gamma_n D)}
                       {\gamma_n\sinh(\gamma_n(L+D))}
      \longrightarrow e^{-\gamma_n t}\frac{1-e^{-2\gamma_n D}}{2\gamma_n}.
\]
For low modes the numerator contains $\sin(\beta_kD)=0$. The full error estimate justifying use of this response with the nonlinear moving domains and the actual changing mouth is in §3 below. In particular (S2) does not discard the incident evanescent tail at the ends. It computes the correction to that tail.

## 2. Solving the complete leading equation with real controls

Prescribe the end graphs
\[
             s=L+\epsilon h_S(x),\qquad
             s=L+D+\epsilon h_D(x).
\]
Write $g_1,g_2$ for real functions defined by the unique real-coordinate decomposition
\[
        c_1g_1+c_2g_2
             =(q_1c_1+q_2c_2)\psi_{31}+H G_B,                     \tag{S3}
\]
where $q_1\ne0$ is the real number from (T3). These functions have only narrow index one and no low modes. With the full transfer $\mathcal S$ in (T7) the desired leading equation is
\[
                p_+ h_S-\mathcal S(p_- h_D)
                                        =c_1g_1+c_2g_2.          \tag{S4}
\]
Set $u=\psi_1 h_S$, $v=\psi_1 h_D$ and $r=\psi_2/\psi_1=2\sin(\pi x/a)$. As in (T10), the equivalent real rows are
\[
               (r\mathcal S+\mathcal S r)v=g_2-r g_1=:g,\qquad
               u=g_1+\mathcal S v .                              \tag{S5}
\]
We use the wide sine signs of the tail calculation so that $r\psi_{n1}=\psi_{n-1,1}+\psi_{n+1,1}$ with index zero omitted. The relevant diagonal and off-diagonal coefficients are
\[
          t_1=1,\quad t_2=-1,\quad t_n=e^{-\pi\sqrt{n^2-5}}\ (n\ge3),
                    \qquad b_n=t_n+t_{n+1}.
\]
Thus $b_1=0$, $b_2<0$ and for $n\ge3$ the $b_n$ are positive and comparable with $e^{-\pi n}$. In particular $|b_{n+1}/b_n|<1$ for every $n\ge2$.

For any sufficiently rapidly exponentially decaying input $g$ the first equation of (S5) has an exponentially decaying solution if
\[
     g_{11}=0,\qquad
       \mathcal L(g)=\sum_{q\ge1}\ell_{2q} g_{2q,1}=0,\qquad
       \ell_2=1,\quad
       \ell_{2q+2}=-(b_{2q}/b_{2q+1})\ell_{2q}.                  \tag{S6}
\]
Indeed the weights grow at most exponentially. For $(v_n)=(v_{n1})$ set $v_1=0$ and solve downward from infinity by the convergent substitution
\[
             v_n=g_{n+1,1}/b_n-(b_{n+1}/b_n)v_{n+2},\qquad n\ge2 .
\]
If $|g_{n1}|\le C e^{-A n}$ for $A$ sufficiently large, this gives $|v_n|\le C' e^{-(A-\pi)n}$. The equations in rows $n\ge3$ hold by construction. The second row then follows from $\mathcal L(g)=0$ by the canceling adjacent pairs in the sum, and the first row from $g_{11}=0$. Necessity of the second condition for rapidly decreasing solutions follows by the same sum. The additional independent freedom in $v_1$ is just a common translation of the ends in the linear limit.

In (S3)–(S5) the first condition in (S6) is automatic. At $H=0$ the second functional equals $-(1+\ell_4)q_1\ne0$ since $\ell_4=-b_2/b_3>0$. The term linear in $H$ is
\[
                  -(1+\ell_4)g_3(B)+O(e^{-\gamma_4 B}).          \tag{S7}
\]
The error is uniform for $B$ sufficiently large because the higher $g_n(B)$ have the indicated exponential in $\gamma_n B$ and the fixed weights grow at most exponentially in $n$. Now $g_3(B)$ is a positive constant times
\[
        e^{-\sigma B}\Im\!\left[
           e^{i\beta_1 B}\int_0^\infty
                           \rho(t)e^{(-\sigma+i\beta_1)t}\,dt\right].
\]
The last integral is nonzero, by choosing the transition sufficiently short so that it is close to $1/(\sigma-i\beta_1)$. Hence along two choices of arbitrarily large $B$ the sign in (S7) can be either sign with magnitude bounded below by a constant times $e^{-\sigma B}$. Choose $B$ once so that the slope is opposite in sign to the value at $H=0$, with all the needed spectral decay in (S6). There is an exact positive **fixed** $H$ making (S6) hold. The monotonicity requirement in (S1) has been respected.

The resulting functions $u,v$ from (S5) give real analytic $h_S,h_D$ on the closed wide interval, independent of $y$. Indeed each wide sine divided by the first is a Chebyshev polynomial of the second kind of $\cos(\pi(1/2-x/a))$, bounded by $n$ on the real interval and by $n e^{C n|\Im x|}$ in a small complex strip using its finite exponential sum. The exponential convergence of the coefficients controls the whole quotient at the side endpoints. Thus (S4) is solved as a full function, not through finitely many rows.

### 2.1. The first spectral change vanishes as well

The first-order change of the last segment has end velocities $h_D$ at its deep face and $-h_S$ at the other face. Its sides have no normal change. The two real cluster modes in (G15) have end derivative factors differing by the signs $t_k$ at the two ends up to a common orientation. Project (S4) on $\psi_k$ for $k=1,2$. The right hand side has no corresponding coefficient. Since $c_1,c_2$ are real-linearly independent, one obtains
\[
                 \int_C\psi_k\psi_i(h_S-t_k t_i h_D)=0,
                                               \qquad i,k=1,2.    \tag{S8}
\]
These are exactly the three independent first variation rows of the chamber spectrum. They hold also for our controls at the edges of the rectangle. In the product box deform the end faces by interpolating linearly in the depth between their displacements, keeping the two transverse variables fixed. This is a smooth diffeomorphism up to the corners with zero side normal velocity. The original modes are smooth product functions, so differentiating the transported forms and integrating their divergence as in §6.1 of the loaded calculation gives the end rows with no edge term.

We may therefore add the three deep end profiles (G32) with coefficients $O(\epsilon^2)$ and make the two levels exactly one on the flat deformed segment. More explicitly, choose a smooth frame by the spectral projection on the fixed transported domain with its transported metric, so the compression is analytic in these finite parameters by the form inverse on a fixed contour. Its first $\epsilon$ derivative is zero by (S8). Its derivative in the three deep controls is invertible by the product Gram calculation of (G32). The ordinary implicit function theorem gives a simple zero for every small $\epsilon$, with the stated size. Using an ambient test frame instead gives the same zero and a nonsingular derivative there by orthogonal conjugation. The full gap and parity remain unchanged up to a fixed fraction. Below these extra $O(\epsilon^2)$ controls are included.

## 3. The nonlinear comparison and the entire tail

We give quantitative justification at the actual small amplitude $\epsilon=e^{-\sigma L}$. Write $P(L)$ for a positive polynomial upper bound with fixed coefficients depending on the chosen widths and controls. It can change between estimates. In particular $P(L)\epsilon^\eta\to0$ for every fixed $\eta>0$. Let $\lambda$ denote the three extra deep profile parameters of size $O(\epsilon^2)$ from §2.1. Until the step using exact resonance we only need that bound.

### 3.1. Fixed box estimates

Pull back both guides to their original boxes by scaling $x$ by $1+(2\epsilon H/a)\rho(L-s-B)$ and shifting the depth near the respective ends by a smooth cutoff times $\epsilon h_S$ or $\epsilon h_D+\sum\lambda_i V_i$. More explicitly take the depth cutoff one at the relevant end, zero outside a fixed strip of width less than $D/4$, and use the original transverse coordinates for the end data. The side and depth changes have disjoint supports. In the deep guide there is a fixed neighborhood of $s=L$ where the map is the identity. The metric forms in the whole boxes differ in energy norm by $O(\epsilon)$ with quadratic Taylor remainders $O(\epsilon^2)$, since the coefficients and their inverse matrices have these uniform bounds. Use traces $f$ on the reference aperture $C$ transported by this same map.

On either unperturbed box the zero-trace relative energy inverse at one has norm at most $C(1+L)$. To verify it, for Laplacian levels $\mu$ the inverse norm is $\sup (1+\mu)/|1-\mu|$. All transverse modes above the two low ones have a fixed gap. For each low one the depth indices nearest to the required $\beta_k$ have wavenumber error at least $c/(1+L)$ since $\beta_k L$ and $\beta_k(L+D)$ stay fixed positive distances from integer multiples of $\pi$. Modes away from the target have a uniform inverse bound. This proves the claim. A mouth extension of $f$ supported in unit depth costs at most $C\|f\|_{X_C}$. The form inverse identity now gives
\[
    \|u^\epsilon(f)-u^0(f)-\epsilon\dot u(f)\|_{H^1}
                        \le P(L)\epsilon^2\|f\|_{X_C}              \tag{S9}
\]
in the pulled boxes, with $u^0$ given by (G8), $\dot u$ the first material derivative for the side and end velocities, and with $\|u^0\|+\|\dot u\|\le P(L)\|f\|_{X_C}$. Indeed the perturbation times inverse norm is $O((1+L)\epsilon)<1/2$ and the quadratic remainder follows by the resolvent identity twice. The extra end controls are included in the quadratic bound. The same estimates for the mouth derivative forms follow by testing against the fixed trace lifts. Identical form estimates apply to the shallow derivative on its end tested by rectangular trace extensions supported in a fixed strip before that end, including the physical area in the pairing.

On the aperture the common dilation is $x\mapsto m_\epsilon x$ with $m_\epsilon=1+2\epsilon H/a$. The pulled exterior form has multiplier $m_\epsilon\tau(\xi_x/m_\epsilon,\xi_y)$ by Fourier transformation. Its difference from (G6) has magnitude at most $C\sqrt\epsilon(1+|\xi|)$ by the real square-root bound on the two sides of the unit circle. Thus its difference as a map $X_C\to X_C'$ is $O(\sqrt\epsilon)$. The pulled actual right hand side in (G10) is $m_\epsilon(-2i\theta_a)e^{i m_\epsilon x/a}$, changing by $O(\epsilon)$. By the uniform coercivity of the original forms, (S9) and (G12), the new deep and short mouth traces satisfy
\[
        \|f_{\rm deep}-f_\infty\|_{X_C}
         +\|f_{\rm short}-f_\infty\|_{X_C}
                                   \le P(L)\sqrt\epsilon .         \tag{S10}
\]
No transverse regularity of an unknown trace beyond $X_C$ is required.

### 3.2. Evaluating the deep derivative at the old short end

Set $f=f_{\rm deep}$. In (S9) for the deep box, the fixed strip about $L$ where the map is the identity permits derivative bounds of any fixed order on a smaller strip by interior estimates and odd reflection in the rectangular sides. This applies to the remainder as well as to the individual fields. We can consequently substitute the graph $L+\epsilon h_S(x)$ with the stated quadratic accuracy. All traces at its four edges vanish. A $C^1$ remainder bound on the closed transverse rectangle bounds its $H^1_0(C)$ norm and thus its $X_C$ norm.

In the flat leading term (G8) the value at $L$ is $\epsilon(q_1 c_1+q_2 c_2)\psi_{31}$ up to $O(P(L)\epsilon^{3/2})$ in these norms. The next attenuation is at least $3\sigma/2$ for the sufficiently large $a$ selected here: the fourth wide factor has $\gamma_4=\sqrt{11}\pi/a$ while $\sigma=2\pi/a$, and all higher narrow factors are bounded away from zero. The actual $f$ differs from $f_\infty$ by (S10). The slice derivative at $L$ is $-p_++O(P(L)\sqrt\epsilon)$, by the same representation. Thus the graph shift contributes $-\epsilon p_+ h_S$ with an error $O(P(L)\epsilon^{3/2})$.

For the deep end part of $\dot u$ the Eulerian boundary data are $-h_D\partial_s u^0(M)=h_D p_-+O(P(L)\sqrt\epsilon)$ at $M=L+D$. At $L$ the response has multipliers $\sin(\beta_k L)/\sin(\beta_k M)=t_k$ for the two low modes and $\sinh(s_{nm}L)/\sinh(s_{nm}M)$ for the high modes. These converge to the multipliers of $\mathcal S$ with exponentially small error, also into any fixed derivative norm from $X_C$ for the high modes. The end derivative is therefore $\mathcal S(h_Dp_-)+O(P(L)\sqrt\epsilon)$ at this slice. The boundary rule used here follows by differentiating the zero trace in the end change of variables. Equivalently subtract the transport term $Z\cdot\nabla u^0$ from the material derivative; the difference solves the homogeneous equation and has trace $-Z\cdot\nabla u^0$ on the changed wall. At the slice the transport term vanishes.

For the side part of $\dot u$, split the velocity by a smooth partition into a part supported in $s>L/2-1$, equal to the original velocity past $L/2$, and a remaining part supported in $s\le L/2$. The latter has a material derivative bounded by $P(L)$ in energy, by the same form calculation. In the straight piece after $L/2$ it is a homogeneous solution vanishing at the deep end and on the sides. The two low projections vanish at $L$ because $\sin(\beta_k D)=0$. The others are bounded in every fixed slice derivative norm by $P(L)e^{-\sigma L/2}$ there, using their hyperbolic transfer from the cut near $L/2$. This split avoids imposing a tangential derivative on the actual mouth trace.

The first part of the split is away from the aperture and on the flat solution (G8) all the required smooth traces exist there. In $s\ge L/2-1$ the high input modes and their side derivatives are $O(P(L)e^{-\sigma L/2})$ by the exponentials. Their contribution to the material derivative is $O(P(L)\sqrt\epsilon)$ in energy and in the required interior strip norms. To see the energy bound directly, the differentiated metric form is supported where the velocity or its derivative is supported, and the flat high-mode energy there is $O(P(L)e^{-\sigma L/2})$. Apply the polynomial inverse bound. For the low input modes replace their coefficients by $(f_\infty)_k$ at cost $O(P(L)\sqrt\epsilon)$ by (S10). Their Eulerian derivative now has smooth side data supported away from both ends, zero trace on the unchanged mouth and end, and the sine projection calculation in §1 applies. On the sides this velocity is normal, with the same outward amount on either side, and the two narrow edges have zero normal change. The product modes vanish along the narrow edges, so the side data are compatible at the corners.

For completeness, on $B\le t\le L/2+1$ the high Green factor used in (S2) is
\[
     e^{-\gamma_n t}\frac{1-e^{-2\gamma_n D}}{2\gamma_n}
             \frac{1-e^{-2\gamma_n(L-t)}}{1-e^{-2\gamma_n(L+D)}} .
\]
The last fraction differs from one by at most $C e^{-2\gamma_n(L/2-1)}$. Extending the integration through the omitted transition at $L/2$ all the way to infinity has cost $O(P(L)e^{-\sigma L/2})$ after summing every index and any fixed number of derivatives. This follows by summing polynomials in $n$ against $e^{-\gamma_n(L/2-1)}$. Hence the contribution of the full side derivative at $L$ is indeed $H G_B+O(P(L)\sqrt\epsilon)$ in the slice norms.

Combining all four terms with (S4) gives a bound on the full trace of the **nonlinear** deep solution on the shallow cap,
\[
        G_\epsilon(v)=u^\epsilon_{\rm deep}
                                (v,L+\epsilon h_S(x)),\qquad
        \|G_\epsilon\|_{X_C}\le P(L)\epsilon^{3/2}.               \tag{S11}
\]
The maps in (S9) were the identity at this interior slice, so (S11) also holds in actual flat physical coordinates. This is not a formal conclusion from a differential with an unknown remainder.

### 3.3. The exact double level removes the direct low-mode cost

Let $\mathcal D_{\rm deep}$ and $\mathcal D_{\rm short}$ be the actual two mouth forms after the common side and individual end changes, expressed on $C$. The difference between the deep solution with input $f=f_{\rm deep}$ and the short solution with the same input is a homogeneous solution on the short guide with zero mouth data and end trace $G_\epsilon$. For a test $k\in X_C$ on the mouth, Green's identity with the short solution of input $k$ gives, in absolute value,
\[
   |\langle(\mathcal D_{\rm deep}-\mathcal D_{\rm short}) f,k\rangle|
                          =|\langle G_\epsilon,P_{\rm end} k\rangle|, \tag{S12}
\]
where $P_{\rm end}$ is its outward derivative on the short end with area included. Both conormal quantities are understood by variational pairing. The two guides have exactly the same sides before the short end.

In the last segment the deeper solution solves Helmholtz with zero data on every face except this same short end. At the exact double level, Green's identity gives
\[
           \langle G_\epsilon,\partial_\nu w\rangle=0
                  \quad \text{for every mode }w
                      \text{ of that deformed segment at one}.    \tag{S13}
\]
The two end conormals in (S13) are within $O(\epsilon)$ in $X_C'$ of fixed nonzero multiples of $\psi_1,\psi_2$, using an appropriate frame. This follows by smooth transport of the spectral subspace of the fixed segment and the derivative form paired against trace lifts on that same segment. It needs no high-order corner regularity. In the unperturbed short guide $P_{\rm end}$ maps low modes into these same two real lines exactly and its remaining part has $X_C\to X_C'$ norm at most $C\epsilon$ by the factors $s_{nm}/\sinh(s_{nm}L)$. The change in $P_{\rm end}$ is at most $P(L)\epsilon$ by the form estimates of §3.1. Therefore for every $k$ of unit $X_C$ norm one can subtract from $P_{\rm end} k$ a combination of the two actual conormals, leaving norm at most $P(L)\epsilon$. Equations (S11)–(S13) prove
\[
     \|(\mathcal D_{\rm deep}-\mathcal D_{\rm short}) f\|_{X_C'}
        \le P(L)\epsilon^{5/2},\qquad
     \|f_{\rm deep}-f_{\rm short}\|_{X_C}
        \le P(L)\epsilon^{5/2}.                                  \tag{S14}
\]
For the second inequality invert the short form minus the common exterior form, whose inverse is uniformly bounded by §3.1. Without the full spectral adjustment the direct low-order term in (S12) could cost order $\epsilon^{3/2}$, which would not improve the original far discrepancy.

The actual short-guide interior difference is $O(P(L)\epsilon^{3/2})$ in energy, by the ordinary polynomial Dirichlet inverse on that guide, (S11), (S14) and fixed-strip lifts of its two end data. In the last segment the unperturbed limiting profile (G15) is perturbed by $o(1)$ in energy after the fixed-domain pullback, by (S9), (S10) and (G16). Therefore both real directions still have a positive mass lower bound. In addition the distance in energy of that last field to its exact two-dimensional eigenspace is $O(P(L)\epsilon^{3/2})$. Indeed lift $G_\epsilon$ from its shallow boundary with bounded energy norm on the fixed-length perturbed segment. Off the full level-one subspace, the zero-trace relative energy inverse is uniformly bounded by the gap. Applying it to the lifted inhomogeneity and adding back the lift gives the stated distance. Projection in mass only alters its constant since the projection into this eigenspace has uniformly bounded mass-to-energy norm.

## 4. Actual obstacles at the improved scale

We record the transfer since the new widening is not a compactly supported perturbation of the two caps. All notation (G2)–(G5) below refers to the original physical definitions of [roots-loaded.md](roots-loaded.md). At fixed $L$ let $\lambda$ be the three real deep controls of §2.1, now varying in a sufficiently small ball about the exact flat solution. Use the same nonsingular spectral compression and an ambient test frame at that solution.

### 4.1. Stepped obstacles

Use the chosen spherical charts (G26) of that calculation. The apertures there now have cross section
\[
      C^\epsilon=(-a/2-\epsilon H,a/2+\epsilon H)
                         \times(-b/2,b/2).
\]
On $C=C_{a,b}$ use the deep and shallow radial depths
\[
       d_D=M+\epsilon h_D(x)+\sum\lambda_i V_i(x,y),
       \qquad d_S=L+\epsilon h_S(x),
\]
with the three profiles $V_i$ of (G32). On $C^\epsilon\setminus\bar C$ use for **both** the same depth
\[
       J(x)=L-B-\rho^{-1}\big((|x|-a/2)/(\epsilon H)\big).
\]
Take $\rho$ strictly increasing on $(0,c_0)$. Outside the enlarged opening use depth zero. The jumps are filled by the corresponding vertical walls, so this is exactly the monotone side (S1) in the depth coordinates. In particular the last segment is bounded laterally by the original fixed rectangle. The other opening exchanges deep with shallow. The stepped domains are Lipschitz. At the joins of the smooth taper to its straight sides use its graph in $s$ as in (S1), not the inverse graph. The rectangular rim at the opening is unchanged in type. The perturbed end intersections are carried by the end transports of §3 from the original rectangular edges.

At each fixed $L$ as $R\to\infty$ the two exterior mouth calculations of §§5.1–5.3 of the loaded proof hold for this fixed enlarged rectangle. In the guide, the pulled-back metric in (G26) converges uniformly to the flat one with its volume factor. On the already deformed, fixed, bounded domains the Dirichlet inverse and mouth lifts of §3.1 give norm convergence of the corresponding pocket forms. Equivalently one may use their fixed-domain transports first. The coercive comparison in the aperture equations follows from the original coercivity and the small norm perturbations in §3.1 for the flat problem. For the spherical exterior the real part of the negative outgoing derivative is nonnegative by (G18)–(G19), so the same small perturbation of the positive pocket form suffices. Thus (G28)–(G31) hold with these new limiting solutions and their fields on the two cap surfaces. The common unit phase at both apertures cancels in the comparisons and does not alter the real Gram lower bound. In particular the limiting far norm is bounded by a fixed multiple of the left side of the second bound in (S14), by the bounded exterior flux form. The exposed cap norm in the limit uses its actual surface Jacobian, uniformly bounded on $C$. 

The limit of the common-exterior energy error is at most $P(L)\epsilon^{3/2}$ by §3.3 and the outgoing shell bound (G31). The analogous segment estimate and two-phase lower bound follow from that same section and the fixed-segment spectral projection. For the chamber use the compression on the perturbed segment transported as in §6.2 of the loaded proof. All comparisons hold in the joint limit of $R\to\infty$ and $\lambda$ tending to the exact flat controls at fixed $L$, by norm continuity of the finite domain forms and the strong aperture convergence. Choose the parameter ball with nonzero degree small enough, then $R\ge L^2$ sufficiently large, for the stated upper bounds with a factor of two and the lower bounds with a fixed positive margin, uniformly on the ball. Increase $R$ as needed to keep the compression error below a quarter of its boundary margin. This argument does not require a positive lower bound on the new flat far discrepancy.

### 4.2. Smoothing, including the entire steep face

Convolve the two piecewise depths in the transverse plane by the same nonnegative smooth mollifier of radius $\delta$ even in $x,y$. Denote the results $d_D^\delta,d_S^\delta$. They preserve the order and their supports lie in the $\delta$-enlargement of the opening. Replace the two cutoff terms in (G33) by these respective smooth depths. Use the same global signed offset $h_\delta$ of §7.1 there. The seam, right angle and connected interval chamber persist exactly. In the remainder of this section $R,L$ are held fixed while $\delta\downarrow0$.

We add a harmless way to keep the eventual far inequality strict even without an asymptotic lower bound for the flat construction. Write $n_0=(1,0,0)$, away from the two chart closures and the seam. In the disk of angular radius $\sqrt{\delta/R}$ about $n_0$ in the positive hemisphere the radius of $B$ was $R+\delta$. Blend it by a smooth radial cutoff to
\[
                      (R+2\delta)/(n_0\cdot\omega)
\]
on the concentric disk of half the angular radius, with no change outside the larger disk. Use the reflected change to $A$ about $T_0 n_0$. These changes are even in $y$, are of size $O(\delta)$ with bounded slopes at fixed $R$, and preserve the order. The material $A$ in the positive half still has radius at most $R$. Its exterior contains the whole plane $n_0\cdot X=R+2\delta$. Equality of the two far fields would force the true $U_A$ to vanish on the open planar disk by exterior uniqueness, the connected common exterior and the boundary condition of $B$. The real analytic restriction then vanishes on the whole plane, contradicting the modulus-one incident wave and outgoing decay. Thus at this fixed smoothing the far difference is positive at **every** parameter of the closed ball.

The rounded solids and their complements converge on compact interior sets to the stepped ones, including for convergent parameters. At a jump, convolution stays between local extreme depths, whose limiting interval is precisely the vertical wall. At a rectangular corner the same interval description holds. At a taper join this uses continuity up to the one-sided endpoint of $J$. The two almost coincident radial sheets outside the central rectangle leave no extra limiting chamber volume. The ambient zero-extension compactness, cutoff identity and isolated-chamber projection argument in §7.2 of the loaded calculation therefore give all the energy, far and spectral comparisons as $\delta\downarrow0$.

Here is the needed exposed trace argument for the tapered geometry. In the opening box use $(x,y,s)$ and write $g=d_S^\delta-\delta$ for the depth on the wall of $B$. The area weight is bounded by a constant at fixed $R,L$ times $1+|g_x|+|g_y|$. On $x>0$ one has $g_x\le K$ uniformly in $\delta$ and parameters. Indeed away from $x=0$ the distributional derivative of the original depth in that direction is the sum of a nonpositive measure and a bounded function. This uses monotonicity of the taper, downward jumps and smoothness on the central cap. Near $x=0$ there is no vertical jump in the $x$ direction. Similarly $-g_x\le K$ on $x<0$ and the corresponding inequalities hold in $y$. 

To bound the $|g_x|$ contribution take a smooth ambient function $f$ at fixed $y$. The convolved depth is the sum $g=m+v$ where $m$ is nonincreasing on the positive half and $v$ is uniformly Lipschitz in $x$. For example take $m=g-Kx$, $v=Kx$. Change the transverse-depth coordinates by this fixed shear and put $\tilde f(x,y,s)=f(x,y,s+Kx)$, with a bounded box extension if necessary. Then
\[
 \begin{split}
 \int |g_x||f(x,y,g)|^2\,dx
 &\le \int |m_x||\tilde f(x,y,m)|^2dx+
                      K\int \sup_s|f(x,y,s)|^2dx\\
 &\le \int\sup_x|\tilde f(x,y,s)|^2ds
                      + K\int\sup_s|f(x,y,s)|^2dx .
 \end{split}
\]
The second line is the one-dimensional monotone substitution, valid also with flat intervals. The ordinary interval supremum inequality and the bounded fixed shear give an energy bound after integration in $y$. The other three half-directions give the same bound. Together with the normal-depth and off-chart radial estimates this proves a uniform trace bound on the full graph, as well as a uniform area bound. All constants at this step may depend on $R,L$.


For clarity, the stepped true field extended by zero is continuous at each point of its own wall. Here is a short proof. If $u$ is the total, $e^\xi u$ is harmonic on the product of the fluid and a real auxiliary interval in $\xi$. Its modulus extended by zero is nonnegative subharmonic on the full local product box. Indeed the convex approximation $(|e^\xi u|^2+\tau^2)^{1/2}-\tau$ has derivative zero at the origin, so its first-derivative vector times a nonnegative test is an admissible zero-trace test for the real and imaginary harmonic equations. The nonnegative Hessian gives the subharmonic inequality on the box, and $\tau\to0$ gives the assertion. The mean inequality gives local boundedness. At each point of the Lipschitz wall a fixed positive fraction of small balls is occupied by the solid. At a point in the concentric ball of radius $r/4$, the ball of radius $r/2$ about that point contains the central ball of radius $r/4$ and stays within the original ball. The mean inequality and the solid fraction give a fixed factor strictly below one for the supremum on the inner ball in terms of the supremum on the original ball. Iteration gives continuity with value zero.

On each closed subrectangle interior to $C$ the exposed graphs converge in $C^1$ to the stepped shallow cap. Outside the open limiting cap every accumulation point of the other pieces of these exposed graphs lies on the limiting **deep** wall. This includes all of the common taper, the vertical jumps at the original and enlarged widths, the narrow sides up to the shallow end and the spherical region off the openings. It follows directly by the two one-sided depth bounds for the mollifier, also where a narrow side meets a jump. For a fixed stepped field the complement of successively larger interior subrectangles therefore has vanishing limiting contribution. To see this, a sequence there with $\delta\downarrow0$ and trimming distance tending to zero, on which the field stays bounded away from zero, would have a subsequential limit on the deep wall, contrary to continuity. Use the uniform area bound to convert this to the squared trace integral. The trace bound just proved and strong ambient convergence replace that fixed stepped field by the true moving fields. Thus (G34) holds with the **actual perturbed shallow cap** on its right, with no geometry-dependent factor multiplying its surviving norm. This proof works for each convergent parameter sequence, which suffices uniformly over the closed parameter ball.

### 4.3. Analytic final designs

At fixed $R,L,\delta$ the true far difference is continuous on the compact parameter ball by the preceding energy argument, hence has a strictly positive minimum there by the planar disk argument. Approximate the midpoint and signed half-width as in §7.4 of the loaded calculation, retaining that lower bound up to a factor of two. The prescribed equatorial jets and the strict order are preserved exactly. This approximation can be simultaneous with all the absolute upper tolerances and the next spectral tolerance. The planar disk is no longer needed in the approximants. The regularizations can also keep the full radial gap away from the two opening charts bounded by $C\delta<1$ with arbitrarily small $\delta R^2$.

Choose both smoothing and polynomial approximation to change the compression by less than a quarter of its original boundary margin each. For the energy, segment, trace and far comparisons use tolerances at most $\epsilon^{3/2}$, and for the far comparison at most $\epsilon^{5/2}$. The degree now supplies a parameter with the **full** two-dimensional level exactly one on the analytic obstacle pair. The uniform gap, even parity, star property, single orthogonal crossing and two-phase lower bounds are just as in (G2)–(G3). Since the terminal thickness tends to $D$ on the fixed rectangle and the rest of the chamber has arbitrarily small volume at fixed $L,R$, the symmetric difference still tends to $2abD$. The thin part has not been replaced by additional rooms or openings. In original units use the exact rigid rotation and scaling at the end of the loaded proof.

## 5. Scope of the correction

For this new sequence the error in (G3), the full exposed trace and common-exterior energy error of (G4), and the weak conormal error of (G5) are at most $P(L)e^{-3\sigma L/2}$. For (G5) use exactly the energy estimate in §8 of the loaded proof. Also
\[
                0<\|F_A-F_{T_0A}\|_{L^2(S^2)}
                         \le P(L)e^{-5\sigma L/2}.               \tag{S15}
\]
The exposed trace and (G5) are nonzero at every selected finite stage by the same uniqueness and gluing arguments as there. These inequalities compare fields with coefficient one for the **same** prescribed incident plane on the same obstacles. Neither the new side coefficient nor the chamber eigenfunctions represent any extra incident directions.

The leading obstruction for cap-only controls is thus real but can be removed by a shared monotone side change. This does not settle the existence of an exact geometry. Even at the next step a correction must handle the entire evanescent family, including the higher narrow modes of the actual aperture data. Suppressing the first forcing along one narrow row says nothing by itself about a bounded right inverse on the full space. Also a zero residual in a flat comparison would still leave a finite-radius physical lifting problem. Our choices of $R$ and smoothing accuracy depend on $L$ and involve no compact family of legal shapes.
