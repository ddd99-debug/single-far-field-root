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
