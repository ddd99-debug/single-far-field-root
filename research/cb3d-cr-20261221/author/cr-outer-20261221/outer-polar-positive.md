# Positive logarithmic profiles and the true negative root

## PG1. What is tested

Use PR with Theorems B and N of the edge analysis (respectively [edge-turn.md](../cr-edge-20261221/edge-turn.md) and [edge-extension-v2.md](../cr-edge-20261221/edge-extension-v2.md)). Here a matching completion always means a smooth physical completion in that one-chamber problem with the same whole exposed face, using the same unit incident plane. The true exterior, in particular its characteristic coefficients, is fixed by this face and the reflection. Positive meridian coordinates below are scaled as in V. Changing the fixed scale in Theorems B and N does not change the conclusions.

**Theorem PG.**

* In the log-Gaussian version of PR with $L\ge20$ one can arrange the following. For the analytic reference version, **every** match with the given exposed face requires that the entire exposed face already be the analytic reference, regardless of the buried wall under consideration. This assertion does not require the fold of (PR.5). For the finite-angular version there can be no such match.
* With the fold of (PR.5), taking $a_0$ sufficiently small after each seed, one obtains log-Gaussian examples with **no matching completion**. On these examples the radial sections as functions of the angle span infinite-dimensional spaces on **both** short collars, also on every open radial subinterval and restricted to any angular arc of nonempty interior.
* In the square-root version with the same fold one can ensure that the chosen pair does not match. No exclusion of every other completion is claimed here for that version.

These conclusions retain the full physical comparisons of PR. No nonzero pressure reading is prescribed in obtaining them. In particular for the log-Gaussian examples the costs in (PW.10) must grow at every real center. For the square-root examples of the last assertion (PW.9) with $s<3$ must fail at every center. These are actual limitations of these choices of profiles or reference. In the analytic reference version without (PR.5), equality to the reference does not by itself imply a physical match.

## PG2. The positive scalar series before regularization

Fix the log-Gaussian choice. Write $u=e^{-z}$, temporarily using $z$ solely for the covering variable. Take the positive scalar series of the **corrections** of PR2–PR3 or PR5–PR6. In this series replace $U_*$ by $u$ and $T_l$ by $e^{il\theta}$, with all coefficient amplitudes unchanged. Denote the resulting function by
$$
                  F(z,\theta)=\sum_l F_l(z)e^{il\theta}.
$$
No seed or witness term is included. There are no additional Y pulses. We can arrange that each $F_l$ is entire with
$$
         \sum_l e^{d|l|}\sup_{z\in\mathbb C}
                          e^{-2(\Im z)^2}|F_l(z)|<\infty          \tag{PG.1}
$$
for some $d>0$, and $F(x,\theta)\to0$ as real $x\to-\infty$.

Indeed put $t=\log(u/\delta)=-z-\log\delta$. At every given grade the profiles, after extracting their scale and log factors in V2, are finite combinations of
$$
          e^{-t^2-jt}t^k,\qquad e^{jt}\operatorname{erfc}(t)
                                          \quad(j\ge 0\text{ here}).
$$
The indicated nonnegative index requirement concerns the second family only. On $t=p+iq$ the bound in (PG.1) holds with constants depending on the list, independently of the real translation. For the second family use
$$
         |\operatorname{erfc}(p+iq)|
                    \le (2/\sqrt\pi)e^{q^2}\int_p^\infty e^{-v^2}dv .
$$
Each term tends to zero as $p\to+\infty$ on a fixed horizontal strip. Take the corresponding absolute component majorants with any $d$ smaller than the working translated width. At fixed grade their costs are polynomial in the iteration indices, exactly as in PR3 with $q=0$ there for the size of the functions. At increasing grades the single high pulse has $a\ge m-6$ in the bound $C_m\delta^a(1+|\log\delta|)^{C_m}$ per unit angular amplitude, so the new finite constants are allowed before the choice of scale. In particular one may require summably small additional majorants for (PG.1). Deleting angular labels in the preliminary truncations only decreases the corresponding absolute component sums, as in PR6. These bounds prove (PG.1), normal convergence, and the asserted limit by dominated convergence. No uniform bound on the Gram inverses as the grade grows is used.

## PG3. A one-variable uniqueness estimate

For finitely many real angles let $D$ be any linear combination of the corresponding point evaluations. Suppose
$$
                  D H_+(s,\cdot)
                       \quad\text{is analytic through }s=0        \tag{PG.2}
$$
in the actual graph variable $s$. We prove that $DF(z,\cdot)=0$ identically. Here $D$ precedes no pullback to a reference meridian.

In the analytic reference version write $H_0$ for that analytic germ. In the finite-angular version write $H_0$ for the sum of the rotational reference and its initial analytic finite-band scalar in the signed coordinate, **without** the flat positive witness or tangential shifts. In either case for $s=e^{-z}$ we have
$$
    H_+(s,\theta)
        =H_0(s,\theta)+F(z,\theta)+O(e^{-8x^2}),
           \qquad x=\Re z\to+\infty,\quad |\Im z|\le 3\pi.        \tag{PG.3}
$$
All evaluations here use the indicated mark of the logarithmic cover. We justify the error including the physical-argument change. For the reference parameter $u=e^{-\tilde z}$, $X=u/\sqrt2+O(u^3)$ and $R_c=1+O(u)$. Thus on each fixed slightly enlarged horizontal strip
$$
 \log X=-\tilde z-\log\sqrt2+O(u^2),
 \qquad |E_X|\le C e^{-L(\Re\tilde z)^2+O(\Re\tilde z)} .
$$
Consequently $U_*/u-1,\ell,\sigma$ in PR6 and V1 are $O(e^{-15(\Re\tilde z)^2})$ by the square-root formulas (even fixed inverse powers of $|u|$ are allowed). The witness in the finite-angular case has this bound as well. The actual correction scalar is
$$
             \sum_l F_l(-\log U_*) e^{il\theta-|l|\sigma}.
$$
It differs from $F(\tilde z,\theta)$ by $O(e^{-15(\Re\tilde z)^2})$ by (PG.1), Cauchy estimates on slightly larger horizontal strips and the reserved exponential weight to bound the angular factors and their differences. In particular it is bounded. The positive parameter change of V1 is $s=u+\ell P$ with $P$ the total scalar over the corresponding reference, including the bounded additional seed terms when present. As in PR3 invert on smaller sectors on the cover. Then $\tilde z-z=O(e^{-12x^2})$ by the estimate for $\ell$ and division by $u$. The change of height has the factor $1+\ell$. Cauchy bounds for $F$ on strips and the analytic seed bounds now give (PG.3). All end retunings here are those of U in the interior reservoir, so there is no further exterior term.

Set $f(z)=D F(z,\cdot)$ and $p(z)=f(z+2\pi i)-f(z)$. From (PG.1) and (PG.2)–(PG.3),
$$
       |p(z)|\le C e^{3(\Im z)^2}\quad (z\in\mathbb C),
           \qquad |p(x)|\le C e^{-8x^2}\quad (x>0).
$$
Indeed the analytic germ in (PG.2) gives identical values on the two rays for sufficiently small $s$, by continuation in the strip between them. Put $h(z)=e^{5z^2}p(z)$. Its bound $C e^{5(\Re z)^2-2(\Im z)^2}$ is uniform on the right half-plane outside $|\arg z|<\phi$ for any fixed $\arctan\sqrt{5/2}<\phi<\pi/2$. It is also bounded on the positive ray. On $0\le\arg z\le\phi$ apply the maximum principle after multiplying by
$$
                  \exp(-\tau e^{-i\beta\phi/2}z^\beta),
                        \qquad 2<\beta<\pi/\phi,\quad\tau>0 .
$$
The real part of the rotated power is uniformly positive on the unit arc, so the large arcs tend to zero and the same bound holds independently of $\tau$. Let $\tau\downarrow0$ and repeat on the lower sector to see that $h$ is bounded throughout the right half-plane. On the positive ray it is $O(e^{-3x^2})$. Apply (PW.11) to a fixed normalization of $h(1/w)$ on $[\delta,2\delta]$, with $m$ a fixed small multiple of $\delta^{-2}$. This gives zero on an interval of interior centers as $\delta\downarrow0$. Thus $p=0$ identically.

The periodic function $f$ is entire and bounded on a full period strip by (PG.1), hence bounded on the plane. Its constant value is zero by the left-end limit. This proves the claim.

## PG4. Consequences for actual completions and angular rank

For a hypothetical match with **any** buried wall, Theorem N applies as in PR4. The assumptions on the true sector, all exterior logarithms and the two leading coefficients are fixed by the exterior alone. At such a match the positive physical graph is analytic through zero. Use (PG.2) separately for each real angle. Then $F(z,\theta)=0$ for every $z,\theta$, hence each $F_l$ vanishes identically by the Fourier integral. This last step matters because $U_*$ and $\sigma$ in the true series can depend on $\theta$. The actual regularized series is zero as well, since all its coefficients vanish at all positive real arguments. For the analytic reference the positive graph equals the reference, on the whole open arm by its analytic parameterization (or by PR7). For the finite-angular version, (PG.3) and analyticity imply $H_+=H_0$ near zero. This violates Theorem FT on the positive collar. This proves the first assertion.

In the folded analytic reference of PR7 choose real angles with distinct first negative fold values. A linear relation among their positive radial height functions on an open interval extends along the positive collar by real analyticity, giving $D H_+=0$ there. Then $DF=0$ by PG3, so $D H_0$ is flat on the positive real axis by (PG.3). Its analytic germ at zero vanishes. Continue the relation of these **reference** functions along the negative ray to the nearest fold and then repeat the independence proof in PR7. All coefficients must vanish. This proves the asserted infinite-dimensionality on the actual positive collar. The negative statement is PR7. No inference of nonmatching from infinite-dimensionality is made.

## PG5. Using a uniform real negative root instead of a uniform analytic germ

Fix one seed before (PR.5) and all finite initial approximation requirements. Let $a_0\downarrow0$ afterwards, taking $0<\epsilon\le e^{-1/a_0^2}$ as small as necessary for PR5–PR7. We record the following uniformity on this family.

1. On a fixed angular strip and a fixed sector $0<|u|<r_0,\ |\arg u|<\pi/2+\xi$ with $0<\xi<\pi/2$, the **positive references** have common bounds in the norm of (B1) with $|H_+|/|u|^2$. In fact write the axial parameter of the old analytic graph as $X=X(u,\theta)=u/\sqrt2+O(u^3)$. The denominator $X+a_0$ in (PR.5) has modulus $\ge c(|u|+a_0)$ on a slightly larger sector by reducing $r_0$ and the strip, with $c>0$ independent of $a_0$. The perturbation of its meridian variable is $O(\epsilon |u|^6)$ there, with corresponding scaled derivatives. Invert the small change by contraction on disks of a fixed small fraction of $|u|$ on the smaller sector. The same bound holds for the positive graph change. This also gives convergence in the indicated norm to the unfurled seed. On real chart radii, every fixed finite derivative bound, also on smaller angular strips in the translated core, persists by the elementary inverse power losses in $a_0$ absorbed by $\epsilon$. Away from that core use ordinary smooth norms. The negative join in PR5, if needed for the construction, has just the same fixed-order bounds.
2. The **positive corrected faces** can have common bounds on a smaller (B1) product and stay in a common small neighborhood in the low norms of B2–B4. Here and below this need only be arranged on each fixed starting member, with constants allowed to depend on it. We give details to avoid a possible circular dependence of the fold size on the radius provided by B4. Keep the starting index fixed with strict margins for PR5. The angular reserves there and in (PR.6) hold on a common smaller strip by step 1. The low translated form inverses and extraction estimates of AS2 are uniform there by small perturbation, also through the fixed orders needed to start the iteration. Choose the AS4 working width $\kappa>0$ sufficiently small **uniformly** in all sufficiently small $a_0$. Indeed before the fold one uses strict starting residual tolerances and continuity at zero strip width. The folded references converge to this seed also in the required translated chart norms, so these tolerances persist. Take the common width with the same extra initial bandwidth margin as in PR5. The first correction estimates of PR6 depend only on these uniform finite bounds and the fixed low inverse margins. For the positive profiles one may fix a common smaller (B1) product by step 1: $\sigma$ and $U_*/u-1$ are uniformly flat there on shrinking the initial radius, since $X/u=1/\sqrt2+O(u^2)$ uniformly, and $\pi/2+\xi<\pi$ also allows the square-root choice. Thus (PR.2) at order two has uniform constants for this initial grade and product. Its fixed polynomial losses are included when choosing the thresholds in PR3. The physical parameter change is uniformly small and invertible with these bounds. As in PR3, at each further grade one can impose arbitrarily small additional summable changes in this same order-two norm, including the convergence of the preliminary angular deletions. The later scales may depend on $a_0$. One also keeps the prescribed low graph and exterior leading-coefficient neighborhoods, using the corresponding real and translated norms. These choices use no sector meeting the negative ray for a uniform bound. The individual all-order asymptotic constants need not be uniform.

For the order-two assertion in step 2 one may equivalently obtain a uniform bound through order three first and shrink the common sector radius. The initial finite-grade cost through order three is bounded uniformly in $a_0$ after fixing the starting index, by the same polynomial estimate with one extra power of $1/\delta$. Its constant may depend on the chosen strip. The corrections have zero low jets. Thus an arbitrarily small order-two bound on a common sufficiently short sector follows without having to choose an initial index as a function of the reciprocal of the working width. Subsequent grades retain this fixed bound.

Apply B3–B4 to these neighborhoods. We obtain a fixed $r_->0$ such that on $-r_-<u<0$ the true first-phase root $H_-(u,\theta)$ in (B4) exists and is real analytic. This uses precisely the low uniformity statement in B4: the continued leading remainder in (B3), its scaled derivatives and the strictly positive first phase suffice for the simple root, after the energy and analytic turns of B3. The tilt, sectors, translated inverse bounds, real smooth low norms and the order-two holomorphic graph bound used there have just been kept uniform. There is no need to keep a common radius of analytic continuation **through** zero in Theorem N. For the log-Gaussian matching test, by PG4 it even suffices to use step 1 for this interval, since the entire exterior of a hypothetical match is that of the analytic reference.

For the log-Gaussian version assume any match. Its actual buried arm agrees near zero with $H_-$ by B4 and with the continuation of the analytic reference by Theorem N and PG4. For the square-root version assume a match for the chosen geometry. Its actual buried arm agrees near zero with $H_-$ by B4. The latter geometry has on its inner collar the folded analytic reference plus the uncut negative correction expression of PR7. This expression for the correction continues analytically in $s=-u$ through every positive $s$ in the short interval, by the convergent profile series without the cutoff. In both cases take a real angle and the first fold $u_*(\theta)$ in PR7. It lies in $(-r_-,0)$ once $a_0$ is small enough. In using the fixed-$a_0$ expansion of PR7 decrease $\epsilon$ for each $a_0$ to ensure, for instance, $|u_*|\le 3a_0$. The equality of the real analytic expressions near zero continues along the real interval from zero down to $u_*$. It would make the square-root singularity of the reference at $u_*$ removable by subtracting an analytic correction from the analytic $H_-$. This contradicts PR7.

This proof uses no continuation of a remote smooth cutoff. The initial equality near zero comes from the actual waves, and continuation along that interval uses two auxiliary analytic expressions for the same germ. The uniform interval belongs to the physical exterior first-phase root. In particular no assertion on the unknown length or geometry of an alternative buried wall is needed. This finishes Theorem PG.
