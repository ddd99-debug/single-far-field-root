
# A positive additional term from the two separate physical walls

We now combine the two preceding single-wall calculations. In this part $h_t$ is a normalized field, distinct from the angular multiplier $h(\mu)$ of (9). The volume L and I below are scalar integrals, distinct from the local density L used in the dipole proof. A reference for the comparison without the extra term is review-jet/manuscript.md, (16), in research/cb3d-n2ax-20261217 at commit 5edff6c380ea448135e60699fe53b33f6a944fce. We rederive all the matrix calculations for the present test pair.

## Definitions for this part

Use the matched pair and angular assumptions in the last theorem. Every Hermitian form has first argument linear. On $t\in I_A$ let
\[
 h_t=e^{-ikt}G_t,\qquad u_t=\partial_t h_t=e^{-ikt}(g_t-ikG_t),\qquad
 b_0=e^{-2ikt}-e^{-ikt}\bar Z(t),\qquad a_0=1+M_0(t).
\]
Here $u_t$ is a test, not a derivative of the scattering solution. The two physical moments of a test in the span of these columns agree on the walls. By the layer calculation in the preceding dipole proof they are
\[
 (P[h_t],V[h_t])=(1,b_0),\qquad (P[u_t],V[u_t])=(0,b_0').
\]
The two columns are independent on each wall since the ratio $g_t/G_t$ has distinct imaginary parts at the poles.

For $j=A,B$, put $s_j=\sin\ell_j$, $c_j=\cos\ell_j$, $\alpha_j=e^{2i\beta_j}$. Write the Hermitian expressions
\[
 N_j(v)=2\Re(\bar\alpha_j P[v]\overline{V[v]})-c_j(|P[v]|^2+|V[v]|^2),
 \qquad E_j(v)=N_j(v)-s_j\sigma_j A_j(v).
\]
In particular if $s_j\ne0$, set $Q_j=E_j/s_j$. For a long arc this is an algebraic definition, without assuming positivity. Define
\[
 d_j=2\Re(\alpha_j b_0)-2c_j\Re a_0+2s_j\sigma_j\Im M_0.
\]
For the sum use
\[
 a=s_A s_B,\quad C=\sin(\ell_A+\ell_B),\quad
 F=s_B\bar\alpha_A+s_A\bar\alpha_B,\quad
 D_*=2\big(\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B)\big),\quad
 H=2\Re(F\bar b_0)-C(1+|b_0|^2).
\]
The scalar H here is distinct from the geometric factor in the stress integration. The hypothesis $D_*>0$ is precisely the sign supplied by the two free-axis gaps: if those lengths are $g_-,g_+$ with $2(\beta_B-\beta_A)=\pm(g_+-g_-)$ modulo $2\pi$ and $g_-+g_+=2\pi-\ell_A-\ell_B$, then $D_*=4\sin g_-\sin g_+$. The center relation follows by listing, in clockwise order starting at the B south pole, the lower gap, the A sweep, the upper gap and the reversed B sweep. The signed angle of the inner derivative acquires a shift of $\pi$, invisible in the doubled angle. Reversing the common phase orientation only changes the sign of the center difference.

# Lemma S1. The physical quantities on each wall

## statement

One has $d_j=E_j(h_t)$, and $H=s_Bd_A+s_Ad_B$. Neither $d_A$ nor $d_B$ may be assigned a different scale at individual t. In fact if they are positive on the material interval their ratio is nonconstant on every open subinterval.

## proof

From $B_t(1)=-\bar Z$ we get $2\Re M_0=|Z|^2-2\Re(e^{-ikt}Z)$, hence
\[
 |b_0|^2=1+2\Re M_0 .
\]
This holds on the entire real line. The first single-wall formula gives $A_j(h_t)=-2\Im M_0$ on the simultaneous material interval and yields $d_j=E_j(h_t)$. Equivalently, writing $\Delta_j=\sigma_j\ell_j$ and $\xi_j=e^{2i\beta_j-i\Delta_j}$,
\[
 d_j=-2\Re\left(e^{i\Delta_j}(a_0-\xi_j b_0)\right).
\]
This calculation divides by no sine. The identity for H follows from $\sigma_A=-\sigma_B$.

For clarity, the integral defining $M_0$ gives
\[
 M_0(t)=\int_0^2 m(w)e^{-ikwt}\,dw,\qquad
 m(w)=ik f(1-w)+ k^2\int_{-1}^{1-w} f(v)\overline{f(v+w)}\,dv.
\]
The double integral arises by writing the two ordered directional variables as v and $v+w$. The endpoint term supplies the first summand. We have $m(0)=ik\overline{f(1)}\ne0$. Indeed on either wall $p=S_j^+q_j$, and
\[
 \Im\int_{\partial j}\bar q_j p\,dS
    =4\pi\Im f(1)=k\int_{\mathbb S^2}|f|^2\,d\omega
\]
by symmetry of the cosine kernel and the spherical exponential average for the sine kernel in the single layer. The scattered amplitude cannot vanish identically since the total has zero trace and p does not, by outgoing uniqueness. Thus $2\Im f(1)=k\int_{-1}^1 |f|^2$ is positive.

Suppose now that $d_A=r_0d_B$ on an open interval with $r_0>0$. Use the real-analytic expressions defining $d_j$ to extend the identity to all real t. The Fourier measures in the convention $e^{-ikwt}$ have an atom at $w=2$ of coefficient $\alpha_j$ from $b_0$, and one at $w=0$ of coefficient $-2c_j$. All terms involving Z or $M_0$ here have integrable densities. By uniqueness of Fourier transforms of compactly supported measures, $\alpha_A=r_0\alpha_B$, $c_A=r_0c_B$, so $r_0=1$ and $\alpha_A=\alpha_B$. Equal cosines together with the strict bound on the sum of spans then give $\ell_A=\ell_B<\pi$. The opposite signs force $\Im M_0(t)=0$ on the whole real line. A real Fourier transform of a measure with integrable density supported on $[0,2]$ has conjugate-symmetric density, so this would force $m=0$ almost everywhere and hence $m(0)=0$ by continuity. This contradiction uses the nonzero optical amplitude and the fixed incident atom.

# Lemma S2. Shell and interval algebra

## statement

On the span of $h_t,u_t$,
\[
 {\cal B}(v,w)=-2\int_M x\Delta_2s\, v\bar w
    =\sigma_A A_A(v,w)+\sigma_B A_B(v,w).
\]
Moreover
\[
 {\cal B}(h_t,h_t)=0,\quad {\cal B}(u_t,h_t)=-6ikL,\quad
 {\cal B}(u_t,u_t)=-4I,
\]
using I and L in the final theorem. Each short wall gives a positive definite $Q_j$ on these columns. On a long wall $Q_j$ is strictly positive on some nonzero combination of the two columns. At a semicircle $\sigma_j A_j(v)<0$ for a nonzero combination with $V[v]+e^{-2i\beta_j}P[v]=0$.

## proof

For the shell identity use the two primitives of the dipole proof for the physical shell restriction and any test v in this span. The shell meridian is a disk, the source lies in A and the angle order is along the actual walls. With normalization at the southern B pole the pair of primitive differentials on A is $xv(\Re q_A,\Im q_A)\,dl$ from south to north. On B it is $-xv(\Re q_B,\Im q_B)\,dl$ in the reverse traversal, with positive arclength measure. The common first moments imply opposite integrated vectors. In the area expression the contribution from the constant vector carried from A to B has zero real value, since the determinant of a complex vector with its conjugate is imaginary. The axes have constant primitives and zero boundary stream gradient. Thus the real Green identity of the dipole proof gives $-2\int_M x\Delta_2 S |v|^2=A_A(v)-A_B(v)$. Multiply by $\varepsilon$ and polarize.

Set $\zeta=(z-t)/r_t$ and $r=r_t$. In the product formula for $\Delta_2(xv\bar w)$ of the dipole proof, use
\[
 |h_t|^2=r^{-2},\quad u_t\bar h_t=\zeta/r^3-ik(1+\zeta)/r^2,\quad
 |u_t|^2=\zeta^2/r^4+k^2(1+\zeta)^2/r^2 .
\]
The radial-angular differentiation rule there gives, after division by x, respectively
$0,\ 3ik\zeta/r^4,\ 2r^{-6}+2k^2(1+\zeta)(1-4\zeta)r^{-4}$.
Moving the flat Laplacian twice by parts using the zero boundary jet of s proves the three entries.

The short-wall assertion is Lemma 5 of the dipole proof. For $\pi<\ell_j<2\pi$, the two endpoint masses still interpolate both moments independently, with energy $N_j/s_j$. Their cross term with the residual still vanishes. The residual energy is $\int(|y_0|^2-|y_0'|^2)$ for the causal primitive on the interval as in that lemma. Thus $Q_j$ equals its negative. The mapping from tests in the two-column span to these primitives is injective: a vanishing primitive would leave only endpoint masses for an atomless wall measure, forcing zero wall trace, impossible for a nonzero combination. Impose one linear orthogonality to the first Dirichlet sine on the interval. A nonzero combination survives, and on it the second Dirichlet frequency $2\pi/\ell_j>1$ gives strict positivity of $Q_j$. This argument does not make the invalid long-arc upper-bound inference.

For $\ell_j=\pi$ the condition in the lemma means that the centered cosine moment is zero. Match the sine moment by endpoint masses. They have zero energy and their potential is proportional to the centered cosine, so the cross term vanishes. For the remaining primitive the Dirichlet estimate is now non-strict. Equality forces a first sine mode, whose extension by zero has $(\partial_\theta^2+1)$ supported on the endpoints. Hence the original measure would consist only of endpoint masses, again excluded. This proves strict negativity on the stated kernel.

# Lemma S3. Accounting for the two separate Schur complements

## statement

For every $t\in I_A$, all of $H,d_A,d_B$ are positive. Write $h=h_t,\ v=u_t,\ \tau_0={\cal B}(v,h)=-6ikL$. Define
\[
 {\cal R}=-{\cal B}(v,v)
 -\frac C{D_*}|\tau_0|^2
 -\frac{D_*}{H}\left|b_0'-\frac{F-Cb_0}{D_*}\tau_0\right|^2.
\]
Then
\[
 {\cal R}>\frac{d_A d_B}{4H}
       \left|\frac{d_A'}{d_A}-\frac{d_B'}{d_B}\right|^2 .
\]

## proof

Write $N=s_B N_A+s_A N_B$. Direct expansion gives
\[
 N(w)=2\Re(FP[w]\overline{V[w]})-C(|P[w]|^2+|V[w]|^2),\quad
 |F|^2-C^2=aD_*,\quad |F-Cb_0|^2=aD_*-CH.
\]
First suppose $a\ne0$. The algebraic sum $Q=Q_A+Q_B=N/a-\mathcal B$ satisfies $Q(h)=H/a$. If both walls are short then $H>0$ by strict positivity. If one wall is long then $a<0$, $C<0$ by the sum of the spans and $|F|<-C$ because $D_*>0$. Hence $H>0$ since $P[h]=1$. Now $Q(h)<0$ and the short-wall value is positive, giving a strictly negative long-wall value. Consequently $d_j=s_j Q_j(h)>0$ in either case. Put
\[
 \delta_j=Q_j(h),\qquad z_j=Q_j(v,h).
\]
Each wall has
$Q_j(v)-|z_j|^2/\delta_j>0$.
For the short one this is strict Cauchy–Schwarz. For the long one the matrix has a negative direction h and a positive direction by Lemma S2, so its determinant is negative and division by $\delta_j<0$ gives the strict inequality.

Using $P[v]=0,V[v]=b_0'$ and the displayed identities above gives
\[
 Q(v)-\frac{|Q(v,h)|^2}{Q(h)}
 =-{\cal B}(v,v)-\frac{C}{a}|b_0'|^2
   -\frac{|\overline{(F-Cb_0)}\,b_0'-a\tau_0|^2}{aH}
 ={\cal R}.
\]
The scalar identity
\[
 \frac{|z_A|^2}{\delta_A}+\frac{|z_B|^2}{\delta_B}
 -\frac{|z_A+z_B|^2}{\delta_A+\delta_B}
 =\frac{d_A d_B}{H}\left|\frac{z_A}{\delta_A}-\frac{z_B}{\delta_B}\right|^2
\]
uses $\delta_A\delta_B/(\delta_A+\delta_B)=d_A d_B/H$, positive also for one long wall. The sum of the two separate strict inequalities therefore bounds $\mathcal R$ strictly from below by the displayed right side. Taking the real part inside the modulus as a lower estimate and using $2\Re z_j=\delta_j'$ proves the claim for these spans.

Finally suppose one wall L has span exactly $\pi$ and denote the short one by J. In this paragraph L labels a wall only. Put $\eta=e^{-2i\beta_L}$. Then
\[
 C=-s_J,\qquad F=s_J\eta,\qquad
 d_L=|b_0+\eta|^2,\qquad H=s_Jd_L .
\]
On the kernel $V[w]+\eta P[w]=0$ the short bound equals
$N_J(w)/s_J=-D_*|P[w]|^2/s_J$ by substitution. For a nonzero combination in this kernel, Lemma S2 gives
\[
 {\cal B}(w,w)<-D_*|P[w]|^2/s_J .
\]
Thus h cannot be in the kernel by its null value. It follows that $d_L,H>0$, and $d_J>0$ by the short-wall inequality.

Take $\lambda=b_0'/(b_0+\eta)$ and $w=v-\lambda h$, a nonzero combination in the kernel. Direct expansion using $P[w]=-\lambda$ gives
\[
 \begin{split}
 {\cal R}
 &=-{\cal B}(v,v)+2\Re(\bar\lambda\tau_0)-D_*|\lambda|^2/s_J\\
 &=N_J(w)/s_J-{\cal B}(w,w)
   =Q_J(w)-\sigma_L A_L(w).
 \end{split}
\]
The first identity uses $|F-Cb_0|^2=-CH$ at $a=0$. The second summand $-\sigma_L A_L(w)$ is positive. Also
\[
 Q_J(w)>\delta_J|\lambda-z_J/\delta_J|^2,
\]
where the short symbols have the same definitions as before. This follows by expanding the square and retaining the strict short Schur complement. Since $\Re\lambda=d_L'/(2d_L)$, $\Re(z_J/\delta_J)=d_J'/(2d_J)$ and $\delta_J=d_J d_L/H$, the desired bound follows directly without any deformation of walls.

# Theorem. An additional physical term in the two-wall derivative estimate

## statement
Under the matched-pair physical hypotheses of the preceding dipole theorem with the same coefficient-one plane $p=e^{ikz}$, assume also that the positive-radius shell meridian M is a Jordan disk, and both material pressures are nonvanishing with strictly monotone phases from the southern to the northern pole. Let the signs be $\sigma_A=\varepsilon$ and $\sigma_B=-\varepsilon$, the absolute phase spans $\ell_A,\ell_B>0$ with $\ell_A+\ell_B<2\pi$, the midpoints $\beta_A,\beta_B$ and the oriented stream $s=\varepsilon S$ positive in M. Put
\[
 s_j=\sin\ell_j,\quad c_j=\cos\ell_j,\quad\alpha_j=e^{2i\beta_j},
 \quad C=\sin(\ell_A+\ell_B),\qquad F=s_B\bar\alpha_A+s_A\bar\alpha_B,
\]
and assume $D_*=2(\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B))>0$ as supplied by the two strict free gaps. With the common physical $M_0,Z$ of the first single-wall theorem, define
\[
 b_0=e^{-2ikt}-e^{-ikt}\bar Z(t),\quad a_0=1+M_0(t),\quad
 d_j=2\Re(\alpha_j b_0)-2c_j\Re a_0+2s_j\sigma_j\Im M_0,\quad
 H=2\Re(F\bar b_0)-C(1+|b_0|^2).
\]
For $t\in I_A$ use $r=r_t$, $\zeta=(z-t)/r$ and
\[
 L(t)=\int_M x s\,\zeta/r^4,\qquad
 I(t)=\int_M x s\left\{r^{-6}+k^2(1+\zeta)(1-4\zeta)r^{-4}\right\},
 \qquad x=\rho .
\]
Then $H,d_A,d_B>0$ and
\[
 4I>
 \frac{36k^2 C}{D_*}L^2+
 \frac{D_*}{H}\left|b_0'+\frac{6ikL}{D_*}(F-Cb_0)\right|^2
 +\frac{d_A d_B}{4H}
       \left|\frac{d_A'}{d_A}-\frac{d_B'}{d_B}\right|^2 .
\]
The last summand is positive except possibly at isolated points of $I_A$. In particular it has strictly positive integral on every nondegenerate compact subinterval. This is a necessary condition including the long-wall and semicircle cases. It does not assert that a violation occurs for every candidate geometry.

## proof

Lemmas S2 and S3 give the inequality and the positivity of the denominators. By Lemma S1 the logarithm of the ratio $d_A/d_B$ is real analytic and nonconstant on every open subinterval. Its derivative can only vanish at isolated points. This proves the strict integrated improvement. The term containing the ratio uses the two separate physical wall values, which the sum alone cancels. Neither the nonconstant-ratio argument nor the normalized first moment may be carried over by keeping these same expressions in the presence of an added illumination.
