# Where the physical exclusion stopped

Author's calculations and failure record. These comparisons are not a separate independent verification. All assertions of reviewed status refer to the particular version and scope in status.json. Use the hypotheses at the end of review-physical, and the symbols $a,C,F,D,H(t),b(t)$ of review-jet. In particular F below is the angular coefficient, f the true scattered amplitude. The common axis is the z axis. No source below is a second incident experiment.

## Two final tests of the same missing sign

Let $h_t=e^{-ikt}G_t$ for $t\in I_A$, so $(P[h_t],V[h_t])=(1,b(t))$ and $\mathcal B(h_t,h_t)=0$. For a regular test g write $\tau_g(t)=\mathcal B(g,h_t)$ and $w_g=g-P[g]h_t$. Define
\[
 \begin{split}
 \mathscr D_t(g)={}&-\mathcal B(g,g)+2\Re(\overline{P[g]}\tau_g)
       - \frac{C}{D}|\tau_g|^2\\
 &-\frac{D}{H(t)}
 \left|V[g]-b(t)P[g]-\frac{F-Cb(t)}D\tau_g\right|^2 .          \tag{A}
 \end{split}
\]
This is exactly the deficit of (15), using first-slot linearity. The volume expression for its first term is $2\int_M \rho s\,\mathcal L_4 |g|^2$ when g is smooth. On a match these deficits must be nonnegative, and the outgoing trace relation of review-graph gives a positive margin measured in the full angular norm, with a configuration-dependent constant. In particular it suffices for exclusion to force $\mathscr D_t(g)\le0$ for one t and one test with nonzero $w_g$ trace. There is **no proof of that implication from the pure incidence**. The alternative of forcing zero infimum after division by $\|\mu_{w_g}\|_{H^{-1}}^2$ on the outgoing trace relation has not been proved either.

### First substitution

The physical plane belongs to the outgoing *trace* relation because $p-U_A$ has trace p on both walls. For $g=p$ one gets
\[
 -2\Re(\overline{f(-1)}\tau_p)>
 \frac CD|\tau_p|^2+
 \frac D{H(t)}
 \left|-\overline{f(1)}+b(t)f(-1)
       -\frac{F-Cb(t)}D\tau_p\right|^2.                        \tag{B}
\]
Indeed $P[p]=-f(-1), V[p]=-\overline{f(1)}$ and the plane and source measures are independent. When $C\ge0$ this requires the curve $\tau_p(I_A)$ to lie strictly in one open half-plane with orientation prescribed by $f(-1)$. There is no orientation of this half-plane independent of the actual backward amplitude. With $r=r_t,\ \zeta=(z-t)/r$, direct use of $\Delta_2(\rho T)=\rho\mathcal L_4 T$ gives
\[
 \tau_p =2\int_M \rho s\, e^{ik(z+t-r)}
 \left\{r^{-3}+2k^2(1-\zeta)/r+ik(1+2\zeta)/r^2\right\}.
\]
The positive real part inside braces does not control its real projection after the displayed oscillation and the backward phase. Likewise in (16) the factor $(1+\zeta)(1-4\zeta)$ changes sign. For instance at $\zeta=0$ the I kernel is positive, while for $\zeta=1/2$ and $kr>1$ it is negative. This is a sign check on the kernel, not a choice of a physical s. The strict estimates bound the permitted oscillation of the same Z and its derivative. The optical norm supplies no demonstrated opposite inequality for these integrals. For $C<0$ dropping the signed first term on the right of (B) is invalid.

### Second substitution

Use the full regular sine wave
\[
 Z_3(x)=-\frac{ik}{2\pi}\int_{\mathbb S^2} f(\omega_z)e^{ik\omega\cdot x}\,d\omega .
\]
It restricts to Z on the axis. The test $r_0=\bar p-\overline{Z_3}$ here denotes a function, unrelated to the ratio bound in Part II. It has the outgoing traces of $S_A^+\bar q_A$ on both walls. Indeed $Z_3=S_A^+q_A-S_A^-q_A$ globally, and $S_A^+q_A=p$ on both walls. Therefore
\[
 P[r_0]=-\overline{f(1)},\qquad
 V[r_0]=-\overline{f(-1)}+ik\int_{-1}^1\overline{f(\mu)f(-\mu)}\,d\mu.
\]
The first equality also follows by symmetry of the A single layer. Equivalently use $P[\bar p]=-f(1)$ and $P[\overline{Z_3}]=-ik\int |f|^2$ with the optical theorem. Thus
\[
 z_0=\overline{f(1)}p-f(-1)r_0
\]
is a genuine outgoing trace combination with $P[z_0]=0$. It need not be assumed to have nonzero trace. For nonzero trace (A) gives the necessary strict comparison
\[
 2\int_M\rho s\,\mathcal L_4 |z_0|^2 >
   \frac CD|\tau_{z_0}|^2+
   \frac D{H(t)}
     \left|V[z_0]-\frac{F-Cb}D\tau_{z_0}\right|^2.                \tag{C}
\]
For zero trace it is an equality of zeros and gives no exclusion. Expanding the left side retains the phase of $\mathcal B(p,\bar p)$, the mixed plane–band terms and the full two-variable angular kernel paired with the Fourier density of $Z_3$. The optical identity controls an unweighted squared norm of f. The positive average (17) controls a weighted **diagonal** of the angular kernel. Neither calculation bounds these off-diagonal complex terms in the direction needed to violate (C). Replacing them by the diagonal would change the quadratic form. This returns to precisely the missing nonpositive direction in (A). No additional physical sign emerged from the second substitution. Exploration was stopped under the two-return rule.

## Scope of the other failed shortcuts

* The jump of each primitive is generally nonzero. Removing the atom or dropping the term with the source's conormal in Green's formula changes the zeroth moment and the mixed pairing. The signed orientation used to order the shell has no radiation interpretation when it conjugates the physical total. Taking the opposite plane for the second outgoing layer loses the nonzero band Z.
* A single long wall can have arbitrarily large algebraic positive correction at fixed first moments on abstract measures. For $h>\pi/2$ take the moment-preserving interpolant of Lemma 5 with $X=Y=0$, $m\ne0$ and scale m. It has positive energy $-\cos h\,|m|^2/(2(\sin h-h\cos h))$. At $h=\pi/2$ fix $X\ne0$, so the energy contains a free linear term in m. This does not assign arbitrary values to a true pressure layer. The rank-one and determinant arguments eliminate the extra moment from inequalities, without constructing a new physical pressure.
* The compactness argument for (11) reconstructs at most a member of a closed band ball, not the stipulated entire function with its true far density. In particular meeting finitely many samples or the closed disks is not sufficient. The angular bound originally submitted as review-cap had a factor-of-two error. Its false bound tends to 2 as the ratio tends to 1. The corrected version review-capv2 uses $E/(2|T|)$ and one quarter of the original squared cost. The first draft and its negative report are retained.
* Two source intervals give a trace approximation mechanism even after the pure longitudinal differential multiplier is used. It concerns auxiliary test functions. The resulting endpoint approximation cannot be imported into the interior-only family: exterior sources in the second interval need not belong to the outgoing trace relation. The positive margin on that relation has no established lower bound uniform over geometries. It is not an automatic contradiction to an infimum over a larger space.
* N145 used a zero inner trace in (5) and allowed an auxiliary potential in a different calculation. Here both traces occur and every shell equation for the physical problem is the unmodified three-dimensional Helmholtz equation. N225 has a true doublet without a match and permits accurate bulk approximations. The structural calculation alone does not single out the unit plane. R998 changes the incident field and the spectral position. For an added nonzero axial entire Herglotz correction H, the interior first moment is $p+H$ and the normalized derivative includes $\partial_t(e^{-ikt}H(0,t))$. If this vanished on an open interval, axial continuation would force H to be a multiple of p, impossible for a nonzero smooth angular density. Its power relation is not the unit-plane optical formula used here.

No example in these tests realizes a second physical obstacle or arbitrarily changes the prescribed incidence. There is no additional claim for a higher spectral position, a detached torus, or crossing walls.
