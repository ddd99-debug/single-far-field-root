# Complete second periodic obstruction on the double-degenerate orthogonal loop

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are
\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,
\qquad Z=\int_0^L\frac w\tau B\,ds,
\qquad K_{\rm new}=4\int_0^L\frac w\tau R\,ds.
\]
They depend on the specified geometry, frame, origin and \(k\), and contain
no unknown physical field.


Assume in addition
\[
K_{\rm new}=0,\qquad J_5+Z=0.                                      \tag{D0}
\]
Together with the stated \(\psi(L)=0\) and nowhere-zero \(\tau\), these
are the double-degenerate hypotheses. Retain the actual wall coefficients
\(f_{i,r}=[t^r]f_i(s,t)\) for \(2\le r\le7\), with their factorials
included. Thus \(f_{1,2}=a,f_{1,3}=b,f_{1,4}=c,f_{1,5}=d_1\) and
\(f_{2,2}=e,f_{2,3}=f,f_{2,4}=g,f_{2,5}=d_2\). The sixth and seventh
coefficients are arbitrary actual smooth periodic functions.

For every nonnegative integer \(j\), define
\(H_j=\operatorname{Im}(X+iY)^j\),
\(C_j=\operatorname{Re}(X+iY)^j\), and
\(r_\perp^2=X^2+Y^2\); thus \(H_0=0\), \(C_0=1\).

The following finite scalar prescription defines the new obstruction
before stating its properties. Every derivative in it acts on the
complete coefficient to its right.

For every integer \(j\), define \(h_j\); define the following scalar
operator and coefficient for positive even \(j\):
\[
h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},\qquad
\mathcal L_j z=\frac{j(j+2)}{j+1}
 [\tau z'+(\tau'/2+(j+1)\delta)z],\quad
c_{j,1}=\frac{j(j+2)}{j+1}\tau .
\]
Only positive even \(j\) are used in the transport equations. Negative
parameter values used in the proof refer solely to rational coefficient
identities, not physical origins.

Define the geometric function and the periodic primitives
\[
\begin{split}
V_{\rm aux}&=\frac{(ae)'}{\tau}+\frac{a'x-e'y}{2\tau}
 +\frac{b'-f'}{4\tau}
 +\frac{\delta}{\tau^2}
       [2ae+ax-ey+(b-f)/2-xy/2]\\
 &\quad+\frac32(ay+ex)+\frac12(x^2-y^2),\\
\Lambda&=\frac w2(a^2-e^2),\qquad V=wV_{\rm aux},\\
I_0(s)&=\int_0^s\frac w\tau(d_1-d_2+B)\,dt,\qquad
I_R(s)=\int_0^s\frac w\tau R\,dt,\\
\Delta\Lambda&=\Lambda(s)-\Lambda(0),\qquad
\Delta V=V(s)-V(0).
\end{split}                                                       \tag{1}
\]
The integrands in (1) are evaluated at the integration variable \(t\).
For an even integer \(n\ge2\), a real constant \(C\), and
\(\ell_n=\ell_0-(n+1)\delta/\tau\), set
\[
Z_n(C)=w^{-1}\left[
 C-\frac{n(n+3)}{n+2}I_0
 -\frac{n^2(n+3)}{n+2}\Delta\Lambda
 -\frac{2n}{(n+1)(n+2)}I_R
 -\frac{n}{n+2}\Delta V\right].                                  \tag{2}
\]
In particular \(h_n Z_n(C)\) is retained as a full forced function,
including all of its derivatives.

We next define five real coefficient arrays. An array at relative degree
\(j\) is written \(\mathcal V_j=\{(c_{j,q},s_{j,q})\}_q\). It represents on the unit
normal circle
\[
 \sum_q[c_{j,q}\cos((n+q)\theta)+s_{j,q}\sin((n+q)\theta)] .
\]
Its homogeneous extension has degree \(n+j\).
Let \(\mathcal V_0\) have only \(q=0\), with pair \((0,1)\).
For \(j=1\) the only offset is \(q=1\); for \(j\ge2\) the allowed offsets
are \(2-j,4-j,\ldots,j\). Missing entries are zero. Coincident signed
frequencies are added, and zero sine modes are zero.

For a pair at offset \(q\), define
\[
T_q(c,s)=(c'+\ell_n c-\tau(n+q)s,\quad
          s'+\ell_n s+\tau(n+q)c).
\]
The operator \(T\) applies this to each pair. For functions \(u,v\), the
map \(M(u,v)\) sends a pair \((c,s)\) at \(q\) to the two contributions
\[
 q+1:\ \tfrac12(uc-vs,\ vc+us),\qquad
 q-1:\ \tfrac12(uc+vs,\ -vc+us).
\]
Let \(M_r=M(x,y)\), \(M_b=M(\xi_1,\xi_2)\), and
\(M_e=M(\eta_1,\eta_2)\). For \(a=0,\ldots,4\), put
\[
\begin{split}
\widehat Q_a={}&(a+1)M_r^aT^2
 +a(a+1)M_r^{a-1}M_bT+\tfrac{a+1}{4}K_cM_r^a\\
 &+\tfrac{a(a+1)}4 M_r^{a-1}M_e
 +\tfrac{5a(a-1)(a+1)}{24}M_r^{a-2}M_b^2
 +k^2{\bf1}_{a=0}\operatorname{Id}. 
\end{split}                                                       \tag{3}
\]
Terms with zero numerical prefactors are omitted before taking powers,
so no negative power is used.

Here are explicit finite wall sums. For integers \(0\le j<k\le6\) and
\(1\le h\le k-j\), set
\[
\begin{split}
D_{j,q,h}(n)&=\sum_{v=0}^h(-1)^{h-v}
 \binom{n+(j+q)/2}{v}\binom{(j-q)/2}{h-v},\\
A_{i,m,h}&=\sum_{\substack{a_1+\cdots+a_h=m\\a_\ell\ge1}}
                    \prod_{\ell=1}^h f_{i,a_\ell+1},\\
U_{1,k}&=\sum_{j=0}^{k-1}\sum_q\sum_{h=1}^{k-j}
 A_{1,k-j,h}D_{j,q,h}
 [\cos(h\pi/2)c_{j,q}+\sin(h\pi/2)s_{j,q}],\\
U_{2,k}&=\sum_{j=0}^{k-1}\sum_q\sum_{h=1}^{k-j}
 A_{2,k-j,h}D_{j,q,h}
 [\cos((q+h)\pi/2)c_{j,q}+\sin((q+h)\pi/2)s_{j,q}].
\end{split}                                                       \tag{4}
\]
An empty composition sum is zero. Generalized binomial notation in (4)
means the finite falling-factorial polynomial divided by the factorial;
all the actual section exponents at \(n\ge2\) are nonnegative integers.

For \(j=1,\ldots,5\), construct successively
\[
 G_j=-\sum_{a=0}^{j-2}\widehat Q_a\mathcal V_{j-2-a},\qquad
 (p^c_{j,q},p^s_{j,q})=
       \frac{(G^c_{j,q},G^s_{j,q})}{(j-q)(2n+j+q)}
 \quad(q=2-j,\ldots,j-2),                                      \tag{5}
\]
where the offsets in the last range increase by two. For \(j=1\) the
source and the particular list are empty. Take
\[
\begin{split}
(c_{j,q},s_{j,q})&=(p^c_{j,q},p^s_{j,q})\quad(q<j),\\
c_{j,j}&=-U_{1,j}-\sum_{q<j}p^c_{j,q},\\
s_{j,j}&=-\sin(j\pi/2)
  [U_{2,j}+\sum_{q<j}\sin(q\pi/2)p^s_{j,q}]\quad(j\text{ odd}),\\
s_{2,2}&=Z_n(C),\qquad s_{4,4}=0 .
\end{split}                                                       \tag{6}
\]
Thus all arrays in (5)--(6) are explicitly specified finite scalar
operations. In particular \(\mathcal V_5\) is included. Write
\(W_{n+j}\) for \(h_n\) times the homogeneous polynomial represented by
\(\mathcal V_j\).

Finally form
\[
\begin{split}
G_6&=-\sum_{a=0}^4\widehat Q_a\mathcal V_{4-a},\\
E_n(C)&=U_{1,6}+U_{2,6}
 +\frac{G^c_{6,-4}}{10(n+1)}
 +\frac{G^c_{6,0}}{6(n+3)}
 +\frac{G^c_{6,4}}{2(n+5)},\\
\Theta_n(C)&=\frac{n+5}{n+4}\int_0^L\frac{w^2}{\tau}E_n(C)\,ds,\\
J_7&=\int_0^L\frac{w^2}{\tau}(f_{1,7}+f_{2,7})\,ds,\\
B_n^{(2)}&=\int_0^L\frac{w^2}{\tau}\,
       \frac{E_n(0)|_{f_{1,7}=f_{2,7}=0}}{n}\,ds.
\end{split}                                                       \tag{7}
\]
The restriction in the last line is extraction of the lower-wall part
of the explicit coefficient expression; the original walls themselves
are not changed.

To give finite geometric exclusion tests, let
\(\mathfrak d(n)=(n+1)(n+3)(n+5)\), \(n_l=2+2l\) for \(0\le l\le8\),
and define
\[
 q_j=[t^j]\sum_{l=0}^8
   \mathfrak d(n_l)B_{n_l}^{(2)}
   \prod_{\substack{0\le m\le8\\m\ne l}}\frac{t-2m}{2(l-m)}
 \quad(0\le j\le8).                                             \tag{8}
\]
Define \(p_j\) by
\[
 \sum_{j=0}^8p_jt^j
   =J_7(t^3+15t^2+71t+105)+\sum_{j=0}^8q_jt^j.                 \tag{9}
\]
The condition \(H_{2,\mathrm{mon}}\) holds if either all \(p_j\),
\(j\ge1\), are nonnegative with at least one positive, all are nonpositive
with at least one negative, or all vanish and \(p_0\ne0\).

For a second condition let \(Q(t)=\sum q_jt^j\). If \(Q\ne0\), put
\[
 M=\max\{j:q_j\ne0\},\quad \epsilon_Q=\operatorname{sign}(q_M),
 \quad S_Q=\sum_{j<M}|q_j|,\quad
 R_Q=1+\frac{S_Q}{|q_M|},\quad
 C_Q=\sum_{j=0}^M|q_j|R_Q^j.
\]
If \(Q=0\), put \(\epsilon_Q=1,R_Q=1,C_Q=0\).
The condition \(H_{2,\mathrm{dom}}\) is
\[
                 \epsilon_QJ_7>C_Q/105.                         \tag{10}
\]
These conditions consist of finitely many specified derivatives,
integrals, arithmetic operations, and comparisons of the given
geometric data. No decision algorithm for arbitrary black-box smooth
functions is asserted.

**Theorem.** The following conclusions hold.

1. The construction (1)--(7) uses the complete original finite jet
   equations through the degree \(n+6\) compatibility, for every positive
   even \(n\), including \(n=2\). Its raw residual, before adding the
   degree-\(n+4\) free harmonic, is \((n+6)h_nE_n(C)\).
   Adding \(y(s)H_{n+4}\) and its complete degree-\(n+5\) response gives
   exactly
   \[
       \mathcal L_{n+4}y+(n+6)h_nE_n(C)=0.                       \tag{11}
   \]
   Equation (11) has a smooth periodic solution if and only if
   \(\Theta_n(C)=0\); when it has one, its arbitrary homogeneous constant
   is retained.

2. If \(O_j^{(1)}\) denotes the accepted first obstruction, normalized
   explicitly by
   \[
   O_j^{(1)}=\frac{j(j+3)}{j+2}
      \left[J_5+Z+\frac{K_{\rm new}}{2(j+1)(j+3)}\right],
   \]
   the full propagated constant response satisfies
   \[
       \Theta_n(C+\eta)-\Theta_n(C)=\eta O_{n+2}^{(1)}=0.
                                                                    \tag{12}
   \]
   All legal smooth periodic particular-representative changes give the
   same period. The exact evaluation is
   \[
       \boxed{\frac{\Theta_n}{n(n+5)/(n+4)}=J_7+B_n^{(2)}}.       \tag{13}
   \]
   In particular the seventh-wall term is a sum. The part of
   \(B_n^{(2)}\) involving sixth-wall coefficients is exactly
   \[
       4\int_0^L\frac{w^2}{\tau}(e f_{1,6}-a f_{2,6})\,ds .
                                                                    \tag{14}
   \]
   All remaining terms are given by the finite prescription (1)--(7);
   no unspecified residual is part of the definition.

3. The expression in (13) is the restriction to positive even integers
   of a single real rational function of \(n\), with
   \[
      \mathfrak d(n)[J_7+B_n^{(2)}]
              \text{ a polynomial of degree at most }8.        \tag{15}
   \]
   This is a proven upper bound, not a claimed exact generic degree.
   Formula (8) therefore gives exactly the coefficients of
   \(\mathfrak d(2+t)B_{2+t}^{(2)}\). There are no missing low-order or
   residue-class exceptions. A change of marked origin on the same
   oriented curve from \(0\) to \(b\) multiplies \(J_7\),
   \(B_n^{(2)}\), and all \(p_j,q_j\) by the common positive factor
   \(e^{-4\psi(b)}\); both conditions in (9)--(10) are consequently
   independent of this choice.

4. Every nonzero real projection of a hypothetical actual common field
   with \(F_1=F_2\) has a finite positive even origin \(n\) and must
   satisfy \(J_7+B_n^{(2)}=0\). The two actual real phases supply two
   distinct such origins after real constant elimination.
   \(H_{2,\mathrm{mon}}\) permits at most one positive even zero, and
   \(H_{2,\mathrm{dom}}\) permits none. Consequently
   \[
      \boxed{\text{(D0) and }(H_{2,\mathrm{mon}}\text{ or }
           H_{2,\mathrm{dom}})\quad\Longrightarrow\quad
             F_1\not\equiv F_2.}                               \tag{16}
   \]
   This is a new conditional exclusion of the stated original pair,
   with the fixed coefficient-one incident plane, original complete
   walls, and actual complete sources.

5. The dominance condition is compatible with arbitrary fixed lower
   data satisfying (D0) at the coefficient level: the seventh-wall sum
   alone can change \(J_7\) to either sign and arbitrary finite size.
   More precisely, relative to any already existing pair of smooth
   geometries satisfying all the stated geometric (D0) hypotheses, the
   first wall can be modified in an arbitrarily small collar by a
   \(C^1\)-small smooth perturbation which preserves the curve, the
   frame, all wall jets through six and their \(s\)-derivatives, and all
   the stated topological and exposure hypotheses, while prescribing
   \(J_7\) sufficiently far in the sign required by (10).
   This is a relative geometric compatibility statement. It asserts
   neither existence of a starting admissible (D0) geometry nor
   realization of an equal-data physical pair, and is not used to
   replace the given walls in (16).

All boundary expansions here are finite one-sided jets. No analytic wall,
convergent formal tower, genericity, density, or unconditional nonempty
family is asserted. Twist zeros, other angles, unrestricted (D0), and
general N/X/CB/SC uniqueness remain outside this theorem.
