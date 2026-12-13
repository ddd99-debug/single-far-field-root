# Phase of the leading small-capacity source at arbitrary diameter

Working derivation. It uses the unit-scale estimates (1)–(3) of absolute-capacity-singleton.md. This is a limit diagnostic for physically generated sources and for possible equality constructions.

At \(k=1\), let \(\lambda_A\) be the positive Newtonian equilibrium measure of the closure of the smooth reference body, \(\eta=\lambda_A(\mathbb R^3)\) small, \(p=e^{id\cdot x}\), and \(\sigma=-\partial_\nu U_A\,dS\) its exact FF4 source. The equilibrium measure is supported on its complete wall and has finite energy. The candidate zeroth approximation is \(\sigma_0=-p\lambda_A\). On the wall \(G*\lambda_A=1\), where \(G=1/(4\pi|\cdot|)\). The residual of this charge in the exact trace equation, up to an overall sign, is the restriction of
\[
 r(x)=\int
 \frac{e^{i|x-y|}p(y)-p(x)}{4\pi |x-y|}\,d\lambda_A(y).
\]
The kernel is uniformly bounded for all \(x,y\). Its weak \(x\)-gradient is \(O(1/|x-y|)\) locally, hence uniformly square integrable on unit balls; at distance at least one its \(x\)-gradient is uniformly bounded. These estimates include the first-order term in \(p(x)-p(y)\), which generally gives a directional limit on the diagonal.

For a smooth test density \(\tau\) on the wall, use the lattice decomposition and norms \(b_j=\|\chi_j\tau\|_{\dot H^{-1}}\) as in (2) of the cited derivation. For \(y\in B(j,5)\), the kernel as a function of \(x\), localized to \(B(j,3)\), has bounded \(H^1\) norm, so its pairing with \(\chi_j\tau\) is bounded by \(Cb_j\). If \(y\notin B(j,5)\), the pairing is bounded by \(C\sqrt{c_j}b_j\) by (2). Consequently
\[
 |\langle\bar\tau,r\rangle|\le
 C\sum_j b_j\lambda_A(B(j,5))
   +C\eta\sum_j\sqrt{c_j}b_j
 \le C(\eta+\eta^{3/2})\|\tau\|_{\dot H^{-1}} .
\]
Indeed the sum of the local masses is at most \(C\eta\), and their \(\ell^2\) norm is no larger. The constants ignore the diameter. Smooth equilibrium density on a smooth wall permits taking \(\tau=\sigma-\sigma_0\); alternatively extend the energy estimate by approximation. Coercivity (3) for the actual full kernel gives
\(\|\sigma+p\lambda_A\|_{\dot H^{-1}}\le C\eta\).
Testing against the observation plane with (1)–(2) gives, uniformly in both physical directions and in the diameter,
\[
 F_A(\theta;d)=-\int e^{i(d-\theta)\cdot y}\,d\lambda_A(y)
                      +O(\eta^{3/2}) .
\]
In particular \(F_A(d;d)=-\eta+O(\eta^{3/2})\). This is a small-capacity estimate at fixed frequency, even for many-wavelength supports. It does not bound angular derivatives independently of their spatial moments.

If a decreasing sequence of bounded original bodies of capacity tending to zero has nonzero patterns all proportional to one fixed \(F\), the normalized measures \(\lambda_{A_j}/\eta_j\) have a weakly convergent subsequence supported in \(K=\bigcap_j\bar A_j\). The forward estimate yields \(F(d)\ne0\) and an exact representation
\[
 \frac{F(\theta)}{F(d)}=\int_K e^{i(d-\theta)\cdot y}\,d\nu(y),
 \qquad \nu\ge0,\quad \nu(K)=1 .
\]
If a member of the line has an algebraic wall patch satisfying the infinity conditions of the earlier physical source-size theorems, their appropriate excluded carriers constrain \(K\). Shrinkage to a point would yield a single real monopole pattern, already incompatible with any actual original wall by historical C005. This limit argument does not imply a physical realization of an arbitrary probability measure or rule out positive-capacity cores.
