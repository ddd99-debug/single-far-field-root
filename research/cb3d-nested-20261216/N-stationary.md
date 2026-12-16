# N283. Analytic stationary density and mixing for the active Green correspondence

Use the finite annular correspondence of N281 with $\lambda>1$. Upon a boundary start choose each of its $d$ outputs with probability $1/d$, counting with multiplicity. From an interior output use its disk Poisson measure on the circle, and from a boundary output use the point itself. Denote by $P$ the resulting operator on functions of the starting angle. This probability construction is auxiliary, in particular interior outputs are ordinary stops in the real mathematical problem. Take normalized length measure. Null sets of inputs or outputs do not matter by N281.

There is a unique stationary probability among absolutely continuous probabilities. Its density $w$ is nonnegative real analytic and positive a.e. On $L^1$ densities $P^*$ is mixing in norm:
\[
                  (P^*)^n v\longrightarrow w\int v .
\]
The dynamics that is killed at the first ordinary stop dies almost surely if the stopping probability is positive on a positive-length set. If instead there are only circle outputs almost everywhere, one obtains a genuine stationary expanding random itinerary, with each of the $d$ choices used with equal probability and the same equivalent angular measure at every step. These conclusions require no differentiability of any boundary branch. They use only the actual finite expanding alternative if invoked for NNT42.

## Proof

The positive adjoint preserves masses and contracts $L^1$. For an analytic Laurent polynomial density $v$, and integer $m\ge1$, use
\[
  P(\zeta^m)(x)=d^{-1}\sum_j y_j(x)^m
\]
in radial boundary values. The right hand side is holomorphic in the annulus, bounded by $|x|^{\lambda m}$ regardless of branching. Move the integral against $v(x)dx/(2\pi i x)$ to $|x|=e^{-s}$ with $0<s<\delta$. The resulting $(-m)$-th Fourier coefficient of $P^*v$ is bounded by $e^{-\lambda sm}\sup_{|x|=e^{-s}}|v|$. The opposite coefficient uses the reflected density or complex conjugation. The same calculation holds for analytic densities on a closed symmetric strip of width $s$, by continuity from smaller widths.

In particular for any fixed $0<s<\delta$, iterates of a polynomial are uniformly bounded on that closed strip. In detail let $A_n$ be the sup there. Each Fourier coefficient on the circle is bounded by $\|v\|_1$, and the tail $|m|>M$ in strip norm at the next iterate is bounded by $2\sum_{m>M} e^{-(\lambda-1)sm} A_n$. Take $M$ so this factor is below $1/2$. The remaining contribution is bounded by $(2M+1)e^{Ms}\|v\|_1$. Moreover the iterates after the first are bounded on any fixed strip of width strictly between $s$ and $\lambda s$. Thus every polynomial has relatively compact orbit in $L^1$, as does every $L^1$ density by contraction and approximation. Cesàro limits for the initial constant one supply a probability $w$ analytic across the circle. It is positive a.e. since it is nonnegative with integral one.

For a mean-zero real polynomial $v$, take a subsequential limit $b$ of its iterates. It is analytic as are all its forward limits, and all $\|(P^*)^j b\|_1$ equal the same limiting norm. If this is positive, put $b_j=(P^*)^j b$. Its positive and negative sets $E_j,E_j^c$ both have positive measure and are unions of finitely many arcs up to null sets. By equality in total variation almost every transition from $E_j$ lands in $E_{j+1}$, and from $E_j^c$ in $E_{j+1}^c$. There can be no positive-measure ordinary stops since a Poisson law is equivalent to full length. Consequently every output from almost every input belongs to the indicated next set. The stationary masses of $E_j$ are constant by stationarity.

Here is a uniform exclusion of this moving partition. The family of all $b_j$ is relatively compact on a fixed closed narrower analytic strip, and its limits have the same nonzero norm and mean zero. Thus the lengths of both signs are bounded below independently of $j$ (also immediate from the common sup bound). Let $u_j$ be the zero-inner annular harmonic extension of $1_{E_j^c}$ as in N281. The same proof gives
\[
                    \max_i u_{j+1}(y_i(x))\le u_j(x).
\]
On any one fixed circle $t=t_0$ in the annulus the infima of $u_j$ have a uniform positive lower bound by positivity and compactness of its outer harmonic measure kernel. Therefore the nonempty outer sublevels $V_j$ of N281 at a common small height have all outputs in $V_{j+1}$. This contradicts expansion. This proves norm decay for mean-zero polynomials, then by approximation and contraction for all mean-zero densities. Applying this to $v-w\int v$ proves the claim, including uniqueness.

Finally let $P_0$ keep only boundary outputs, dropping the mass of all stops. The limit $f=\lim P_0^n1$ exists, $0\le f\le1$ and $f=P_0 f\le P f$. Stationarity and equivalence imply $P f=f$ almost everywhere. Norm mixing on densities makes $f$ constant a.e., and this constant must be zero when there is a positive stopping mass. Thus the first stop is finite almost surely for a.e. start. This describes actual finite angular itineraries up to the stopping time. It does not identify all projected terminal paths or assert any smoothness of their physical positions.
