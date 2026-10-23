# Complete author proof

execution_backend: PHAROS. closurephase, round 1.
This is the proof of S.md, with the same physical objects and no auxiliary
author result used as a predecessor. Every added argument below remains
unverified. The accepted inputs are ac6edaca56e3ddfa (the actual positive
pair and first-step margins), 9c6765dbbdd8695f (complete inverse, physical
shape regularity and complete Green/DtN kernels), and edce6d1507222d53
(original-source, optical and outgoing Green identities).

## 1. Actual domains, differentiability and material conventions

Strict nesting puts a complete two-sided neighborhood of Σ in G_D.
Thus T and Q require only the actual U_D in its own fluid. No continuation
of U_B into B, through a cavity, or along a new wall is being asserted.
The difference U_D-U_B is outgoing on the complete G_B, with trace T.
Exterior Dirichlet uniqueness gives
\[
 U_D-U_B=E_BT,\qquad Q=q+\Lambda T.                     \tag{P1}
\]

For completeness, the native shape mechanism is used on two independent
complete problems. Fix an enclosing sphere S_(45/k), disjoint from the
ambient supports, at the first-H pair. The entire outgoing sphere DtN
and the original incident-plane load are fixed. If an ambient map is
χ=I+V, the pulled weak operator has the coefficients
\[
 A_V=\det(I+DV)(I+DV)^{-1}(I+DV)^{-T},\quad
 n_V=\det(I+DV).
\]
Let K_E be the norm of the actual complete inverse at E=D,B. The native
9c proof I.0 and II constructs this inverse with every sphere mode and
every actual fluid branch. No inverse of a resonant bounded shell is used.

In a small fixed C¹ neighborhood,
\(\|\mathscr L_{E,V}-\mathscr L_{E,0}\|\le c_E\|V\|_{C^1}\).
Choose \(K_Ec_E\|V\|_{C^1}\le1/2\). The inverse norm is then at most
2K_E, by its operator Neumann series. In a finite smooth parameter family,
the coefficients are smooth in every finite spatial coefficient norm.
Differentiating the inverse is justified in the weak operator norm.
For a multiindex μ in the finite parameters, differentiation of
\(\mathscr L_Vu_V=\ell_p\) gives
\[
 \mathscr L_V\partial^\mu u_V
 =-\sum_{0<\nu\le\mu}{\mu\choose\nu}
       (\partial^\nu\mathscr L_V)\partial^{\mu-\nu}u_V.    \tag{P2}
\]
The load has no parameter derivatives. This is also a recursive bound,
starting with \(\|u_V\|_{H^1}\le2K_E\|\ell_p\|\).

Use the native 9c collar estimates on successively smaller complete
collars. The right side of P2 is a finite sum of coefficient derivatives
times already bounded field derivatives. Tangential difference quotients
and the nonzero normal principal coefficient give every fixed H^N bound.
The same equations for difference quotients give parameter continuity
and Taylor remainders at that order. Thus the finite smooth families here
are C³, indeed smooth, in every fixed strong collar seminorm. The
observation on Yplus is bounded from the outer-sphere trace by separated
Green kernels, as in native ac6 proof §5.3. These facts justify all first
and mixed differentiations and the finite rectangle remainder below.
The constants depend on the fixed pair and finite high derivatives;
nothing here bounds them uniformly in a changing design or h.

For a real boundary velocity fν+τ, the Eulerian derivative of the actual
total field is
\[
 U_E'=-E_E(q_Ef).                                      \tag{P3}
\]
It has zero incident derivative, is outgoing, and its differentiated
Dirichlet data are -q_E f. Tangential velocity contributes no physical
shape derivative. In matrix notation the physical normal and area are
\[
 \nu_V\circ\chi=\frac{(I+DV)^{-T}\nu}
 {|(I+DV)^{-T}\nu|},\qquad
 J_{\partial,V}=\det(I+DV)|(I+DV)^{-T}\nu|.              \tag{P4}
\]
Their derivatives are precisely S3. The normal formula and the area
formula are distinct: a scalar normal trace has no area factor.

Since the actual wall trace is zero, \(\nabla_\Gamma U_E=0\), and the
Helmholtz equation in fluid normal coordinates gives
\(\partial_{\nu\nu}U_E=-H_Eq_E\). Differentiating its physical normal trace,
including the normal change, yields
\[
 \dot q_E=\partial_\nu U_E'
       +f\partial_{\nu\nu}U_E
       -\nabla_\Gamma f\cdot\nabla_\Gamma U_E
       +\tau\cdot\nabla_\Gamma q_E
 =-\Lambda_E(q_E f)-H_Ef q_E+\tau\cdot\nabla_\Gamma q_E. \tag{P5}
\]
This derivation applies to the inner and outer problems separately.
Applying P3 to D and differentiating its value on the moving outer wall
gives \(\dot T=-C_a+bQ+\tau\cdot\nabla_\Sigma T\). Together with P1 and
P5 this proves S2 and S3, with no division by a wall density.

If one instead expands the original finite-h source in qualified moment
coordinates, it has the form \(U_D=v+\widehat Hc,\ \mathsf M c=\mathsf b\).
The actual derivative is
\[
 \dot U_D=\dot v+\dot{\widehat H}c+
             \widehat H\mathsf M^{-1}(\dot{\mathsf b}-\dot{\mathsf M}c).
                                                               \tag{P6}
\]
All three coordinates, the whole Gram matrix and original load, receivers,
background, complementary field and any tuning terms remain in P6.
P3 is the derivative of that same complete PDE and cannot delete them.
Along the executed native outer segment D is fixed, so those inner
quantities are fixed, while their traces on Σ change. For the independent
inner germs in this packet we use the complete PDE, and do not assume that
an old Schur target or six roots stay fixed under ordinary motion. If an
additional retuning constraint is imposed later, its total physical a,
including all six columns, must be inserted into P3; no arbitrary
retuned tangent space is claimed here.

## 2. Undivided scalar and density first variations

Apply the real product rule to \(\Phi=\Im(\bar qT)\), using S2:
\[
\begin{split}
 (\partial_t-\tau\cdot\nabla)\Phi
 &=\Im\{[-\overline{\Lambda(qb)}-Hb\bar q]T\\
 &\hspace{31mm}+\bar q[-C_a+bq+b\Lambda T]\}.
\end{split}
\]
The sole direct term \(b|q|^2\) is real. The other terms give S4's
scalar formula. Multiplication by the physical area adds
\((Hb+\operatorname{div}\tau)\Phi\), leaving exactly the density
formula S4. Curvature cancels here because the differentiated object is
the density. It has not vanished from either individual physical law.

At a zero of q, the formula remains meaningful:
\[
 \mathcal A(a,b)(y)=-\Im[T(y)\overline{\Lambda(qb)(y)}].
                                                               \tag{P7}
\]
The inner term and the direct bq term vanish there. This is not obtained
by extending a quotient from a punctured set.

## 3. Optical identity and the full normalization derivative

The native edce complete source pairing at original center states, for
every outgoing v in G_B with trace g,
\[
 \int_\Sigma g\bar q
  =F_v(d)-2i\gamma\int_{S^2}F_v\overline{F_B}.
\]
Define its continuous real optical functional on master X by
\[
 \ell_B(\operatorname{Obs}v)
 =\Im F_v(d)-2\gamma\Re\int F_v\overline{F_B}
 =\Im\int_\Sigma g\bar q.                              \tag{P8}
\]
Continuity follows because H²(S²) controls evaluation at d and L².
For \(w=U_B-U_D\), subtract the two original optical laws
\(\Im F_E(d)=\gamma\|F_E\|_2^2\) and expand the squared norm. The result is
\[
 \ell_B(R)=-\gamma\|F_B-F_D\|_2^2=-\Pi.
\]
But its trace is -T, so the last expression in P8 is \(-\int\Phi\).
This proves S5's mean identity, including its sign. The fields are
actual same-incident responses; this argument would not apply to
freely assigned boundary densities. Differentiation in the paid family,
and the fact that Σ is closed, gives the two formulas for \(\dot\Pi\)
in S5.

The scalar m is positive. If q vanished identically on Σ, zero Dirichlet
and Neumann data would allow extension of U_B by zero through a wall
patch as a distributional Helmholtz solution. Interior regularity and
unique continuation would make U_B zero in G_B, contrary to its
coefficient-one incident plane and outgoing scattered part. This same
argument shows that q, and also q_D, has no open zero patch.

P5 and physical area give
\[
 \partial_t(|q|^2dS)
 =[\mathcal B b+\operatorname{div}(\tau|q|^2)]dS.
\]
Integrating removes the tangential divergence, giving \(\dot m_b\).
The quotient rule for the scalar m, with the density \(|q|^2dS\) in the
numerator, yields
\[
 \partial_t(\rho\,dS)
 =[\beta_b+\operatorname{div}(\tau\rho)]dS.
\]
Consequently differentiating \((\Phi-\Pi\rho)dS\) proves S6. In particular
\(\int\beta_b=0\) and \(\int\mathcal A^\circ=0\), checks on the area and
normalization conventions.

P8 applied to E_B(iq) gives \(\ell_B(\operatorname{Obs}E_B(iq))=m\).
Thus the analysis correction R-circ in part 2 of the statement has zero optical
functional. Its Yplus cost is exactly bounded as stated because
\(\Pi\le\gamma e^2\). This upper bound is not a positive lower comparison
between Π and e². If Φ vanishes identically, Π=0; zero complete far field
of the outgoing w then gives w=0 in G_B by Rellich and continuation.

## 4. Actual mixed derivative: both wall sources are retained

Use independent normal graphs \(D_\alpha\) and \(B_\beta\).
At α=0 the derivative of the pulled density with respect to α alone is
\[
 -\Im[\overline{q_{B_\beta}}\,V_D(a)|_{\Sigma_\beta}]\,dS_\beta.
                                                               \tag{P9}
\]
The complete outgoing field V_D(a) is independent of β. Its outer
material trace derivative is \(b\,\partial_NV_D(a)\).
Because V_D(a) is outgoing on all G_B, exterior uniqueness gives
\[
 \partial_NV_D(a)|_\Sigma=\Lambda C_a.                \tag{P10}
\]
Differentiate P9 using P5 and the area factor Hb:
\[
\begin{split}
 &-\Im\{[-\overline{\Lambda(qb)}-Hb\bar q]C_a
                           +b\bar q\Lambda C_a\}
       -Hb\Im(\bar qC_a)\\
 &\qquad=\Im\{C_a\overline{\Lambda(qb)}-b\bar q\Lambda C_a\}.
\end{split}
\]
The two curvature contributions cancel. This proves S7. Computing in
the opposite order is also a check: the D derivative of T in S4 is -C_a,
while q, Λ, H and b belong only to B. It gives the same answer. The
inner normal/area response was already included in P3; it is not a
second independent density to append to P9.

For S8 use the native complete outgoing Green pairing with traces
qb and C_a:
\[
 \int_\Sigma\{b\bar q\Lambda C_a
                      -C_a\overline{\Lambda(qb)}\}
 =2i\gamma\int_{S^2}F_{V_D(a)}\overline{F_{V_B(b)}} .
\]
Taking the negative imaginary part gives exactly S8. In particular the
sign is negative, since \(R_\alpha=+\operatorname{Obs}V_D(a)\) and
\(R_\beta=-\operatorname{Obs}V_B(b)\). The Eulerian residual has zero
mixed derivative: its two summands depend on independent shapes.
Nevertheless its squared norm, and the phase density, have the mixed
term displayed here.

Direct expansion of
\(\gamma\|F_{B_\beta}-F_{D_\alpha}\|_2^2\) proves S11 without a Taylor
approximation. For the centered density, \(\rho\,dS\) depends on B alone,
so the mixed product rule is
\[
 \partial_{\alpha\beta}[\Pi(\rho\,dS)]
 =[\Pi_{\alpha\beta}\rho+\Pi_\alpha\beta_b]dS.
\]
Now \(\Pi_{\alpha\beta}=\int\mathcal M\) and
\(\Pi_\alpha=\Pi_D(a)\), proving S9. At q=0, the exact expressions for
ρ and β_b vanish, proving S10.

For arbitrary tangential relabeling, the first density laws acquire the
divergences already recorded. S7 and S9 are stated in independent normal
graph coordinates, so there is no unmentioned tangential acceleration
or joint parameter dependence of the wall maps. For the native first
outer path, its reference vector is fν_0; at the current wall it must be
split into its normal component fν_0·N and its tangential component.
S2-S6 apply with this actual split. One cannot retain the old scalar f
as the current physical normal speed.

## 5. Constructing a nonzero actual inner transfer at any outer point

Fix y in Σ. It is separated from Γ. Write
\[
 C_a(y)=\int_\Gamma P_D(y,x)q_D(x)a(x)dS_x.             \tag{P11}
\]
The smooth function \(P_D(y,\cdot)\) cannot vanish identically.
Indeed, as a function of x, the outgoing Dirichlet Green function
G_D(y,x) vanishes on Γ. If its normal derivative also vanished on Γ,
extension by zero across any wall patch would solve Helmholtz there.
Unique continuation would give G_D(y,x)=0 on the connected punctured
exterior G_D minus {y}. Removing one point from a connected open
three-dimensional domain does not disconnect it: each finite path
can be detoured inside a small punctured ball. The zero conclusion
contradicts the Green pole at x=y.

Therefore P_D(y,x) is nonzero on some open patch. The no-open-zero
property of q_D from §3 supplies a point x_0 in that patch with
\(P_D(y,x_0)q_D(x_0)\ne0\). Choose a nonnegative real smooth bump a of
physical integral one, supported sufficiently close to x_0 that
\[
 |C_a(y)-P_D(y,x_0)q_D(x_0)|
       <\tfrac12|P_D(y,x_0)q_D(x_0)|.
\]
It follows that C_a(y)≠0. This uses an actual finite smooth control, not
a delta actuator, an independently chosen complex load, or a new incident
field. Every C^j norm of the fixed bump is finite.

## 6. Real outer directions from the full physical kernel

At a zero y of q, the punctured real onto statement is the rank module
proved inside native 9c, Part I §§5-7. Its accepted carrying kernel
statements also give the same conclusion at a point with q(y)≠0.
Here is the extension argument, including the m=0 case explicitly.

Let K(y,x) be the physical-area distribution kernel of Λ. Off the
diagonal it is smooth and reciprocal under transpose. In an orthonormal
tangent graph x=κ(z) at y, native 9c I§§3-4 gives
\[
 \Re K(y,\kappa(z))=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),\qquad
 \Im K(y,\kappa(z))=B_0+O(|z|),\quad B_0>0.             \tag{P12}
\]
The remainder is uniform in direction. The imaginary kernel is smooth,
real and symmetric, from the complete FF4 identity; its positive
diagonal is not inferred merely from a principal symbol.
At q(y)=0, the finite nonzero tangential jet needed below is part of
the native 9c rank proof. At q(y)≠0 its order is m=0.

Suppose the values of
\[
 b\longmapsto \Lambda(qb)(y),\qquad
 b\in C_c^\infty(O\setminus\{y\};\mathbb R)
\]
do not span C over R. There is one constant phase β annihilating all
these real integrals. The real fundamental lemma, applied away from y,
gives \(\Im[e^{-i\beta}q(\kappa(z))K(y,\kappa(z))]=0\).
Write \(e^{-i\beta}q(\kappa(z))=u(z)+iv(z)\) with real u,v, and let m
be the least nonzero Taylor degree of this complex function. It is finite.
Writing A=Re K and B=Im K, we have \(Av+Bu=0\). Since
\(A\ge c|z|^{-3}\) and B is bounded,
\[
 v(z)=O(|z|^{m+3}).
\]
Thus the degree-m Taylor polynomial u_m is nonzero, and v has no terms
below degree m+3. At z=rθ, divide Av+Bu by r^m and let r decrease to zero:
\[
 (2\pi)^{-1}v_{m+3}(\theta)+B_0u_m(\theta)=0.
\]
Evaluating also at -θ and using the opposite parities of degrees m
and m+3 forces \(2B_0u_m(\theta)=0\) for every unit θ, a contradiction.
This proof covers m=0 as well. No division by q, u or v has occurred.

Two real smooth bumps b_1,b_2, with disjoint small supports compactly
in the punctured O, can therefore be chosen with
\[
 z_j=\Lambda(qb_j)(y),\qquad
 \Delta=\Im(\bar z_1z_2)\ne0.
\]
One explicit construction chooses two point-kernel values spanning R²
and approximates each by a physical-area unit bump. The determinant
remains nonzero by continuity after the bumps are fixed.

For the actual nonzero C=C_a(y) from §5 set w_*=iC and
\[
 r_1=\frac{\Im(\overline{w_*}z_2)}{\Delta},\qquad
 r_2=\frac{\Im(\bar z_1w_*)}{\Delta},\qquad b=r_1b_1+r_2b_2.
                                                               \tag{P13}
\]
The coefficients are REAL and \(\Lambda(qb)(y)=iC\).
The function b is zero on a neighborhood of y. In S7 its local
multiplication term therefore vanishes, leaving
\[
 \mathcal M(a,b)(y)=\Im(C\overline{iC})=-|C|^2.
\]
If q(y)=0, S10 makes this the centered mixed response as well.
Replacing b by -b reverses its sign. At q=0,T≠0 the same construction,
with w_*=iT, makes P7 nonzero. At q=T=0 P7 is zero for every control,
but the mixed construction remains nonzero.

The precise finite norm debit from P13 is
\[
 \|b\|_{C^j}
 \le\frac{|C|}{|\Delta|}
      (|z_2|\|b_1\|_{C^j}+|z_1|\|b_2\|_{C^j}).         \tag{P14}
\]
There is no uniform bound on this expression as O shrinks, the pair
changes, or the residual decreases. Pointwise rank therefore has not
been substituted for an affordable full-wall inverse.

## 7. Legal realization, all fixed-order costs and the mixed remainder

Let g=dist(Γ,Σ)>0. Choose disjoint two-sided wall collars with radii
less than one eighth of their reaches, g/8, and the clearance to
|x|=44/k. Extend the chosen real a,b by fixed normal cutoffs to smooth
ambient fields V_D,V_B. Their norms obey
\[
 \|V_E\|_{C^j}\le A_{E,j}\|f_E\|_{C^j},\quad E=D,B,      \tag{P15}
\]
where A_{E,j} is the finite sum of chart, normal and cutoff derivative
bounds from the actual fixed collars. These constants include the small
inner reach and channel scales at the frozen positive h.

Use χ_D,α=I+αV_D and χ_B,β=I+βV_B independently. An explicit finite set
of sufficient strict tests for the parameter rectangle is
\[
 |\alpha|\|V_D\|_{C^1}<1/4,\quad|\beta|\|V_B\|_{C^1}<1/4,
\]
\[
 |\alpha|\|V_D\|_\infty+|\beta|\|V_B\|_\infty<g/4,\qquad
 K_Ec_E|t_E|\|V_E\|_{C^1}<1/2\quad(E=D,B),              \tag{P16}
\]
with \(t_D=\alpha,t_B=\beta\), together with the positive C² reach/tube
margins and C⁶ collar-regularity margins of each fixed body.
All quantities on the right are known finite quantities or positive
geometric margins of this same pair, not new selections of n or h.

The contraction equation x=z-t_EV_E(x) proves global invertibility.
These ambient diffeomorphisms preserve the material, boundary and own
exterior connectedness and the one-sided topology. P16 retains gap
at least 3g/4. The Fermi-map and separated-pair argument of native ac6
§5.1, applied on each fixed atlas, retains positive reach. The marked
inner tube-core charts have positive metric and separation margins, so
a sufficiently small C² change retains a fixed positive channel radius.
The inverse-operator tests are exactly those used in §1. The original
incident plane and the full observer are unchanged.

For each j, differentiating χ inverse by
\[
 D\chi^{-1}=(D\chi\circ\chi^{-1})^{-1},\qquad
 D^j(\chi\circ\chi^{-1})=0\quad(j\ge2)
\]
bounds its jth derivative by a finite polynomial in lower inverse
derivatives and derivatives of χ through j. The first derivative
matrix norm is at most 4/3. Applying the same product rules to P4 gives
normal and physical-area costs using V_E through j+1. Regraphing uses
the inverse nearest-normal projection in the retained reach tube and
the same inverse differentiation. Consequently every fixed C^j
displacement, inverse displacement, normal, area and regraph cost is
bounded by
\[
 G_{E,j}|t_E|,
\]
where G_{E,j} is a finite expression in the chosen V_E derivatives
through at most j+2, the fixed collars, the inverse 4/3 bound and reach
margins. P14 is included in these constants. The recursive weak and
collar estimates P2 similarly give fixed-order field and conormal
costs \(H_{E,j}|t_E|\), retaining the full K_D and K_B.

At either of the two native qualified first-H states, all the defining
finite class inequalities have strict slack. Let δ_i be those slacks
and L_i finite local Lipschitz constants of the respective quantities
under this two-dimensional smooth family, obtained from the geometry
bounds, P2, P4 and the observed response. Require additionally
\[
 |\alpha|+|\beta|<
    \min_i\frac{\delta_i}{2\max(1,L_i)}.                \tag{P17}
\]
The finite list includes positivity of the actual residual, the actual
angle reserve, the gap and regraph reserves, inverse bounds, and
conormal-chart stability. Hence these small germs are actual eligible
motions. P17 is an explicit price in the same fixed state, not a
nonstagnating step-size bound.

Let J_β be the outer physical Jacobian, and put
\(\mathscr F(\alpha,\beta)=
 J_\beta\,\Phi(D_\alpha,B_\beta)\circ\chi_{B,\beta}\).
The smooth finite-parameter regularity from P2 makes
\(\mathscr F\) C³ into H^{s-1}(Σ) for every fixed s. The double fundamental
theorem of calculus gives its mixed rectangle difference as
\[
 \int_0^\alpha\int_0^\beta
             \mathscr F_{\alpha\beta}(u,v)\,dv\,du.
\]
The derivative at zero is S7. Bounded third parameter derivatives on
a smaller closed rectangle therefore give remainder
\(K_s|\alpha\beta|(|\alpha|+|\beta|)\) in H^{s-1}.
For Ψ the denominator m_β remains at least m/2 after shrinking once,
so exactly the same proof applies, with S9 as coefficient.
This supplies the physical mixed remainder claimed in part 4 of the statement.

No bound G_{E,j} or K_s is claimed independent of the actual full inner
inverse, gap, chosen determinant Δ, or high-order bump norms.
There is no executed correction update in this packet.

## 8. Full real adjoint, optical centering and differential order

For real ψ, pairing the inner part of S4 against ψ and using P11 gives
g_D^ψ in S13 by Fubini on the separated compact wall product.

For the second outer term use complex conjugation first:
\[
 -\Im\int_\Sigma\psi T\,\overline{\Lambda(qb)}
 =\Im\int_\Sigma\psi\bar T\,\Lambda(qb)
 =\Im\int_\Sigma qb\,\Lambda(\psi\bar T).
\]
The last equality uses the BILINEAR transpose identity of native 9c,
\(\int f\Lambda g=\int g\Lambda f\). Combining with the first outer
term gives g_B^ψ. The same transpose calculation on \(\mathcal B b\)
gives h_B^ψ, including its negative curvature term.

Pair S6 against ψ. Subtracting its mean term replaces ψ by
\(\widehat\psi=\psi-\int\rho\psi\). Also
\[
 \int_\Sigma\psi\beta_b
       =m^{-1}\int_\Sigma\widehat\psi\,\mathcal B b .
\]
These two calculations prove S13, with the coefficient Π/m.

As a check on radiation and variable tests, define the incoming DtN by
\(\Lambda^-f=\overline{\Lambda\bar f}\), and
\(J=(\Lambda-\Lambda^-)/(2i)\). The native complete Green identity and
transpose reciprocity give the smooth real symmetric kernel of J and
\(J=\gamma\mathcal F_B^*\mathcal F_B\), where
\(\mathcal F_Bg=F_{E_Bg}\). Algebra then yields
\[
 g_B^\psi=2\psi\Re(\bar qJT)
                        +\Im\{q[\Lambda,\psi]\bar T\}. \tag{P18}
\]
For a constant ψ the commutator is zero. A variable test retains it.
The optical mean therefore does not control all spatial phase tests.

At the fixed smooth pair, Λ has order one and principal symbol -|ξ|,
as established for this outgoing problem inside native 9c.
The first term of \(\mathcal A_B\) is multiplication by a smooth
coefficient; its second gives symbol Φ|ξ|. The scalar integral
\(\int\mathcal A_B b\) is a continuous pairing against smooth g_B^1,
so its normalized subtraction is a smooth finite-rank operator.
Similarly \(\dot m_b=\int b h_B^1\) is a smooth scalar functional.
The principal symbol of β_b is \(2|q|^2|\xi|/m=2\rho|\xi|\).
It follows that the centered symbol is \((\Phi-2\Pi\rho)|\xi|\).
The extra factor 2 arises from differentiating the current q twice in
|q|²; replacing the coefficient by Ψ would be incorrect.
Neither symbol supplies an elliptic estimate at its zeros.

## 9. What is paid in Sobolev norms, and what is not

Fix an integer s≥4 and physical Sobolev norms in fixed atlases.
The native complete Λ is bounded H^s→H^{s-1}; let its finite norm
be D_s. On the separated wall product, P_D and every fixed derivative
are smooth. Cauchy-Schwarz in x and differentiation in y in P11 give
\[
 \|C_a\|_{H^{s+1}(\Sigma)}
       \le K_{D\Sigma,s}\|a\|_{L^2(\Gamma)}.            \tag{P19}
\]
For example a permissible K is the sum, through s+1, of the L² norms
in x and y of derivatives of \(P_D(y,x)q_D(x)\), multiplied by the
fixed finite chart-equivalence constants. It explicitly retains the
complete inner kernel and the positive gap.

Since s-1>1 on the two-dimensional surface, Leibniz and the Sobolev
product inequality give finite constants c_s, depending on q, geometry
and D_s, with
\[
 \|\mathcal A_Da\|_{H^{s-1}}\le c_s K_{D\Sigma,s}\|a\|_{L^2},
\]
\[
 \|\mathcal A_Bb\|_{H^{s-1}}
       \le c_s\|T\|_{H^s}\|b\|_{H^s},\qquad
 \|\beta_b\|_{H^{s-1}}\le c_s'\|b\|_{H^s},              \tag{P20}
\]
where c_s' also retains m^-1, m^-2, q,H and the finite area.
The scalar mean functional is bounded on H^{s-1}. Hence, after including
ρ's fixed H^{s-1} norm,
\[
 \|\mathcal A_B^\circ b\|_{H^{s-1}}
       \le c_s''(\|T\|_{H^s}+\Pi)\|b\|_{H^s}.
                                                               \tag{P21}
\]
The centered inner bound still uses \(K_{D\Sigma,s}\|a\|_{L^2}\).
The raw mixed term obeys
\[
 \|\mathcal M(a,b)\|_{H^{s-1}}
       \le c_sK_{D\Sigma,s}\|a\|_{L^2}\|b\|_{H^s}.      \tag{P22}
\]
The exact S9 gives its centered bound by adding the explicitly displayed
mean and \(\Pi_D(a)\beta_b\) terms. In particular the mean of M is
bounded by \(2\gamma\|F_{V_D(a)}\|_2\|F_{V_B(b)}\|_2\).
The mean of the first derivative is bounded by
\(2\gamma e\|L(a,b)\|_X\). These small means are not small local operators.

P20 is a one-derivative FORWARD estimate. A bound
\(\|T\|_{H^s}\le C e\) is not supplied by the fixed distant master X.
Even if that separate actual-family estimate were proved, P21 would
only bound the forward outer response by O(e), not its inverse.
Likewise Π=O(e²) supplies no \(\|\Psi\|_{H^{s-1}}=O(e²)\) theorem.
The nonzero mixed construction does not remedy these missing estimates.

Pair any smooth real proposed correction with S13. By dual Cauchy-Schwarz,
the allowed residual error and the proposed control budget imply S15.
This is a necessary test on the ACTUAL pair kernels. It is not an
equivalent sufficiency assertion under the smooth and geometric
constraints, nor a new price upper bound. An optical test ψ=1 has
\(\widehat\psi=0\); it supplies no non-optical coercivity.

For an inverse with a specified finite derivative loss ℓ, the natural
separate statement would be a bound on an actual solver of the form
\[
 \|u\|_{H^s}\le C_{\ell,s}e^{-1}
                   \|\Psi\|_{H^{s-1+\ell}},             \tag{P23}
\]
together with the prescribed approximation error, and an actual-source
bound that makes the right side affordable. Neither P23 nor any value
of ℓ is proved or disproved here. An arbitrary already frozen design
cannot be refined to meet a later tolerance: δ,n,h stay fixed.

## 10. Direct attempts at full correction and exact obstruction status

The first direct attempt uses the raw outer symbol and the optical
mean as a proposed order-e correction mechanism. It does not close.
The coefficient of the order-one symbol is the LOCAL Φ, not a known
positive function comparable to e. Its centered value is
Φ-2Πρ, which vanishes at every q-zero and can change sign elsewhere.
The lower-order commutator in P18 remains. There is no paid lower bound,
solvability statement, or finite-loss estimate for the actual target.

The second direct attempt adds the inner transfer to remove those
degeneracies. P19 proves it is smoothing across the positive gap; §§5-6
prove real pointwise mixed rank and give exact finite costs. Neither
argument supplies a uniform family of spatial corrections, a bound on
their supports/determinants/high derivatives, or the actual dual
inequality needed for every ψ. The full ordinary two-wall operator is
retained in this failure; an inner-only countersequence is not asserted
to rule it out.

The counterexample stress test asks whether the mixed terms disappear
identically for actual real controls, perhaps after optical centering.
S12 refutes the raw identity on every fixed legal nested pair. At every
q-zero present, S10 and S12 refute its centered version as well. This
refutes only that proposed cancellation. It neither constructs a
separating ψ violating the full price inequality for the actual defect
nor excludes a coupled finite-loss correction. If the frozen outer wall
has no zeros, the centered-at-zero assertion is vacuous, not a fabricated
witness. S12 uses newly chosen finite smooth diagnostic directions; no
claim is made that the single polynomial f of native ac6 has this
nonzero mixed value.

The R45 same-order source-norm countersequence and its review were read
at their stated scope. They concern a different inverse-defined trace
norm and do not resolve P23. Closureadjoint R2 allows extra initial
parameter choices before freezing its family; that author estimate is
not inherited by this already frozen pair. No new original-source
non-optical witness was found in these tests.

## 11. Nonlinear geometry and residual descent are additional obligations

For a fixed pair and a bounded finite smooth control family, the inverse
and collar argument of §1 gives finite quadratic remainder constants.
For example, for some sufficiently high finite p=p(s), one may use
p=s+8 and obtain locally
\[
 \|\mathscr\Psi(u)-\Psi-\mathcal A^\circ u\|_{H^{s-1}}
       \le Q_s\|u\|_{C^p}^2,\qquad
 \|R(u)-R-Lu\|_X\le Q_R\|u\|_{C^p}^2.                \tag{P24}
\]
Here \(\mathscr\Psi\) includes the outer physical-density pullback.
P2 through two parameter derivatives, fixed H^{s+3} collar estimates
and trace/product bounds give Q_s; the observation estimate gives Q_R.
Both are finite functions of the complete pair inverses, the fixed
chart coefficient bounds and positive geometric margins. They are not
universal affordability constants.

If a linear correction had phase error ≤ηd_s, where
\(d_s=\|\Psi\|_{H^{s-1}}\), a damped step θu would require, among its
actual sufficient conditions,
\[
 \theta Q_s\|u\|_{C^p}^2\le(1-\eta)d_s/2
\]
and all of P16-P17. A bound merely \(\|u\|=O(e)\) and an upper bound
\(d_s=O(e²)\) do not alone prove this condition, since d_s might be
much smaller and high derivatives might be expensive.

Phase contraction also does not imply original residual descent.
One must additionally control
\[
 \|R+\theta Lu\|_X^2
 =e^2+2\theta(R,Lu)_{\mathbb R}+\theta^2\|Lu\|_X^2
\]
and the second remainder in P24. No favorable pairing is established for
a control solving S14 or P23. Finally, one finite correction would still
require a renewed source bound and summable all-order geometric costs
at later states of the same finite design. Those are not consequences
of this mixed-variation packet.

This completes the author proof at exactly the bounded mixed-response
scope of S.md. No theorem about an affordable whole defect correction,
ordinary-annihilator classification, invariant iteration, or exact
distinct pair has been promoted.
