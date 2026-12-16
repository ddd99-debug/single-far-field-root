# NVP56-2. Six fixed tests detect every smooth added incidence in the positive optical class

In the notation of NVP56-1 let $x$ be the polynomial indeterminate evaluated at $T=-i\partial_z/k$. Form the single scalar
\[
 \mathscr D(t)=2 M_1(t)+M_{1+x^2}(t)-M_{1-x^2}(t)
                  -2M_{x^2}(t)-M_{1+x}(t)-M_{1-x}(t).
\]
Write $a=|A(\mu)|$, $b=|B(\mu)|$, $u=|\mu|$. At that angle put
$I_a=[(1-u)a,(1+u)a]$, $I_b=[(1-u)b,(1+u)b]$. Then
\[
 \boxed{\lim_{t\to\infty}\frac{\mathscr D(t)}{t^3}
 =\frac{4k^2}{9\pi}\int_{\mathbb S^2}
           \left(\int_{I_a\times I_b}\Phi_{12}(s,t')\,ds\,dt'\right)d\omega
 \ \ge\ \frac{k^2}{2\pi}\int_{\mathbb S^2}
                   \frac{\mu^2 a^2 b^2}{a+b}\,d\omega .}             \tag{1}
\]
A $0/0$ quotient on the right is set to 0. This detects simultaneous incoming and outgoing spherical amplitudes, even if their phases are tuned.

Indeed (2) of NVP56-1 and homogeneity give
\[
 [2+(1+u^2)^3-(1-u^2)^3-2u^6]\Phi(a,b)
 =[(1+u)^3+(1-u)^3]\Phi(a,b)
\]
for the first four terms. The last two subtract precisely the other two corners of this rectangle. For $s,t'>0$ radial differentiation in each of two copies of the plane gives
\[
 \Phi_{12}(s,t')=
 \frac9{s\,t'}\int_0^s \xi\,d\xi\int_0^{t'}\zeta\,d\zeta
 \left\langle|\xi+\zeta e^{i\theta}|^{-1}\right\rangle_\theta
 \ \ge\ \frac{9s\,t'}{4(s+t')}.
\]
To justify the formula, average $|X+Y|^3$ over independent rotations of the two vectors. Its successive planar Laplacians in $X,Y$ give $9/|X+Y|$, since $\Delta |X|^3=9|X|$ and $\Delta |X|=1/|X|$ distributionally, with no point mass in two dimensions. Integrate over the two disks and use the divergence theorem twice, or first convolve the function of $X+Y$ by an approximate identity and pass to the limit. The second derivatives converge locally uniformly and $1/|X+Y|$ is locally integrable in four variables. Restricting to $[a,(1+u)a]\times[b,(1+u)b]$ in the rectangle gives the lower bound in (1). The mixed derivative is continuous up to both coordinate axes by the same $C^2$ formula.

For a smooth Herglotz correction, put $F_{\rm sc}$ equal to the far coefficient of the *scattered* outgoing term with the convention that its contribution is $e^{ikR} F_{\rm sc}/(4\pi R)$. Then
\[
 F_{\rm sc}(\omega)/(4\pi)=a_+(\omega)+a_-(-\omega).
\]
This follows from the two endpoint terms of the Herglotz expansion, whose outgoing coefficient at $\omega$ is the negative of its incoming coefficient at $-\omega$. The difference is real analytic in the angular variable by the compact pressure formula on the actual obstacle. As in N458 we are in the axial class. Suppose $\Im F_{\rm sc}(d)>0$. In particular $F_{\rm sc}$ is nontrivial. Then
\[
 \boxed{\lim_{t\to\infty} t^{-3}\mathscr D(t)=0
                                 \quad\Longleftrightarrow\quad a_-=0.}     \tag{2}
\]
The positive sign is automatic for the actual pure experiment and for any proposed smooth correction reproducing that full coefficient.

To verify (2), equality in (1) forces $a_+(\mu)a_-(\mu)=0$ for every $\mu$ by continuity. On the complement of the finitely many zeros of $F_{\rm sc}(\mu)F_{\rm sc}(-\mu)$, if $a_-(\mu)\ne0$ then $a_+(\mu)=0$, hence $a_-(-\mu)\ne0$ and $a_+(-\mu)=0$. Otherwise, if $a_-(\mu)=0$, then $a_+(-\mu)\ne0$, hence $a_-(-\mu)=0$ and $a_+(\mu)\ne0$. The alternatives are locally fixed there. Switching across any interior exceptional angle would make the smooth $a_+$ equal to zero on one side and $F_{\rm sc}/(4\pi)$ on the other, impossible by the finite order of a nontrivial analytic zero. Thus all coefficients are either purely outgoing or purely incoming. The latter violates
\[
  \Im F_{\rm sc}(d)=k\int_{\mathbb S^2}(|a_+|^2-|a_-|^2)\,d\omega .
\]
This optical identity follows by integrating the true conserved current of $U$ to large radius. The pure-plane cross terms have leading spherical integrals
$kR\int (\mu\pm1)\Re(e^{ikR(\pm1-\mu)}a_\pm)\,d\omega$,
with limits $-4\pi\Im a_+(d)$ and $-4\pi\Im a_-(-d)$ respectively by integration by parts. All subleading such terms vanish after integration. The spherical-spherical current has the displayed signed power, and the Dirichlet wall current vanishes. Conversely a purely outgoing correction has zero rectangular increment in (1). With smooth extra incidence $a_-=0$ means that the added Herglotz density is identically zero.

Without the positive optical sign a wholly incoming branch can have zero cubic detector. Keeping the sign is essential. This supplies a countertest against smooth added waves, with the physical unit plane fixed throughout. The conclusion does not assert that (2) is inconsistent with the two wall conditions.