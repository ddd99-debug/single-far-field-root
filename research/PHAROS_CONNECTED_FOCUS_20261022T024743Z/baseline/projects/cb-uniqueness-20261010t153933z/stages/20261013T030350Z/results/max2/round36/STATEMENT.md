# Whole next orthogonal-loop resonance and its physical source obstruction

Author candidate, not submitted or verifier accepted. One whole theorem.
The sole proposed verified predecessor is `e134fee5ad2d6fa8`.

Fix (k>0) and a unit vector (d\in\mathbb R^3). For (j=1,2), let
(D_j\subset\mathbb R^3) be nonempty bounded open sets with one-sided
embedded (C^\infty) boundaries (\Gamma_j) and connected exteriors
(G_j=\mathbb R^3\setminus\overline{D_j}). Let
(U_j(x)=\exp(ikd\cdot x)+s_j(x)) solve
((\Delta+k^2)U_j=0) in the complete (G_j), with zero Dirichlet trace on
all of (\Gamma_j), and with (s_j) outgoing. Suppose their complete
complex far fields agree, with convention
(s_j(r\theta)=e^{ikr}F_j(\theta)/(4\pi r)+O(r^{-2})).
Let (E) be the unbounded component of (G_1\cap G_2).

Assume (\Gamma_1\cap\Gamma_2\cap\partial E) contains a smooth embedded
closed curve (C), with (\nu_1\cdot\nu_2=0) there; (\nu_j) points
from (D_j) to (G_j). Parametrize (C) by arclength
(\gamma:\mathbb R/(L\mathbb Z)\to C), (L>0), choosing
(T=\gamma'=\nu_1\times\nu_2). Put (e_1=\nu_2), (e_2=\nu_1),

\[
x=T'\cdot e_1,\quad y=T'\cdot e_2,\quad \tau=e_1'\cdot e_2,
\quad \Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s).
\]

Here (x,y) are curvature functions, (X,Y) are transverse coordinates,
and primes always denote (s)-derivatives. Suppose (\tau) is nowhere
zero on the loop. Define the actual wall graphs in this fixed tube by

\[
\begin{aligned}
\Gamma_1 &: (X,Y)=(t,f_1(s,t)),&
f_1&=at^2+bt^3+ct^4+d_1t^5+O(t^6),\\
\Gamma_2 &: (X,Y)=(-f_2(s,t),t),&
f_2&=et^2+ft^3+gt^4+d_2t^5+O(t^6).
\end{aligned}                                                    \tag{S1}
\]

All coefficients in (S1) are real smooth periodic functions and are Taylor
coefficients, including factorial denominators. No coefficient is set to
zero. Set

\[
\begin{gathered}
\delta=b+f,\qquad v=(f-b)/2,\qquad \mathcal K=x^2+y^2,
\qquad \psi(s)=\int_0^s\delta/\tau,\qquad w=e^{2\psi},\\
V_0=k^2+\mathcal K/4,\qquad \ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad\xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad\eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_0=x\xi_1-y\xi_2,\quad T_2=x\eta_2+y\eta_1.
\end{gathered}                                                    \tag{S2}
\]

The predecessor's first compatibility requires (\psi(L)=0). In all
following definitions and conclusions impose this condition, so (w)
is positive and periodic. Define the differential expression

\[
\begin{aligned}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J(z)&=z''-2\frac{\tau'}\tau z'
 +\left(\mathcal K-9\tau^2-2\frac{\tau''}\tau
                      +3\frac{(\tau')^2}{\tau^2}\right)z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_0
             +\mathcal Kxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal J(x)+e\mathcal J(y)]/8
       +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)
       -\delta(a^2-e^2)/2+\tau(aa'-ee')\\
 &\quad-ae\tau^2-a'e'-\tau(a'y+e'x)
       -3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{aligned}                                                     \tag{S3}
\]

The three real geometric integrals to be used are

\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,\qquad
Z=\int_0^L\frac w\tau B\,ds,\qquad
K=4\int_0^L\frac w\tau R\,ds.                                  \tag{S4}
\]

They use the same original geometry and (k) for every degree. These
definitions do not assert that arbitrary periodic coefficient functions
are realized by closed embedded walls.

Here is an explicit definition of the next-row obstruction, independent
of helper nomenclature. Write (H_j=\operatorname{Im}(X+iY)^j),
(C_j=\operatorname{Re}(X+iY)^j), (r_2=X^2+Y^2). For every positive
even integer (n), put

\[
\begin{gathered}
h_n=\sqrt{|\tau(0)|/|\tau|}\,e^{-(n+1)\psi},\quad
M=n+1,\quad N=(n+1)(n+3),\quad
\ell=\ell_0-M\delta/\tau,\quad C_\tau=2\tau\ell+\tau'=-2M\delta,\\
F_H=\ell'+\ell^2-n^2\tau^2,\quad F_C=-nC_\tau,\quad
p=-\frac{F_H+V_0}{4M},\quad q=-n\delta/2,\quad B_n=n(v+Mae).
\end{gathered}                                                     \tag{S5}
\]

For scalar coefficient functions put (\nabla z=z'+\ell z), and define

\[
\begin{aligned}
D_a&=\nabla a-M\tau e,& D_e&=\nabla e+M\tau a,\\
U_a&=\nabla^2a-M^2\tau^2a-M(2\tau\nabla e+\tau'e),&
U_e&=\nabla^2e-M^2\tau^2e+M(2\tau\nabla a+\tau'a),\\
S_{+C}&=n(U_a+V_0a)+yF_H-xF_C+\xi_2\ell+n\tau\xi_1
                                          +(\mathcal Ky+\eta_2)/4,\\
S_{+H}&=n(U_e+V_0e)-xF_H-yF_C-\xi_1\ell+n\tau\xi_2
                                          -(\mathcal Kx+\eta_1)/4,\\
S_{-C}&=-yF_H-xF_C-\xi_2\ell+n\tau\xi_1-(\mathcal Ky+\eta_2)/4,\\
S_{-H}&=-xF_H+yF_C-\xi_1\ell-n\tau\xi_2-(\mathcal Kx+\eta_1)/4,\\
T_1&=n[-c+Meb-ap-(n^2+3n-1)a^3/3],\\
T_{2w}&=n[-g-Maf-ep-(n^2+3n-1)e^3/3],\\
Z_1&=S_{+H}/2-S_{-H}/(2M)-(n+3)T_{2w},\\
Z_2&=(n+3)T_1-S_{+C}/2-S_{-C}/(2M).
\end{aligned}                                                     \tag{S6}
\]

Finally define the complete wall shift, PDE terms and normalized residual

\[
\begin{aligned}
\Sigma={}&n(d_1-d_2)+\frac{n(n^2+5n-2)}2(a^2b-e^2f)
 -nM(ec+ag)+\frac{n^2M(n-1)}6ae(a^2+e^2)+np(b-f)\\
&-\frac M2[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]+aZ_1-eZ_2,\\
Z_{\rm op}={}&xU_a-yU_e+\xi_1D_a-\xi_2D_e
                       +[(\mathcal Kx+\eta_1)a-(\mathcal Ky+\eta_2)e]/4,\\
V_B={}&[\nabla^2+V_0-(n+2)^2\tau^2]B_n,\\
G={}&xyF_H+S\ell+(2n+3)\tau E_0+\mathcal Kxy/4+T_2/4
       +5\xi_1\xi_2/12+(2n+3)C_\tau(x^2-y^2)/2,\\
\mathfrak F_n={}&\Sigma/n-V_B/[2n(n+3)]+Z_{\rm op}/[2(n+3)]+G/(2N),\\
c_n={}&n(n+3)/(n+2),\qquad
O_n=c_n\int_0^L(w/\tau)\mathfrak F_n\,ds.
\end{aligned}                                                     \tag{S7}
\]

The conclusions are:

1. For every positive even (n), the whole finite jet calculation gives

   \[
   \boxed{O_n/c_n=J_5+Z+\frac{K}{2(n+1)(n+3)}.}                    \tag{S8}
   \]

   More precisely, the same identity holds for arbitrary real smooth
   periodic coefficient functions in (S1)–(S2), with (\tau\ne0) and
   (\psi(L)=0), for the formal operator and wall substitutions derived
   in the proof. It is an algebraic identity, not an existence assertion.

2. A common physical real jet with first degree (n) and leading amplitude
   (\alpha h_n), (\alpha\ne0) a real constant, has after the real gauge
   (W=(1-xX-yY)^{1/2}U) the coefficients

   \[
   \begin{aligned}
   W_n&=\alpha h_nH_n,\\
   W_{n+1}&=-n\alpha h_n(aC_{n+1}+eH_{n+1}),\\
   W_{n+2}&=\alpha h_n[r_2(pH_n+qC_n)+B_nC_{n+2}]+zH_{n+2}.
   \end{aligned}                                                  \tag{S9}
   \]

   The actual smooth periodic amplitude (z) obeys the entire forced row

   \[
   \frac{(n+2)(n+4)}{n+3}
      [\tau z'+(\tau'/2+(n+3)\delta)z]
       +n(n+4)\alpha h_n\mathfrak F_n=0.                         \tag{S10}
   \]

   Its full family of solutions at this row is

   \[
   z(s)=h_{n+2}(s)\left[C-\alpha c_n
                    \int_0^s\frac w\tau\mathfrak F_n\,dt\right],   \tag{S11}
   \]

   with an arbitrary real constant (C). It is periodic if and only if
   (O_n=0). For complex formal jets the constants may be complex. The
   constant (C) and the further degree (n+4) harmonic amplitude remain
   subject to later equations; neither is removed or asserted globally free.

3. For two distinct degrees (m>n), both even, the numbers
   (\lambda_n=-Z-K/[2(n+1)(n+3)]) satisfy

   \[
   \lambda_m-\lambda_n=
    \frac K2\left[\frac1{(n+1)(n+3)}-
                         \frac1{(m+1)(m+3)}\right].              \tag{S12}
   \]

   Thus two distinct surviving first degrees require
   (K=0) and (J_5+Z=0). If either equality fails, the real vector space
   of complete compatible periodic formal jets for this fixed operator
   and these fixed walls has dimension at most one.

4. The physical hypotheses force two distinct finite even real phase
   orders by fact `e134fee5ad2d6fa8`. Consequently they force

   \[
   \boxed{\psi(L)=0,\qquad K=0,\qquad J_5+Z=0.}                  \tag{S13}
   \]

   In particular, failure of either of the last two equalities, when the
   first holds, excludes equal far fields for the original pair in the
   stated orthogonal closed-loop, nowhere-zero-twist scope.

All original walls, full fields, and hidden fluid components remain in the
physical hypotheses. No continuation through material, convergence of a
normal Taylor series, simplicity of an eigenvalue, or additional incidence
is assumed. The three equalities are necessary conditions; their simultaneous
validity does not prove physical existence or uniqueness. Nonorthogonal
loops and zeros of the twist are outside this theorem's added conclusion.
