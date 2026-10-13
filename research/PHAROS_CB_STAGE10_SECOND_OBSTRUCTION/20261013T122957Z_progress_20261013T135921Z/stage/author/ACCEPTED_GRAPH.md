---
fact_id: 49bf9327e2f93d1d
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
# Proof of the complete second obstruction and scoped exclusion

## 1. Accepted input and the exact finite-jet equation

The sole direct predecessor is fact 5c672a0e2a039ba2. Its full statement
and proof are used at their stated scopes: the complete conjugated
finite-jet equation, the first obstruction for every positive even
origin, its full inhomogeneous periodic equation, and the actual
two-real-origin entrance for the original coefficient-one plane.
Its predecessors e134fee5ad2d6fa8 and 2c98210dc59fde04 are not used outside
the scopes already included in that fact. No external theorem, computed
sample, unverified note, or independent helper result is a premise of
this proof.

Let rho=xX+yY, h=1-rho, Jrot=-Y partial_X+X partial_Y,
D=partial_s-tau Jrot, and beta=D rho=xi1 X+xi2 Y. In a sufficiently
small tube h>0. The accepted exact equation for W=h^(1/2)U is

 [Delta_perp+D(h^(-2)D)+k^2+Kc/(4h^2)
             +(D beta)/(2h^3)+5 beta^2/(4h^4)]W=0.             (P1)

Its wall substitutions are the original zero wall substitutions,
because h^(1/2) is a positive real unit. This multiplication also
preserves the leading section and the real physical span. We use it as
an exact change of finite jets; there is no assertion of PDE continuation
through material or convergence of a normal series.

Expand only the raising terms needed for the present row. The coefficient
of transverse degree a in the operator other than Delta_perp is

 Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
      +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)(D beta)/4
      +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).          (P2)

For example h^(-2) has coefficient (a+1)rho^a;
2 beta h^(-3)D has coefficient a(a+1)rho^(a-1)beta D;
the last coefficient is (5/4)binom(a+1,3).
A zero numerical coefficient is omitted before a negative power would
be read. Thus Q0 through Q4 in (P2) are the complete operators required,
including every potential and derivative term. The finite equations are

 Delta_perp W_(n+j)=-sum_(a=0)^(j-2) Q_a W_(n+j-2-a),
                         j=1,...,6,                         (P3)

with an empty sum for j=1 and W_n=h_n H_n.
In particular W_(n+5) is absent from the final PDE source but present
in both final wall substitutions.

## 2. The forced primitive and the first four solved rows

Write M=n+1 and ell=ell0-M delta/tau. The accepted first-row calculation
gives the canonical second section

 W_(n+2)=h_n{r_perp^2(p H_n+q C_n)+B_n C_(n+2)}
                         +z_n H_(n+2),
 p=-(ell'+ell^2-n^2 tau^2+k^2+Kc/4)/(4M),
 q=n(2tau ell+tau')/(4M)=-n delta/2,
 B_n=n[(f-b)/2+M ae].                                    (P4)

The first odd section is -n h_n[a C_(n+1)+e H_(n+1)].
The complete odd response to the last term in (P4) is
-(n+2)z_n[a C_(n+3)+e H_(n+3)]. Neither this function nor its
descendants will be removed.

For clarity the accepted full local first forcing is

 F_n=(d1-d2)+B+n Lcal+Sder/(n+3)
                         +2R/[(n+1)(n+3)],
 Lcal=delta(a^2-e^2)+tau(aa'-ee'),
 Sder=tau Vaux'+2delta Vaux.                             (P5)

Fact 5c672a0e2a039ba2 proves (P5) from the entire first finite row,
with the normalizations in its statement; it is not inferred from the
value of its periodic integral. It also proves

 (w/tau)Lcal=[w(a^2-e^2)/2]',
 (w/tau)Sder=(w Vaux)',
 L_(n+2) z_n=-n(n+4)h_n F_n,                             (P6)

where L_j here denotes the scalar operator mathcal L_j in the statement.
The complete solution of this forced equation is

 z_n=h_(n+2)[C-kappa_n integral_0^s (w/tau)F_n],
 kappa_n=n(n+3)/(n+2).                                  (P7)

Use (P5)--(P6) to perform only the two exact-derivative integrations.
This gives

 integral_0^s (w/tau)F_n
   =I0+n DeltaLambda+DeltaV/(n+3)
                              +2IR/[(n+1)(n+3)].        (P8)

Since h_(n+2)/h_n=w^(-1), (P7)--(P8) give exactly (2).
The periods of I0 and IR are respectively J5+Z and Knew/4. On (D0)
they vanish, and the other two differences in (P8) are periodic
functions by their explicit endpoint definitions. All constants C
therefore remain available, and every coefficient in (2) is smooth and
periodic. This proves the required periodicity without replacing z_n
by a homogeneous solution.

## 3. Verification of the real harmonic prescription

In the array calculations and denominator tables, V_j denotes the
array mathcal V_j in the statement. The scalar potential in (P4)
has been written out as k^2+Kc/4 to distinguish it from the array V0.

For a homogeneous function of degree d=n+j with angular frequency
m=n+q, the transverse Laplacian on the unit circle multiplies its
angular coefficient by

 d^2-m^2=(j-q)(2n+j+q).                                (P9)

For n>=2 and q=2-j,4-j,...,j-2 these factors are positive.
The smallest variable factor is 2(n+1). The homogeneous extension is
a polynomial: equivalently its complex angular factor has exponents

 A=n+(j+q)/2,   B=(j-q)/2

in (X+iY)^A(X-iY)^B, both nonnegative integers. This observation
only defines the real cosine and sine basis; all coefficient
operations in the statement are real. It includes signed frequencies
at n=2 and zero sine modes, without treating duplicate tags as
independent polynomials.

On the unit circle D acts on a real pair as
(c'-tau m s,s'+tau m c). Dividing W by h_n adds ell to each derivative,
which is exactly T_q. The four elementary products of cos(theta) and
sin(theta) with cos(m theta) and sin(m theta) give the two shifts in
M(u,v). Applying them to rho, beta, and D beta gives (3) directly
from (P2), in the displayed order. In particular T^2 differentiates
ell, tau, the wall functions, and every primitive as required.

At the first ray v1=(1,0), with wall direction w1=(0,1), the
degree-(n+j) complex angular factor at v1+u w1 is

 (1+iu)^(n+(j+q)/2)(1-iu)^((j-q)/2).

Its coefficient of u^h is i^h D_(j,q,h), by the binomial theorem.
At the second ray v2=(0,1), with the actual graph direction
w2=(-1,0), the same expression is multiplied by
sigma_n i^q, where sigma_n=(-1)^(n/2).
Replacing u by f_i(s,t)/t, and extracting total degree n+k, gives
precisely the finite composition coefficient A_(i,k-j,h).
Thus the exact lower wall shifts satisfy

 S_(1,k)=h_n U_(1,k),    S_(2,k)=sigma_n h_n U_(2,k).     (P10)

All terms with j<k occur in (4). This also proves there is a single
rational formula across the two even residue classes.

Dividing the source coefficient in (P3) by (P9) proves (5).
The first ray value of the particular is sum p^c. The cosine
harmonic has first ray value one, so (6) fixes its coefficient.
For odd j the second ray value of the sine harmonic, divided by
sigma_n, is sin(j pi/2)=1 or -1. The cosine modes vanish on this
ray. This gives the odd line of (6), uniquely.

At j=2, the construction just checked agrees with (P4); its only free
harmonic is z_n H_(n+2). At j=3, odd uniqueness gives the accepted
complete third section including its z_n response.
At j=4, the compatibility of the two ray values is exactly the complete
first obstruction equation in (P6), which (2) solves.
The choice s_(4,4)=0 fixes one periodic particular section. At j=5,
odd uniqueness again imposes both full wall values. Therefore the
prescription solves every required lower PDE and both wall substitutions
through n+5. It does not assume existence of an infinite formal field.

## 4. The whole degree n+6 projection and seventh- and sixth-wall terms

Let r=n+6. If Q is homogeneous of degree r, integration by parts on
[0,pi/2] gives

 P_r(Delta_perp Q)=r[Q(v1)-sigma_r Q(v2)],
 P_r F=integral_0^(pi/2) sin(r theta)F(cos theta,sin theta)dtheta,
 sigma_r=cos(r pi/2)=-sigma_n.                          (P11)

Indeed on the unit circle Delta_perp Q=Q_(theta theta)+r^2 Q,
the endpoint sine values vanish, and the endpoint cosines give (P11).
Thus the necessary and sufficient compatibility of a polynomial
solution of the final PDE with ray values -S1,-S2 is
P_r(source)+r(S1-sigma_r S2)=0. Sufficiency also follows from (P9):
the source has only frequencies of magnitude at most r-2; its
particular polynomial is fixed by those divisions, a cosine harmonic
fixes the first ray, and (P11) fixes the second. A sine harmonic
remains free.

In G6 the offsets are -4,-2,0,2,4. All sine projections vanish.
For a cosine frequency m=n+q, product-to-sum integration gives

 P_r cos(m theta)
  =[1-cos((r+m)pi/2)]/[2(r+m)]
   +[1-cos((r-m)pi/2)]/[2(r-m)].                       (P12)

The nonzero offsets are exactly -4,0,4, with respective values

 r/[10(n+1)],   r/[6(n+3)],   r/[2(n+5)].              (P13)

The zero-frequency value and n=2's negative frequency are already
included in this formula. Equations (P10)--(P13) show that the complete
raw residual is r h_n E_n(C), exactly as defined in (7).
In particular it includes U_(1,6) and U_(2,6), hence W_(n+5).

The seventh coefficients cannot have entered an earlier section or a
PDE operator. Their only occurrence is the first displacement of
W_n. Direct differentiation gives

 partial_Y H_n(1,0)=n,
 (-partial_X)H_n(0,1)=n sigma_n.

Because sigma_r=-sigma_n, their whole residual is
n(n+6)h_n(f17+f27). Thus E_n contains exactly
n(f17+f27); extracting those coefficients gives (13) and its sum sign.

For completeness the sixth coefficients also have a closed contribution.
They enter W_(n+5) only through W_n's first wall shifts, producing

 -n h_n[f16 C_(n+5)+f26 H_(n+5)].

Their two final derivatives contribute
n(n+5)h_n(e f16-a f26) to the combined lower wall shift.
The only other final occurrences are the first shifts of
W_(n+1)=-n h_n[a C_(n+1)+e H_(n+1)], which contribute
-n(n+1)h_n(e f16-a f26).
The difference in the combined lower wall shift is
4n h_n(e f16-a f26). The raw angular residual multiplies that
shift by n+6, so its contribution is
4n(n+6)h_n(e f16-a f26). No sixth coefficient occurs in the final
PDE source through W_(n+4). Dividing this raw contribution by
n(n+6)h_n and integrating with w^2/tau proves (14).

## 5. New harmonic transport, constants, and representative invariance

Put j=n+4 and add y H_j to the degree-j section. Its full next response
is -j y[a C_(j+1)+e H_(j+1)]. This is harmonic, and its two coefficients
are forced by the quadratic-wall displacements of yH_j.
The final source contribution is -Q0(yH_j).
Its cosine coefficient is j(2tau y'+tau'y), whose angular projection
is multiplied by (j+2)/[2(j+1)].
The combined two wall shifts contribute j delta y, multiplied by j+2
in the raw residual; the quadratic products cancel.
Their sum is exactly

 L_j y=j(j+2)/(j+1)[tau y'+(tau'/2+(j+1)delta)y].        (P14)

This proves (11), including the full n+5 response. Since L_j h_j=0,
the entire solution of this row is

 y=h_j[C4-integral_0^s (n+6)h_n E_n(C)/(c_(j,1)h_j)] . (P15)

Every homogeneous constant C4 is retained.
The integrand has period integral Theta_n(C), because
h_n/h_(n+4)=w^2 and c_(n+4,1)=(n+4)(n+6)tau/(n+5).
Consequently (P15) is periodic exactly when Theta_n(C)=0.
The preceding polynomial sufficiency argument then constructs the
degree n+6 section, still with its own arbitrary sine harmonic.

We now compute the response to C before selecting C=0 for the period.
Set m=n+2 and replace C by C+eta in the full five sections.
The complete difference chain is:

 degree m:       eta h_m H_m;
 degree m+1:    -eta m h_m[a C_(m+1)+e H_(m+1)];
 degree m+2:     eta times the accepted canonical second section
                 for origin m, with its additional H_(m+2)
                 coefficient zero;
 degree m+3:     eta times the accepted complete canonical third
                 section for that origin.

To check the third line, its only PDE source is -Q0(eta h_m H_m).
The inverse factor in (5) is 4(m+1), exactly the accepted second
particular factor. Both ray values are its complete origin-m lower
shifts, and the additional sine harmonic is zero in both prescriptions.
Thus the polynomials coincide. For the fourth line the sources are
-Q0 of the entire degree m+1 difference and -Q1 of the degree m
difference, and both wall values include that just-matched degree m+2
section. Odd uniqueness proves equality with the entire third
section, not only its leading harmonic.
This verifies all propagated states through n+5.

It follows, in this fixed real harmonic prescription, that the raw
residual difference is exactly eta times the accepted raw first
residual R_m^(1). With a different smooth periodic particular
prescription, the degree m+2 comparison can instead differ by
chi(s)H_(m+2). Its degree m+3 comparison then differs by
-(m+2)chi[a C_(m+3)+e H_(m+3)], and (P14) adds
L_(m+2)chi to the raw residual. The normalization is the same
c_(m+2,1)h_(m+2) as in the accepted definition of O_m^(1).
The derivative contribution has period

 integral_0^L L_(m+2)chi/(c_(m+2,1)h_(m+2))
       =integral_0^L (chi/h_(m+2))'=0.                 (P16)

Thus the exact change is eta O_m^(1), with no extra degree factor.
On (D0) the accepted formula gives O_m^(1)=0 for every positive
even m, proving (12).

A legal representative change at degree n+2 is paid by subtracting
the same periodic function from its free coefficient. This keeps
the full degree n+2 section unchanged; the complete degree n+3
section is then unchanged by odd uniqueness. Any remaining
degree n+4 difference is a periodic sine harmonic, whose full
n+5 response and zero-period transport are given by (P14)--(P16).
An independent change of the integration constant is exactly the
chain just computed. This covers all legal periodic representatives.
It justifies selecting C=0 in (7) while keeping the entire particular
function (2). It says nothing about any n+8 row.

## 6. Rational degree dependence and the two removable even factors

In this section n is an algebraic parameter in the explicitly printed
coefficient formulas. The functions I0,IR,DeltaLambda,DeltaV and all
geometric data are independent of n. Formula (2) has denominator
dividing (n+1)(n+2). T is affine in n, all M maps are independent of n,
and each wall coefficient D_(j,q,h) is polynomial of degree at most h.
Derivatives in s do not add n denominators.

Write A_r=n+r. The complete frequency-resolved denominator audit is

 row    particular offsets        particular denominator bounds     harmonic bound
 V2     0                         A1                                A1 A2
 V3     -1,1                      A1, A2                            A1 A2
 V4     -2,0,2                    A1, A1 A2, A1 A2 A3               A1 A2 A3
 V5     -3,-1,1,3                 A1, A1 A2, A1 A2 A3,
                                  A1 A2 A4                          A1 A2 A3 A4.       (P17)

Each entry can be checked before any cancellation between unrelated
coefficients. For V4 offset -2 only Q2V0 can reach it; its division
introduces A1. At offset 0, Q0V2 can use only V2 offset 0, and the
other sources are regular or have A1; its division introduces A2.
At offset 2, the full V2 harmonic can occur, with A1 A2, and the
division introduces A3. For V5 the sources at offsets -3,-1,1,3
have respectively bounds 1,A1,A1 A2,A1 A2; their new divisions
introduce A1,A2,A3,A4. In the last two entries a common A1 A2
bound includes all relevant lower sources. The harmonic bounds
follow by the linear wall sums from already constructed sections.
For V2 its cosine harmonic is actually polynomial, but the sine
harmonic has the stated A1 A2 bound.

Before the final angular divisions, the selected G6 offsets
-4,0,4 have denominator bounds 1,A1 A2,A1 A2 A3.
After (P13) their bounds are A1,A1 A2 A3,A1 A2 A3 A5.
The wall terms have bound A1 A2 A3 A4. Thus the product A1...A5
clears E_n, without any repeated factor.

We can remove A4 pointwise by using the full fifth-section derivatives.
Let g^c_q,g^s_q be the coefficients of G5. Direct substitution of
the harmonic coefficients in (6) gives

 D1=partial_(w1)W_(n+5)(v1)/h_n
    =-(n+5)U_(2,5)-g^s_(-3)/(2A1)+g^s_(-1)/6
                              -g^s_1/(2A3)+g^s_3/2,
 D2=partial_(w2)W_(n+5)(v2)/(sigma_n h_n)
    =(n+5)U_(1,5)+g^c_(-3)/(2A1)+g^c_(-1)/6
                              +g^c_1/(2A3)+g^c_3/2.     (P18)

Here is the complete sign and division check. Put d=n+5,m=n+q.
The first derivative multiplies each particular sine coefficient
by m-d sin(q pi/2); the second multiplies each particular cosine
coefficient by d-m sin(q pi/2). Divide by (d-m)(d+m).
For q=-3,-1,1,3 the values of sin(q pi/2) are 1,-1,1,-1.
The resulting first factors are -1/(2A1),1/6,-1/(2A3),1/2;
the second factors are 1/(2A1),1/6,1/(2A3),1/2.
The remaining harmonic terms are the two U terms printed in (P18).
This checks the actual direction w2=-partial_X as well.

In U_(1,6)+U_(2,6), the entire j=5 contribution is a D1+e D2.
The other terms use only V0 through V4. By (P17)--(P18) all of
them have denominator dividing A1 A2 A3. The final bulk adds A5,
so

 d_star(n)=A1 A2 A3 A5 clears E_n pointwise.            (P19)

For growth, V0 is O(1), V1 is O(n), and (2) is O(n^2).
Inductively a source Q_a V_l increases growth by at most two powers,
a particular inverse reduces it by one, and a wall shift from l
to j multiplies by a polynomial of degree at most j-l.
Thus V_j=O(n^j) for j<=5. The final wall sum is O(n^6),
and the final projected source divided by n+6 is O(n^5).
Consequently E_n=O(n^6).

The apparent factor 1/n in (7) is removable. At the algebraic
parameter n=0 the complete physical polynomial sections vanish:
H0=0, Z0(0)=0, all particular inverse factors are nonzero,
odd two-ray solutions are unique, and the even free sine coefficients
have been set to zero. Coincident signed frequencies must first be
combined, which is legitimate because their inverse multipliers agree.
This proves E_0(0)=0 for every s. The same argument includes the
seventh coefficients. Therefore d_star E_n(0)/n is a polynomial
of degree at most nine. Integrating its finitely many coefficients
against w^2/tau preserves this assertion.

The remaining even factor A2 disappears after the periodic integral.
This is a Laurent-residue argument about finite rational formulas,
not a claim of a negative physical origin or a ray identity for
arbitrary real n. Take the coefficient residues at n=-2, and then
combine their signed harmonics at that even integer. Every possible
pole is simple by (P17). Multiplication by h_n is analytic in n
and periodic in s.

The relative degree-0 and degree-1 sections have no pole.
In V2 only Z_n can have a pole at -2; its sine frequency n+2
specializes to zero, so the entire degree-zero residue polynomial
vanishes. The other V2 sector has denominator A1 and is regular.

In V3 the potentially singular particular at q=1 has degree one
and frequency -1. Its q=3 cosine correction subtracts its cosine
coefficient, and its q=3 sine correction adds its sine coefficient.
Thus its residues cancel using cos(-theta)=cos(theta) and
sin(-theta)=-sin(theta). The full Z_n response has the prefactor
n+2, so is regular. The complete degree-one residue is zero.

In V4 the q=-2 sector is regular. The potentially singular q=0
sector has degree two and frequency -2. The q=2 sine residue has
frequency zero and is physically zero. No q=2 cosine pole survives:
the only possible source is Q0 on Z_n H_(n+2), whose cosine
coefficient contains the factor n+2. Explicitly T^2 applied to a
pure sine coefficient s has cosine coefficient
-(n+2)[2tau s'+(tau'+2ell_n tau)s]. This cancels its simple pole.
The q=4 harmonic can have frequency two. Hence the whole V4
residue, after multiplication by h_(-2), is a homogeneous degree-two
polynomial. Its Laplacian and its two ray values vanish, because
the full lower residues vanish. It must be chi(s)H2 for a smooth
periodic chi.

The V5 residue is also a genuine degree-three polynomial. Its
q=-3 sector, the only frequency whose absolute value could exceed
three, is regular at -2. All remaining signed frequencies have
absolute value at most three. Its PDE source has zero residue
because the full V3 and V2 residues vanish. Its two boundary
values come solely from the quadratic shifts of chi H2.
Odd uniqueness therefore gives exactly
-2chi[a C3+e H3].

The complete final raw residue is consequently L2 chi, by (P14).
This residue has a homogeneous degree-two PDE source, so the
specialized angular projection is legitimate. In particular the
otherwise excessive source offsets q=-4,-2 have no pole at -2;
only the polynomial residue is projected. The coefficients in (P13)
at this even integer agree with its actual Green integral.
Regular parameter changes of ray factors cannot create a pole,
since all coefficient poles are simple.

The normalizing denominator at -2 is c_(2,1)h2, which is nonzero,
and its periodic integral of the residue is
integral (chi/h2)'=0. The scalar relating Theta_n to the normalized
integral E_n/n is n(n+5)/(n+4), whose value at -2 is -3, also
nonzero. Thus the integrated rational function in (13) has zero
residue at -2. Cancelling A2 in its denominator proves (15):
the resulting degree is at most eight over
mathfrak d(n)=A1 A3 A5. The seventh term is constant in n and
does not affect any of these removability arguments.

This proof establishes polynomiality and the degree bound before any
evaluation at finitely many n. The nine values in (8) recover that
already-proved polynomial by the explicit Lagrange formula; they do not
supply an inference from finite samples to all degrees.

## 7. Change of marked origin

Keep the oriented curve and its actual frame fixed and choose a new
marked origin b. Then psi_b(s)=psi(s)-psi(b) and

 w_b=e^(-2psi(b))w,
 h_j^b=alpha_j h_j,
 alpha_j=sqrt(|tau(b)|/|tau(0)|) exp((j+1)psi(b)).       (P20)

Each alpha_j is a positive constant in s. Formula (P7), with lower
limit b and the new normalization, gives

 z_n^b(0;s)=alpha_n z_n^0(0;s)
     +alpha_n kappa_n h_(n+2)(s)
                         integral_0^b(w/tau)F_n.       (P21)

The second term is a full constant column, whose period is zero
on (D0) by Section 5. All its descendants must be included for
that conclusion. The remaining leading column scales by alpha_n,
while its new period denominator scales by alpha_(n+4).
Thus Theta_n^b=e^(-4psi(b))Theta_n^0.
J7 has that same factor directly from its weight, hence so does B2.
Every coefficient in (8)--(9) has the same positive scaling.
The sign and radius in (10) are invariant, C_Q scales by that factor,
and J7 does as well. Both finite conditions are independent of the
marked origin. The zero conditions in (D0) are also preserved.

## 8. The finite coefficient tests and the actual original pair

Let P(t)=mathfrak d(2+t)[J7+B_(2+t)^(2)].
By Section 6 this is exactly the polynomial (9). Under either
nonconstant alternative of H2_mon it is strictly monotone on
t>=0: each nonconstant power is increasing, and at least one
coefficient has the common strict sign. Under its constant alternative
it has no zero. Since mathfrak d(n)>0 for n>=2, there is at most
one positive even zero of the normalized period.

For H2_dom, write Q(t)=sum q_jt^j. For 0<=t<=R_Q,
|Q(t)|<=C_Q and mathfrak d(2+t)>=mathfrak d(2)=105. Hence

 epsilon_Q P(t)>=105 epsilon_Q J7-C_Q>0.             (P22)

For nonconstant Q and t>=R_Q>=1,

 epsilon_Q Q(t)>=|q_M|t^M-S_Q t^(M-1)>0,             (P23)

because |q_M|R_Q=|q_M|+S_Q.
For nonzero constant Q its signed value is positive; for Q=0 it is
zero. In every case the signed J7 term is positive by (10).
Thus P has no zero for t>=0. This proves the dominance claim by
finite inequalities on explicitly specified coefficients.

Now suppose the two actual complete complex far fields agree.
Fact 5c672a0e2a039ba2 supplies a common one-sided jet on the exposed
curve for the original fields, and gives a finite even origin
for every nonzero real projection. Its leading section is
alpha h_n H_n for a nonzero real constant alpha. Divide this
projection by alpha solely for calculating its normalized necessary
row. Its actual coefficients obey the complete equations in
Sections 1--5, including some constant C and its actual periodic
degree n+4 amplitude. Equation (P15) forces Theta_n=0, hence
J7+B_n^(2)=0.

The real span of Re U1 and Im U1 has dimension two by the accepted
unit-plane-at-infinity entrance. If two independent real elements
have the same leading degree n, their leading coefficients are
alpha1 h_n and alpha2 h_n with real constants. Subtracting
(alpha2/alpha1) times the first from the second leaves a nonzero
actual real projection with a strictly larger finite first degree.
Thus two distinct positive even origins always occur.
They contradict either finite condition just proved. This establishes
(16) for the given original pair, without modifying its walls,
sources, wave, or measurement. The dominance test already excludes
one nonzero projection, but the same accepted two-origin consumer
also applies to it.

## 9. Compatibility of the new condition with fixed lower geometry

The lower expression B2 uses no seventh coefficient by Sections 3--4.
The old (D0) data use only wall orders through five. For a nonnegative
smooth periodic function chi not identically zero, set

 c_chi=integral_0^L (w^2/tau)chi .

Because tau has one constant sign on the connected circle, c_chi
is nonzero. Changing f17 by lambda chi changes only
J7 by lambda c_chi, with every q_j fixed. Thus at the level of
coefficient data (10) can be achieved for either required sign by
a sufficiently large finite lambda. It is not forced to fail by (D0).

Here is a relative geometric implementation, with no starting geometry
asserted to exist. Suppose a pair of complete smooth walls satisfying
the geometric hypotheses and (D0) is given. Use its existing embedded
tube, and choose smooth compactly supported cutoff functions b,b0,
both equal to one near zero. For a fixed finite lambda, let
epsilon>0 be sufficiently small and define in that tube

 (s,X,Y) maps to
 (s,X,Y+lambda chi(s)X^7 b(X/epsilon)
                          b0((Y-f1(s,X))/epsilon)).               (P24)

Its Y derivative is 1+O(|lambda|epsilon^6), uniformly on the compact
s circle. For small epsilon it is strictly positive; on each Y line
it is the identity outside a compact interval and is therefore
bijective. The full map keeps s and X fixed, has a smooth inverse
from its nonzero Y derivative, and equals the identity near the
tube boundary. Extending it by the identity defines a global smooth
diffeomorphism of physical space through the tube chart.

Apply this diffeomorphism only to the first obstacle; leave the second
wall fixed. On the first graph, b0(0)=1, so its new graph is exactly

 f1_lambda(s,t)=f1(s,t)+lambda chi(s)t^7 b(t/epsilon).       (P25)

All its transverse jets through six, with every s derivative, are
unchanged at t=0. The seventh coefficient changes by lambda chi.
In particular the intersection curve, both normals on it, their
adapted frame and x,y,tau are unchanged exactly, as are (D0) and
every coefficient q_j. The displacement is O(|lambda|epsilon^7)
and its first derivatives are O(|lambda|epsilon^6) plus bounded
s-derivative terms of order epsilon^7. Thus it is arbitrarily
C1-small for that prescribed finite seventh jet.

A global diffeomorphism preserves nonempty bounded material, its
path connectedness, connected complete embedded boundary, one-sided
smoothness, and connected own exterior for the first obstacle.
The second retains its original properties. Exposure to the unbounded
common fluid can be checked without assuming it is preserved by an
arbitrary pair perturbation. Cover the compact curve by finitely many
transverse chart neighborhoods. In each choose a fluid point on a
sufficiently short positive diagonal X=Y>0, and choose a path from
that point through the old unbounded common exterior to a fixed
exterior point. The finitely many compact path pieces avoid the
walls and the curve, so have positive distance from them.
Take the support of (P24) thinner than that distance.
Those paths and their endpoints are untouched.

For the changed local charts, f1_lambda=O(t^2), f2=O(t^2), and their
slopes remain uniformly small. The connected local common-fluid
quadrant therefore contains the short positive diagonal and connects
to its untouched anchor. One can also see the fluid inequalities
directly on X=Y=t>0: Y-f1_lambda(s,X)>0 and
X+f2(s,Y)>0 for small t, uniformly in s. Consequently the local
quadrant still joins the unbounded common exterior, and every curve
point remains on its boundary. The transverse orthogonality and
nowhere-zero twist along the curve persist exactly.

Choosing lambda to meet (10), followed by a sufficiently small
epsilon, proves the relative compatibility statement.
It does not produce a starting closed-loop (D0) geometry, claim that
a given original pair satisfies the inequality, construct an
equal-data field, or change the original pair in the exclusion
argument of Section 8. No genericity, density, or general uniqueness
conclusion follows from this relative freedom.

All steps use finite one-sided coefficients and accepted physical
entrance results. The full second period, its invariances, its
all-even finite formula, and the conditional new original-pair
exclusion are thereby established at the stated scope.

## intuition
The full finite real harmonic jet response gives a second periodic scalar whose free-constant dependence descends to the already-zero first obstruction. Exact frequency tracking and periodic transport residues leave a finite rational sequence; explicit finite polynomial tests exclude the two distinct actual unit-plane origins.
