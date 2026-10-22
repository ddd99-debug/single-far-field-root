started_at_utc: 2026-10-13T13:39:21.186253+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

2026-10-13T13:39:26.405922Z ERROR codex_models_manager::manager: failed to refresh available models: timeout waiting for child process to exit
OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a1357d-4c46-7183-8ccf-b5e3e5fc54c1
--------
user
Run_id: 20261013T133921Z_caf68b6de4c5. Statement: # Complete second periodic obstruction on the double-degenerate orthogonal loop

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json.
codex
I’ll use the required verification skills to check the proof in order, read the cited fact, and write the verdict to the specified JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat ../fact_graph/facts/5c672a0e2a039ba2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 5c672a0e2a039ba2
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04]
glossary_introduces: {}
external_refs: []
---

## statement
# Nondegenerate orthogonal-loop exclusion for the original pair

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

Here is a finite-row definition of the obstruction in the theorem. It is
given before its evaluation, to fix its normalization independently of
the proposed formula. Let \(n\ge2\) be any even integer. For every integer
\(j\ge0\) define \(H_j,C_j\), and for every positive even integer \(j\)
define \(h_j\), by
\[
H_j=\operatorname{Im}(X+iY)^j,\quad
C_j=\operatorname{Re}(X+iY)^j,\quad r_\perp^2=X^2+Y^2,
\quad h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},
\quad A=h_n.
\]
In particular \(H_0=0,C_0=1\). Put \(\rho=xX+yY\),
\(h=1-\rho\), \(J_{\rm rot}=-Y\partial_X+X\partial_Y\),
\(D=\partial_s-\tau J_{\rm rot}\), and \(\beta=D\rho\).
All operator products act on everything to their right. Define the
homogeneous-degree-preserving, raising-one and raising-two operators
\[
\begin{split}
L_0&=D^2+V_0,\\
L_1&=2\rho D^2+2\beta D+K_c\rho/2+(D\beta)/2,\\
L_2&=3\rho^2D^2+6\rho\beta D+3K_c\rho^2/4
                          +3\rho(D\beta)/2+5\beta^2/4.
\end{split}
\]
Construct homogeneous polynomials \(W_n,W_{n+1},W_{n+2},W_{n+3}\), with
smooth periodic coefficients, by \(W_n=AH_n\) and
\[
\Delta_\perp W_{n+1}=0,\quad
\Delta_\perp W_{n+2}=-L_0W_n,\quad
\Delta_\perp W_{n+3}=-L_0W_{n+1}-L_1W_n.
\]
At each degree impose the full Taylor substitution of both stated wall
graphs to that degree, with all degrees below \(n\) zero. The odd sections
are unique. For the even section fix the representative with no additional
\(H_{n+2}\) summand:
\[
\begin{gathered}
M=n+1,\quad \ell=A'/A=\ell_0-(n+1)\delta/\tau,\quad
C_\tau=2\tau\ell+\tau',\\
p_n=-[\ell'+\ell^2-n^2\tau^2+V_0]/(4M),\quad
q_n=nC_\tau/(4M),\quad B_n=n[v+M ae],\\
W_{n+2}=A\{r_\perp^2(p_nH_n+q_nC_n)+B_nC_{n+2}\}.
\end{gathered}
\]
This construction is well defined: \(A\) solves the first compatibility
equation, as the proof shows. It is a finite polynomial construction; no
infinite formal solution is required.

Let \(r=n+4\), \(\sigma=(-1)^{n/2}\), and
\[
\begin{split}
S_1&=[t^r]\sum_{j=n}^{n+3}W_j(s,t,f_1(s,t)),\\
S_2&=[t^r]\sum_{j=n}^{n+3}W_j(s,-f_2(s,t),t),\\
\mathscr F&=-L_0W_{n+2}-L_1W_{n+1}-L_2W_n,\\
\mathscr P_rQ&=\int_0^{\pi/2}\sin(r\theta)
                           Q(s,\cos\theta,\sin\theta)\,d\theta,\\
\mathscr R_n&=\mathscr P_r\mathscr F+r(S_1-\sigma S_2),\\
c_{n+2,1}&=\frac{(n+2)(n+4)}{n+3}\tau,\qquad
O_n=\int_0^L\frac{\mathscr R_n}{c_{n+2,1}h_{n+2}}\,ds.
\end{split}
\]
Here \([t^r]\) means the degree-\(r\) coefficient of the finite Taylor
substitution. Thus \(O_n\) is defined from the complete PDE row and both
original walls, not from the following identity.

**Theorem.** For every positive even integer \(n\), this obstruction obeys
\[
\boxed{\frac{O_n}{n(n+3)/(n+2)}
          =J_5+Z+\frac{K_{\rm new}}{2(n+1)(n+3)}.}
\]
For each nonzero real projection of an actual common field arising from
\(F_1=F_2\), its first transverse order is a finite positive even integer
\(n\), its leading coefficient is a nonzero real multiple of \(h_n\), and
the entire next forced periodic row requires \(O_n=0\). All homogeneous
constants of that forced row are retained. Two independent real
projections of the original unit-plane field require two distinct such
origins, after a real constant elimination if their initial origins agree.
Consequently a hypothetical equal-far-field pair necessarily satisfies
\[
K_{\rm new}=0,\qquad J_5+Z=0.
\]
In particular, under precisely the geometric hypotheses printed here,
\[
\boxed{(K_{\rm new},J_5+Z)\ne(0,0)\quad\Longrightarrow\quad
                 F_1\not\equiv F_2\text{ on }\mathbb S^2.}
\]
This is exclusion of the stated original pair. It asserts no genericity,
density or nonemptiness of the allowed geometric family, and makes no
claim for the simultaneous-zero case, twist zeros, other intersection
angles, or general uniqueness. Every use of a boundary Taylor polynomial
is finite and one-sided; no analytic wall or convergent normal series is
assumed.

## proof
# Proof of the nondegenerate orthogonal original-pair exclusion

## 1. Verified inputs and the exact orientation

The only mathematical predecessors are facts e134fee5ad2d6fa8 and
2c98210dc59fde04. We use the former's exact orthogonal transport and common
one-sided-jet scope, and the latter's finite boundary order for every real
projection of the actual coefficient-one field. Their native statements
and carrying proofs were read. The higher obstruction proved here is not
a conclusion of either predecessor.

Assume for contradiction that the two complete complex far fields in the
statement agree. Fact 2c98210dc59fde04(4), equivalently the jet entrance of
e134fee5ad2d6fa8, identifies U_1 and U_2 only on E. Near a point of the
exposed transverse curve, the two defining functions for the fluid sides,
together with a coordinate along the curve, give a connected common-fluid
positive quadrant. It meets E by exposure, hence is contained in E. Equality
of all derivatives there and their continuous one-sided limits gives one
common full jet on the curve. The zero traces of the two original fields
give both original wall substitutions of this jet. Naming the jet by a
smooth extension through one wall asserts no PDE through that material.

Here is the conversion to the predecessor, including the orientation and
factorials. Denote its normal coordinates by (u,v), so

    gamma + u nu_1 + v nu_2 = gamma + X e_1 + Y e_2,
    u=Y, v=X.

Its arclength orientation is the same T=nu_1 cross nu_2 as in this theorem.
Its twist, called tau_old here, is
nu_1' dot nu_2=e_2' dot e_1=-tau. Its first graph is
u=f_1(s,v); its second is v=-f_2(s,u). Therefore

    beta_1=6b, beta_2=-6f, beta_1-beta_2=6delta.

For even n and sigma=(-1)^(n/2),

    Im(u+iv)^n=Im(i^n conjugate(X+iY)^n)=-sigma H_n(X,Y).

Thus A=-sigma a_old. Substitution in the predecessor's exact equation
2 tau_old a_old'+tau_old' a_old=(n+1)(beta_1-beta_2)a_old/3
gives precisely

    tau A'+[tau'/2+(n+1)delta]A=0.                    (1.1)

No positive orientation of (T,e_1,e_2) is required for the metric below.
In fact the chosen swapped frame has negative orientation. The fixed
orientation is part of this statement; no extra change-of-frame invariance
is claimed.

Every nonzero real projection of U_1 is a nonzero real multiple of
Im(exp(-i theta)U_1) for some constant theta. It is nonzero in its connected
own exterior: on x=R d its incident term is an oscillatory real sine with
nonzero amplitude, and its scattered term is O(R^-1). Fact
2c98210dc59fde04(1) supplies a nonzero finite full boundary derivative for
every such projection at every original wall point.

Consequently its transverse homogeneous Taylor sections along the loop
cannot all vanish identically. If they did, differentiating them in s
would make the entire one-sided jet zero at every curve point, contrary to
that accepted finite-order statement. There is therefore a least transverse
degree n. The lowest PDE and two tangent-wall values say that this section
is a harmonic homogeneous polynomial vanishing on both axes. It must have
the form A(s)H_n; the constant and degree-one cases are zero, and the second
axis requires n even. Thus n is a positive even integer. Equation (1.1)
holds for this first section by the predecessor, or by the direct
calculation in Section 3 below.

Since tau is nowhere zero, a nonzero solution of (1.1) is alpha h_n for
one nonzero constant alpha. For a real projection alpha is real. The
function h_n in the statement is positive, periodic, and nowhere zero;
periodicity uses psi(L)=0. This proves that this actual origin degree is
constant along the loop, rather than assuming constant order in advance.

## 2. The complete operator on finite jets

The derivatives of Phi are

    Phi_s=h T+tau(Xe_2-Ye_1), Phi_X=e_1, Phi_Y=e_2,
    h=1-rho, rho=xX+yY.

The metric and positive volume density are

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,     h.

Shrink the tube so that h>0. Applying
h^-1 partial_i(h g^(ij) partial_j) gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-1 D h^-1 D
         =Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-2 D^2+h^-3 beta D,
    D=partial_s-tau J_rot, beta=D rho=xi_1 X+xi_2 Y,
    D beta=eta_1 X+eta_2 Y.                            (2.1)

In particular D acts on every coefficient to its right, including tau,
h, beta, and the s-dependent amplitudes. For example D h=-beta,
D(h^-2)=2 beta h^-3 and

    D(h^(-1/2))=beta h^(-3/2)/2,
    D^2(h^(-1/2))=(D beta)h^(-3/2)/2+3 beta^2 h^(-5/2)/4.

Set W=h^(1/2)U. Direct product differentiation in (2.1) gives the exact
equation

    [Delta_perp+D(h^-2 D)+k^2+K_c/(4h^2)
                   +(D beta)/(2h^3)+5 beta^2/(4h^4)]W=0.      (2.2)

For the transverse part the first derivatives of W cancel and leave
K_c/(4h^2). For the longitudinal part the two first-derivative terms
combine to 2 beta h^-3 D, and the two beta^2 terms have coefficients
3/4 and 1/2, giving 5/4. These observations verify the potential as well
as the placement of D.

The terms of transverse degree zero, one and two in the operator other
than Delta_perp are exactly L_0,L_1,L_2 in the statement. Terms of degree
at least three cannot act on an origin n to enter degree n+2. The
required finite equations are consequently

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L_0 W_n,
    Delta_perp W_(n+3)=-L_0 W_(n+1)-L_1 W_n,
    Delta_perp W_(n+4)=-L_0 W_(n+2)-L_1 W_(n+1)-L_2 W_n.     (2.3)

All degrees below n vanish. The real positive unit h^(1/2) preserves the
zero substitution on each actual wall and the real span of the physical
components. Equations (2.1)--(2.3) are equalities of finite one-sided jets,
not an asserted convergent expansion of U.

We use H_j,C_j as defined in the statement, r_perp^2=X^2+Y^2, and the rays

    v_1=(1,0), v_2=(0,1), w_1=(0,1), w_2=(-1,0).

Here w_i is the transverse direction used by the corresponding graph;
w_2 is minus the physical normal nu_2 at the curve. For positive integers
j and integers q>=0, polynomial differentiation gives

    J_rot H_j=j C_j, J_rot C_j=-j H_j,
    Delta_perp(r_perp^(2q) H_j)=4q(j+q)r_perp^(2q-2)H_j,
    Delta_perp(r_perp^(2q) C_j)=4q(j+q)r_perp^(2q-2)C_j.       (2.4)

The q=0 right sides are zero. The formulas with C_0 also hold.

## 3. The first two corrections and the first compatibility

First take the normalized A=h_n; a general alpha h_n is restored by
linearity. Let

    M=n+1, N=(n+1)(n+3), ell=A'/A=ell_0-M delta/tau,
    Ctau=2tau ell+tau'=-2M delta,
    F_H=ell'+ell^2-n^2 tau^2, F_C=-n Ctau.

The two degree n+1 wall values fix the harmonic section to be

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                 (3.1)

Indeed its values on v_1,v_2 are -nAa and -sigma nAe, the negatives of
the first wall shifts of A H_n. Since n+1 is odd, C_(n+1) and H_(n+1)
have independent values on the two rays, so there is no free harmonic
coefficient at this degree.

The next PDE has H_n,C_n coefficients -A(F_H+V_0), -A F_C. By (2.4)
its complete solution with the first-wall harmonic value imposed has form

    W_(n+2)=A[r_perp^2(p H_n+q C_n)+B_n C_(n+2)]
                                                     +z(s)H_(n+2),
    p=-(F_H+V_0)/(4M), q=n Ctau/(4M),
    B_n=n[v+M ae].                                    (3.2)

The wall requirements for its two ray values divided respectively by
A and sigma A are

    -nb+nM ae,                 -nf-nM ae.              (3.3)

The polynomial in (3.2) has respective values q+B_n and q-B_n.
Adding (3.3) gives q=-n delta/2; its comparison with n Ctau/(4M) is
exactly (1.1). Subtracting (3.3) gives the displayed B_n. This derives
the first transport directly from the full finite row and pays for the
quadratic-wall terms. If performed before normalizing A, replace A ell
by A' and A(ell'+ell^2) by A''; the resulting equation is (1.1) without
division at a zero of A.

The smooth periodic function z is the actual next resonant coefficient,
and is not set to zero in the full state. In Sections 4--6 we compute the
forcing column by choosing the representative z=0. Its full contribution,
including its response in W_(n+3), will be restored in Section 7.

## 4. Every part of the third correction

For any scalar coefficient u define nabla u=u'+ell u. Introduce

    D_a=nabla a-M tau e,       D_e=nabla e+M tau a,
    U_a=nabla^2 a-M^2 tau^2 a-M(2tau nabla e+tau'e),
    U_e=nabla^2 e-M^2 tau^2 e+M(2tau nabla a+tau'a).       (4.1)

These are the C/H coefficients of D and D^2 acting on
W_(n+1)/(-nA). On the unit normal circle the source
[-L_0 W_(n+1)-L_1W_n]/A has the four coefficients

    S_+C=n(U_a+V_0 a)+y F_H-x F_C+xi_2 ell+n tau xi_1
                                             +(K_c y+eta_2)/4,
    S_+H=n(U_e+V_0 e)-x F_H-y F_C-xi_1 ell+n tau xi_2
                                             -(K_c x+eta_1)/4,
    S_-C=-y F_H-x F_C-xi_2 ell+n tau xi_1
                                             -(K_c y+eta_2)/4,
    S_-H=-x F_H+y F_C-xi_1 ell-n tau xi_2
                                             -(K_c x+eta_1)/4.        (4.2)

The plus modes have frequency n+1 and the minus modes n-1. For example,
XH_n=(H_(n+1)+r_perp^2 H_(n-1))/2 and
YH_n=(r_perp^2 C_(n-1)-C_(n+1))/2; the corresponding formulas for C_n
give all four lines by substitution in L_1. In particular both potential
terms n V_0 a and n V_0 e are present in (4.2).

A particular polynomial for W_(n+3)/A is

    P_3=r_perp^2[S_+C C_(n+1)+S_+H H_(n+1)]/[4(n+2)]
       +r_perp^4[S_-C C_(n-1)+S_-H H_(n-1)]/[8(n+1)].       (4.3)

This follows from (2.4), including at n=2. Put

    A_c=(n^2+3n-1)/3,
    T_1=n[-c+M e b-a p-A_c a^3],
    T_2w=n[-g-M a f-e p-A_c e^3].                         (4.4)

The full degree n+3 wall substitutions require respectively
W_(n+3)(v_1)/A=T_1 and W_(n+3)(v_2)/(sigma A)=T_2w.
For the first of these, the lower shifts are

    W_n:       n c-n(n-1)(n-2)a^3/6,
    W_(n+1):  -nM e b+n^2 M a^3/2,
    W_(n+2):   n a p.

Negating their sum gives T_1, because
(n-1)(n-2)/6-nM/2=-(n^2+3n-1)/3.
For the second wall divided by sigma A, the corresponding three shifts are

    n g-n(n-1)(n-2)e^3/6,
    nM a f+n^2 M e^3/2,
    n e p.

Their negative sum is T_2w. Thus all graph-composition factorials used here
are explicit.

Since n+3 is odd, the complete polynomial is uniquely

    W_(n+3)/A=P_3+[T_1-P_3(v_1)]C_(n+3)
                         +[P_3(v_2)/sigma-T_2w]H_(n+3).       (4.5)

Its two derivatives needed at the next boundary row are

    Z_1=partial_(w_1)W_(n+3)(v_1)/A
                    =S_+H/2-S_-H/(2M)-(n+3)T_2w,
    Z_2=partial_(w_2)W_(n+3)(v_2)/(sigma A)
                    =(n+3)T_1-S_+C/2-S_-C/(2M).             (4.6)

For verification of the multipliers, the plus-mode derivative in (4.3)
and its harmonic correction together multiply by 2(n+2), which cancels
4(n+2) to give 1/2. The minus-mode pair multiplies by 4, leaving
1/[2(n+1)]. On the second ray the sine values of frequencies
n+1,n-1,n+3 are respectively sigma,-sigma,-sigma; inserting those values
in (4.5) gives exactly the two signs in (4.6). All formulas in this section
refer to the z=0 column; there has been no inversion of a periodic
transport equation.

## 5. The complete final PDE row and both wall substitutions

Let r=n+4. Define Sigma=(S_1-sigma S_2)/A for the lower four sections of
the z=0 column, exactly as in the statement. The contribution from each
section is as follows:

| Lower section | Contribution to Sigma |
|---|---|
| W_n | n(d_1-d_2)-n(n-1)(n-2)(a^2b-e^2f)/2 |
| W_(n+1) | -nM(ec+ag)+n^2M(a^2b-e^2f)+n^2M(n-1)ae(a^2+e^2)/6 |
| W_(n+2) | np(b-f)-M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2 |
| W_(n+3) | a Z_1-e Z_2 |

For the first row of this table, the first and third normal derivatives
of H_n at either ray, with the second ray divided by sigma, are n and
-n(n-1)(n-2). The second and fourth are zero. The coefficient of t^r
from its cubic shift is therefore the third derivative times a^2b/2
on wall 1 and e^2f/2 on wall 2. The derivatives of (3.1) give the second
row: its first shift uses c,g, its second uses ab,ef and its third uses
a^3/6,e^3/6. For the third row, the first derivatives of (3.2) divided
by A and sigma A are both np. The second derivatives of its radial
q part are both -M(n-2)q, and those of its C_(n+2) part are
-M(n+2)B_n and +M(n+2)B_n. This yields the printed third row.
The last row uses (4.6). No higher shift can enter degree r.

Collecting the table gives

    Sigma=n(d_1-d_2)+n(n^2+5n-2)(a^2b-e^2f)/2-nM(ec+ag)
       +n^2M(n-1)ae(a^2+e^2)/6+np(b-f)
       -M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2
       +aZ_1-eZ_2.                                             (5.1)

The full degree n+2 PDE source is

    mathscr F=-L_0 W_(n+2)-L_1 W_(n+1)-L_2 W_n.             (5.2)

There is no W_(n+3) in this source, since the gauged operator has no term
lowering transverse degree by one. Its nonzero boundary contribution
in (5.1) is nevertheless essential.

For brevity write P=mathscr P_r. When restricting a polynomial to the unit
circle, radial factors are one. Product-to-sum integration gives

    P(H_n)=P(H_(n+2))=P(H_(n-2))=P(C_n)=0,
    P(C_(n+2))=r/[2(n+3)],
    P(C_(n-2))=r/[6(n+1)].                              (5.3)

Here H_0=0 and P(C_0)=1/3 when n=2, agreeing with the last formula.
For a direct check of the two cosine values, use
sin(r theta)cos(j theta)=[sin((r+j)theta)+sin((r-j)theta)]/2;
r-j equals 2 or 6, and r+j is 2 modulo 4. The sine projections vanish
by the same elementary integration of products of distinct even modes.

The following projection table evaluates all factors in L_1,L_2, and
also fixes their signs:

| Polynomial on the unit circle | P of the polynomial |
|---|---|
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi_1 r/[4(n+3)], -xi_2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta_1 r/[4(n+3)], -eta_2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E_aux/(12N) |
| rho(D beta)H_n | -nr T_2/(12N) |
| beta^2 H_n | -nr xi_1 xi_2/(6N) |

For example
rho^2=K_c/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta).
Multiplying by H_n and using (5.3) gives
xy[P(C_(n-2))-P(C_(n+2))]/2=-nr xy/(6N).
Multiplying by C_n gives
(x^2-y^2)[P(C_(n-2))+P(C_(n+2))]/4.
The mixed rows follow by replacing the two factors of rho separately
by beta or D beta; this is a bilinear identity and includes their cross
terms. The first three rows follow directly from multiplying a frequency
n+1 mode by X or Y.

Define the following completely evaluated scalar coefficients:

    Z_op=xU_a-yU_e+xi_1 D_a-xi_2 D_e
                              +[(K_c x+eta_1)a-(K_c y+eta_2)e]/4,
    V_B=(nabla^2+V_0-(n+2)^2 tau^2)B_n,
    G=xy F_H+S ell+(2n+3)tau E_aux+K_cxy/4+T_2/4
                  +5xi_1xi_2/12+(2n+3)Ctau(x^2-y^2)/2.        (5.4)

All p,q terms of L_0 W_(n+2), including their s derivatives, have angular
frequency n and hence zero projection. The remaining C_(n+2) coefficient
is A V_B. The L_1 term follows from the first three rows of the table.
The L_2 terms follow from its last six rows and
D(AH_n)/A=ell H_n-n tau C_n,
D^2(AH_n)/A=F_H H_n+F_C C_n.
In particular the projected 3 rho^2 F_C C_n is present. The result is

    P(mathscr F)/A=-r V_B/[2(n+3)]
                   +nr Z_op/[2(n+3)]+nr G/(2N).          (5.5)

For a homogeneous polynomial Q of degree r, integration by parts gives

    P(Delta_perp Q)=r[Q(v_1)-sigma Q(v_2)].              (5.6)

Indeed its restriction satisfies Delta_perp Q=Q_thetatheta+r^2 Q and
sin(r pi/2)=0, cos(r pi/2)=sigma. The required ray values of W_(n+4)
are -S_1,-S_2. Thus its necessary angular compatibility is
P(mathscr F)+r(S_1-sigma S_2)=0.
This is exactly the residual mathscr R_n in the statement.
Equations (5.1) and (5.5), rather than the target identity, now define

    F_n=Sigma/n-V_B/[2n(n+3)]+Z_op/[2(n+3)]+G/(2N),
    mathscr R_n=n(n+4)A F_n.                            (5.7)

Every quantity on the right of the first line has been evaluated by
(3.2), (4.1)--(4.6), (5.1), and (5.4).

## 6. An all-degree rational identity

We reduce the finite expressions (5.7). Define functions independent of n:

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    V_aux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
       +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
       +3(ay+ex)/2+(x^2-y^2)/2,
    S_der=tau V_aux'+2delta V_aux.                      (6.1)

With B,R as explicitly defined in the statement, the identity to prove is

    F_n=(d_1-d_2)+n Lcal+B+R/(n+1)+(S_der-R)/(n+3).     (6.2)

Here is a finite polynomial coefficient verification, valid for an
indeterminate n. It supplies an algebra check for all degrees, rather
than substituting finitely many values of n. Write u=delta/tau. In
(3.2), (4.1)--(4.6) and (5.1), (5.4), replace every occurrence of nabla^2 z,
ell and ell'+ell^2 by

    nabla^2 z=z''+2ell z'+(ell'+ell^2)z,
    ell=ell_0-(n+1)u,
    ell'+ell^2=ell_0'+ell_0^2
                   -(n+1)(u'+2ell_0 u)+(n+1)^2u^2,      (6.3)
    Ctau=-2(n+1)delta, q=-n delta/2,
    ell_0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.

Multiply (5.7) minus (d_1-d_2) by N=n^2+4n+3.
The apparent factor 1/n cancels upon inserting B_n=n[v+(n+1)ae]
and the two derivative expressions (4.6). Expanding by (6.3) and
collecting powers gives the following complete coefficient table:

| Power of n | Coefficient in N[F_n-(d_1-d_2)] |
|---|---|
| 3 | delta(a^2-e^2)+tau(aa'-ee') = Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+tau V_aux'+2delta V_aux |
| 0 | 3B+2R+tau V_aux'+2delta V_aux |
| powers above 3 | 0 |

This table is an identity between the explicit scalar expressions already
printed; it entails no PDE assumption beyond the earlier rows. Some
details of the collection, useful for verifying all its derivative and
potential terms, are as follows. The sum of the two simple-pole residues
in (5.7) is S_der. Its second-derivative part is

    (ae)''-(tau'/tau)(ae)'
     +(a''x+a'x'-e''y-e'y')/2-(tau'/tau)(a'x-e'y)/2
     +(b''-f'')/4-(tau'/tau)(b'-f')/4.                  (6.4)

These are exactly tau times the derivatives of the first three terms of
V_aux. The terms involving delta or delta' are
tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], together with 2delta
times those first four terms. The remaining part is

    3tau(ay+ex)'/2+3delta(ay+ex)
                       +tau(xx'-yy')+delta(x^2-y^2),   (6.5)

which is tau times the derivative plus 2delta times the last two terms
of V_aux. The residue at n=-1 is

    (v/2-ae)[V_0-tau^2+ell_0'+ell_0^2]
      +[-a J(x)+e J(y)]/8
      +3tau(ay'+ex')/4-tau'(ay+ex)/8+G_-/4 = R.        (6.6)

The equality in (6.6) uses
ell_0'+ell_0^2=-tau''/(2tau)+3(tau')^2/(4tau^2).
The other residue is S_der-R. Removing them from (5.7) leaves the
polynomial n Lcal+B. Its fourth-wall-jet terms are 2(ag+ec);
its cubic products are
(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
Its remaining derivative, frame and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These are exactly all remaining terms of B. Together (6.3)--(6.6)
and the coefficient table give the explicit polynomial identity

    N[F_n-(d_1-d_2)]
       =Lcal n^3+(4Lcal+B)n^2
           +(3Lcal+4B+S_der)n+(3B+2R+S_der),           (6.7)

which is equivalent to (6.2) by multiplying out its right side.

There is also a short separate check on the full k^2 dependence, where
omitting the potential in (4.2) would change the answer. The k^2 part of
Sigma/n is
k^2[(n-1)ae+v]/[2(n+1)], and that of
-V_B/[2n(n+3)] is -k^2[v+(n+1)ae]/[2(n+3)].
Z_op and G contain no k^2. Their sum is
k^2(v-2ae)/[(n+1)(n+3)], agreeing with 2R/N.
In particular nV_0a and nV_0e in (4.2) contribute +aeV_0 to F_n
through aZ_1-eZ_2. There is no -aeV_0 constant left in B:
its printed term is -ae tau^2.

All divisions in the calculation are by nonzero integers or products of
n, n+1, n+2, n+3 and tau. They are valid at every even n>=2. There is no
division by n-2; at n=2 the factor n-2 in (5.1) is simply zero. The
frequency n-1 is then one, and the occurrence of frequency n-2 is C_0
or H_0, already included in (5.3). The rational identity (6.7) therefore
includes the lowest origin without a limiting convention.

Finally w'=2delta w/tau. Direct product differentiation gives the two
weighted derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)S_der=(w V_aux)'.                           (6.8)

Every factor on the right is smooth and periodic because psi(L)=0.
Their integrals over [0,L] vanish.

## 7. The full forced equation, every free constant, and normalization

The previous sections computed the column with normalized A=h_n and z=0.
For a physical real projection A=alpha h_n with alpha a nonzero real
constant, every displayed lower forcing section is multiplied by alpha.
The general even section still contains z(s)H_(n+2).
Its complete degree n+3 response is

    -(n+2)z(s)[a C_(n+3)+e H_(n+3)],                  (7.1)

in addition to alpha times (4.5). This response has zero transverse
Laplacian and is forced by the two quadratic-wall shifts of zH_(n+2).
Both harmonic coefficients in that odd degree are fixed by these wall
values. In particular (7.1) is included when the full row is restored.

For any even j define the scalar operator

    L_j z=j(j+2)/(j+1) [tau z'+(tau'/2+(j+1)delta)z],
    c_(j,1)=j(j+2)tau/(j+1).                          (7.2)

To compute the z contribution to the raw angular residual directly, put
j=n+2. The source -L_0(zH_j) has C_j coefficient
j(2tau z'+tau'z). Its projection against H_(j+2) multiplies this by
(j+2)/[2(j+1)]. Its two complete wall shifts from zH_j and (7.1)
have combined contribution j delta z, multiplied by j+2 in the
boundary residual. The quadratic products cancel between the walls,
as in (3.3). Summing gives exactly (7.2), with no normalization factor
left unaccounted for. The entire equation is therefore

    L_(n+2) z = -alpha n(n+4)h_n F_n.                 (7.3)

This is the complete forced equation, not a homogeneous approximation.
Since L_j h_j=0, its full solution on [0,L] is

    z(s)=h_(n+2)(s)
       [C-alpha*n(n+3)/(n+2)
                    * integral_0^s (w(t)/tau(t))F_n(t) dt],            (7.4)

where C is an arbitrary real constant for a real projection, and an
arbitrary complex constant for complex data. We used

    h_n/h_(n+2)=w,
    c_(n+2,1)*[n(n+3)/(n+2)]=n(n+4)tau.               (7.5)

Thus z is smooth periodic if and only if alpha O_n=0, where the
definition of O_n in the statement and (5.7) give

    O_n=[n(n+3)/(n+2)] integral_0^L (w/tau)F_n ds.     (7.6)

When alpha O_n=0 all values of C remain allowed at this row. Subsequent
rows, which are outside this proof, may constrain C, but cannot be used
to set it to zero here.

For completeness, the degree n+4 unknown is not removed either.
Delta_perp maps the finite-dimensional homogeneous polynomials of degree
n+4 onto those of degree n+2. A polynomial right inverse can be obtained
by integrating twice in X and then finitely correcting with alternating
X antiderivatives of successive even Y derivatives; the last derivative
vanishes because the input is a polynomial. Its kernel is
span{C_(n+4),H_(n+4)}. Condition (5.6) is exactly the compatibility
of its two ray values. When it holds, the C_(n+4) coefficient fixes
the first ray and hence the second, and an arbitrary smooth periodic
coefficient times H_(n+4) remains. That free function has zero Laplacian
and both ray values zero; it cannot affect (7.3). No higher amplitude
enters the row.

A different smooth periodic representative for the section (3.2)
differs by alpha chi(s)H_(n+2), for some real smooth periodic chi in
the real case. Its degree n+3 section changes by the corresponding
response (7.1), and its raw load changes by alpha L_(n+2)chi.
Upon division by c_(n+2,1)h_(n+2), this change is
alpha (chi/h_(n+2))'. It has zero integral. Equivalently the same
actual field is described by replacing z with z-alpha chi.
This proves independence from the legal periodic particular choice.

The use of W=h^(1/2)U also preserves the first unsolved obstruction.
Here is the residual-level argument, so that the real unit is not
silently discarded. The conjugated differential equation is obtained by
applying h^(1/2) to the original equation for h^(-1/2)W. Set r=n+4
and write W_r=U_r+Q, where Q is the homogeneous polynomial of degree r
contributed by lower sections. Denote the source terms in their degree
r-2 PDE equations by mathscr F_W and mathscr F_U, so that the equations
are Delta_perp W_r-mathscr F_W=0 and
Delta_perp U_r-mathscr F_U=0. Multiplication by a unit whose constant
term is one changes that residual only by lower PDE residuals, all
already zero. Hence mathscr F_W=mathscr F_U+Delta_perp Q.
If S_(W,i),S_(U,i) are the corresponding degree-r lower wall shifts,
the identity W=h^(1/2)U on the actual wall and the vanishing lower
wall residuals give S_(W,i)=S_(U,i)-Q(v_i). Thus the change in the
raw angular residual is exactly

    P(Delta_perp Q)-r[Q(v_1)-sigma Q(v_2)]=0

by (5.6). This pays for both the source and boundary changes.
The leading A is unchanged because h^(1/2)=1+O(r_perp);
the next resonant coordinate can undergo only the periodic
particular change just treated. Hence the normalization (7.2)--(7.6)
is also the original-field normalization. No current, phase, or
source is replaced by an unrelated object.

Integrating (6.2) against w/tau, and using (6.8), now proves

    integral_0^L (w/tau)F_n
       =J_5+Z+[1/(n+1)-1/(n+3)] integral_0^L (w/tau)R
       =J_5+Z+K_new/[2(n+1)(n+3)].                    (7.7)

Equations (7.6) and (7.7) prove the stated all-degree evaluation of O_n.
The value on the right has been derived from the full row; it was not
used to define that row.

## 8. Two actual physical origins and the contradiction

Let V=span_R{Re U_1,Im U_1}. Every nonzero real coefficient vector gives
a nonzero field in G_1 by the plane-at-infinity argument in Section 1;
therefore dim_R V=2. Its elements have common two-wall finite jets because
they are real projections of the two original equal fields on E.
Every nonzero element has a finite first degree by the scoped finite-order
input from fact 2c98210dc59fde04. For each such first degree, the lowest
section and (1.1) show that the degree is even and that its leading
real coefficient lies in span_R{h_n}.

Choose two real linearly independent elements v_1,v_2 of V. If their
first degrees differ, label them n<m. If their first degrees coincide
at n, write their leading coefficients alpha_1 h_n and alpha_2 h_n.
The scalar alpha_2/alpha_1 is REAL and independent of s. The field

    v_2-(alpha_2/alpha_1)v_1

is a nonzero element of V, by the independence of v_1,v_2. Its jets
through degree n vanish, so its finite first degree m is strictly
greater than n. It has a leading nonzero real multiple of h_m.
Thus the full actual two-dimensional space always supplies two
different positive even origins. This elimination does not throw away
the later physical phase or replace it by a formal solution.

One may make the same conclusion using one constant complex phase
rotation. The first complex leading coefficient is a constant complex
multiple of the positive h_n. Rotate to make it real. The imaginary
projection has no section at or below n and is still a nonzero original
real projection. Its finite first degree is m>n. Write the first real
and imaginary field coefficients as alpha h_n and beta h_m, with
nonzero real alpha,beta.

The relationship with both complete original sources is explicit.
Let q_j=partial_(nu_j)U_j. On wall 1 its leading coefficients are
n alpha h_n and m beta h_m; on wall 2 they are
-sigma_n n alpha h_n and -sigma_m m beta h_m, where
sigma_l=(-1)^(l/2). Indeed nu_1=e_2 and nu_2=e_1 at the curve, so the
leading derivatives of H_l on the respective rays are l and
-sigma_l l. The actual unit normals, the graph substitutions and the
unit h^(-1/2) are real and triangular in transverse order. They change
only higher coefficients of these source expansions. Thus after the
constant rotation, on the respective complete sources the first
transverse current coefficients are

    [t^(n+m-3)] Im(conjugate(q_1) partial_t q_1)
                      =nm(m-n)alpha beta h_n h_m,
    [t^(n+m-3)] Im(conjugate(q_2) partial_t q_2)
                      =sigma_n sigma_m nm(m-n)alpha beta h_n h_m.   (8.1)

Both are nowhere zero. To check this without suppressing any lower real
term, write q=u+iv. Then Im(conjugate(q)q_t)=u v_t-v u_t.
Its first term is (m-n) times the two leading coefficients, at degree
n+m-3. Every later real coefficient times the leading imaginary one
has larger degree, and the imaginary source has no earlier coefficient.
This is also exactly the two-origin mechanism in
2c98210dc59fde04(4)--(5). All other source coefficients and all other
parts of the two original walls remain present; (8.1) records necessary
coefficients of their full sources, not substitute sources.

Apply (7.3)--(7.7) separately to these two actual real projections.
Both actual next coefficients are periodic, so

    0=J_5+Z+K_new/[2(n+1)(n+3)],
    0=J_5+Z+K_new/[2(m+1)(m+3)].                       (8.2)

The positive integers satisfy n<m, and
(n+1)(n+3)<(m+1)(m+3). Subtracting the two equations in (8.2)
forces K_new=0; either equation then forces J_5+Z=0.
This contradicts the stated nondegeneracy assumption and proves
F_1 is not identically equal to F_2.

The argument proves necessity for actual finite jets and uses the original
unit incident plane to guarantee two independent physical real phases.
It needs no realization or convergence of any infinite formal tower.
It asserts no equality of the fields in a hidden common-fluid component,
no continuation through material, and no exclusion in the simultaneous
zero case. This completes the scoped original-pair theorem.

## intuition
The complete degree n+4 obstruction reduces, after two periodic weighted derivatives vanish, to an affine function of 1/((n+1)(n+3)). Nondegeneracy permits at most one positive even physical origin, whereas the original coefficient-one field has two real independent finite origins.

exec
/bin/bash -lc 'cat ../fact_graph/facts/2c98210dc59fde04.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/e134fee5ad2d6fa8.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

The orthonormal frame satisfies
\[
 t'=\kappa_1\nu_1+\kappa_2\nu_2,\quad
 \nu_1'=-\kappa_1t+\tau\nu_2,\quad
 \nu_2'=-\kappa_2t-\tau\nu_1.
\]
Put \(h=1-\kappa_1x-\kappa_2y\), \(r^2=x^2+y^2\), and
\(A=x\partial_y-y\partial_x\). Then
\(X_s=ht+\tau(x\nu_2-y\nu_1)\), \(X_x=\nu_1\),
\(X_y=\nu_2\), and the volume density is \(h\). Directly using
\(h^{-1}\partial_i(hg^{ij}\partial_j)\) gives
\[
 \Delta=\Delta_{x,y}-\frac{\kappa_1\partial_x+\kappa_2\partial_y}{h}
       +\frac1h(\partial_s-\tau A)\frac1h(\partial_s-\tau A).
\tag{4}
\]
For example, the inverse metric has
\(g^{ss}=h^{-2}\), \(g^{sx}=\tau y h^{-2}\),
\(g^{sy}=-\tau xh^{-2}\); its normal block is the identity plus the
corresponding rank-one block. This verifies both the sign and placement of
the two factors in (4).

For \(j\geq0\), write
\(H_j=\operatorname{Im}(x+iy)^j\) and
\(C_j=\operatorname{Re}(x+iy)^j\).
The lowest equation is \(\Delta_{x,y}P_m=0\). Its two boundary values on
the coordinate axes vanish. A homogeneous harmonic polynomial is a linear
combination of \(C_m,H_m\); the value at \(y=0\) kills \(C_m\), and the
value at \(x=0\) requires \(m\) even. Degrees zero and one cannot survive.
Thus \(m\geq2\) is even and \(P_m=aH_m\), with a smooth periodic complex
coefficient \(a\) not identically zero. This conclusion holds even at zeros
of \(a\).

At normal degree \(m-1\), (4) gives
\[
 \Delta_{x,y}P_{m+1}
 =am(\kappa_1H_{m-1}+\kappa_2C_{m-1}).
\]
Since \(\Delta(r^2H_{m-1})=4mH_{m-1}\), and likewise for \(C_{m-1}\),
the two wall substitutions determine the harmonic correction uniquely:
\[
 \begin{split}
 P_{m+1}=a\big[&\tfrac14r^2(\kappa_1H_{m-1}+\kappa_2C_{m-1})\\
 &-(m\alpha_2/2+\kappa_2/4)C_{m+1}
 +(m\alpha_1/2+\kappa_1/4)H_{m+1}\big].
 \end{split}
\tag{5}
\]
To check the values, set \(\epsilon=(-1)^{m/2}\). Substitution in the first
wall requires \(P_{m+1}(0,1)=am\epsilon\alpha_1/2\); the second requires
\(P_{m+1}(1,0)=-am\alpha_2/2\). Equation (5) has exactly those values.
Because \(m+1\) is odd, these two values fix both harmonic coefficients.

## 3. The first resonant compatibility equation

The equation at degree \(m\) is
\[
 \begin{split}
 \Delta_{x,y}P_{m+2}={}&
 (\kappa_1\partial_x+\kappa_2\partial_y)P_{m+1}
 +(\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\\
 &-(\partial_s-\tau A)^2P_m-k^2P_m.
 \end{split}
\tag{6}
\]
Terms containing \(h-1\) in the longitudinal part have degree at least
\(m+1\), hence do not enter (6). The longitudinal contribution is
\[
 -(a''-m^2\tau^2a+k^2a)H_m
       +m(2\tau a'+\tau'a)C_m.
\tag{7}
\]
The right side of (6) is a linear combination of
\(H_m,C_m,r^2H_{m-2},r^2C_{m-2}\). Its \(C_m\) coefficient is
\[
 c_m=\frac{am(m+1)}2(\alpha_1\kappa_2-\alpha_2\kappa_1)
       +m(2\tau a'+\tau'a).
\tag{8}
\]
Here are the cancellations in (8). The \(r^2\) term in (5) contributes zero
to \(C_m\), because
\(\partial_y(r^2H_{m-1})=-C_m+mr^2C_{m-2}\) and
\(\partial_x(r^2C_{m-1})=C_m+mr^2C_{m-2}\). The harmonic terms in (5)
give the first term of (8). The two cross terms in
\((\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\)
cancel in \(C_m\), using
\(xC_{m-1}=(C_m+r^2C_{m-2})/2\) and
\(yH_{m-1}=(-C_m+r^2C_{m-2})/2\).

Write \(b_x=P_{m+2}(1,0)\), \(b_y=P_{m+2}(0,1)\). The degree
\(m+2\) wall substitutions give
\[
 \begin{split}
 b_x&=-am\beta_2/6-am\alpha_2[\kappa_1+(m+1)\alpha_1]/4,\\
 b_y&=am\epsilon\beta_1/6
       +am\epsilon\alpha_1[\kappa_2+(m+1)\alpha_2]/4.
 \end{split}
\tag{9}
\]
For instance, differentiation of (5) gives
\(\partial_yP_{m+1}(1,0)=am[\kappa_1+(m+1)\alpha_1]/2\) and
\(\partial_xP_{m+1}(0,1)=-am\epsilon[\kappa_2+(m+1)\alpha_2]/2\).
The second normal derivative of \(H_m\) on the relevant axis is zero,
so no quadratic graph-substitution term has been omitted at this degree.
Consequently
\[
 b_x+\epsilon b_y
 =am\left[\frac{\beta_1-\beta_2}{6}
             +\frac{\alpha_1\kappa_2-\alpha_2\kappa_1}{4}\right].
\tag{10}
\]

Set \(n=m+2\), and restrict (6) to the unit normal circle. If \(P(\theta)\)
is that restriction of \(P_{m+2}\), its angular equation is
\(P''+n^2P=F(\theta)\). Multiplication by \(\sin(n\theta)\) and integration
over \([0,\pi/2]\) yields
\[
 \int_0^{\pi/2}\sin(n\theta)F(\theta)\,d\theta
       =n(b_x+\epsilon b_y).
\]
The integrals against \(\sin(m\theta)\), \(\sin((m-2)\theta)\), and
\(\cos((m-2)\theta)\) vanish. The latter statement also holds for \(m=2\).
The one remaining integral is
\[
 \int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)\,d\theta
       =\frac{m+2}{2(m+1)}.
\]
Thus \(b_x+\epsilon b_y=c_m/[2(m+1)]\). Comparing (8) and (10) cancels
the curvature term and gives (3). This is a necessary condition for each
actual smooth jet, not a sufficient criterion for realizing prescribed jets.

## 4. Closed-loop, torsion-zero, and phase consequences

When \(\tau\ne0\), equation (3) is an ordinary scalar equation with smooth
real coefficients. Its complete solution is
\[
 a(s)=a(0)\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}
       \exp\left(\frac{m+1}{6}\int_0^s
                     \frac{\beta_1-\beta_2}{\tau}\,dt\right).
\tag{11}
\]
The choice of initial point can be made where \(a\ne0\). This formula
then proves nonvanishing everywhere, hence constant transverse order, without
assuming it in advance. Periodicity gives (2), since the exponent in (11) is
real. The positive real multiplier gives constant complex phase.

Choose a constant phase \(\vartheta\) so that
\(e^{-i\vartheta}a(s)>0\) for every \(s\). The common jets of
\(\operatorname{Im}(e^{-i\vartheta}U_j)\) vanish through degree \(m\).
This real solution cannot vanish on an open subset of its connected own
exterior: unique continuation would make it zero everywhere, whereas at
\(x=rd\) it equals \(\sin(kr-\vartheta)+O(1/r)\). The same statement holds
for every nontrivial real combination of the two components. Section 5
therefore gives a finite normal order \(n>m\). Repeating Sections 2--3 for
this real solution makes \(n\) even and its leading amplitude a real nonzero
solution of (3), with \(n\) in place of \(m\). Equation (11) again makes
that order constant on the loop. No extra physical illumination was used;
these are components of the one given field.

The original complete normal sources also record the condition. In the wall
coordinates (1), their first nonzero coefficients are
\[
 q_1(s,y)=-m(-1)^{m/2}a(s)y^{m-1}+O(y^m),\qquad
 q_2(s,x)=ma(s)x^{m-1}+O(x^m).
\tag{12}
\]
The unit normal differs from the relevant frame normal by \(O(|x|+|y|)\),
which only changes higher terms. Thus (3) is a restriction on the actual
source coefficients, including their complex phase.

The derivation of (3) itself did not divide by \(\tau\). It also applies on
any open interval of the curve: choose the least normal Taylor degree which
is not identically zero on that interval, and repeat Sections 2--3 verbatim.
This justifies the next two cases without assuming a constant order near a
zero of \(\tau\).

Suppose \(\tau(s_0)=0\) and \(\tau'(s_0)\ne0\). Choose a sufficiently small
interval around \(s_0\) with no other twist zero, and choose its least
nonzero normal degree \(m\). Write \(t=s-s_0\) and
\(\delta=\beta_1-\beta_2\). On the two punctured halves, equation (3) is
\[
 a'=\left[\frac{\lambda}{t}+c(t)\right]a,
 \qquad
 \lambda=\frac{(m+1)\delta(s_0)}{6\tau'(s_0)}-\frac12,
\tag{14}
\]
where \(c\) is smooth across zero. To see this smoothness, write
\(\tau=tb(t)\) with smooth nonzero \(b\); subtract the residue \(\lambda\)
from the smooth numerator before dividing by \(t\).
The solutions on the punctured halves are
\(a(t)=C_\pm |t|^\lambda e^{\int_0^t c(r)dr}\).
At least one \(C_\pm\) is nonzero. Smoothness at zero then requires
\(\lambda=\ell\) to be a nonnegative integer: negative exponents are
unbounded and nonintegral nonnegative exponents fail smoothness at a finite
derivative. The \(\ell\)-th derivative also forces the constants on both
sides to match with the sign of \(t^\ell\); in particular no nonzero smooth
solution can be flat on one half and nonzero on the other. Solving (14) for
\(\delta(s_0)/(3\tau'(s_0))\) gives (13).

If \(\tau\equiv0\) on an open arc and \(\delta\ne0\) at one point, shrink
to an interval on which \(\delta\ne0\). Its least nonzero coefficient
would satisfy \((m+1)\delta a=0\), which is impossible. Thus \(\delta=0\)
on that arc. Existence of a least nonzero normal degree on every interval
again follows from Section 5.

## 5. Finite boundary order needed by the application

This section reproduces the substance of R007/R033's finite-order argument,
as an internal proof obligation rather than a citation to an unverified fact.
It proves: a nonzero real Helmholtz solution, smooth to and zero on a smooth
one-sided boundary, has some nonzero finite jet at every boundary point.

First let \(v\) be harmonic in \(\Omega=\{z_n>f(z')\}\), smooth to and zero
on the graph, near the origin, with \(f(0)=Df(0)=0\),
\(\|D^2f\|\le M\). Suppose \(v\) is nonzero in every interior open set.
For a fixed interior center \(y\), radius \(s\), \(Z=z-y\), and
\(w=s^2-|Z|^2\), integrate over \(\Omega\cap B_s(y)\) and set
\[
 H_y=\int v^2w,\quad I_y=\int|\nabla v|^2w^2,\quad
 J_y=\int(Z\cdot\nabla v)^2w.
\]
Integration of \(\operatorname{div}(v\nabla v\,w^2)\) gives
\(I_y=4\int v(Z\cdot\nabla v)w\). Integration of
\(\operatorname{div}(Zv^2w)\), followed by differentiating \(H_y\), gives
\[
 H_y'=(n+2)H_y/s+I_y/(2s).
\]
The Rellich identity
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\), integrated with \(w^2\), gives
\[
 sI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_s(y)}
             (Z\cdot\nu)|\nabla v|^2w^2.
\]
Here \(\nu\) is the outward fluid normal. Its sign is essential: the
unweighted Rellich vector has normal value
\(-(Z\cdot\nu)|\nabla v|^2\) at the zero boundary. Cauchy--Schwarz gives
\(I_y^2\le16H_yJ_y\), so \(N_y=I_y/H_y\) obeys \(N_y'\ge0\) wherever
\(Z\cdot\nu\ge0\). Thus \(\log H_y\) is convex as a function of
\(\log s\) in that range. The weighted integrals justify the calculations
first for regular radii and then in integrated form by absolute continuity.

Choose \(A>M+1\), \(a=Ar^2\), \(y=ae_n\). For small \(r\), every graph
point \(z\in B_r(0)\) satisfies
\[
 (z-y)\cdot\nu
 =\frac{z'\cdot Df(z')-f(z')+a}{\sqrt{1+|Df(z')|^2}}\ge0,
\]
because \(|z'\cdot Df-f|\le M|z'|^2/2\). Hence the convexity applies for
\(s\le r-a\). Let
\(G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2)\).
The pointwise weight comparison
\((s^2-|z-y|^2)_+\le((s+a)^2-|z|^2)_+\), and its reverse-center version,
give, with \(s_1=r/4-a\), \(s_2=r/2+a\), \(s_3=r-a\),
\[
 H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Log convexity yields
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\qquad
 L(e)=\frac{\log[(1/2+e)/(1/4-e)]}{\log[(1-e)/(1/2+e)]}
       \le1+Ce
\]
for sufficiently small \(e\ge0\). On dyadic radii \(r_j=2^{-j}r_0\),
the successive log ratios are bounded by their initial value times
\(\prod_j(1+CAr_j)<\infty\). Consequently \(G(r)\ge cr^\lambda\) for
some finite \(\lambda\) and all small \(r\). An infinite jet zero would
give \(G(r)\le C_Nr^{2N+n+2}\) for every \(N\), a contradiction.

For a real Helmholtz solution \(u(x)\), the local function
\(v(x,t)=e^{kt}u(x)\) is harmonic in four dimensions on the product of the
same graph domain with a \(t\)-interval. The graph is independent of \(t\)
and has the same Hessian bound. The argument just given applies and proves
finite order for \(u\). Interior nonvanishing follows from analytic unique
continuation. For each real projection of an actual \(U_j\), it follows
also from the nonzero oscillatory plane at infinity, as in Section 4.

Finally, if every normal Taylor section \(P_r(s,\cdot)\) were identically
zero, all its tangential derivatives would be zero too. The tube coordinate
map would then make the full jet zero at each point of \(C\), contrary to
this lemma. This pays for the initial choice of \(m\).

## 6. Transfer interpretation and limitations

An arbitrary zero Dirichlet trace is not admissible Cauchy data. A precise
local data space is the space of actual smooth one-sided Helmholtz germs
with zero wall trace, or its injective image under the full Cauchy trace on
an open wall patch. Injectivity follows by zero-Cauchy extension, elliptic
regularity, and unique continuation. Continuation from one patch to another
is only a partial map on germs which really extend through a specified
connected true-fluid domain. Existence is not provided for arbitrary data.

For a cover of the exposed loop, patch restrictions of a pre-existing
physical field satisfy every overlap and closed-loop consistency condition
by construction. That assertion alone adds no new restriction. There is no
claimed continuation through material, no bounded operator on all Sobolev
Cauchy data, and no finite-dimensional monodromy of all germs.

Equation (3) has a different status: it is derived from the next resonant
degree of the full admissible jets and supplies the independently testable
condition (2). It is valid for every possible even leading degree, not a
cutoff calculation. It is only a necessary projection of the complete
Cauchy problem. It does not make (2) sufficient, reconstruct a field from
\(a\), or determine subsequent Taylor coefficients.

Every hidden fluid component remains part of each original forward field.
No continuation into a hidden component, no finite hidden-cell geometry,
no spectrum truncation, and no positivity of a Helmholtz energy is used.
Other exposed loops and all other wall patches remain unchanged. The
constant-phase conclusion concerns a leading coefficient, not the total
field. Indeed the independent imaginary projection has a larger finite
order and cannot be discarded.

The plane wave is used only to supply the lawful same-data equality and
nontriviality of every real phase projection. Its precise direction and
unit amplitude do not create a new separation estimate in this proof. The
first OPEN arrow after this candidate is a restriction excluding the actual
complete field when the displayed geometric conditions hold, or covering
nonorthogonal loops and the remaining degenerate zeros of \(\tau\). Neither
CB topology nor (3) presently supplies that arrow.

## 7. Why the geometric conditions are not angle identities

The two graph functions in (1) are independent smooth surface data. In the
fixed tube, a small ambient diffeomorphism changing only the first obstacle
can replace \(f(s,y)\) by \(f(s,y)+\varepsilon b(s)y^3\) near the curve,
with a smooth cutoff away from it. The defining vector field in tube
coordinates points in the \(x\) direction and vanishes to third normal
order on the curve. Therefore the curve, both wall normals along it, the
orthogonal angle, \(\tau\), and the lower graph coefficients are unchanged,
whereas \(\beta_1\) changes by \(6\varepsilon b\).

This is a geometric variation of an assumed legal comparison geometry, not
a construction of a matched pair. A sufficiently small compactly supported
ambient diffeomorphism preserves the first obstacle's smoothness, material
connectivity, and connected own exterior. The second obstacle is left intact.
Transversality preserves the local crossing curve. Exposure persists after
shrinking the tube and the variation: a fixed point in the common-fluid
quadrant has a compact path to a far point, with positive clearance from the
original walls except in the chosen small starting chart; that chart still
contains the corresponding perturbed quadrant. Compactness covers the loop
by finitely many such charts. This retains the original class of comparison
geometries, but makes no assertion about equality of their data.

If \(\tau\) is nowhere zero, choose \(b=\tau\). The integral in (2) changes
by exactly \(6\varepsilon L\). Thus it is not a consequence of a fixed
rational angle, a closed loop, or unchanged normal framing alone. At a
simple zero, choosing \(b(s_0)\ne0\) varies the ratio in (13) continuously
without changing that zero or its derivative. This also separates (13) from
the old rational-angle test. This argument is conditional on a legal
geometry in the printed subclass; it is not a global nonemptiness claim
for every possible normal framing.

## Dependencies and source audit

- Verified fact predecessors: none currently available; none fabricated.
- The finite-order proof in Section 5 is supplied in full from the mechanism
  in R007/R033. Before submission, either keep it internal for review or
  replace it by a real accepted fact_id with exactly the same scope.
- Basic smooth boundary regularity, constant-coefficient interior analytic
  continuation, and the all-mode Rellich argument are used in their printed
  scopes. No exterior field is asserted analytic across a smooth wall.
- Literature mechanism read: A. Fernandez-Bertolin, K. Grochenig, P. Jaming,
  *From Heisenberg uniqueness pairs to properties of the Helmholtz and
  Laplace equations*, arXiv:1711.05520v2 (2019), Theorem 4.1 and its proof.
  Its statement excludes irrational-angle zeros for a solution on a full
  ambient neighborhood. It is not invoked as a theorem here; the present
  calculation treats the rational orthogonal case with actual one-sided
  jets. Current v2 was checked on the arXiv record. Targeted theorem search
  for this torsion equation returned no relevant hit; novelty is UNKNOWN.

No computation, verifier invocation, independent review, external contact,
or publication was performed for this draft.


# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

## intuition
The first resonance after an even transverse leading order produces a real scalar transport equation along an orthogonal exposed curve. Its periodicity and regular-singular compatibility give geometric exclusions while retaining the actual one-sided complex field. This is a scoped candidate, not general CB uniqueness.

 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

In a smooth fluid normal collar the Euclidean metric is
dt^2+g_t, with
 g_t(v,w)=g((Id+tS)v,(Id+tS)w).
Writing H_t=partial_t log(sqrt(det g_t)), the real collar equation is
 U_tt+H_t U_t+Delta_(g_t)U+k^2 U=0.                      (3.1)
At t=0 its value is zero and U_t=q.

Fix y and theta and suppose every tangential derivative at y of
Im(exp(-i theta)q) is zero. Every tangential derivative of w_theta
itself at t=0 is already zero, from the entire Dirichlet trace.
We prove by induction on normal order that
partial_y^alpha partial_t^j w_theta(y,0)=0 for every multiindex alpha.
Orders j=0,1 are the two data just stated. For j>=2, differentiate
(3.1) j-2 times in t and arbitrarily in y. The coefficient of
partial_t^j is one. Every other term is a smooth real coefficient
times a derivative with normal order at most j-1, possibly with
more tangential derivatives. The induction hypothesis makes all
such terms zero. Thus the full one-sided jet is zero. This contradicts
Section 2. Smooth coordinate changes preserve flatness.

If all complex tangential q derivatives at y spanned a real space
of dimension at most one, there would be a real theta annihilating
their imaginary parts after multiplication by exp(-i theta).
This is precisely the excluded case. The span is therefore C,
and two finite derivatives have a nonzero real two-by-two determinant,
equivalently the imaginary determinant in part 1 of the statement.

For the uniform order, write q_R=Re q, q_I=Im q, and define the
symmetric real two-by-two matrix
 G_N(y)_(ab)=sum_(j=0)^N
       <nabla_Gamma^j q_a,nabla_Gamma^j q_b>,
       a,b in {R,I}.
Covariant and coordinate derivatives up through a finite order are
related by triangular real transformations with the identity at the
top order. Thus they generate the same span. At every y some finite
N makes G_N(y) positive definite by the just proved rank result.
This remains true on a neighborhood by continuity. A finite cover
of compact Gamma and monotonicity G_(N+1)>=G_N as quadratic forms
give a single N for which G_N is positive definite everywhere.
Its least eigenvalue has a positive minimum c.
The unit coefficient vector (-sin theta,cos theta) has quadratic
form exactly
sum_(j=0)^N|nabla_Gamma^j Im(exp(-i theta)q)|^2.
This proves the claimed phase-uniform bound on the complete wall.

## 4. First nonzero source current, including critical zeros

Take smooth coordinates z on the wall at a point. Section 3 ensures
that q has a first nonzero finite homogeneous Taylor polynomial P_m.
Multiplying finite Taylor expansions shows that the first possible
current coefficient is Im(conjugate(P_m)dP_m), of degree 2m-1.
If it is nonzero, no higher q term can contribute at that degree.

If it is zero, write P_m=A+iB with real homogeneous polynomials.
If A is identically zero, rotate by a constant phase first. On a
connected ball where A!=0, A dB-B dA=0 says d(B/A)=0.
The ratio is a real constant c there; the polynomial B-cA vanishes
on an open set and hence is the zero polynomial (successive
one-variable polynomial identities prove this). Therefore P_m has
one constant complex phase globally. Rotate to make it real A_m.
Section 3 still excludes vanishing of all imaginary derivatives,
so the rotated imaginary part has a first nonzero homogeneous
polynomial B_n at a finite n>m.

Write the rotated q=a+ib. Its current is a db-b da. The first
homogeneous coefficient is
 A_m dB_n-B_n dA_m,
because a starts at m and b at n; every unused term has strictly
higher coefficient degree. Euler's identities for homogeneous
polynomials give its contraction with E_z as (n-m)A_m B_n.
Both factors are nonzero polynomials and n-m>0, so this product
is nonzero. Thus the current has a nonzero finite jet at this point.
This covers m=0, for which the first possible expression
Im(conjugate(P_0)dP_0) is zero, and all critical zeros m>=1.
All order comparisons are finite smooth Taylor comparisons.

At each point some finite tensor derivative of kappa is nonzero.
For a sufficiently large finite M its squared derivative sum is
positive on a neighborhood. The finite-cover argument on compact
Gamma, followed by a positive minimum, gives c_K and one M for the
whole wall. No convergence or geometry-uniform order has entered.

## 5. The actual one-sided fluid current

The metric formula in Section 3 gives
 H_t=tr[S(Id+tS)^(-1)], H_0=H,
 partial_t H_t|_0=-tr(S^2).
At t=0 all tangential derivatives of U vanish. Evaluate (3.1) and
its first t derivative there:
 U_t=q, U_tt=-Hq,
 U_ttt=(H^2+|S|^2-k^2)q-Delta_Gamma q.                   (5.1)
In differentiating Delta_(g_t)U, the derivative of its coefficients
acts on a zero tangential jet; the remaining term is Delta_Gamma q.
Taylor's theorem gives the stated cubic field expansion with
smooth tangential remainders.

For J=Im(conjugate(U)grad U), the Helmholtz equation and real k give
 div J=Im(grad(conjugate(U))·grad U-k^2|U|^2)=0.
The pulled-back tangential one-form is
Im(conjugate(U)d_y U)=t^2 kappa+O(t^3).
Conversion to physical tangential vectors uses g_t and Id+tS,
both agreeing with their t=0 values to order t, so the leading
vector term is t^2 K.

For the normal component write U=tq+t^2 a+t^3 b+O(t^4), where
a=-Hq/2 and b is one sixth of the last expression in (5.1).
The coefficient at t^2 of Im(conjugate(U)U_t) is
Im(conjugate(q)a)=0. Its coefficient at t^3 is
2Im(conjugate(q)b)=-(1/3)Im(conjugate(q)Delta_Gamma q).
The product rule gives
div_Gamma K=Im(conjugate(q)Delta_Gamma q),
since the contraction of conjugate(grad_Gamma q) with grad_Gamma q
is real. This proves the displayed normal component and its sign.
In particular its first normal divergence cancels the first tangential
divergence, as required by div J=0.
For every mixed tangential jet of kappa, the corresponding mixed jet
of the coefficient of t^2 in the actual pulled-back current equals it.
Nonflatness therefore has a genuine fluid-side coefficient.
No sign of div_Gamma K or nonzero integrated flux is claimed.

## 6. Whole-wall sublevel estimates

We prove the elementary real one-dimensional estimate used here.
Let f be C^r on a bounded interval, r>=1, and |f^(r)|>=a>0 everywhere
on it. If the set S_e={x:|f(x)|<=e} has length ell>0, select
r+1 ordered points x_0,...,x_r in its closure with consecutive
spacings at least ell/(2r). One way is to use the distribution
function of Lebesgue measure restricted to S_e and choose successive
measure quantiles; coordinate distance is at least the intervening
measure. If an endpoint is not attained in the open interval,
approximate from within it, leaving the factor 2 in the spacing.
At each chosen point |f|<=e by continuity. The order-r divided
difference is
 sum_(j=0)^r f(x_j)/product_(l!=j)(x_j-x_l),
and its modulus is at most (r+1)e(2r/ell)^r.
Repeated Rolle's theorem applied to f minus its degree-r interpolation
polynomial identifies this divided difference with f^(r)(xi)/r!
for a point between the selected endpoints. Its modulus is at least
a/r!. It follows that
 length S_e <= C_r(e/a)^(1/r).                            (6.1)
Limit approximations handle unattained quantiles; sets of length zero
already obey the estimate.

Let f_theta(y)=Im(exp(-i theta)q(y)). At every point of the compact
product Gamma times R/(2pi Z), Section 3 gives a nonzero finite
coordinate derivative of f_theta. If its order r>=1, the symmetric
order-r derivative tensor is nonzero. Its homogeneous directional
polynomial cannot be identically zero; therefore some fixed coordinate
direction v has partial_v^r f_theta!=0 there. On a sufficiently small
rectangular coordinate patch, with one axis in direction v, and
sufficiently small phase interval, its absolute value has a positive
lower bound. If order zero suffices, |f_theta| itself has a positive
lower bound on such a product patch.

Choose finitely many smaller rectangles and phase intervals covering
the compact product, with the derivative lower bounds valid on each
whole rectangle. For fixed theta use all patches whose phase
interval contains theta. They cover Gamma at this theta. Apply (6.1)
on each line slice in the chosen direction, integrate in the other
coordinate, and use bounded smooth surface Jacobians. The largest
positive derivative order across these finitely many patches, or
one if none is positive, is an integer N_0>=1. Choose epsilon_0<=1
below every order-zero lower bound. Those patches then contain no
sublevel points. For r<=N_0 and 0<epsilon<=1,
epsilon^(1/r)<=epsilon^(1/N_0).
Summing the finite slice bounds proves the first area estimate,
uniformly in theta for this one fixed q.

For kappa, at each point Section 4 gives a nonzero finite coordinate
derivative of at least one of its real coordinate components.
Apply the same directional argument to that scalar component.
On a fixed chart |kappa|<=epsilon implies that component's absolute
value is at most C_patch epsilon by metric comparability.
A finite cover of Gamma gives an integer M_0>=1 and the second
area estimate. Enlarge C and decrease epsilon_0 to handle both.
The total wall area is finite. Letting epsilon decrease to zero
and using continuity from above of finite measure proves the
positive-area fixed-phase exclusion and area-zero current zero set.
An intersection curve has surface area zero, so the next section's
identically zero current on that curve is consistent with this result.

## 7. General exposed curves and the full coefficient tower

By Section 1 the two fields agree on E. At a transverse exposed
point choose the two smooth wall defining functions as two coordinates,
with their positive values denoting their own fluid sides; a third
coordinate runs along their intersection. A sufficiently small
coordinate box has connected common-fluid positive quadrant. Since
the point is in boundary E, the quadrant meets E and hence lies in E.
All Cartesian derivatives of the fields agree there. Smoothness to
each own wall makes their boundary derivative limits agree at the
curve. The zero wall trace implies
grad U_j=q_j nu_j on C_curve. Equality of these vectors and the
nonparallel real normals force both q_j and the common gradient to
be zero. This argument applies to every curve point and asserts
no equality on bounded common-fluid components.

The curve has a periodic unit tangent. In each oriented wall its
cross product with the wall normal is a nonvanishing conormal.
A smooth tubular wall coordinate along that vector supplies signed
r and periodic s on a sufficiently small collar of the compact curve.
Any specified smooth such coordinates may be used. Since q_j(s,0)=0,
its finite Taylor coefficients are a_l, l>=1. Multiplying finite
Taylor polynomials for conjugate(q_j)partial_r q_j gives coefficients
j Im(conjugate(a_i)a_j). The terms with i=j are zero; pairing the
(i,j) and (j,i) terms leaves (j-i)D_ij. The s component has coefficient
E_ij at degree i+j. The product rule gives
 D_ij'=Im(conjugate(a_i')a_j)+Im(conjugate(a_i)a_j')
       =-E_ji+E_ij.
Writing q_j=u+iv also gives
d kappa=d(u dv-v du)=2du wedge dv.
These statements hold to every finite order with Taylor remainders.
No convergence of the displayed infinite notation is used and no
inverse metric occurs in these covector identities.

The full current jet at every point of this curve is nonzero by
Section 4 applied to the original wall. The value itself vanishes
because q_j=0. If after one constant phase rotation the real and
imaginary sources begin at a<b with coefficients A,B, substitute
those two finite expansions into u dv-v du. The first transverse
term is (b-a)AB r^(a+b-1); the first longitudinal term is
(AB'-BA')r^(a+b). Higher real coefficients cannot change these terms
because the imaginary part has no degree below b. This proves the
two-phase coefficient formulas with their complete order conventions.

## 8. Forced transport and the conditional periodic consumer

For a regular scalar differential equation in the statement, solving
only for its highest derivative gives Y'=BY+f. Reality of B and
the product rule applied to conjugate(Y)Y^T yield
 W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
The same product rule for conjugate(Y_i)Y_j^T proves the mixed-system
identity, including both forcing terms and unequal matrix sizes.
When f=0, differentiating Phi(s,s0)^(-1)Y(s) shows it is constant.
The real fundamental matrix is invertible, because its inverse solves
the inverse linear equation with identity initial value. Therefore
W(s)=Phi W(s0)Phi^T and rank, including zero versus nonzero, propagates
on that regular connected interval. Periodic coefficients and actual
periodic Y give the stated monodromy constraint on W. This constraint
is necessary, not a converse reconstruction of Y. Directly differentiating
w=Im(conjugate(A)A') in the second-order case gives
w'=Im(conjugate(A)A''); insertion of the equation proves its forced
formula. If F=0, integration gives the loop condition
[exp(-integral_0^L c_1/c_2)-1]w(0)=0.
For an equation of order one its homogeneous complex solutions have
constant phase, but the mixed-system identity can still carry a
nonzero determinant between different onset degrees. All divisions
in this paragraph require the stipulated nonzero top coefficient.

For the physical filtration, V has dimension two by Section 1.
The source on the selected curve is zero for every element of V,
so V_1=V. The map w -> a_n[w] on V_n has kernel exactly V_(n+1).
It consequently induces an injective real map
 V_n/V_(n+1) -> C-infinity(R/(LZ);R).                     (8.1)
If w lies in every V_n, every transverse derivative of its source
vanishes as a function along the whole curve. Every further s
derivative also vanishes. Thus the complete tangential jet of
partial_nu_1 w is zero at every curve point. The collar induction
in Section 3 makes its full field jet zero there. If w were nonzero,
it would be a nonzero multiple of a w_theta and violate Section 2.
Hence the intersection of the descending V_n is {0}.

A decreasing sequence of subspaces of a two-dimensional space can
have only two strict dimension drops. After its last drop it is
constant; since its intersection is zero, it eventually is zero.
Dimension differences therefore telescope to
sum_(n>=1)dim(V_n/V_(n+1))=dim V=2.
Under the statement's additional hypothesis L_n a_n[w]=0, (8.1)
has image in ker_per L_n. Degrees outside A contribute zero by
hypothesis. Summing the dimension inequalities proves the consumer,
also if one of the kernel dimensions or their sum is infinite.
No L_n, bound on that sum, or general-geometry monodromy conclusion
has been assumed without being stated as an extra hypothesis.
In applying a derived coefficient recurrence, it must apply
homogeneously to the first nonzero coefficient of each actual
real phase in the indicated filtration. The equations of subsequent
coefficients may be forced, and the product-rule identities above
retain that forcing.

## 9. The existing orthogonal loop, with both physical phases retained

All hypotheses of e134fee5ad2d6fa8(B) now hold: the original same-plane
pair, exposed smooth closed orthogonal loop, exact stated tube and
wall graphs, and nowhere-zero real tau. That predecessor's statement
gives a constant phase rotation, distinct even field orders m<n,
and everywhere nonzero real amplitudes a_m,a_n for the physical
real and imaginary components. It gives the full logarithmic
transport
 a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)
for each l=m,n, with beta_1,beta_2 the third wall derivatives,
including their factorial convention. It also gives the two
complete leading normal-source signs:
wall 2 multiplies a_l by l, and wall 1 multiplies it by
-l(-1)^(l/2).

Thus on either fixed wall the real source begins at a=m-1 with
coefficient A, and the imaginary source begins at b=n-1 with
coefficient B, exactly as defined in the statement. Their real
multipliers are constants in s. Adding and subtracting the two
logarithmic equations yields
 (AB)'=[-tau'/tau+(m+n+2)delta/(6tau)]AB,
 AB'-BA'=(n-m)delta AB/(6tau).
The functions A and B are nowhere zero, hence so is D_mix=AB.
Solving this scalar real equation gives its displayed formula with
|tau(0)|/|tau(s)|; the absolute value is legitimate because continuous
tau is nowhere zero and therefore has constant sign. Inserting these
identities into Section 7 proves both current coefficients.

At r=0 the derivative of order m-1 of the rotated q_j is
(m-1)! A, a real number. The imaginary part of its derivative
of order n-1 is (n-1)! B. Any real coefficient at that latter
degree contributes only a real product. Hence their imaginary
determinant is (m-1)!(n-1)!AB, nonzero everywhere.
Both the current and this determinant are invariant under the
constant phase rotation. Since the exponential in D_mix is real
and D_mix is nonzero and periodic, periodicity says exactly
integral_0^L delta/tau=0; this condition already belongs to the
predecessor. The computation furnishes no new exclusion if that
condition holds. It demonstrates the retained later phase of the
actual original source rather than a realization of arbitrary
solutions of the scalar equations.

## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

The proved chain starts from the original unit plane and connected
own fluid domain, obtains finite boundary order for every constant
real phase, obtains rank two of the whole tangential source jet
at every wall point, identifies its first nonzero current determinant,
and carries that coefficient into the actual fluid collar.
Compactness strengthens this to field-dependent finite orders and
area estimates on the complete original wall. The two-wall statements
retain all mixed curve coefficients and all transport forcing.
In the already accepted orthogonal subclass the explicit nonzero
later-phase determinant survives the leading constant-phase amplitude.

To turn this necessary source theorem into an exclusion one would
still have to derive, from the complete actual pair and its full
global source equations, a contradiction to this full rank/current
condition, for example flatness of the entire current at an original
wall point, or the stipulated periodic-kernel bound at most one.
Vanishing of the current on the curve is automatic and supplies no
such contradiction. The local diagnostic rules out a purely local
smooth-jet argument forcing rank one in arbitrary geometry; it does
not rule out an argument using the original complete outgoing field.
No unverified closed-restriction propagation principle or analytic
extension through material is used. No source budget, boundary-control
kernel phase locking, or general N/X/CB/SC uniqueness follows.

## intuition
Every fixed real phase of the original unit-plane field has finite boundary order. Its complete normal-source jet therefore has real rank two at every original wall point. The first mixed homogeneous determinant makes the full phase-current jet nonflat, with actual fluid coefficients and whole-wall sublevel consequences; all curve forcing and later physical phases are retained.

exec
/bin/bash -lc "sed -n '440,820p' ../fact_graph/facts/5c672a0e2a039ba2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
Their negative sum is T_2w. Thus all graph-composition factorials used here
are explicit.

Since n+3 is odd, the complete polynomial is uniquely

    W_(n+3)/A=P_3+[T_1-P_3(v_1)]C_(n+3)
                         +[P_3(v_2)/sigma-T_2w]H_(n+3).       (4.5)

Its two derivatives needed at the next boundary row are

    Z_1=partial_(w_1)W_(n+3)(v_1)/A
                    =S_+H/2-S_-H/(2M)-(n+3)T_2w,
    Z_2=partial_(w_2)W_(n+3)(v_2)/(sigma A)
                    =(n+3)T_1-S_+C/2-S_-C/(2M).             (4.6)

For verification of the multipliers, the plus-mode derivative in (4.3)
and its harmonic correction together multiply by 2(n+2), which cancels
4(n+2) to give 1/2. The minus-mode pair multiplies by 4, leaving
1/[2(n+1)]. On the second ray the sine values of frequencies
n+1,n-1,n+3 are respectively sigma,-sigma,-sigma; inserting those values
in (4.5) gives exactly the two signs in (4.6). All formulas in this section
refer to the z=0 column; there has been no inversion of a periodic
transport equation.

## 5. The complete final PDE row and both wall substitutions

Let r=n+4. Define Sigma=(S_1-sigma S_2)/A for the lower four sections of
the z=0 column, exactly as in the statement. The contribution from each
section is as follows:

| Lower section | Contribution to Sigma |
|---|---|
| W_n | n(d_1-d_2)-n(n-1)(n-2)(a^2b-e^2f)/2 |
| W_(n+1) | -nM(ec+ag)+n^2M(a^2b-e^2f)+n^2M(n-1)ae(a^2+e^2)/6 |
| W_(n+2) | np(b-f)-M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2 |
| W_(n+3) | a Z_1-e Z_2 |

For the first row of this table, the first and third normal derivatives
of H_n at either ray, with the second ray divided by sigma, are n and
-n(n-1)(n-2). The second and fourth are zero. The coefficient of t^r
from its cubic shift is therefore the third derivative times a^2b/2
on wall 1 and e^2f/2 on wall 2. The derivatives of (3.1) give the second
row: its first shift uses c,g, its second uses ab,ef and its third uses
a^3/6,e^3/6. For the third row, the first derivatives of (3.2) divided
by A and sigma A are both np. The second derivatives of its radial
q part are both -M(n-2)q, and those of its C_(n+2) part are
-M(n+2)B_n and +M(n+2)B_n. This yields the printed third row.
The last row uses (4.6). No higher shift can enter degree r.

Collecting the table gives

    Sigma=n(d_1-d_2)+n(n^2+5n-2)(a^2b-e^2f)/2-nM(ec+ag)
       +n^2M(n-1)ae(a^2+e^2)/6+np(b-f)
       -M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2
       +aZ_1-eZ_2.                                             (5.1)

The full degree n+2 PDE source is

    mathscr F=-L_0 W_(n+2)-L_1 W_(n+1)-L_2 W_n.             (5.2)

There is no W_(n+3) in this source, since the gauged operator has no term
lowering transverse degree by one. Its nonzero boundary contribution
in (5.1) is nevertheless essential.

For brevity write P=mathscr P_r. When restricting a polynomial to the unit
circle, radial factors are one. Product-to-sum integration gives

    P(H_n)=P(H_(n+2))=P(H_(n-2))=P(C_n)=0,
    P(C_(n+2))=r/[2(n+3)],
    P(C_(n-2))=r/[6(n+1)].                              (5.3)

Here H_0=0 and P(C_0)=1/3 when n=2, agreeing with the last formula.
For a direct check of the two cosine values, use
sin(r theta)cos(j theta)=[sin((r+j)theta)+sin((r-j)theta)]/2;
r-j equals 2 or 6, and r+j is 2 modulo 4. The sine projections vanish
by the same elementary integration of products of distinct even modes.

The following projection table evaluates all factors in L_1,L_2, and
also fixes their signs:

| Polynomial on the unit circle | P of the polynomial |
|---|---|
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi_1 r/[4(n+3)], -xi_2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta_1 r/[4(n+3)], -eta_2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E_aux/(12N) |
| rho(D beta)H_n | -nr T_2/(12N) |
| beta^2 H_n | -nr xi_1 xi_2/(6N) |

For example
rho^2=K_c/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta).
Multiplying by H_n and using (5.3) gives
xy[P(C_(n-2))-P(C_(n+2))]/2=-nr xy/(6N).
Multiplying by C_n gives
(x^2-y^2)[P(C_(n-2))+P(C_(n+2))]/4.
The mixed rows follow by replacing the two factors of rho separately
by beta or D beta; this is a bilinear identity and includes their cross
terms. The first three rows follow directly from multiplying a frequency
n+1 mode by X or Y.

Define the following completely evaluated scalar coefficients:

    Z_op=xU_a-yU_e+xi_1 D_a-xi_2 D_e
                              +[(K_c x+eta_1)a-(K_c y+eta_2)e]/4,
    V_B=(nabla^2+V_0-(n+2)^2 tau^2)B_n,
    G=xy F_H+S ell+(2n+3)tau E_aux+K_cxy/4+T_2/4
                  +5xi_1xi_2/12+(2n+3)Ctau(x^2-y^2)/2.        (5.4)

All p,q terms of L_0 W_(n+2), including their s derivatives, have angular
frequency n and hence zero projection. The remaining C_(n+2) coefficient
is A V_B. The L_1 term follows from the first three rows of the table.
The L_2 terms follow from its last six rows and
D(AH_n)/A=ell H_n-n tau C_n,
D^2(AH_n)/A=F_H H_n+F_C C_n.
In particular the projected 3 rho^2 F_C C_n is present. The result is

    P(mathscr F)/A=-r V_B/[2(n+3)]
                   +nr Z_op/[2(n+3)]+nr G/(2N).          (5.5)

For a homogeneous polynomial Q of degree r, integration by parts gives

    P(Delta_perp Q)=r[Q(v_1)-sigma Q(v_2)].              (5.6)

Indeed its restriction satisfies Delta_perp Q=Q_thetatheta+r^2 Q and
sin(r pi/2)=0, cos(r pi/2)=sigma. The required ray values of W_(n+4)
are -S_1,-S_2. Thus its necessary angular compatibility is
P(mathscr F)+r(S_1-sigma S_2)=0.
This is exactly the residual mathscr R_n in the statement.
Equations (5.1) and (5.5), rather than the target identity, now define

    F_n=Sigma/n-V_B/[2n(n+3)]+Z_op/[2(n+3)]+G/(2N),
    mathscr R_n=n(n+4)A F_n.                            (5.7)

Every quantity on the right of the first line has been evaluated by
(3.2), (4.1)--(4.6), (5.1), and (5.4).

## 6. An all-degree rational identity

We reduce the finite expressions (5.7). Define functions independent of n:

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    V_aux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
       +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
       +3(ay+ex)/2+(x^2-y^2)/2,
    S_der=tau V_aux'+2delta V_aux.                      (6.1)

With B,R as explicitly defined in the statement, the identity to prove is

    F_n=(d_1-d_2)+n Lcal+B+R/(n+1)+(S_der-R)/(n+3).     (6.2)

Here is a finite polynomial coefficient verification, valid for an
indeterminate n. It supplies an algebra check for all degrees, rather
than substituting finitely many values of n. Write u=delta/tau. In
(3.2), (4.1)--(4.6) and (5.1), (5.4), replace every occurrence of nabla^2 z,
ell and ell'+ell^2 by

    nabla^2 z=z''+2ell z'+(ell'+ell^2)z,
    ell=ell_0-(n+1)u,
    ell'+ell^2=ell_0'+ell_0^2
                   -(n+1)(u'+2ell_0 u)+(n+1)^2u^2,      (6.3)
    Ctau=-2(n+1)delta, q=-n delta/2,
    ell_0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.

Multiply (5.7) minus (d_1-d_2) by N=n^2+4n+3.
The apparent factor 1/n cancels upon inserting B_n=n[v+(n+1)ae]
and the two derivative expressions (4.6). Expanding by (6.3) and
collecting powers gives the following complete coefficient table:

| Power of n | Coefficient in N[F_n-(d_1-d_2)] |
|---|---|
| 3 | delta(a^2-e^2)+tau(aa'-ee') = Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+tau V_aux'+2delta V_aux |
| 0 | 3B+2R+tau V_aux'+2delta V_aux |
| powers above 3 | 0 |

This table is an identity between the explicit scalar expressions already
printed; it entails no PDE assumption beyond the earlier rows. Some
details of the collection, useful for verifying all its derivative and
potential terms, are as follows. The sum of the two simple-pole residues
in (5.7) is S_der. Its second-derivative part is

    (ae)''-(tau'/tau)(ae)'
     +(a''x+a'x'-e''y-e'y')/2-(tau'/tau)(a'x-e'y)/2
     +(b''-f'')/4-(tau'/tau)(b'-f')/4.                  (6.4)

These are exactly tau times the derivatives of the first three terms of
V_aux. The terms involving delta or delta' are
tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], together with 2delta
times those first four terms. The remaining part is

    3tau(ay+ex)'/2+3delta(ay+ex)
                       +tau(xx'-yy')+delta(x^2-y^2),   (6.5)

which is tau times the derivative plus 2delta times the last two terms
of V_aux. The residue at n=-1 is

    (v/2-ae)[V_0-tau^2+ell_0'+ell_0^2]
      +[-a J(x)+e J(y)]/8
      +3tau(ay'+ex')/4-tau'(ay+ex)/8+G_-/4 = R.        (6.6)

The equality in (6.6) uses
ell_0'+ell_0^2=-tau''/(2tau)+3(tau')^2/(4tau^2).
The other residue is S_der-R. Removing them from (5.7) leaves the
polynomial n Lcal+B. Its fourth-wall-jet terms are 2(ag+ec);
its cubic products are
(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
Its remaining derivative, frame and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These are exactly all remaining terms of B. Together (6.3)--(6.6)
and the coefficient table give the explicit polynomial identity

    N[F_n-(d_1-d_2)]
       =Lcal n^3+(4Lcal+B)n^2
           +(3Lcal+4B+S_der)n+(3B+2R+S_der),           (6.7)

which is equivalent to (6.2) by multiplying out its right side.

There is also a short separate check on the full k^2 dependence, where
omitting the potential in (4.2) would change the answer. The k^2 part of
Sigma/n is
k^2[(n-1)ae+v]/[2(n+1)], and that of
-V_B/[2n(n+3)] is -k^2[v+(n+1)ae]/[2(n+3)].
Z_op and G contain no k^2. Their sum is
k^2(v-2ae)/[(n+1)(n+3)], agreeing with 2R/N.
In particular nV_0a and nV_0e in (4.2) contribute +aeV_0 to F_n
through aZ_1-eZ_2. There is no -aeV_0 constant left in B:
its printed term is -ae tau^2.

All divisions in the calculation are by nonzero integers or products of
n, n+1, n+2, n+3 and tau. They are valid at every even n>=2. There is no
division by n-2; at n=2 the factor n-2 in (5.1) is simply zero. The
frequency n-1 is then one, and the occurrence of frequency n-2 is C_0
or H_0, already included in (5.3). The rational identity (6.7) therefore
includes the lowest origin without a limiting convention.

Finally w'=2delta w/tau. Direct product differentiation gives the two
weighted derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)S_der=(w V_aux)'.                           (6.8)

Every factor on the right is smooth and periodic because psi(L)=0.
Their integrals over [0,L] vanish.

## 7. The full forced equation, every free constant, and normalization

The previous sections computed the column with normalized A=h_n and z=0.
For a physical real projection A=alpha h_n with alpha a nonzero real
constant, every displayed lower forcing section is multiplied by alpha.
The general even section still contains z(s)H_(n+2).
Its complete degree n+3 response is

    -(n+2)z(s)[a C_(n+3)+e H_(n+3)],                  (7.1)

in addition to alpha times (4.5). This response has zero transverse
Laplacian and is forced by the two quadratic-wall shifts of zH_(n+2).
Both harmonic coefficients in that odd degree are fixed by these wall
values. In particular (7.1) is included when the full row is restored.

For any even j define the scalar operator

    L_j z=j(j+2)/(j+1) [tau z'+(tau'/2+(j+1)delta)z],
    c_(j,1)=j(j+2)tau/(j+1).                          (7.2)

To compute the z contribution to the raw angular residual directly, put
j=n+2. The source -L_0(zH_j) has C_j coefficient
j(2tau z'+tau'z). Its projection against H_(j+2) multiplies this by
(j+2)/[2(j+1)]. Its two complete wall shifts from zH_j and (7.1)
have combined contribution j delta z, multiplied by j+2 in the
boundary residual. The quadratic products cancel between the walls,
as in (3.3). Summing gives exactly (7.2), with no normalization factor
left unaccounted for. The entire equation is therefore

    L_(n+2) z = -alpha n(n+4)h_n F_n.                 (7.3)

This is the complete forced equation, not a homogeneous approximation.
Since L_j h_j=0, its full solution on [0,L] is

    z(s)=h_(n+2)(s)
       [C-alpha*n(n+3)/(n+2)
                    * integral_0^s (w(t)/tau(t))F_n(t) dt],            (7.4)

where C is an arbitrary real constant for a real projection, and an
arbitrary complex constant for complex data. We used

    h_n/h_(n+2)=w,
    c_(n+2,1)*[n(n+3)/(n+2)]=n(n+4)tau.               (7.5)

Thus z is smooth periodic if and only if alpha O_n=0, where the
definition of O_n in the statement and (5.7) give

    O_n=[n(n+3)/(n+2)] integral_0^L (w/tau)F_n ds.     (7.6)

When alpha O_n=0 all values of C remain allowed at this row. Subsequent
rows, which are outside this proof, may constrain C, but cannot be used
to set it to zero here.

For completeness, the degree n+4 unknown is not removed either.
Delta_perp maps the finite-dimensional homogeneous polynomials of degree
n+4 onto those of degree n+2. A polynomial right inverse can be obtained
by integrating twice in X and then finitely correcting with alternating
X antiderivatives of successive even Y derivatives; the last derivative
vanishes because the input is a polynomial. Its kernel is
span{C_(n+4),H_(n+4)}. Condition (5.6) is exactly the compatibility
of its two ray values. When it holds, the C_(n+4) coefficient fixes
the first ray and hence the second, and an arbitrary smooth periodic
coefficient times H_(n+4) remains. That free function has zero Laplacian
and both ray values zero; it cannot affect (7.3). No higher amplitude
enters the row.

A different smooth periodic representative for the section (3.2)
differs by alpha chi(s)H_(n+2), for some real smooth periodic chi in
the real case. Its degree n+3 section changes by the corresponding
response (7.1), and its raw load changes by alpha L_(n+2)chi.
Upon division by c_(n+2,1)h_(n+2), this change is
alpha (chi/h_(n+2))'. It has zero integral. Equivalently the same
actual field is described by replacing z with z-alpha chi.
This proves independence from the legal periodic particular choice.

The use of W=h^(1/2)U also preserves the first unsolved obstruction.
Here is the residual-level argument, so that the real unit is not
silently discarded. The conjugated differential equation is obtained by
applying h^(1/2) to the original equation for h^(-1/2)W. Set r=n+4
and write W_r=U_r+Q, where Q is the homogeneous polynomial of degree r
contributed by lower sections. Denote the source terms in their degree
r-2 PDE equations by mathscr F_W and mathscr F_U, so that the equations
are Delta_perp W_r-mathscr F_W=0 and
Delta_perp U_r-mathscr F_U=0. Multiplication by a unit whose constant
term is one changes that residual only by lower PDE residuals, all
already zero. Hence mathscr F_W=mathscr F_U+Delta_perp Q.
If S_(W,i),S_(U,i) are the corresponding degree-r lower wall shifts,
the identity W=h^(1/2)U on the actual wall and the vanishing lower
wall residuals give S_(W,i)=S_(U,i)-Q(v_i). Thus the change in the
raw angular residual is exactly

    P(Delta_perp Q)-r[Q(v_1)-sigma Q(v_2)]=0

by (5.6). This pays for both the source and boundary changes.
The leading A is unchanged because h^(1/2)=1+O(r_perp);
the next resonant coordinate can undergo only the periodic
particular change just treated. Hence the normalization (7.2)--(7.6)
is also the original-field normalization. No current, phase, or
source is replaced by an unrelated object.

Integrating (6.2) against w/tau, and using (6.8), now proves

    integral_0^L (w/tau)F_n
       =J_5+Z+[1/(n+1)-1/(n+3)] integral_0^L (w/tau)R
       =J_5+Z+K_new/[2(n+1)(n+3)].                    (7.7)

Equations (7.6) and (7.7) prove the stated all-degree evaluation of O_n.
The value on the right has been derived from the full row; it was not
used to define that row.

## 8. Two actual physical origins and the contradiction

Let V=span_R{Re U_1,Im U_1}. Every nonzero real coefficient vector gives
a nonzero field in G_1 by the plane-at-infinity argument in Section 1;
therefore dim_R V=2. Its elements have common two-wall finite jets because
they are real projections of the two original equal fields on E.
Every nonzero element has a finite first degree by the scoped finite-order
input from fact 2c98210dc59fde04. For each such first degree, the lowest
section and (1.1) show that the degree is even and that its leading
real coefficient lies in span_R{h_n}.

Choose two real linearly independent elements v_1,v_2 of V. If their
first degrees differ, label them n<m. If their first degrees coincide
at n, write their leading coefficients alpha_1 h_n and alpha_2 h_n.
The scalar alpha_2/alpha_1 is REAL and independent of s. The field

    v_2-(alpha_2/alpha_1)v_1

codex
The cited fact supplies the exact jet equation, the full first forced row, and the two-origin physical argument used here. I’m checking the new harmonic construction and denominator cancellations, where the proof’s main additional claims lie.

exec
/bin/bash -lc "sed -n '1,270p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

The orthonormal frame satisfies
\[
 t'=\kappa_1\nu_1+\kappa_2\nu_2,\quad
 \nu_1'=-\kappa_1t+\tau\nu_2,\quad
 \nu_2'=-\kappa_2t-\tau\nu_1.
\]
Put \(h=1-\kappa_1x-\kappa_2y\), \(r^2=x^2+y^2\), and
\(A=x\partial_y-y\partial_x\). Then
\(X_s=ht+\tau(x\nu_2-y\nu_1)\), \(X_x=\nu_1\),
\(X_y=\nu_2\), and the volume density is \(h\). Directly using
\(h^{-1}\partial_i(hg^{ij}\partial_j)\) gives
\[
 \Delta=\Delta_{x,y}-\frac{\kappa_1\partial_x+\kappa_2\partial_y}{h}
       +\frac1h(\partial_s-\tau A)\frac1h(\partial_s-\tau A).
\tag{4}
\]
For example, the inverse metric has
\(g^{ss}=h^{-2}\), \(g^{sx}=\tau y h^{-2}\),
\(g^{sy}=-\tau xh^{-2}\); its normal block is the identity plus the
corresponding rank-one block. This verifies both the sign and placement of
the two factors in (4).

For \(j\geq0\), write
\(H_j=\operatorname{Im}(x+iy)^j\) and
\(C_j=\operatorname{Re}(x+iy)^j\).
The lowest equation is \(\Delta_{x,y}P_m=0\). Its two boundary values on
the coordinate axes vanish. A homogeneous harmonic polynomial is a linear
combination of \(C_m,H_m\); the value at \(y=0\) kills \(C_m\), and the
value at \(x=0\) requires \(m\) even. Degrees zero and one cannot survive.
Thus \(m\geq2\) is even and \(P_m=aH_m\), with a smooth periodic complex
coefficient \(a\) not identically zero. This conclusion holds even at zeros
of \(a\).

At normal degree \(m-1\), (4) gives
\[
 \Delta_{x,y}P_{m+1}
 =am(\kappa_1H_{m-1}+\kappa_2C_{m-1}).
\]
Since \(\Delta(r^2H_{m-1})=4mH_{m-1}\), and likewise for \(C_{m-1}\),
the two wall substitutions determine the harmonic correction uniquely:
\[
 \begin{split}
 P_{m+1}=a\big[&\tfrac14r^2(\kappa_1H_{m-1}+\kappa_2C_{m-1})\\
 &-(m\alpha_2/2+\kappa_2/4)C_{m+1}
 +(m\alpha_1/2+\kappa_1/4)H_{m+1}\big].
 \end{split}
\tag{5}
\]
To check the values, set \(\epsilon=(-1)^{m/2}\). Substitution in the first
wall requires \(P_{m+1}(0,1)=am\epsilon\alpha_1/2\); the second requires
\(P_{m+1}(1,0)=-am\alpha_2/2\). Equation (5) has exactly those values.
Because \(m+1\) is odd, these two values fix both harmonic coefficients.

## 3. The first resonant compatibility equation

The equation at degree \(m\) is
\[

exec
/bin/bash -lc "sed -n '1,355p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

codex
The wall substitutions, transport normalization, and responses to the free constants check out so far. I’m finishing the all-even rationality argument, especially the removable factor at \(n=-2\), and the geometric perturbation claim.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The denominator cancellations follow from the displayed derivative and residue identities. The wall perturbation also preserves exposure through the fixed exterior paths. I’m writing the verification report now.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..b8ae1bdbb8f70af1bb22588da741cda19f9806c0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all nine proof sections sequentially using text-only reasoning. Fact 5c672a0e2a039ba2 supplies the exact conjugated equation, full first forced row, and actual two-origin entrance at the required scope; the cited predecessor statements pass the conditional-premise chain check. The harmonic recursions and wall substitutions retain all terms through degree n+6, including the n=2 signed-frequency coincidences. The forced primitive, residual normalization, propagated constant response, periodic representative invariance, and seventh- and sixth-wall contributions are consistent. The denominator audit removes n+4 pointwise, vanishing at n=0 removes the apparent division by n, and the periodic transport residue at n=-2 removes n+2 after integration, establishing the degree-eight polynomial bound. The interpolation, origin scaling, monotonicity and dominance tests, and two-origin contradiction follow. The relative collar perturbation preserves the lower jets, topology, and exposure as claimed. No direct external-paper citation requires retrieval, and no hard-prohibition violation, critical error, or gap was found. All five conclusions hold at the stated conditional finite-jet scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..b8ae1bdbb8f70af1bb22588da741cda19f9806c0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all nine proof sections sequentially using text-only reasoning. Fact 5c672a0e2a039ba2 supplies the exact conjugated equation, full first forced row, and actual two-origin entrance at the required scope; the cited predecessor statements pass the conditional-premise chain check. The harmonic recursions and wall substitutions retain all terms through degree n+6, including the n=2 signed-frequency coincidences. The forced primitive, residual normalization, propagated constant response, periodic representative invariance, and seventh- and sixth-wall contributions are consistent. The denominator audit removes n+4 pointwise, vanishing at n=0 removes the apparent division by n, and the periodic transport residue at n=-2 removes n+2 after integration, establishing the degree-eight polynomial bound. The interpolation, origin scaling, monotonicity and dominance tests, and two-origin contradiction follow. The relative collar perturbation preserves the lower jets, topology, and exposure as claimed. No direct external-paper citation requires retrieval, and no hard-prohibition violation, critical error, or gap was found. All five conclusions hold at the stated conditional finite-jet scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and all nine proof sections sequentially using text-only reasoning. Fact 5c672a0e2a039ba2 supplies the exact conjugated equation, full first forced row, and actual two-origin entrance at the required scope; the cited predecessor statements pass the conditional-premise chain check. The harmonic recursions and wall substitutions retain all terms through degree n+6, including the n=2 signed-frequency coincidences. The forced primitive, residual normalization, propagated constant response, periodic representative invariance, and seventh- and sixth-wall contributions are consistent. The denominator audit removes n+4 pointwise, vanishing at n=0 removes the apparent division by n, and the periodic transport residue at n=-2 removes n+2 after integration, establishing the degree-eight polynomial bound. The interpolation, origin scaling, monotonicity and dominance tests, and two-origin contradiction follow. The relative collar perturbation preserves the lower jets, topology, and exposure as claimed. No direct external-paper citation requires retrieval, and no hard-prohibition violation, critical error, or gap was found. All five conclusions hold at the stated conditional finite-jet scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..b8ae1bdbb8f70af1bb22588da741cda19f9806c0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all nine proof sections sequentially using text-only reasoning. Fact 5c672a0e2a039ba2 supplies the exact conjugated equation, full first forced row, and actual two-origin entrance at the required scope; the cited predecessor statements pass the conditional-premise chain check. The harmonic recursions and wall substitutions retain all terms through degree n+6, including the n=2 signed-frequency coincidences. The forced primitive, residual normalization, propagated constant response, periodic representative invariance, and seventh- and sixth-wall contributions are consistent. The denominator audit removes n+4 pointwise, vanishing at n=0 removes the apparent division by n, and the periodic transport residue at n=-2 removes n+2 after integration, establishing the degree-eight polynomial bound. The interpolation, origin scaling, monotonicity and dominance tests, and two-origin contradiction follow. The relative collar perturbation preserves the lower jets, topology, and exposure as claimed. No direct external-paper citation requires retrieval, and no hard-prohibition violation, critical error, or gap was found. All five conclusions hold at the stated conditional finite-jet scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and all nine proof sections sequentially using text-only reasoning. Fact 5c672a0e2a039ba2 supplies the exact conjugated equation, full first forced row, and actual two-origin entrance at the required scope; the cited predecessor statements pass the conditional-premise chain check. The harmonic recursions and wall substitutions retain all terms through degree n+6, including the n=2 signed-frequency coincidences. The forced primitive, residual normalization, propagated constant response, periodic representative invariance, and seventh- and sixth-wall contributions are consistent. The denominator audit removes n+4 pointwise, vanishing at n=0 removes the apparent division by n, and the periodic transport residue at n=-2 removes n+2 after integration, establishing the degree-eight polynomial bound. The interpolation, origin scaling, monotonicity and dominance tests, and two-origin contradiction follow. The relative collar perturbation preserves the lower jets, topology, and exposure as claimed. No direct external-paper citation requires retrieval, and no hard-prohibition violation, critical error, or gap was found. All five conclusions hold at the stated conditional finite-jet scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..b8ae1bdbb8f70af1bb22588da741cda19f9806c0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T133921Z_caf68b6de4c5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all nine proof sections sequentially using text-only reasoning. Fact 5c672a0e2a039ba2 supplies the exact conjugated equation, full first forced row, and actual two-origin entrance at the required scope; the cited predecessor statements pass the conditional-premise chain check. The harmonic recursions and wall substitutions retain all terms through degree n+6, including the n=2 signed-frequency coincidences. The forced primitive, residual normalization, propagated constant response, periodic representative invariance, and seventh- and sixth-wall contributions are consistent. The denominator audit removes n+4 pointwise, vanishing at n=0 removes the apparent division by n, and the periodic transport residue at n=-2 removes n+2 after integration, establishing the degree-eight polynomial bound. The interpolation, origin scaling, monotonicity and dominance tests, and two-origin contradiction follow. The relative collar perturbation preserves the lower jets, topology, and exposure as claimed. No direct external-paper citation requires retrieval, and no hard-prohibition violation, critical error, or gap was found. All five conclusions hold at the stated conditional finite-jet scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
78,476
{
  "verification_report": {
    "summary": "Verified the statement and all nine proof sections sequentially using text-only reasoning. Fact 5c672a0e2a039ba2 supplies the exact conjugated equation, full first forced row, and actual two-origin entrance at the required scope; the cited predecessor statements pass the conditional-premise chain check. The harmonic recursions and wall substitutions retain all terms through degree n+6, including the n=2 signed-frequency coincidences. The forced primitive, residual normalization, propagated constant response, periodic representative invariance, and seventh- and sixth-wall contributions are consistent. The denominator audit removes n+4 pointwise, vanishing at n=0 removes the apparent division by n, and the periodic transport residue at n=-2 removes n+2 after integration, establishing the degree-eight polynomial bound. The interpolation, origin scaling, monotonicity and dominance tests, and two-origin contradiction follow. The relative collar perturbation preserves the lower jets, topology, and exposure as claimed. No direct external-paper citation requires retrieval, and no hard-prohibition violation, critical error, or gap was found. All five conclusions hold at the stated conditional finite-jet scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
