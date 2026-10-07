# Complete accounting for the selected rounded-shell pair D and rD

This note completes the one construction mechanism of `RESULT.md`; it is not a new route. The original arbitrary-obstacle problem is unresolved. In particular, equality of fields on an overlap never by itself implies equality of obstacles.

## Antecedent exposure

The parent disclosed that phase 049 S/P already contains exact continuation of the actual plane-wave sphere field throughout punctured R3. A workspace-only filename search found no phase049/phase_049 artifact. No outside path or historical transcript was inspected. The required classical argument is retained below so the note is independently readable, and is explicitly **not** claimed as a new sphere-continuation result.

## The actual replacement geometry and field

Use exactly the smooth D, reflection r, vector nu perpendicular to the already fixed d, and scale L defined in (4.1)-(4.2) of `RESULT.md`. The selected second obstacle is

\[
D_2=rD,\qquad D_1=D.
\tag{A.1}
\]

Both are bounded C-infinity obstacles with connected exteriors, and they are distinct. The replacement closes the source aperture near +nu and opens the reflected aperture near -nu. More precisely, D_2\D_1 lies in the cap t>1/2 and D_1\D_2 lies in t<-1/2; in the equatorial region |t|≤1/2 both obstacles equal the full shell L<|x|<2L. All new throat-wall pieces are exact reflections of the old ones. On the opposite cap the target inner and outer walls are the complete spherical pieces that close the old aperture. There is no omitted wall or artificial planar screen in (A.1).

Let U_1 be the actual physical source field. Since r fixes p pointwise, the exact physical target field is

\[
U_2(x)=U_1(r x),\qquad x\in G_{D_2}.
\tag{A.2}
\]

Indeed isometries preserve the scalar Helmholtz operator, reflection preserves outgoingness, and U_1(r x)=0 on every target boundary point. If Q is the linear part of r and n_1 is the normal pointing out of D_1, then at y=r x on the target wall,

\[
n_2(y)=Qn_1(x),\qquad
\partial_{n_2}U_2(y)=\partial_{n_1}U_1(x).
\tag{A.3}
\]

Thus the pure reflected field has all physical wall and normal data appropriate to the reflected obstacle. Its incident plane is exactly the coefficient-one original p, and its far field is f_2(omega)=f_1(r omega). The sole remaining condition for this already admissible pair is f_1(r omega)=f_1(omega) for every observation direction.

That condition is **not** ruled out merely by Proposition 5.2 of `RESULT.md`. That proposition concerns a constant two-copy mixture glued across a fluid seam in the inner pocket. The argument below separately rejects the actual pair (A.1).

## Exact sphere continuation fact needed for this accounting

Let B_R be the ball centered at zero and U_R its actual physical sound-soft field for the fixed k,d. Its exact exterior expansion is

\[
U_R(x)=p(x)-\sum_{l=0}^{\infty}(2l+1)i^l
\frac{j_l(kR)}{h_l^{(1)}(kR)}h_l^{(1)}(k|x|)P_l(\widehat x\cdot d).
\tag{A.4}
\]

This comes from the plane-wave expansion in Legendre polynomials and the outgoing radial Helmholtz solutions, imposing the full Dirichlet trace at |x|=R. The incident expansion follows directly by integrating exp(ikrt) against P_l(t), using Rodrigues' formula. No mode truncation is made. For real positive kR, h_l^(1)(kR) is nonzero, since j_l and y_l have a nonzero Wronskian.

The series (A.4) converges locally uniformly with its derivatives on R3\{0}, so it defines a Helmholtz continuation E_R throughout punctured R3. Here are quantitative bounds sufficient to justify the continuation. For real z>0, the defining series gives

\[
|j_l(z)|\le \frac{z^l}{(2l+1)!!}e^{z^2/2}.
\tag{A.5}
\]

The finite spherical Hankel formula is

\[
h_l^{(1)}(z)=\frac{(-i)^{l+1}e^{iz}}z
\sum_{m=0}^l\frac{(l+m)!}{m!(l-m)!}\left(\frac{i}{2z}\right)^m.
\tag{A.6}
\]

Multiplication of its finite polynomial by its conjugate gives the exact positive-coefficient identity

\[
|h_l^{(1)}(z)|^2
=z^{-2}\sum_{m=0}^l
\frac{(l+m)!}{(l-m)!}\frac{(2m)!}{(m!)^2 2^{2m}}z^{-2m}.
\tag{A.7}
\]

Here is an algebraic derivation of (A.7), so the lower bound does not rest on a guessed lack of cancellation. Put A=l(l+1) and y(t)=sum from m=0 to l of (l+m)! t^m/[m!(l-m)!2^m]. Its displayed coefficients directly satisfy t^2 y''+2(t+1)y'-Ay=0. Set P(t)=y(it), Q(t)=y(-it), and S(t)=P(t)Q(t). Their equations are t^2 P''+2(t-i)P'-AP=0 and t^2 Q''+2(t+i)Q'-AQ=0. Differentiating S, and eliminating W=P'Q-PQ' and Z=P'Q', gives

\[
t^4S'''+6t^3S''+(6-4A)t^2S'+4S'-4AtS=0.
\tag{A.7a}
\]

For clarity, the two elimination identities are (t^2 W)'=2i S' and Z'+4Z/t=A S'/t^2, with t^2 W=2i(S-1) because S(0)=1. Since S is even, write S=sum b_m t^(2m). The coefficient of t^(2m+1) in (A.7a) gives

\[
b_{m+1}=\frac{2m+1}{2(m+1)}[l(l+1)-m(m+1)]b_m,\qquad b_0=1.
\tag{A.7b}
\]

Solving this finite recurrence gives exactly the coefficients in (A.7), and it terminates after m=l. All coefficients are positive up to that index. Its last term and the triangle inequality in (A.6) now give

\[
(2l-1)!!\,z^{-l-1}
\le |h_l^{(1)}(z)|
\le e^z(2l-1)!!\,z^{-l-1}.
\tag{A.8}
\]

For the upper bound, divide the term m=l-j in the absolute-value polynomial by its m=l term. The ratio is

\[
\frac{(2z)^j}{j!}\prod_{q=0}^{j-1}\frac{l-q}{2l-q}
\le\frac{z^j}{j!},
\]

and sum. These formulas include l=0 with (-1)!!=1.

On a real compact annulus epsilon≤|x|≤M, combining (A.5) and (A.8), and using |P_l|≤1, bounds the l-th scattered term in (A.4) by

\[
C_{k,R,M}(2l+1)
\frac{(kR)^{2l+1}}{(2l+1)!!(k\epsilon)^{l+1}}.
\tag{A.9}
\]

The ratio tends to zero, proving local uniform convergence. Since each term solves the Helmholtz equation, the limit solves it distributionally; interior regularity for the constant-coefficient elliptic operator makes it a smooth solution, and the local Green representation makes it analytic. Alternatively, fixed-order derivatives in the explicit formulas cost only polynomial factors in l and fixed annular constants, leaving the same convergent majorant. This proves the asserted continuation, rather than assuming an interior continuation of an arbitrary sphere boundary value.

The continuation cannot be removable at zero. If it were, E_R-p would be an entire outgoing Helmholtz solution and hence zero, while E_R=0 at |x|=R and p never vanishes. No assertion about a particular individual singular multipole is needed; the full exact series and whole-space uniqueness suffice.

## Rejection of the complete selected pair

Suppose, for contradiction, the actual far fields of D and rD were equal. Outgoing uniqueness gives U_1=U_2 on the common unbounded fluid component |x|>2L. Every point of the outer sphere |x|=2L lies on a physical wall of D or rD, because their union is the complete shell. Taking exterior traces of the equal fields shows

\[
U_1=0\quad\hbox{on the entire sphere }|x|=2L.
\tag{A.10}
\]

Therefore, on |x|>2L, U_1 equals the actual physical field U_{2L} of the full sound-soft ball B_{2L}: both have the same original incident plane, outgoing scattered field, and full spherical Dirichlet wall.

Let E_{2L} be the punctured-space continuation just established. The domain G_D\{0} is connected: any path in the connected open three-dimensional G_D can be locally detoured around a removed point. Both U_1 and E_{2L} solve the Helmholtz equation there and agree on its outer open subset, so analytic continuation gives

\[
U_1=E_{2L}\quad\hbox{throughout }G_D\setminus\{0\}.
\tag{A.11}
\]

The open ball B_L is contained in G_D. Hence the actual U_1 is smooth at zero and supplies a removable continuation of E_{2L} there. This contradicts the non-removability proved above. Thus

\[
f_D\ne f_{rD}
\quad\text{as full complex functions, for every }k>0,L>0.
\tag{A.12}
\]

This exact argument checks the selected smooth pair, all of its replacement walls, its incident plane, its radiation condition, and its proposed pointwise exterior equality. It does not infer domain equality from overlap equality.

## Hybrid version and first failed condition

One might instead retain U_1 on the outer region and use the reflected donor branch through the new target aperture near -nu, where the original U_1 was undefined inside its old solid. That is a legitimate type of analytic-continuation attempt, and the preceding seam calculation alone does not prohibit it.

For this selected target rD, however, the donor branch (A.2) must meet the unchanged outer field on an open cross-section before entering the new aperture. Matching both Cauchy traces there gives equality on an open subset of the connected outer common fluid component, and therefore equality throughout |x|>2L. Equations (A.10)-(A.12) contradict that match. The hybrid attempt thus first fails at the complete outer Cauchy match. It is not excluded merely because its two formulas already agree on some bounded overlap.

General nonspherical overlap chambers are outside this exact rejection. The first open physical arrow remains the aperture Cauchy match stated in `RESULT.md`. The parent's independent nonspherical eigenfield test is not duplicated or assumed here.
