# Independent reconstruction 002-A: original source and full matrix

Role: R008 native R2, AUDIT_RH, nonauthor. Evidence: AUDIT_FINDING_ONLY.
This is a reconstruction of the three frozen B002 R008 targets, not a repair
or a new original-problem blueprint. All references below are local supplied
full texts; exact hashes and actual reading ranges are in READ_LEDGER_002.json.
The names A001/A002/A004 mean the exact R007 frozen versions in that ledger.

## A1. Source conventions and the specified reference

Put \(\kappa=k^2/4>0\). The original outgoing fundamental solution has
\((\Delta+k^2)\Phi=-\delta\). Zero extension of the exterior total field has
source \(q\delta_\Gamma\), so its representation is \(p-Sq\), not \(p+Sq\).
Only the scattered component is outgoing. The incident coefficient is one,
and its original \(k,d\) are fixed.

For \(u=(z-b)(w-\bar b)\), the full complex kernel is
\[
 J(u)=\sum_{m\ge0}\frac{(-\kappa u)^m}{(m!)^2},\qquad
 \Phi=E(u)-\frac1{4\pi}J(u)(\ell_z+\ell_w),
\]
\[
 E(u)=\left[\frac i4-\frac{\log(k/2)+\gamma}{2\pi}\right]J(u)
 -\frac1{2\pi}\sum_{m\ge1}
       \frac{(-1)^{m+1}H_m(\kappa u)^m}{(m!)^2}.
\]
Thus \(J(0)=1,\ J'(0)=-\kappa,\ J''(0)=\kappa^2/2\) and
\(uJ''+J'+\kappa J=0\). In particular a characteristic kernel solves
\(\partial_z\partial_w J+\kappa J=0\).
The second phase contains \(p^{-1},\bar q,E^c\), where
\(E^c(u)=\overline{E(\bar u)}=E(u)-iJ(u)/2\).
Replacing \(E^c\) by \(E\), or imposing an outgoing condition on the
conjugate total field, changes the source. Neither replacement is used here.

For either phase let \(C_f=p_f-\int_\Gamma E_f f\), and let \(Z_f^i,W_f^i\)
be its two interior log integrals with coefficient \(1/(4\pi)\).
On the interior product,
\[
             C_f+Z_f^i=-W_f^i.
\]
This follows first on the interior real diagonal from the zero extension,
and then on the product by holomorphic uniqueness. The left side is
holomorphic on \(D\times\mathbb C\), the right side on
\(\mathbb C\times D^*\). At a common interior center fix disks of radius
\(r>0\) in both interior domains. Cauchy's formula on \((r,R)\) and
\((R,r)\) gives two bounds for the common Taylor coefficient:
\[
 |a_{mn}|\le M_1(R)r^{-m}R^{-n},\qquad
 |a_{mn}|\le M_2(R)R^{-m}r^{-n}.
\]
Their geometric mean is
\(\sqrt{M_1(R)M_2(R)}(rR)^{-(m+n)/2}\). For every desired finite
polydisk, choose one finite \(R\) with \(\sqrt{rR}\) larger than its radius.
This proves convergence there; no uniform bound as \(R\to\infty\) was
assumed. The resulting entire function \(T_f\) agrees with both original
pieces by uniqueness. Hence
\[
                    \mathcal X_f=T_f+W_f^e
\]
is the specified ie reference: entire in its first coordinate and
holomorphic along the prescribed exterior lift in the second. It includes
the incident wave, regular remainder, and both original log contributions.
It is not a freely selected analytic reference and is not the ee field.

This construction uses the actual individual logarithmic lifts. A
single-valued sum of two logs alone would not justify every separate log
integral. The supplied final A002 includes these refined lifts; the
fixed collar and paths select them. Equality of analytic continuations
preserves the field PDE. On a compactly contained exterior second-coordinate
disk, choose a first-coordinate disk THROUGH the source point. This gives
one fixed, slightly larger bidisk on which the complete reference is bounded.
The original one-sided source traces are smooth: local logarithmic
integrability, Taylor subtraction for Cauchy integrals, and tangential
integration by parts give the required one-sided regularity. This is not
an assumption that the wall is analytic.

## A2. Actual endpoint histories and phase conventions

Fix the original source cut and upper endpoint \(T\), the actual arriving
integer \(n\), and \(f=(q,\bar q)^T\). Put
\(B_j(\xi)=\int_\Gamma J((\xi_1-b)(\xi_2-\bar b))f_j\,ds\);
in the original wall notation \(H_j=-B_j\). The actual complete histories are
\[
 F_j(t;\xi)=\mathcal X_j(\xi)
 -\frac i2\int_t^T J((\xi_1-b(s))(\xi_2-\bar b(s)))f_j(s)\,ds
 +\frac{in}{2}B_j(\xi).                                      \tag{A1}
\]
The sign follows from
\(\ell_z^e-\ell_z^i=-2\pi i\,1_{\{s>t\}}\) in the full kernel.
The same compatible source lift gives the two phases. In particular,
\[
 U_{j,n}^{ee}(b(t),w)=F_j(t;b(t),w)                            \tag{A2}
\]
for every \(w\) in the fixed local exterior disk, not just the graph value.
The fixed integer is not chosen later to cancel a value. The reference and
period terms in (A1) have zero endpoint derivative but remain in its initial
state and every field derivative.

All field derivatives below hold \(t\) fixed. The PDE and endpoint equations are
\[
 F_{j,12}=-\kappa F_j,\qquad
 \partial_tF=\frac i2J((\xi_1-b)(\xi_2-\bar b))f.              \tag{A3}
\]
Entire-kernel bounds on fixed bounded bidisks and smooth original traces
give smooth endpoint dependence in the sup norm, including all finite
endpoint derivatives needed here.

The actual regular mixed collar is an explicit hypothesis, not proved by
this audit for an arbitrary end. Write
\[
 \tau=b_t,\quad|\tau|=1,\quad
 g=\phi(b),\quad v=\phi',\quad X(z)=(z,\phi(z)),\quad
 \rho=g-\bar b\ne0.
\]
The exterior graph and its source traces are smooth; its other coordinate
is strictly in the other exterior. Both actual identities
\(F(t;X(b(t)))=0\) hold on the interval. Differentiating before restriction gives
\[
 L=DF(X)(1,v)^T=\frac{(q,\bar q)^T}{2i\tau}.                  \tag{A4}
\]
Both denominators are \(\tau\). Dot denotes \(\tau^{-1}d/dt\) on the real
arc; it does not assert any complex analyticity of \(t\).

Define coefficient reflection, WITHOUT coordinate exchange, by
\(C_t(\eta)=\overline{F_t(\bar\eta)}\), and put
\(Y=(\bar b,\bar g)\), \(Q=\bar\tau/\tau\),
\(\Pi(L_1,L_2)^T=(L_2,L_1)^T\). Actual conjugacy and the real coefficients
of \(J\) imply
\[
 \dot F=-J((\xi_1-z)(\xi_2-Y_1))L,\qquad
 \dot C=+J((\eta_1-Y_1)(\eta_2-z))\Pi L.                     \tag{A5}
\]
For example \(\partial_t C=-iJ(\bar q,q)^T/2\); division by \(\tau\)
and (A4) explain both the plus sign and the component interchange.
Also \(\bar L_1=-L_2/Q\). Identifying \(L_2\) with \(\bar L_1\)
would give a wrong matrix velocity.
This \(C\) is an auxiliary coefficient reflection; the physical operation
\(\#\) later also exchanges the characteristic coordinates.

## A3. Fixed-END derivative and the full matrix

Let \(P=F_{1,1}(t;X(b(t)))\), \(A=F_{1,2}(t;X(b(t)))\).
Taking the endpoint derivative in (A5) before evaluating gives
\[
 (\dot F_1)_{,1}(X)=-J'(0)(g-Y_1)L_1=\kappa\rho L_1.
\]
The moving evaluation then yields
\[
 \dot P=F_{1,11}+vF_{1,12}+\kappa\rho L_1
       =F_{1,11}+\kappa\rho L_1.                             \tag{A6}
\]
The last equality uses \(F_1(X)=0\) and the field PDE. On a WHOLE open
interval where \(P=0\),
\[
                  F_{1,11}=-\kappa\rho L_1\ne0              \tag{A7}
\]
under the stated \(q,A,v,\rho\ne0\) assumptions. This derivative formula
already appears in the exact R007 final A004; it is not a new formula.

Use on a full state neighborhood
\[
 M(C,Y)=
 \begin{pmatrix}C_{1,1}(Y)&C_{1,2}(Y)\\
                 C_{1,11}(Y)&C_{1,12}(Y)\end{pmatrix},
 \qquad r=\binom{-L_2}{\kappa(Y_2-z)L_2}.                    \tag{A8}
\]
At the actual initial point,
\[
 M_0=\begin{pmatrix}0&\bar A\\
                    \overline{F_{1,11}}&0\end{pmatrix},
 \qquad \det M_0=-\bar A\,\overline{F_{1,11}}\ne0.            \tag{A9}
\]
The fixed-\(\eta\) derivatives at \(Y\) are \(L_2\) and
\(-\kappa(Y_2-z)L_2\) for \(C_1\) and \(C_{1,1}\), respectively.
Differentiating \(C_1(Y)=C_{1,1}(Y)=0\) therefore gives
\(M\dot Y=r\), with exactly the signs in (A8).
The off-constraint entry \(C_{1,12}\) MUST remain in \(M\).

As a direct check let \(s=\overline{F_{1,11}}\), \(a=\bar A\).
Then at an actual open-\(P=0\) point,
\[
 (M^{-1}r)_1=\frac{\kappa\bar\rho L_2}{s}=Q,\qquad
 (M^{-1}r)_2=-\frac{L_2}{\bar A}=Q\bar v.                    \tag{A10}
\]
Here \(s=-\kappa\bar\rho\,\bar L_1\) and \(L_1=vA\).
No open \(\Delta=0\) identity and no \(h'\ne0\) condition occurred.
Also \(B\ne0\) is not required for this matrix argument. The proof keeps
the author's explicit nonvanishing hypotheses, even where some follow
from the others and (A4).

## A4. Fixed-space bounds, including the third derivatives

Use one fixed Banach space
\[
 \mathcal E=H^\infty(B_x;\mathbb C^2)
       \times H^\infty(B_y;\mathbb C^2)\times\mathbb C^2,
       \qquad B_y=\overline{B_x}.
\]
The evaluation points lie in smaller convex bidisks at positive margin \(d\).
Cauchy's formula gives
\[
 |\partial^\alpha f(x)|\le\alpha!d^{-|\alpha|}\|f\|_\infty.
\]
In particular, differences of second derivative evaluations obey
\[
 |D^2f(x)-D^2g(y)|
 \le C_d\|f-g\|_\infty+C_d\|g\|_\infty|x-y|,                 \tag{A11}
\]
by splitting the difference and using THIRD derivatives along the segment.
Taylor series on the margin give joint holomorphy in function and point.

Let \(G\) be (A5) with endpoint variable \(z\), and with \(Y'=M^{-1}r\).
Its kernel factors and their state derivatives are bounded on the fixed
bounded sets. Equations (A9), (A11) give a small FULL state ball where
\(|\det M|\) is separated from zero. Matrix inversion there is analytic.
Thus \(G\) is analytic in the state, locally Lipschitz uniformly in \(z\),
holomorphic in exterior \(z\), and continuous to the source edge.
This uses bounded derivative EVALUATIONS, not a bounded differentiation
operator \(H^\infty(B)\to H^\infty(B)\).

The initial state is exactly \((F_{t_0},C_{t_0},\bar X(b(t_0)))\) from (A1).
The equations preserve both \(F(X)=0\) components and the two constraints
\(C_1(Y)=C_{1,1}(Y)=0\) by direct differentiation.
The field PDE is preserved by differentiating the integral equation on
compact sub-bidisks, since each entire \(J\) kernel solves the PDE.
No assertion that arbitrary nearby states preserve \(C_2(Y)=0\) is valid
or needed. Part B recovers that constraint only after matching actual traces.

