# H2 continuation01 — the constrained global control problem

AUTHOR / UNVERIFIED advice. No fact submission. Same Stage08, original
deadline cancelled by the direct user continuation. Complete scoped
derivation at a natural mathematical boundary; N/X/CB/SC remain open.

## First actual formula

Use the complete original strictly nested pair and notation of accepted
`9777c4cd61c4e2fd`: the actual cross trace is
\(Vh(x)=-\int_{\Gamma_-}q(y)P(x,y)h(y)\,dS_y\), and its fixed real
smooth quotient extension is \(Q\). Put \(R=V-rQ\). Then
\[
 \mathcal M=\ker R\subset L^2(\Gamma_-;\mathbb R),\qquad
 R^t\lambda(y)=-\operatorname{Re}\{q(y)
       \langle\overline\lambda,P(\cdot,y)\rangle\}
       -Q^t\operatorname{Re}(r\overline\lambda)(y).       \tag{1}
\]
The second term is the complete quotient correction; it cannot be
deleted even at degenerate zeros of \(r\). Here every transpose is real,
and outer distributions act on the separated smooth kernel. The smooth
physical space is \(\mathcal M_\infty=\mathcal M\cap C^\infty\), not
automatically the range of the orthogonal projector on \(\mathcal M\).

The accepted all-jet source kernels \(K_j\) give
\[
 \mathcal M_\infty^\circ
 =\overline{\operatorname{span}_{\mathbb R}\{K_j\}}
          ^{\sigma(\mathcal D',C^\infty)}.                 \tag{2}
\]
This is a distributional annihilator identity. Replacing its closure by
one multiplier or replacing smooth admissibility by an arbitrary L2
projection would be an extra assertion. The derivation below will keep
these two distinctions and all second-response projection terms.

## 1. Exact scope, notation, and carrying predecessors

Throughout, the hypotheses are exactly the original strict-N hypotheses
of `9777c4cd61c4e2fd`: fixed real k>0, fixed d, coefficient-one incident
plane, the original positively separated nested CB pair, connected own
exteriors, and equal complete complex FF4 far fields. Write
E=C-infinity(Gamma_-;R), E_+=C-infinity(Gamma_+;R), and use the real
duality Re<conjugate(lambda),f> on complex targets. The normals point
out of the respective materials. Both original walls and the complete
shell Omega are retained. This continuation does not concern a new
obstacle or postulate a matching deformation.

The complete statement and proof of accepted `9777c4cd61c4e2fd` were
read through native fact_get. Its parts 1--4 supply outer-wall
analyticity, analytic separated actual traces, Q, every finite-jet
test, and every primitive-divisor remainder. Its part 5 supplies the
distributional probe convention. Accepted `ccec61f8b1a236b2`, statement
parts 1--5 and proof Sections 0--4 as specified in SOURCE_LEDGER, supplies
the actual outgoing inverse, B, the full transpose, Green identities,
the complete shell sector, and the physical first derivatives. No new
acceptance is claimed for any statement below. In particular the old
H2 unrestricted second-rank conclusion is not a premise of this proof.

Let Lambda_- and Lambda_+ be the outgoing exterior Dirichlet-to-material-
normal maps on the respective complete walls. H_- and H_+ are the
corresponding mean curvatures div_Gamma(nu). Set

    P f(x) = integral_(Gamma_-) P(x,y) f(y) dS_y,
    Vh = -P(qh)|_(Gamma_+),       Qh = integral Q(x,y)h(y)dS_y.

The symbol Q(x,y) denotes the real kernel of Q, not a freely chosen
quotient. It is obtained by the fixed contour division of 9777 proof
Section 3, followed by its fixed partition of unity. That proof's
uniform separated-kernel estimates, also with every inner-variable
derivative, show Q(x,y) is smooth on the full compact product. Its
off-kernel extension is not canonical, but Qh on M is the unique actual
real quotient. All final formulas on M are independent of that extension.

## 2. Every divisor, and three distinct annihilators

Enumerate the complete real finite-jet cokernel tests of 9777 as ell_j,
at its finite adapted chart centers and all orders. Set
\[
 K_j(y)=\ell_j\big(J[q(y)P(\cdot,y)]\big),\qquad
 \ell_j(JVh)=-\langle K_j,h\rangle.                         \tag{3}
\]
No complex q is moved through a real functional. All K_j are real
smooth functions on the ENTIRE inner wall. Then
\[
 M_\infty=\{h\in E:\langle K_j,h\rangle=0\ (\hbox{all }j)\}.
                                                                    \tag{4}
\]
This list includes the ordinary phase equations at r!=0. At a zero,
write r=rho(a_0+i b_0), gcd(a_0,b_0)=1. On the phase kernel,
Vh=(a_0+i b_0)t_h. For rho=uD, deg_t D=m, all coefficients and all
Taylor derivatives of the remainder in division of t_h by D must
vanish. These are precisely the extra source conditions of 9777(11),
already represented by (3). They include simple factors, all repeated
factors, isolated real zeros, and singular zero strata. If rho is a
unit there is no divisor remainder. No factor is removed because its
real zero set has small dimension. This proves that (4) is the full
smooth matching kernel, rather than only ker A.

For the phase-plus-divisor implementation explicitly, at every adapted
divisor chart i write the accepted remainder operator as L_(i,b),
0<=b<m_i, and define real source kernels
\[
 D_{i,b,a}(y)=\left.\partial_z^a
       \mathscr L_{i,b}[q(y)P(\cdot,y)](z)\right|_{z=0}.
                                                                    \tag{4a}
\]
All a>=0 are imposed. Then M_infinity=ker A intersect the common
kernel of all these source moments. In particular a simple divisor
still contributes every Taylor moment of its one remainder function.
For D=t^m this says partial_z^a partial_t^b t_h(0)=0 for all a>=0 and
0<=b<m; for general distinguished D its lower coefficients remain
inside L_(i,b). No normal-crossing reduction is made. The corresponding
complete adjoint presentation, equivalent to (2), is
\[
 \mathfrak A=\overline{\operatorname{Ran}A^t+
          \operatorname{span}_{\mathbb R}\{D_{i,b,a}\}}
                         ^{\,\sigma(\mathcal D',E)},
 \quad A^t f=-\operatorname{Im}\{q\langle f,\overline rP\rangle\},
                                                                    \tag{4b}
\]
with ALL real outer distributions f. To see this equality, both sides
have exactly the common smooth nullspace just stated; apply the same
finite-test separation proof given next. The jet implementation (3)
is used for the projection to avoid choosing primitive factors anew.

Define the source annihilator
\[
 \mathfrak A=M_\infty^\circ\subset\mathcal D'(\Gamma_-;\mathbb R).
\]
Then (2) holds. Here is a direct proof of the only closure issue. Every
finite combination of K_j annihilates (4), and so does its weak closure.
If a distribution a is not in that weak closure, some finite collection
of smooth test functions separates its value vector from the value
vectors of span{K_j}. Finite-dimensional linear separation supplies a
linear combination h of those functions with every <K_j,h>=0 but
<a,h>!=0. Thus a does not annihilate (4). No closed-range assertion or
single distributional multiplier is needed.

In real L2, 9777 gives M-perp=closure_L2 span{K_j}. This is NOT being
substituted for the smooth annihilator above. In particular no density
of M_infinity in M and no smoothness of the L2 orthogonal projection is
asserted.

For an outer complex distribution lambda put
\[
 a_\lambda(y)=\langle\overline\lambda,P(\cdot,y)\rangle,
 \quad m_\lambda=\operatorname{Re}(r\overline\lambda),
 \quad K_\lambda=\operatorname{Re}(q a_\lambda).             \tag{5}
\]
The separate full cokernel is
\[
 \ker B^t=\{\lambda:K_\lambda=0,\ m_\lambda=0\},\qquad
 B^t\lambda=(-K_\lambda,m_\lambda).                         \tag{6}
\]
This is ccec's full distributional equation, including every
critical-zero distribution. The representation lambda=i r f is only
local on r!=0; no global division of a distribution by r is performed.

Substitution of R=V-rQ proves (1). Each jet-test distribution lambda_j
satisfies m_lambda_j=0, and R^t lambda_j=-K_j. Conversely R^t lambda
annihilates M_infinity. Consequently
\[
 \mathfrak A=\overline{\operatorname{Ran}R^t}^{\,\mathrm{weak}}.
                                                                    \tag{7}
\]
The annihilator of the full smooth matching GRAPH has the useful exact
form
\[
 (\ker B)^\circ
 =\{(a,b):a-Q^t b\in\mathfrak A\}.
                                                                    \tag{8}
\]
Indeed that graph is {(h,-Qh):h in M_infinity}. Formula (8) also equals
the weak closure of Ran B^t by the same separation argument. Equations
(6), (7), and (8) concern different spaces and are not interchangeable.

## 3. A genuinely smooth admissible projection

A naive L2 projector would not answer this task. The following
construction instead gives exact admissible controls, with every
correction expressed through the full source kernels.

Choose any real smooth L2-orthonormal basis e_n. It can be constructed by
Gram--Schmidt from a countable dense collection of smooth functions.
Any specified finite list of smooth controls can be placed in the
finite initial span. Choose weights mu_n>=1 so large that
\[
 \sum_n\mu_n^{-1}\|e_n\|_{C^j}^2<\infty\quad(\hbox{every }j).
                                                                    \tag{9}
\]
For example, after choosing monotone C^j seminorms on a finite atlas,
mu_n=2^n(1+max_{j<=n}||e_n||_{C^j})^2 works. Put
\[
 \mathscr H=\{\sum u_ne_n:\sum\mu_n u_n^2<\infty\},\qquad
 J(y,z)=\sum_n\mu_n^{-1}e_n(y)e_n(z).                       \tag{10}
\]
Cauchy--Schwarz and (9) show H embeds continuously into C-infinity;
the displayed kernel and every derivative converge uniformly. Thus
J is real smooth and symmetric. For any real distribution a,
Ja=sum mu_n^{-1}<a,e_n>e_n belongs to H and
\[
 (h,Ja)_{\mathscr H}=\langle a,h\rangle.                    \tag{11}
\]
The distribution's finite-order bound and (9) justify this assertion.
No analytic regularity of the inner wall or of h is imposed.

Let k_j=JK_j and, for the first n constraints, form
\[
 (G_n)_{ij}=\langle K_i,JK_j\rangle,
 \quad d_n(u)_i=\langle K_i,u\rangle,
 \quad a_n(u)=\sum_{i\le n}k_i(G_n^\dagger d_n(u))_i.       \tag{12}
\]
Here dagger is the finite real symmetric Moore--Penrose inverse; zero
eigenvalues are retained and treated by their exact range condition,
not perturbed away. Formula (12) is simply orthogonal projection onto
span{k_1,...,k_n}. Linear dependencies cause no difficulty because
d_n(u) belongs to Ran G_n. These subspaces increase, hence
\[
 a(u)=\lim_n a_n(u)\quad\hbox{in }\mathscr H\hbox{ and }C^\infty,
 \qquad \Pi_{\mathscr H}u=u-a(u)\in M_\infty.               \tag{13}
\]
To prove convergence, squared differences of nested projections equal
differences of their squared norms, and those norms are increasing and
bounded by ||u||_H^2. The limit is projection onto the closed span of
all k_j. Its orthogonal complement is precisely H intersect M_infinity
by (11). This proves (13), including every divisor condition at the
limit. A FINITE partial projection need not be matching and will never
be treated as a physical admissible control.

This construction does not secretly shrink the quantifier. Given any
two smooth matching controls, choose the initial basis span to include
them. They belong to one such H and are fixed by Pi_H. Thus the family
of these projections covers every finite tuple in M_infinity. One
fixed auxiliary H need not contain all smooth controls.

In particular the exact amount of a prescribed control that survives is
\[
 \|\Pi_{\mathscr H}u\|_{\mathscr H}^2
 =\|u\|_{\mathscr H}^2-\lim_n d_n(u)^TG_n^\dagger d_n(u).   \tag{13a}
\]
There is no established positive gap in this formula for the local
bumps used in the old unrestricted argument. A sequence of smooth
finite-rank corrections need not have a negligible limit.

If an additional condition Qh(x)=0 is needed, append the single real
smooth kernel Q(x,.) to the list K_j and repeat (12)--(13). Write this
projection Pi_(H,x). Its range consists of ACTUAL smooth matching
controls with outer speed zero at x. Its source annihilator is
\[
 \mathfrak A_x=\overline{\operatorname{span}\{K_j,Q(x,\cdot)\}}
                    ^{\,\mathrm{weak}}.                   \tag{14}
\]
All a(u), Q a(u), and mixed quadratic corrections below are global.
No support preservation or smallness of a(u) follows from this method.

## 4. Actual second response and its compressed source operator

The outgoing inverse in ccec proof Section 1 depends smoothly to every
finite order on finitely many smooth deformation parameters: its pulled-
back coefficients are smooth in their operator norms, and repeated
Neumann-inverse differentiation followed by the stated uniform boundary
estimates gives each derivative. For the two-parameter original normal
graph y -> y+t h(y)nu(y)+s l(y)nu(y), differentiating its zero boundary
trace twice gives
\[
 w_{hl}|_{\Gamma_-}=h\Lambda_-(ql)+l\Lambda_-(qh)+H_-qhl.
                                                                    \tag{15}
\]
Indeed v_h=-P(qh), partial_nu v_h=-Lambda_-(qh), and the Helmholtz
equation on the zero wall gives partial_nu^2 U=-H_-q. The derivative is
outgoing with no differentiated incident field. Outgoing uniqueness
therefore gives
\[
 W_x(h,l):=w_{hl}(x)
 =\int P(x,y)[h\Lambda_-(ql)+l\Lambda_-(qh)+H_-qhl](y)dS_y.
                                                                    \tag{16}
\]
This rederives the actual response without invoking the old H2
unrestricted-transversality conclusion or its pseudodifferential input.

Fix x in G_- where the COMPLETE first response has rank one, with line
R alpha. Define tau_x(y)=P(x,y)/alpha. It is globally smooth even where
q vanishes, and Im(tau_x q)=0. No division by q is made. The full
transverse form is
\[
 T_x(h,l)=\operatorname{Im}(W_x(h,l)/\alpha)
         =\langle h,S_xl\rangle,
 \quad S_xl=\operatorname{Im}\{\tau_x\Lambda_-(ql)
                              +q\Lambda_-(\tau_xl)\}.      \tag{17}
\]
The curvature term has zero transverse projection here. The bilinear
transpose symmetry Lambda_-^t=Lambda_- follows by Green's formula for
two outgoing solutions: the leading spherical Wronskian cancels, the
remainder tends to zero. It proves the second equality and symmetry
of S_x on real smooth controls. It also defines the distributional
transpose extension without any boundary self-product.

If L_-(y,z) is the complete distribution kernel of Lambda_-, the
source kernel of S_x is
\[
 \mathcal T_x(y,z)=\operatorname{Im}\{L_-(y,z)
                   [\tau_x(y)q(z)+q(y)\tau_x(z)]\}.         \tag{18}
\]
The equality is distributional on the whole product, including the
diagonal. It is not an off-diagonal approximation.

For h=Pi_H u and l=Pi_H v, (13) gives the exact corrected form
\[
 T_x(h,l)=T_x(u,v)-T_x(a(u),v)-T_x(u,a(v))+T_x(a(u),a(v)).   \tag{19}
\]
For a directly usable source-kernel expression, let
b_n(v)_i=T_x(k_i,v), (T_n)_{ij}=T_x(k_i,k_j), and
c_n(u)=G_n^dagger d_n(u). Then (19) equals
\[
 \lim_n[\,T_x(u,v)-c_n(u)^Tb_n(v)-b_n(u)^Tc_n(v)
                       +c_n(u)^TT_nc_n(v)\,].             \tag{20}
\]
Convergence follows in C-infinity from (13) and continuity of Lambda.
Thus all nonlocal source corrections are explicit. The initial local
term may be nonzero while the displayed limit is zero.

The precise obstruction to nonvanishing is
\[
 T_x|_{M_\infty\times M_\infty}=0
 \quad\Longleftrightarrow\quad
 S_xh\in\mathfrak A\quad(\hbox{every }h\in M_\infty).       \tag{21}
\]
Equivalently Pi_H J S_x Pi_H=0 for EVERY auxiliary H above. This follows
from (11), (17), and the coverage of all finite control tuples. For
the outer-speed-zero subspace replace Pi_H by Pi_(H,x) and A by A_x.
Equations (18), (20), and (21) compute the obstruction in complete
original source kernels; they do not prove it is absent.

## 5. Full second matching residual, with the outer cost

For h,l in M_infinity put g_h=-Qh, g_l=-Ql. The actual mixed residual is
\[
 C(h,l)=W_{\Gamma_+}(h,l)
  -(Qh)\Lambda_+(rQl)-(Ql)\Lambda_+(rQh)-H_+r(Qh)(Ql).     \tag{22}
\]
For h=l this is exactly the original H2 residual, with both signs of
g retained. A putative second matching acceleration must solve the
algebraic equation
\[
 B(\eta,\zeta)=-C(h,l),\qquad \eta,\zeta\hbox{ real smooth}.
                                                                    \tag{23}
\]
We study this equation; no matching path is introduced.

Pair (22) with any outer distribution lambda and define real operators
\[
 \begin{split}
 S_\lambda l&=\operatorname{Re}\{a_\lambda\Lambda_-(ql)
                 +q\Lambda_-(a_\lambda l)+H_-qa_\lambda l\},\\
 N_\lambda t&=\operatorname{Re}\{\overline\lambda\Lambda_+(rt)
                 +r\Lambda_+(\overline\lambda t)
                 +H_+r\overline\lambda t\},\\
 L_\lambda&=S_\lambda-Q^tN_\lambda Q.
 \end{split}                                                \tag{24}
\]
Products with lambda and applications of Lambda_+ to distributions
are defined by multiplication and the bilinear transpose just proved.
Pairing against smooth t is always legitimate; no finite energy of a
singular Green probe is claimed. Since Q has a smooth kernel, Q^t
maps the resulting outer distribution to an inner smooth function.
Green symmetry and interchange with the separated kernel yield
\[
 \operatorname{Re}\langle\overline\lambda,C(h,l)\rangle
      =\langle h,L_\lambda l\rangle.                        \tag{25}
\]
This calculation keeps the ENTIRE term Q^t N_lambda Q. If lambda is
in ker B^t, Re(qa_lambda)=0 and Re(r conjugate(lambda))=0; hence both
curvature terms in (24) vanish after pairing. The two DtN terms on
each wall and Q^t N_lambda Q still remain.

Formula (24) is not an unspecified inverse or a definition of a desired
bound. Its full distributional source kernel can be written explicitly.
With Q_x(y)=Q(x,y), let
\[
 \begin{split}
 \mathcal C_x(y,z)={}&L_-(y,z)[P(x,y)q(z)+P(x,z)q(y)]\\
 &+H_-(y)q(y)P(x,y)\delta_y(z)\\
 &-Q_x(y)[\Lambda_+(rQ_{\cdot}(z))](x)
  -Q_x(z)[\Lambda_+(rQ_{\cdot}(y))](x)\\
 &-H_+(x)r(x)Q_x(y)Q_x(z).
 \end{split}                                                \tag{26}
\]
Then C(h,l)(x)=<C_x,h tensor l>, and the kernel of L_lambda is
Re<conjugate(lambda(x)),C_x(y,z)>. The diagonal term is essential.
The last three terms contain the complete smooth nonlocal outer
response. No resonant inverse has been taken.

Define (22) off M using the same fixed Q solely as a bilinear algebraic
extension. Its restriction after the true projections obeys exactly
the four-term expansion (19), now with C in place of T. Pairing with
lambda gives (20) with L_lambda in place of S_x. Thus projection
corrections and outer-response corrections are both retained, including
all mixed terms Q a(u) and Q a(v). In operator form the compression is
\[
 E_{\lambda,\mathscr H}
      =\Pi_{\mathscr H}J(S_\lambda-Q^tN_\lambda Q)\Pi_{\mathscr H}.
                                                                    \tag{27}
\]
It is bounded and real self-adjoint on H, since the underlying smooth
bilinear form is continuous and symmetric. This follows already from
the original boundary expressions, without a pseudodifferential claim.

For a fixed lambda the exact vanishing obstruction is
\[
 \langle\overline\lambda,C(h,l)\rangle_{\mathbb R}=0
       \ (h,l\in M_\infty)
 \quad\Longleftrightarrow\quad
 L_\lambda M_\infty\subset\mathfrak A
 \quad\Longleftrightarrow\quad E_{\lambda,\mathscr H}=0
       \ (\hbox{every }\mathscr H).                         \tag{28}
\]
A single nonzero compression for lambda in ker B^t produces smooth
admissible h,l for which (23) is impossible. Because the forms are real
symmetric, polarization then produces a diagonal h with the same
nonvanishing conclusion. The result concerns a tangent correction,
not the existence or nonexistence of the original matching pair.

## 6. A genuine constrained cancellation: the forced physical mode

The accepted forced adjoint lambda=i r supplies NO second-order
obstruction on M_infinity. More precisely,
\[
 \operatorname{Im}\int_{\Gamma_+}\overline r\,C(h,l)=0
                      \quad(h,l\in M_\infty).              \tag{29}
\]
This is a new consequence at the constrained second-order level.

To prove it, apply the bilinear Green identity in the COMPLETE shell
to w_hl and conjugate(U). Since U has zero value on both walls, with
shell normals nu_+ and -nu_-,
\[
 \int_{\Gamma_+}\overline r\,W(h,l)
 =\int_{\Gamma_-}\overline q
       [h\Lambda_-(ql)+l\Lambda_-(qh)+H_-qhl].              \tag{30}
\]
The curvature contribution is real. For an outgoing Dirichlet solution
with trace f, Green flux in the exterior gives
Im integral conjugate(f)Lambda f = k||F_f||^2/(16 pi^2) in FF4.
Real polarization therefore gives
\[
 \operatorname{Im}\int[\overline f\Lambda g+overline g\Lambda f]
 =\frac{k}{8\pi^2}\operatorname{Re}\int_{S^2}F_f\overline{F_g}.
                                                                    \tag{31}
\]
For f=qh,g=ql, the outgoing solutions are -v_h,-v_l in G_-.
For f=rQh,g=rQl on the outer wall, the outgoing solutions are the
same -v_h,-v_l restricted to G_+, because Vh=rQh and Vl=rQl.
Their full derivative far fields therefore agree by exterior
uniqueness. The two instances of (31) are equal. Subtracting them in
(22), and discarding only their real curvature pairings, proves (29).
All complete sources are used; no added incident wave is measured.

Every other nonradiating full adjoint remains present. For
e in the full shell space satisfying the accepted E_B constraints,
lambda=conjugate(r_e) has a_lambda=q_e and (24) uses both q_e and r_e.
No reduction to the one physical mode is made. Radiating adjoints and
critical-stratum distributions remain governed by the same (24)--(28).
The cancellation (29) alone says nothing about them.

### 6.1 All translation directions have an explicit second correction

There is a stronger cancellation on the known translation controls,
valid for EVERY full adjoint. This can be checked by differentiating
the original field spatially; it does not require introducing a path.
For real constant b,c put
\[
 h_b=b\cdot\nu_-,\quad g_b=b\cdot\nu_+,\qquad
 \mathscr D_b=ik(d\cdot b)-b\cdot\nabla,\quad
 W_{bc}=\mathscr D_b\mathscr D_c U.
\]
The plane is killed by each D_b, so W_bc is outgoing. Write
II_j(t,s)=<D_t nu_j,s>, with positive II on an outward sphere, and
b_(T,j)=b-(b dot nu_j)nu_j. Define the smooth real speeds
\[
 \eta_-={\rm II}_-(b_{T,-},c_{T,-}),\qquad
 \eta_+={\rm II}_+(b_{T,+},c_{T,+}).                         \tag{29a}
\]
On either wall the elementary Hessian identities are
\[
 D^2U(\nu,\nu)=-Hq_j,\quad
 D^2U(t,\nu)=\partial_tq_j,\quad
 D^2U(t,s)=q_j\,{m II}_j(t,s),                            \tag{29b}
\]
where q_-=q and q_+=r. The last sign follows by differentiating U=0
along the wall: the normal part of D_t s is -II(t,s)nu. Using the
accepted translation derivative v_(h_c)=D_c U gives
\[
 \Lambda_j(q_j h_c)
   =-ik(d\cdot c)q_j-H_jh_cq_j+\partial_{c_T}q_j.
\]
Substituting (29b) in W_bc therefore yields its complete boundary value
\[
 W_{bc}|_{\Gamma_j}
 =h_b\Lambda_j(q_jh_c)+h_c\Lambda_j(q_jh_b)
     +H_jq_jh_bh_c+\eta_jq_j.                              \tag{29c}
\]
Outgoing uniqueness on G_- identifies W_bc=w_(h_b h_c)-v_(eta_-).
On the outer wall (29c) is the outer quadratic trace plus eta_+ r.
Consequently the EXACT residual is
\[
 C(h_b,h_c)=B(\eta_-,\eta_+).                              \tag{29d}
\]
Thus (23) has the explicit smooth solution (-eta_-,-eta_+), and every
lambda in ker B^t annihilates this residual. In particular at a regular
rank-one outer point, if b and c are tangent there, both outer speeds
vanish and T_x(h_b,h_c)=0 by (32). This is an actual restriction on the
known global matching directions, not an abstract logical example or
a physical counterpair. The curvature sign in (29b) is essential.

## 7. The regular rank-one point and the zero-speed restriction

Suppose x is on the original outer wall, r(x)!=0, and its COMPLETE
inner first response has rank one. Accepted ccec identifies that line
with R r(x). Take alpha=r(x) in (17) and set
\[
 \lambda_x=\frac{i r(x)}{|r(x)|^2}\delta_x.
\]
Then m_lambda_x=0, and
K_lambda_x=Im(q P(x,.)/r(x))=0. Hence lambda_x is an actual full
distributional cokernel element, not just a pointwise phase test.
Equations (22) and (25) give
\[
 \operatorname{Re}\langle\overline\lambda_x,C(h,l)\rangle
 =T_x(h,l)-\operatorname{Im}\frac{
       (Qh)\Lambda_+(rQl)+(Ql)\Lambda_+(rQh)}{r}(x).       \tag{32}
\]
The curvature quotient is real. Only on the ACTUAL subspace
M_(infinity,x)={h in M_infinity:Qh(x)=0} does (32) reduce to T_x.
For both controls in that subspace, nonvanishing of T_x rules out (23).
Its exact obstruction is (21) with A_x, and its correct source
projection is Pi_(H,x). Dropping this extra projection would invalidate
the inference. At r=0 one must use the full jet tests and (24); (32)
does not divide there.

The old disjoint-support argument cannot establish (21) fails: its
test functions need not lie in M_(infinity,x), and their admissible
projections have global corrections (19)--(20). Even strict radiation
of the point probe from 9777 does not force its compressed bilinear
form to be nonzero. Equation (29) explicitly demonstrates cancellation
for another genuine adjoint despite nontrivial response fields.

## 8. Exact, rather than merely closure, second-order solvability

Vanishing of every full adjoint pairing places -C only in the smooth
closure of Ran B. The following source criterion retains exact
solvability and smooth acceleration, without assuming that range closed.

For actual h,l in M_infinity, C(h,l) is analytic on the outer wall.
Indeed W is an inner-source potential evaluated a positive distance
away. Qh and Ql are analytic by 9777. Moreover exterior uniqueness gives
\[
 \Lambda_+(rQh)=-\partial_{\nu_+}v_h,
                                                                    \tag{33}
\]
and the right side is the restriction of a field analytic through
Gamma_+ in G_-. Thus no independent analytic-DtN theorem is needed.
The separated estimates of 9777, its fixed quotient contours, and
slightly smaller analytic charts give fixed analytic neighborhoods for
this joint family. If necessary refine its finite adapted chart cover
once; retain all old tests and append those of the refinement. Equation
(4) is unchanged. This refinement is needed before applying a
finite-center analytic-division test to the new dividend C.

For these complete tests put
\[
 c_j(h,l)=\ell_j(JC(h,l))
          =\langle\ell_j(J\mathcal C_{\cdot}),h\otimes l\rangle.
                                                                    \tag{34}
\]
Every RHS is a specified quadratic complete-source kernel, with all
terms of (26). Then (23) is solvable in real smooth eta,zeta exactly
when
\[
 \langle K_j,\eta\rangle=c_j(h,l)\quad(\hbox{all }j)
                \quad\hbox{for some real smooth }\eta.     \tag{35}
\]
Necessity follows by testing C+Veta=-r zeta. Conversely (35) makes
every finite cokernel test of that analytic dividend vanish. The
analytic-division proof of 9777 Section 4 then gives a unique real
analytic quotient on each adapted chart; uniqueness patches it on
overlaps. Its negative is zeta. This application uses the established
analytic family; it is not a claim about arbitrary smooth dividends.

There is a finite-Gram expression for the exact smooth-source range in
(35). For any H of Section 3, take the same G_n and c_n=(c_1,...,c_n).
An eta in H solving (35) exists if and only if
\[
 c_n\in\operatorname{Ran}G_n\quad(\hbox{every }n),\qquad
 \sup_n c_n^TG_n^\dagger c_n<\infty.                        \tag{36}
\]
The necessity is the minimum-norm property of the finite solutions.
For sufficiency define eta_n=sum k_i(G_n^dagger c_n)_i. The range
condition gives exact agreement on the first n moments. For m>=n,
eta_m-eta_n is orthogonal to span{k_1,...,k_n}; hence
||eta_m-eta_n||_H^2=||eta_m||_H^2-||eta_n||_H^2. Bounded increasing
norms give convergence in H and C-infinity to a solution of all moments.

Consequently exact smooth solvability of (23) is equivalent to (36)
for SOME auxiliary H of the allowed family. One direction uses its
smooth embedding; the other puts any existing smooth eta in the first
basis span when choosing H. This existential choice of H is explicit
and cannot be silently replaced by one arbitrary fixed norm. Conditions
(34)--(36) are an exact source-kernel obstruction, including all
divisors and the regularity cost. They are stronger than the adjoint
closure test; no bounded inverse for the original matching map follows.

## 9. What this continuation actually settles

The complete smooth annihilator, an admissible smooth projection, the
four projection terms, the outer response Q^t N_lambda Q, and the exact
all-divisor second-residual range criterion have been derived. The
forced physical adjoint cancels identically on the actual matching
kernel at second order, by (29). All translation residuals are explicitly
in Ran B by (29d). None of these formulas assumes that the matching
kernel is larger than its known rigid directions.

The first unpaid estimate is now concrete: find a regular rank-one
point and an actual projected control for which (20) with the extra
Qh(x)=0 constraint is nonzero, or find another lambda in the full
ker B^t for which the compression (27) is nonzero; alternatively
establish failure of the exact moment range (36) for a specified
actual residual. No such nonvanishing or failure is proved here.
The fixed original q,r,P,Lambda_-,Lambda_+ and all divisor kernels,
rather than a new incident field or free density, are the required input.

Even a successful obstruction to (23) would concern a nonintegrable
tangent. It would NOT exclude an isolated original equal-data pair.
A separate original-pair uniqueness bridge is still required. General
N, X, CB, and SC remain OPEN. These are complete author derivations and
advice only, never accepted facts; no native review or submission has
been initiated by this helper.
