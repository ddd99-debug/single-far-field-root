# Independent reconstruction 002-C: general singular-neighborhood residual

The identities below are checked on the WHOLE actual neighborhood, with
the same complete histories as Parts A--B. They diagnose an unclosed
implication; they do not construct a physical counterexample.

## C1. What remains valid at a stationary zero only

Assume at the selected actual point \(t_0\) that \(q,A,v,\rho\ne0\) and
\(P(t_0)=\dot P(t_0)=0\). A nonisolated zero of a differentiable trace
has zero first derivative, but an isolated zero need not. The stationary
condition is expressly required. Equation (A6) gives
\(F_{1,11}(t_0)=-\kappa\rho L_1\ne0\).
Thus the FULL matrix remains invertible in a small actual-time
neighborhood and a small full-state neighborhood, even without open \(P=0\).

On the actual trace define
\[
\begin{gathered}
 p_c=C_{1,1}(Y)=\bar P,\quad a=C_{1,2}(Y)=\bar A,\quad
 s=C_{1,11}(Y)=\overline{F_{1,11}},\\
 j=C_{2,2}(Y)/a,\quad
 \delta=C_{2,1}(Y)-jp_c,\quad N=jL_2-L_1,\quad
 Q=\bar\tau/\tau,\quad d_y=Y_2-z=\bar\rho .
\end{gathered}
\]
Here \(p_c\) is a derivative trace, not the incident plane \(p\).
Because \(C_1(Y)=0\) and the field PDE hold on the actual trace,
\(C_{1,12}(Y)=0\) there even if \(p_c\ne0\). Hence on that trace,
\[
                  M=\begin{pmatrix}p_c&a\\s&0\end{pmatrix}. \tag{C1}
\]
The off-constraint matrix still contains its full \(C_{1,12}\) entry.

Differentiating the two actual evaluations gives exactly
\[
              M\dot Y=r+\binom0{\dot p_c}.                  \tag{C2}
\]
Thus, with \(u=M^{-1}r\) and \(H=M^{-1}(0,1)^T\),
\[
 u_1=\frac{\kappa d_y L_2}{s},\quad
 u_2=\frac{-L_2-p_cu_1}{a},\quad
 H=\binom{1/s}{-p_c/(as)},\qquad \dot Y=u+H\dot p_c.          \tag{C3}
\]
No term is omitted. Independently conjugating (A6) using
\(\dot{\bar P}=Q\overline{\dot P}\) and \(\bar L_1=-L_2/Q\) gives
\[
                  \dot p_c=sQ-\kappa d_yL_2=s(Q-u_1).       \tag{C4}
\]
The first coordinate of (C3) is consequently \(Q\), as it must be.
This checks the conjugations, tangent factors and endpoint signs.

## C2. Full second phase, with no division by the singular factor

The second actual value constraint yields
\(0=L_1+DC_2(Y)\dot Y\). Define \(R_2=L_1+DC_2(Y)u\).
By (C3),
\[
 DC_2(Y)H=\frac{\delta}{s},\qquad
             0=R_2+\frac{\delta}{s}\dot p_c,\qquad
 R_2=-N+\delta u_1.                                        \tag{C5}
\]
Both actual zero-derivative equations, with
\(\dot Y=Q(1,\bar v)^T\), give after eliminating \(\bar v\)
\[
                         N=\delta Q.                       \tag{C6}
\]
This is only an actual-trace identity. Substituting it into (C5) returns
\(R_2=\delta(u_1-Q)=-(\delta/s)\dot p_c\), agreeing with (C4).
It gives no independent difference estimate between arbitrary states
or between the actual and auxiliary states.

To compare with the original degeneracy,
\[
 \delta=\overline V,\qquad
 V=F_{2,1}-\frac BA F_{1,1}
   =\frac{i\Delta}{2\tau A},\qquad
 \Delta=qB-\bar q A,\quad B=F_{2,2}.                         \tag{C7}
\]
At \(\delta=0\), the second phase gives \(R_2=0\) and does not determine
\(\dot p_c\). Dividing (C5) by \(\delta\ne0\) does not supply a uniform
Lipschitz quotient near \(\delta=0\). The fact \(|Q|=1\) is not a substitute.
This is missing control, not a proof that no stronger original-source
control can exist.

## C3. Recompute the OLD cubic, keeping its history fixed

The following additional hypotheses are those of the exact old A004
good-cubic calculation:
\[
 qABvh'\ne0,\qquad
 \Delta=\Delta_t=\Delta_{tt}=0,\qquad P=P_t=0
\]
at \(t_0\). They are NOT needed for Parts A--B or for (C2)--(C6).
Let \(h=B/A\), with its actual along-graph derivative \(h'\), freeze
\(h_0=h(t_0)\), and put \(G=F_2-h_0F_1\) at the FIXED history \(t_0\).
At the base, both value constraints and \(\Delta=0\) give
\(G=G_z=G_w=G_{zw}=0\). Since the endpoint term in the \(w\)-derivative
vanishes at \(\xi_1=z\), differentiation of \(h=B/A\) gives
\(G_{ww}=Ah'/v\).

For the second \(z\)-derivative let
\(Z=F_{2,11}-hF_{1,11}\), allowing \(h\) to move only in this calculation.
Differentiating \(V\) in (C7), with both field PDE terms zero at the
actual graph, gives
\[
                 Z=\dot V+h'P-\kappa\rho V.                 \tag{C8}
\]
The good-cubic assumptions imply \(Z=\dot Z=0\) at the base.
Passing from moving \(h\) to the fixed \(h_0\) adds
\(h'F_{1,11}\) to the derivative of \(Z\).
The endpoint contribution to the fixed combination \(G_{zz}\) is
\(-J''(0)\rho^2(L_2-h_0L_1)=0\), since \(\Delta=0\);
and \(G_{zzw}=-\kappa G_z=0\). Therefore
\[
                         G_{zzz}=h'F_{1,11}\ne0.            \tag{C9}
\]
Here \(F_{1,11}=-\kappa\rho L_1=i\kappa\rho q/(2\tau)\).
On the fixed first-root curve \(w=\psi(z)\), the base has
\(\psi'=0\); all lower derivatives of the reduced \(G\) vanish, and
its third derivative is (C9). This establishes the exact frozen cubic,
rather than importing its old acceptance label.

Coefficient reflection gives, on the fixed curve \(C_1(\eta)=0\),
a reduced \(C_2\) with first two derivatives zero and third derivative
\(\overline{h'}s\). Along this curve,
\(d\eta_2/d\eta_1=-p_c/a\) and
\(dp_c/d\eta_1=s\), since \(C_{1,12}=-\kappa C_1=0\).
Thus \(p_c\) is a valid local coordinate and \(dY/dp_c=H\).
Taylor expansion gives
\[
 C_2(Y(p_c))
       =\frac{\overline{h'}}{6s^2}p_c^3+O(p_c^4),\qquad
 \frac{d}{dp_c}C_2(Y(p_c))=\frac{\delta}{s}.                  \tag{C10}
\]
The coefficient \(s\) in the cubic term is its value at the base.
Equation (C10) is a coordinate form of the OLD fixed-history statement.
Its center and coefficients move with the full \(J\)-history evolution.
It supplies neither a selector for those evolving histories nor a new
first-order constraint across a positive-measure set.

## C4. Compare the actual state and the constrained cap state

Let \(\widehat Z\) be the analytic cap solution of the regular matrix flow
from the exact same full initial state. In this general situation it
preserves \(C_1(Y)=C_{1,1}(Y)=0\); no actual trace matching or preservation
of \(C_2(Y)\) is asserted. Embed \(H\) as
\(\mathcal H=(0,0,H)\), acting only in the \(Y\) coordinates.
Equation (C2) becomes
\[
 Z_{a,t}=\tau G(b(t),Z_a)+\mathcal H(Z_a)(p_c)_t,\qquad
 \widehat Z_t=\tau G(b(t),\widehat Z).
\]
Write \(E=Z_a-\widehat Z\), \(E(t_0)=0\). Since \(p_c(t_0)=0\),
integration by parts gives the exact equality
\[
 E(t)=\mathcal H(Z_a(t))p_c(t)
 +\int_{t_0}^t\left[
   \tau(G(Z_a)-G(\widehat Z))
   -\frac{d\mathcal H(Z_a(s))}{ds}p_c(s)\right]ds.            \tag{C11}
\]
Smooth actual histories, fixed evaluation margins and the separated
determinant give finite bounds for \(\mathcal H\) and its real derivative.
These constants may depend on the actual smooth solution, including
its derivatives. They are not uniform analytic-source estimates.

Let \(I_t\) be the unoriented interval between \(t_0\) and \(t\).
Lipschitz bounds and Gronwall, separately in either direction, give
\[
 \|E(t)\|\le C\left(|p_c(t)|+\int_{I_t}|p_c|\right),           \tag{C12}
\]
\[
 \|F_a-\widehat F\|+\|C_a-\widehat C\|
       \le C\int_{I_t}|p_c|,\qquad
 |Y_a-\widehat Y-H(Z_a(t))p_c(t)|\le C\int_{I_t}|p_c|.        \tag{C13}
\]
For the function components, integrate their unforced equations and
then (C12); the double integral is bounded by interval length times
the single integral. The last bound follows directly from (C11).
All function norms use the SAME fixed bidisks.

These are valid inhomogeneous bounds. At another zero of \(p_c\),
the integral can still contain nonzero values in intervening gaps.
Neither flat jets nor endpoint zero values remove it.

## C5. The instantaneous coefficient is EXACTLY one

On the full state neighborhood define \(\chi(Z)=C_{1,1}(Y)\).
Since \(\mathcal H\) varies only \(Y\),
\[
 D\chi(Z)[\mathcal H(Z)]
 =[C_{1,11}(Y),C_{1,12}(Y)]\,M^{-1}(0,1)^T=1.               \tag{C14}
\]
This identity is exact even off the actual constraint set.
In particular \(\|D\chi\|\|\mathcal H\|\ge1\).
Applying the constraint coordinate to the instantaneous term in (C11)
therefore returns \(p_c\) with coefficient one. Shrinking time only
shrinks the history integrals, not this coefficient. The proposed
immediate absorption is not a proof of a homogeneous bound.

Equivalently set
\(\widehat P(z)=\widehat F_{1,1}^z(X(z))\).
Cauchy evaluation and (C13) imply
\[
       |P(t)-\widehat P(b(t))|\le C\int_{I_t}|p_c|.           \tag{C15}
\]
If \(\widehat P\) were zero throughout the interval, (C15) would close
Gronwall. But the auxiliary constraint
\(\widehat C_{1,1}(\widehat Y)=0\) does not imply it: coefficient
conjugacy with \(\widehat F\), and \(\widehat Y=\bar X\), are precisely
the unproved actual matching. Direct differentiation leaves
\[
 \widehat P'=\widehat F_{1,11}^z(X)
          +\kappa(\phi-\widehat Y_1)\widehat L_1.             \tag{C16}
\]
It vanishes initially at the stationary zero; its vanishing nearby has
not been proved. Reusing the initial relation throughout would be circular.

## C6. Single first open arrow and status

The first unpaid implication for the attempted general-neighborhood
extension is obtaining, from the FULL original source and both phases,
a homogeneous estimate on a WHOLE actual interval, for example
\[
                   |p_c(t)|\le C\int_{I_t}|p_c(s)|\,ds.      \tag{C17}
\]
Equations (C5), (C12)--(C16) do not establish (C17).
This is exactly the gap retained in the frozen residual paper.
No claim is made that (C17), or another source-specific closure, is false.

The open-\(P=0\) theorem is a conditional local continuation result.
The residual paper correctly keeps its general singular class unresolved.
No positive-measure zero set has been promoted to an open arc.
No general singular positive-original-\(\mu\) exclusion, complete M/N2,
X2, or original CB2D uniqueness follows. Standard comparison, Picard,
Schwarz and characteristic propagation arguments are not new global
source estimates, and no worldwide novelty priority has been verified.

