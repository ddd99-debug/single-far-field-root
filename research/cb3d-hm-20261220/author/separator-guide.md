# Guide to the gate and separator author notes

These files are author-side mathematical work in the hidden-chamber mirror stage. They contain no terminal verification verdict, no field identification in the hidden component and no completed CB answer.

## Independent checks of the main author arguments

* **gate-check.md** checks gate-power.md with (G5) and throat-geometry.md, including the completed exterior, limiting Poisson traces, two half-space zero traces, dyadic scale propagation, the lower-end testing and actual outgoing transposition. I find no structural gap. The conormal norm on scaled dyadic annuli can be bounded by $C S^{m+1/2}$ in the notation there.
* **separator-check.md** checks the rank-two differential calculation, several-center real zero patch argument, full angular tail, moving center groups and sign transfer of separator-ax.md and separator-sign.md. I find no structural gap. The rank argument uses tensor extension of the algebraic differential space before contracting against the analytic derivations.

## Capacity bounds

Use the selection in separator.md and $S=K\cup Z$. Here $K$ is common material, $Z$ the extra cut, $b=\operatorname{cap}_N Z$, and $\alpha=\alpha(S)$ the distributed capacity from the main file. No angular truncation of the physical column is assumed.

1. **separator-cubic.md** uses the main (B3) at finite covering number, hence the genuine plane-wave optical and real-center results. For arbitrary $Z$ the second-level error costs $C b$. For planar $Z$ with omitted regions avoiding the plane the error is $C b^3$. Local exterior supporting balls give the cubic rate as well, and uniform porosity an intermediate exponent. For mirror-exchanged halves the second-level tests work on each copy separately and in both parities of the full hidden fluid. These estimates concern upper bounds on levels and actual opposite-sign Rayleigh tests.
2. **separator-window.md** uses only (CW3) from separator.md §§2–3, derived with the supremum of the selection. It does **not** use (B3). For planar $Z$ and small $\alpha,b$, a cutoff of the actual complex total on one omitted side has an energy window of width $C b^3$ containing at least half its squared mass. The same function works on every containing open hidden region. The mirror case yields a level in each parity. Also $M\ge c/(\alpha b)$ for the genuine maximum. Under the finite-cover hypotheses the two selected signs separately have the same spectral windows on their respective open sign domains. The latter do not give two near levels on the unsplit chamber.
3. **separator-distributed.md** removes the global small-capacity assumption on $Z$. For $d$ the largest local aperture capacity and $\alpha_Z,\tau_Z$ the distributed parameters of $Z$, the genuine mass window costs
$$
   C\min\{d^3+d^2\alpha\tau_Z,\ (d^5\alpha^2\alpha_Z)^{1/3}\}
                  \le C\alpha^{8/3}.
$$
Only small $\alpha$ is needed. The proof uses the actual localized mass, a thin-slab estimate in the low spectral subspace, and a matched spatial weight on the commutator. This also gives $M\ge c/(\alpha d)$.

## Area and rank bounds for the mirror chamber

Use $s=\sqrt{|I|}$, where $I$ is the actual planar aperture. For the shrinking tangent housing, $\epsilon$ is the containing radius in gate-spectrum.md, with $s\le\sqrt\pi\epsilon$. The following require the mixed Neumann description and the regular chamber geometry specified in separator-area.md. In the rank assertions the hypotheses of gate-spectrum.md are needed, including its estimates for **every** projected phase and the genuine containment $MC\subset D_-$.

1. **separator-area.md** uses a radial mean inequality across the true mixed opening. The negative half contributes strictly less than the whole ball and the upper comparison uses the actual planar trace and the mass of its Yukawa Poisson extension. Under small $\alpha$ and small $s$ it gives a $C s^3$ window, even without small total capacity. For a tangent housing as in gate-spectrum.md there is rank at least two on $C$ and in **each** mirror parity of $H$ in the intersection of the $C s^3$ and $o(\epsilon^3)$ windows. Hence at least four dimensions on $H$. In component formulations take the union of whole hidden components in that file and extend by zero over the other components.
2. **separator-phase.md** gives at least one level at distance $o(s^3)$ on $C$ and in each parity on $H$ under the tangent-housing assumptions, even if $s$ is smaller than every power of $\epsilon$. The projected chamber moment selects one real phase. The signed mixed energy identity and an absolute radial Kato test avoid dividing an uncontrolled error by $s$.
3. **separator-powers.md** yields both dimensions at distance $o(s^3)$ on $C$ and in each parity if $s\ge c\epsilon^p$ for any fixed $p,c>0$. A hypothetical phase with aperture amplitude at least $c_0s$ after chamber normalization forces $s=o(\epsilon^p)$ for every fixed $p$. The scarce bad-annulus argument gives a superpolynomially small opposite sign at the intermediate scale and an actual reflection energy test. The remaining second little-oh area dimension is open when the area decays faster than every power.

The mirror windows here include the $J$-even restriction when imposed. They are necessary conditions on a match, with no construction of a resonant shape or claim that multiple resonances are forbidden. The main shrinking neck example already has the distinct geometric and resolvent exclusions proved in the main directory.
