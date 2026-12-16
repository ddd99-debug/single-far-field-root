# NWC33-08. Angular quadratic tests and an exact check on the real mixed pair

This note gives a countertest and a distinction on the characteristic family, under an explicit continuation hypothesis used for that test. It does not impose this hypothesis on the general problem. Keep the sole original plane $p$ in the objective throughout.

Let $M(\omega)$ be a continuous real symmetric uniformly positive definite matrix on the angular sphere. Define
\[
 \mathcal D_M(g)=\int_{\mathbb R^3}
    \nabla(\bar p g)^* M(\hat x)\nabla(\bar p g)\,dx,\qquad
 C_M=\inf_{v=1\ {\rm on}\ B_1}\int_{\mathbb R^3}
    \nabla v^* M(\hat x)\nabla v\,dx
\]
where $\bar p g,v\in\dot H^1$, and equality to one is a.e. throughout the ball. Choose the origin as in NWC33-05. Denote by $K_M(T)$ the least $\mathcal D_M(g)$ with (2) of NWC33-04 on $f_T=p+g$, equivalently the squared dual wave cost with this energy. Then $0<C_M<\infty$ by uniform ellipticity. Use
\[
 \begin{split}
 L_M(\eta)&=4\pi^2\int_{S^2}(\theta-d)^t
 \big[M(-\theta)|\eta(\theta)|^2+
      M(\theta)|l(\eta)(\theta)|^2\big](\theta-d)d\theta,\\
 L_M^*&=\inf_{\eta\in\mathcal H} L_M(\eta).
 \end{split}
\]
The reference origin changes angular amplitudes by unit phases. The same fixed physical phase is included in $\delta_d$ when shifting coordinates, or one can compensate the common phase in every field.

For the test assume the following property of the relevant shell space. Every member is the restriction of an actual field on $G_A$ with an incident density equal to a **finite** sum of atoms plus an $L^2$ angular density, and the usual outgoing correction on $A$. This property is used only in the lower bound. It suffices in the axial problem to use it for the axial eigenspace if one first averages every minimizer by rotations about the given axis, in which case the metric and chosen center must respect that symmetry. The applications below use the full space without this qualification.

Under the property,
\[
          \lim_{T\to\infty}\frac{K_M(T)}T
                 =\frac{C_M L_M^*}{C_M+L_M^*},                        \tag{1}
\]
with value $C_M$ at infinite $L_M^*$. The right side is an upper bound on the limsup with no continuation hypothesis. For $M=I$ this is the sharp form of the capacity estimate in NWC33-06. For $M$ fixed the minimum in the finite case is attained: the direction space of $\mathcal H$ is finite dimensional as in NWC33-03, and the first term of $L_M$ is a positive definite squared norm on it.

## Upper bound

Use NWC33-06's test with the unit ball potential replaced by an energy minimizer for $C_M$ rescaled to radius $R=T+C$. Existence follows by orthogonal projection on the closed affine constraint. Its gradient energy is $R C_M$ by homogeneity of the angular weight. Its contribution to the shell $R<r<R+1$ is $o(R)$ by absolute continuity for the unit scale minimizer. For any actual correction $\eta$ the remodulated far gradient contributes $T L_M(\eta)+o(T)$, by the same two-sign aperture expansion and $L^2$ approximation as NWC33-03. For complex coefficient $c$, the resulting upper estimate is $C_M|1-c|^2+|c|^2L_M(\eta)$ after division by $T$. Minimize in $c,\eta$, also using $c=0$ without a correction.

## The macroscopic limit of a minimizing correction

Apply NWC33-04 and 05 with the sublinear margin to a minimizing $g_T$, on a lower-limit subsequence. Use NWC33-06 with the actual energy of these corrections in place of its minimizing isotropic value: its proof gives the bounds on $D_{\lfloor a_1T\rfloor}(\phi_T)$ and $\|\phi_T\|$ from any isotropic energy bounded by $O(T)$, as here. Pass to a convergent subsequence $\phi_T\to\phi$.

Under the assumed continuation property choose extensions for a basis and use linear combinations. These are unique by continuation, outgoing uniqueness for an entire wave, and injectivity of the Fourier transform of a finite measure. All incident measures thus have their atomic parts on one fixed finite set and their $L^2$ parts in one finite-dimensional space. The extension of $\phi$ has no incident atom except possibly $c\delta_d$. Indeed every fixed partial sum of $D_M(\phi)$ in (2) of NWC33-06 is bounded independently of the partial sum, so $(\omega+d)b^-(\phi)$ is $L^2$ in each component by harmonic completeness. By spherical stationary phase with fixed harmonic tests the incident measure contributes to $b^-$ its reflection times $2\pi i/k$, while the scattered field contributes nothing there. Thus any other atom is impossible.

Set $q_T(y)=(\bar p g_T)(Ty)$ and $\widetilde q_T(y)=(\bar p\,\widetilde g_T)(Ty)$, with the free filter of NWC33-06. They have the same weak limit $q$ in $\dot H^1$, on a subsequence. In fact the operator on these scaled functions has Fourier multiplier $J_T(|kd+\xi/T|)$, bounded by $1+o(1)$ and tending to one at each fixed $\xi$. The latter follows from the sinc formula and polynomial estimate of NWC33-04 with $\gamma=4/5$, $\epsilon=6/25$. The convergence on each fixed test is strong by dominated convergence.

We claim $q=c-1$ throughout the unit ball. On any closed subannulus of $0<|y|<1$, (4) of NWC33-06 gives $1+\widetilde q_T(y)=\bar p(Ty)U_T(Ty)$. Test against a fixed radial test times a fixed harmonic. For the $U_T$ pairing one may replace the test times the plane by harmonics of degree at most $a_2 T$ with exponentially small error, by Taylor expansion as in NWC33-06. The needed scaled $L^2$ bound follows by Sobolev. Replace the coefficients of $U_T$ by the coefficients of the actual extension of $\phi_T$ using NWC33-05, and undo the Taylor truncation, now with bounded amplitudes in the finite basis. Each $L^2$ incident density and each scattered tail contributes $o(1)$ in scaled $L^2$ by the ball estimate of NWC33-02 or the outgoing expansion. The fixed other atoms oscillate away, and the coefficient at $d$ tends to $c$. This proves the claim. Weak lower semicontinuity outside the unit ball therefore charges at least $|1-c|^2 C_M$ to the limit of $K_M(T)/T$ from that region alone.

## The separate inner energy of the two radiation profiles

Let $\mathcal A=\{a<|y|<b\}$ with $0<a<b<1$. Put $D=\nabla-ikd$. On this annulus use $U_T=p+\widetilde g_T$ as before. In scaled variables the operator on gradients is a contraction up to $o(1)$ and has propagation at most $T^{-1/5}$. Thus for each fixed slightly larger annulus $\mathcal A'$ with closure inside the unit ball,
\[
 \|T D U_T(T\cdot)\|_{L^2_M(\mathcal A)}
     \le \|\nabla q_T\|_{L^2_M(\mathcal A')}+o(1).                      \tag{2}
\]
Here scalar unit phases are immaterial. To justify the weighted bound, localize the input gradient to $\mathcal A'$ by propagation. The commutator of the filter with the bounded matrix function $M^{1/2}(\hat y)$ between these annuli tends to zero in operator norm. Partition into cubes of side the propagation radius. Only boundedly many neighboring blocks couple to each output cube. On each block subtract the matrix value at the center of the output cube on both sides, using uniform continuity and the unweighted operator norm. Squaring and summing proves the claim.

The two weak limits of $T D U_T(Ty)$ after multiplication by $e^{-i\sigma kT|y|}$, $\sigma=\pm1$, are
\[
                W_\sigma(y)=\frac{ik}{|y|}
                           (\sigma\hat y-d)\,b^\sigma(\phi,\hat y).
\]
Indeed on every fixed angular test the differentiated coefficient estimate in NWC33-06 applies. Each harmonic has an exact two-sign Hankel expansion with coefficients converging by $\phi_T\to\phi$, hence the other oscillation disappears weakly. Density and (2) give the claim throughout the weighted space. The two modulations are asymptotically orthogonal on fixed tests by Riemann–Lebesgue. Testing against their sum remodulated gives a lower bound on the squared limiting norm by the sum of the two squared norms.

If $c\ne0$ the extension of $\phi$ divided by $c$ is a genuine corrected match with density $\eta\in\mathcal H$. The atom of the free plane is killed by the displayed gradient factors. The two remaining amplitudes are $c$ times $2\pi i\eta(-\omega)/k$ and $2\pi l(\eta)(\omega)/(ik)$, respectively. Consequently the charge from $\mathcal A'$ is at least $(b-a)|c|^2 L_M(\eta)$. Let $a\downarrow0,\ b\uparrow1$ and add the disjoint exterior capacity charge. For $c=0$ that charge already suffices. This proves (1).

## The physical R998 check and the unproved general step

In R998 the real axial shell eigenspace is exactly two-dimensional. Its complexification is spanned by the actual corrected total and its conjugate: a proportionality would extend into the whole fluid, contradicting the distinct atoms at $d$ and $-d$. Conjugation gives an actual corrected incident field with atom at $-d$, as in R998. Thus for axial tests the hypothesis holds. If there are extra nonaxial modes, use rotations to average at a center on the symmetry axis and take rotationally equivariant $M$. The inner body in that construction is close to a ball and contains such a center, so NWC33-05 applies there. The preceding proof then uses just the two axial modes. In the isotropic or equivariant case averaging is a contraction since the wave and energy commute with the rotations. The minimum can also use axial densities by the same averaging and convexity. The axial amendment at the atom $d$ is unique even among $L^2$ densities by the span and injectivity argument.

Take
\[
 M_\varepsilon(\omega)=\varepsilon I+
    |\omega-d|^2 I-(\omega-d)\otimes(\omega-d),\quad \varepsilon>0 .
\]
For the pure plane the upper estimate has $L_{M_\varepsilon}(0)=\varepsilon L_I(0)$. For the actual R998 mixed pair the unique axial density $h$ gives
\[
 L_{M_\varepsilon}(h)\ge
             16\pi^2\int (1-(\theta\cdot d)^2)|h(\theta)|^2\,d\theta>0 ,
\]
by the incoming amplitude alone. For sufficiently small fixed $\varepsilon$ this exceeds the pure upper test computed with the true pure scattered field of $A$. Since $C_{M_\varepsilon}>0$ and $L\mapsto C_{M_\varepsilon} L/(C_{M_\varepsilon}+L)$ is strictly increasing, the characteristic wave costs strictly distinguish this countertest. There is no uniform ellipticity asserted in the limit $\varepsilon\downarrow0$.

The general problem does not grant the stated extension property. The finite-dimensional shell can contain additional Cauchy data with no controlled angular continuation. NWC33-05 only continues each finite radial list. In particular an unbounded angular transfer acting on $\phi_T-\phi\to0$ cannot be discarded at degrees proportional to $T$. Nor does (1), where proved, force a strictly positive incoming correction in an arbitrary geometry.
