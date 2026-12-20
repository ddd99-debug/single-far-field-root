# The first obstruction after fitting real walls near both points of the axis

HM author proof and floating experiments. Use rings.md with $J$-even densities and $k=1$, and a true graph pair $x=f(u),g(u)$ over the opening. In particular $0<f(0)<g(0)$; they need not be extrema on their respective walls. Besides the prescribed two circles (S2), there must be two positive zeros on the $x$ axis. These conditions link the real shape to the same densities used for all azimuths. We analyze simple axial zeros ($U_x\ne0$). No such nondegeneracy is assumed in (S8) or the four-ring obstruction.

## 1. A recurrence with unalterable low angular rows

Write $s=z+iy,\ t=z-iy$ and $x=h+\delta$ where $h$ is one of the two axial heights. Use both heights at once, with all products of pairs understood componentwise unless a matrix is displayed. The graph displacement $\delta=\sum_{i+j>0}d_{ij}s^i t^j$ must have $d_{ij}=d_{ji}$ real by reality and $J$ symmetry. These are first just formal Taylor series. The function $U$ is analytic there. If the axial derivative is nonzero, one real projection of $U$ determines an analytic graph by the implicit function theorem, so matching all orders is sufficient for the local zero trace on that graph. The checks below are necessary finite rows.

In each ring contribution the squared distance at angle $\psi$ is
$$
      h^2+c^2+2h\delta+\delta^2+st-c(se^{-i\psi}+te^{i\psi}).
$$
Put $g(v)=e^{i\sqrt v}/\sqrt v$ and $g_j(v)=g^{(j)}(v)/j!$. It satisfies $4v g''+6g'+g=0$. Thus
$$
      4v(j+2)(j+1)g_{j+2}=-(4j+6)(j+1)g_{j+1}-g_j .
$$
The coefficient of $\delta^k s^i t^j$ before substitution from this carrier is the corresponding multinomial coefficient in the Taylor expansion times $\lambda_{c,|i-j|}$. Explicitly sum over $0\le l\le\min(i,j),0\le q\le\lfloor k/2\rfloor$, with $n=k+i+j-q-l$, the terms
$$
   g_n(h^2+c^2)\frac{n!(2h)^{k-2q}(-c)^{i+j-2l}}
    {q!\,l!\,(k-2q)!\,(i-l)!\,(j-l)!}\,\lambda_{c,|i-j|}.
$$
The incident contribution is $e^{i(s+t)/2}$. This computes the array $P_{kij}$ of pairs of coefficients used in ring_poles.py.

With six carriers let $b_m+B_m p_m$ denote the vector of coefficients after solving the four complex rows (S2) with two free complex amplitudes $p_m$. These symbols are local to this calculation and do not change the incident wave. We use the four outermost columns, two at each end, for the solves whenever those columns are invertible. The order-zero axial equations give two complex linear conditions on $p_0$. For the next two degrees set $d=(f_z(0),g_z(0))$, $e=U_x$ evaluated on the axis at the two heights. All $y$ slopes vanish. Then
$$
  U_z=-e d,\qquad
      \Im\frac{(d^2-1)U_{xx}+2d U_{xz}}{e}=0 .                     \tag{S10}
$$
Indeed these are the first graph derivative and the trace of its Hessian, using the equation to replace $\Delta_u U$ at each zero. The second relation omits only the real trace of the graph Hessian. In particular modes of order two cannot help it. All first-$z$ derivatives appearing use only $m=1$, and all pure $x$ derivatives only $m=0$. Solve the first equation for $p_1$ as an affine function of the real pair $d$, then the second is a pair of real quadratics for those slopes. Multiple roots or singular matrices require separate consideration. A search from a few slope seeds does not exhaust those possibilities.

After requiring the $st$ row, at each $n\ge2$ solve the $s^n$ row for $p_n$ in terms of two real $d_{n0}$. Indeed only the new pair $p_n$ and the real terms $e d_{n0}$ enter beyond previous orders. The new $p_n$ occurs through the pure $s^n$ field coefficient with a two-by-two complex coefficient matrix. Write $K'_n$ for its axial derivative at the two heights with the source coefficients held fixed. In the $s^n t$ coefficient the new terms are exactly
$$
       d_{01} K'_n p_n+(2d_{01} P_{200}+P_{101})d_{n0}
                             +e d_{n1}.
$$
Here $P_{101}$ denotes the coefficient of $\delta t$. Count only the part linear in the new free pair in the first term. The remaining contributions are obtained by setting $p_n=0$ and $d_{n0}=d_{n1}=0$. Divide by $e$ and take imaginary parts, giving two real linear equations for $d_{n0}$. If invertible, recover this real pair and $p_n$. The real parts determine $d_{n1}$.

All remaining coefficients with $i\ge j\ge2,\ i+j=n+1$ must now have zero imaginary part after division by $e$, when $d_{ij}$ is omitted. If so the real part gives $d_{ij}$ with a minus sign. They use no future angular freedom, since each density at order $m$ enters with $s$ or $t$ exponent at least $m$. The first of these two-wall obstructions is the pair at $(i,j)=(2,2)$. A later coefficient cannot repair it. This is a local test at the axis, separate from the radial order-four condition at a circle,
$$
            \Im\left[\bar A\left(F_{rrrr}+A_{\phi\phi}/R^2\right)\right]=0 ,
                                                                    \tag{S11}
$$
on the set $A\ne0$ of (S3). For (S11) insert the real graph in $U=F-x^2 L F/2+x^4 L^2F/24+\cdots$, $L=\partial_r^2+r^{-1}\partial_r+1+r^{-2}\partial_\phi^2$. At fourth order the terms involving $F_{rrrr}$ and $A_{\phi\phi}/R^2$ have equal coefficients $-1/6$, and the rest are real multiples of $A$ by (S3).

## 2. Coupling the fitted poles to the disk and to the true plane

For any prefix of the densities fixed as above evaluate its contribution to $I+\gamma D$ in (S6)–(S8) of ring-price.md. For each further mode compute the Hermitian quadratic in the two free complex entries of $p_m$, including the affine shift from the incident Cauchy rows. With augmented vector $(1,p_m)$ and matrix $H_m$, write $C_m$ for the free block. At positive definite $C_m$ the minimum equals
$$
       H_{00}-(H_{01},H_{02})C_m^{-1}(H_{10},H_{20})^\top .
$$
Terms for $m>0$ have weight two by $J$ symmetry. The lower bound for the remaining sum needs (S8) with effective constants for any certified numerical exclusion. No zero row turns a constrained minimum of this relaxed quadratic into the true boundary matching problem.

## 3. Reproduction and measured failures

These computations are floating diagnostics. The separate five-carrier calculation in rooms-rings.md is a ball-arithmetic argument. Use ring_run.py to regenerate ring_observations.jsonl and ring_levels.py for ring_levels.jsonl. They import the ring_*.py helpers. No quadrature-to-continuum assertion follows from the diagnostics.

* ring_modes.py uses a trapezoidal contour at negative imaginary angle $-\tau$ with $\tau$ the listed tilt times $|\log(r/c)|$ and undoes its exponential factor. The radial derivatives are taken before changing the contour, as justified at each fixed separated pair. It solves the four rows in each represented azimuth with two radii at each end. The vector of middle coefficients remains free. The far norm uses a 96-node Legendre rule. ring_disk.py uses an independent Legendre rule on $0<r<a$. The entries of a case in ring_observations.jsonl give azimuth cutoff, angular grid, tilt, disk radial and angular nodes, ordered radii, maximum column-rescaled condition number, minimum free eigenvalue, truncated joint and optical-only minima, the separate joint minima for $m\ge0$ before pairing, and the scores of the joint minimizer (density norm, optical defect in FF4 units, scattering term, forward imaginary part, circle residual, minimum second derivative modulus and relative imaginary cross-products in (S3),(S11)).
* ring_axis.py, ring_cone.py and ring_solve.py concern the five-carrier trial. On the axis, with one free complex $p_0$, each positive root fixes $p_0$ as a quotient where the denominator is nonzero. The self-intersection search uses sampled chords with spacing $.012$ on $(0,60)$ and nonlinear refinement. Its lines are the two heights, real and imaginary parts of $p_0,p_1$, the two axial derivative moduli, slopes, the residual pair of (S10), and a sampled maximum of the truncated dual lower bound with the corresponding weight. This misses possible close, multiple and remote roots. Exploratory unbounded variation of carrier radii also tried nonordered or negative radii and was discarded. Early coarse tilted-angle values close to a carrier were unstable and are superseded by the three resolution checks.
* ring_poles.py and ring_root.py compute the six-carrier recurrence for $a=7,b=13$ with evenly spaced nodes $7.4,\ldots,12.6$. In the pole entries the first two arrays give heights and slopes, then real and imaginary parts of the free pairs, then successive unscaled imaginary obstructions $(2,2),(3,2),(4,2),(3,3),\ldots$ and the joint minima for prefixes $|m|<j$, $j=2,\ldots,7$, $\gamma=1$. Later entries after a failed row are for diagnostic continuation only, retaining the real corrections. At $(3,15)$ the chosen branch of slopes is close to $(.04638,.50599)$. The $(2,2)$ residual pair is about $(-.00004252,.00010120)$. The first two prefixes have truncated minima about $-24.42$ and $.31$. The four-mode prefix gives about $105.37$.
* Refining the heights to $(2.9798609255,14.9267105252)$ made $(2,2)$ undetectable to the precision of this check, at slopes approximately $(.051045,.505052)$. The next $(3,2)$ inner row remains about $.001835$. More importantly the joint minimum went from about $-1.11$ to **$102.84$** on passing from the prefix through order two to that through order three. The cutoffs $34,46,58$ gave respectively $102.828,102.841,102.841$. This tests the low-mode price even before insisting on one specific value of the fourth radial obstruction.
* ring_levels.py then allowed the radii and both axial heights to move. Its parameter vector holds the heights, inner radius and seven successive positive gaps through the outer radius. It minimized the obstructions scaled by $2^{i+j}$ with a soft price on the optical contribution of the prefix and on the density. The thresholds in the objective are only numerical step choices. The stored rows record order, penalty weight, vector, scaled obstruction, prefix optical cost, density norm, truncated signed minima at five weights, slopes and matrix condition numbers. The runs did not yield a joint candidate. For example in the last family at order six without penalty the largest scaled discrepancy fell below $.00008$, but the computed price exceeded $500$.

The axis test makes no inference at a multiple root, on another branch, with arbitrary nonsymmetric densities or with more independent carriers. A genuine solution must also pass every remaining angular and radial row, converge to complete legal sheets, and keep all sources strictly in the common material.
