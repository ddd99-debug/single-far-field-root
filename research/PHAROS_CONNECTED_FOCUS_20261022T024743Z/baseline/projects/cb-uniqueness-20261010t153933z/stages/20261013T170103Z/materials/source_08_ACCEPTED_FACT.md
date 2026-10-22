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
