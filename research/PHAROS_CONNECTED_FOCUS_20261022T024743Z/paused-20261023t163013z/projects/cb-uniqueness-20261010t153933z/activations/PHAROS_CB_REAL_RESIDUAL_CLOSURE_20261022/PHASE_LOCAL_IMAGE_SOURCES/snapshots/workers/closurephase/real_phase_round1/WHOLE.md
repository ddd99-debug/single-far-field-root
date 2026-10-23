# Complete closurephase R1 public packet

AUTHOR_RESEARCH_UNVERIFIED. No fact_submit; all components below belong to one author proof.

<!-- FILE: real_phase_round1/S.md -->

# Complete physical phase transport and the surviving mixed response

execution_backend: PHAROS. Worker closurephase, round 1.
Status: AUTHOR_RESEARCH_UNVERIFIED. One whole proof packet; no fact_submit.
Native predecessors used at their stated scope:
ac6edaca56e3ddfa, 9c6765dbbdd8695f, edce6d1507222d53.
No invariant renewal, finite-loss inverse, or exact equal-FF4 pair is asserted.

## Physical pair and conventions

Fix the original k>0, d in S², and p(x)=exp(ik d·x), with coefficient one.
Take the actual initial pair or actual first output pair of native
ac6edaca56e3ddfa, and freeze its initial finite design, positive h,
reference gap and incident parameters. Later variations are the actual
shape motions specified below, with no seed reselection.
Write this pair as D compactly contained in B.
More generally, the identities below hold at every strictly nested legal
smooth CB pair: each material is nonempty, bounded and path connected;
its complete boundary is compact, connected, embedded, one-sided and
C-infinity; its complete own exterior is connected.

Let Γ=∂D, Σ=∂B, ν_D and N be the normals from material to its own exterior.
All integrals use physical area. The actual total fields U_E=p+s_E solve
Helmholtz on the complete exterior G_E, have zero complete wall trace,
and have outgoing scattered fields, for E=D,B. For any outgoing field w,
FF4 means w(rω)=exp(ikr)F_w(ω)/(4πr)+O(r^-2).

E_E is the complete outgoing exterior Dirichlet solver, Λ_E its material
normal DtN, and P_E(y,x) its kernel per unit physical area in x.
No interior eigenvalue is deleted. Put
\[
 q_D=\partial_{\nu_D}U_D,\quad q=\partial_NU_B,\quad
 T=U_D|_\Sigma,\quad Q=\partial_NU_D|_\Sigma,\quad
 \Lambda=\Lambda_B,\quad H=\operatorname{div}_\Sigma N.
\]
The residual field is w=U_B-U_D on G_B. Its unchanged master observation is
\[
 R=\operatorname{Obs}w,\quad
 X=H^2(\{50/k<|x|<52/k\};\mathbb C)\oplus H^2(S^2;\mathbb C),\quad
 e=\|R\|_X .
\]
Yplus uses the annulus 46/k<|x|<54/k and the same complete FF4 term.
The product spaces are real Hilbert spaces for control purposes. No
boundary diagnostic norm replaces X.

For REAL smooth normal velocities a on Γ and b on Σ define actual fields
\[
 V_D(a)=E_D(q_Da),\quad V_B(b)=E_B(qb),\quad
 C_a=V_D(a)|_\Sigma,\quad L(a,b)=\operatorname{Obs}(V_D(a)-V_B(b)).
\]
Inner and outer shapes vary independently. A dot denotes material
pullback under the relevant wall parametrization. An additional real
outer tangential velocity is denoted τ; it only changes labels.

Define the undivided phase and its optical centering by
\[
 \Phi=\Im(\bar qT),\quad
 \gamma=\frac{k}{16\pi^2},\quad \Pi=\gamma\|F_w\|_2^2,\quad
 m=\int_\Sigma|q|^2>0,\quad \rho=\frac{|q|^2}{m},\quad
 \Psi=\Phi-\Pi\rho.                                      \tag{S1}
\]
The only divisions here are by the positive scalar m. Neither T/q nor a
phase of q is used anywhere, including at every zero of q.

## Whole transport proposition

**1. Exact first variation on the actual walls.** Exterior uniqueness and
the physical shape derivative give
\[
 w=-E_BT,\qquad Q=q+\Lambda T,\qquad \dot R=L(a,b),
\]
\[
 \dot T=-C_a+b(q+\Lambda T)+\tau\cdot\nabla_\Sigma T,\qquad
 \dot q=-\Lambda(qb)-Hbq+\tau\cdot\nabla_\Sigma q.          \tag{S2}
\]
For either wall with normal ν, mean curvature H_E, normal speed f and
tangential speed τ_E, the normal and area laws are
\[
 \dot\nu=-\nabla_\Gamma f+D_{\tau_E}\nu,\qquad
 \dot{dS}=(H_E f+\operatorname{div}_\Gamma\tau_E)dS.
                                                               \tag{S3}
\]
In particular the inner conormal obeys
\(\dot q_D=-\Lambda_D(q_Da)-H_Da q_D+\tau_D\cdot\nabla_\Gamma q_D\).
The scalar phase law and the phase-density law are, respectively,
\[
 (\partial_t-\tau\cdot\nabla_\Sigma)\Phi
       =\mathcal A(a,b)-Hb\Phi,
\]
\[
 \partial_t\bigl(\Phi\,dS\bigr)
       =[\mathcal A(a,b)+\operatorname{div}_\Sigma(\tau\Phi)]\,dS,
\]
\[
 \mathcal A(a,b)=
 -\Im(\bar qC_a)+b\Im(\bar q\Lambda T)
                   -\Im[T\,\overline{\Lambda(qb)}].       \tag{S4}
\]
These are material density derivatives, not Eulerian surface integrals
with a frozen area factor.

**2. Complete optical mean and moving centering.** The exact identities are
\[
 \int_\Sigma\Phi\,dS=\Pi,\qquad \int_\Sigma\Psi\,dS=0,
\]
\[
 \dot\Pi=\int_\Sigma\mathcal A(a,b)dS
       =2\gamma\Re\int_{S^2}(F_{V_D(a)}-F_{V_B(b)})\overline{F_w}.
                                                               \tag{S5}
\]
For a normal outer speed set
\[
 \mathcal B b=-2\Re[\bar q\Lambda(qb)]-Hb|q|^2,\quad
 \dot m_b=\int_\Sigma\mathcal B b,\quad
 \beta_b=\frac{\mathcal B b-\rho\dot m_b}{m}.
\]
Then the normal centered-density derivative is
\[
 \mathcal A^\circ(a,b)
 =\mathcal A(a,b)-\rho\int_\Sigma\mathcal A(a,b)-\Pi\beta_b.
                                                               \tag{S6}
\]
With tangential relabeling add \(\operatorname{div}_\Sigma(\tau\Psi)\).
Both the current conormal and the normalization m are differentiated.
Subtracting a frozen optical scalar would omit these terms.

For comparison, \(T^\circ=T-i(\Pi/m)q\) satisfies
\(\Im(\bar qT^\circ)=\Psi\), and
\(R^\circ=R+(\Pi/m)\operatorname{Obs}E_B(iq)\) has zero outer optical
functional. This is an analysis target with explicitly charged
Yplus cost at most \(\gamma e^2\|\operatorname{Obs}E_B(iq)\|_{Yplus}/m\).
It is not a real physical control. If the actual uncentered Φ were
identically zero, S5 and Rellich would force R=0.

**3. Actual independent-wall mixed variation.** Take independent normal
graphs \(D_\alpha\) with initial velocity a and \(B_\beta\) with initial
velocity b, using a fixed outer pullback to Σ and its physical Jacobian.
The mixed derivative of the pulled phase density at (0,0) has coefficient
\[
 \mathcal M(a,b)
 =\Im\{C_a\,\overline{\Lambda(qb)}
                         -b\bar q\,\Lambda C_a\}.         \tag{S7}
\]
No term proportional to T occurs in this bilinear formula. This is not
an assertion of a lower bound uniform as e tends to zero.
Its full integral is
\[
 \int_\Sigma\mathcal M(a,b)dS
 =-2\gamma\Re\int_{S^2}F_{V_D(a)}\overline{F_{V_B(b)}}.    \tag{S8}
\]
Put \(\Pi_D(a)=\int_\Sigma-\Im(\bar qC_a)\). The corresponding
centered-density mixed derivative is exactly
\[
 \mathcal M^\circ(a,b)
 =\mathcal M(a,b)-\rho\int_\Sigma\mathcal M(a,b)
                         -\Pi_D(a)\beta_b.               \tag{S9}
\]
At every point y with q(y)=0, both ρ(y) and β_b(y) vanish. Hence
\[
 \mathcal M^\circ(a,b)(y)=\mathcal M(a,b)(y)
            =\Im\{C_a(y)\overline{\Lambda(qb)(y)}\}.       \tag{S10}
\]
There is also a finite, exact radiation identity for the rectangle:
\[
\begin{split}
 &\Pi(\alpha,\beta)-\Pi(\alpha,0)-\Pi(0,\beta)+\Pi(0,0)\\
 &\quad=-2\gamma\Re\int_{S^2}
  (F_{D_\alpha}-F_D)\overline{(F_{B_\beta}-F_B)} .
\end{split}                                               \tag{S11}
\]

**4. A genuine mixed response, using only real controls.** At any fixed
y in Σ there is a real smooth inner velocity a with C_a(y)≠0.
For every outer neighborhood O of y there are real smooth velocities
b supported compactly in O minus {y}, and thus identically zero near y,
for which
\[
 \Lambda(qb)(y)=iC_a(y),\qquad
 \mathcal M(a,b)(y)=-|C_a(y)|^2\ne0.                       \tag{S12}
\]
The proof uses the complete native DtN kernel, including its strictly
positive smooth imaginary diagonal, to construct two real bumps and
solve a real 2-by-2 system. It does not assign a complex wall velocity.
For q(y)=0 the same strict nonzero value holds for \(\mathcal M^\circ\).
Thus an identity deleting the entire mixed term for all actual ordinary
two-wall controls is false; optical centering does not delete it at an
outer conormal zero.

This is quantified over any zeros present. No existence, transversality,
or count of outer q-zeros on the frozen first-H pair is assumed or proved.
At a point with q=0 and T≠0 there is also a real b with
\(\mathcal A^\circ(0,b)(y)\ne0\). At q=T=0 all first variations of
the phase density vanish at that point, while the mixed variation above
survives. These are pointwise physical statements, not a full-wall inverse.

The two-parameter germs in S12 can be realized inside the legal geometry
and, at the two native first-H states, inside their strict finite input
margins after shrinking the parameter rectangle. All fixed-order geometry
and field costs are finite and explicitly depend on the full inner inverse,
the chosen bumps and their real determinant; the ledger below is paid in P.
For the pulled density, the mixed rectangle difference is
\(\alpha\beta\mathcal M+O_{H^{s-1}}(|\alpha\beta|(|\alpha|+|\beta|))\)
for each fixed s, with the analogous centered formula. This proves a
physical mixed coefficient, not merely a formal boundary expression.

**5. The exact real test for the unpaid correction.** For a real smooth
test ψ let \(\widehat\psi=\psi-\int_\Sigma\rho\psi\). Define
\[
 g_D^\psi(x)=-\Im\left[
 q_D(x)\int_\Sigma P_D(y,x)\psi(y)\bar q(y)dS_y\right],
\]
\[
 g_B^\psi=\psi\Im(\bar q\Lambda T)
                   +\Im\{q\Lambda(\psi\bar T)\},\qquad
 h_B^\psi=-2\Re\{q\Lambda(\psi\bar q)\}-H\psi|q|^2 .
\]
Then the real adjoint of S6, with physical L² pairings, is
\[
 (\mathcal A^\circ)^*\psi
 =\left(g_D^{\widehat\psi},
     g_B^{\widehat\psi}-\frac{\Pi}{m}h_B^{\widehat\psi}\right). \tag{S13}
\]
The transpose reciprocity of Λ, not Hermitian self-adjointness, supplies
these signs and conjugations.

For every fixed integer s≥4 the forward map loses at most one Sobolev
derivative in b; the inner separated transfer is smoothing. P gives the
precise finite constants. This is a forward estimate only. For e>0 and a proposed
inverse with specified finite derivative loss ℓ≥0, the unpaid estimate
would have the form
\(\|u\|_{H^s}\le C_{\ell,s}e^{-1}\|\Psi\|_{H^{s-1+\ell}}\),
together with an actual-source bound making that cost at most M e.
In particular, if an actual smooth real correction satisfies
\[
 \|\mathcal A^\circ u+\Psi\|_{H^{s-1}}\le\eta\|\Psi\|_{H^{s-1}},
 \qquad
 \|u\|_{H^s(\Gamma;\mathbb R)\oplus H^s(\Sigma;\mathbb R)}
       \le M e,\quad 0\le\eta<1,                           \tag{S14}
\]
then every real smooth ψ must satisfy
\[
 |\langle\Psi,\psi\rangle|
 -\eta\|\Psi\|_{H^{s-1}}\|\psi\|_{H^{1-s}}
 \le M e\,\|(\mathcal A^\circ)^*\psi\|_
 {H^{-s}(\Gamma)\oplus H^{-s}(\Sigma)}.                    \tag{S15}
\]
The pairing on the left is of densities against tests, with the frozen
physical area. No inequality S15 with a useful M, no witness violating it
for this actual Ψ, and no nonlinear contraction estimate is established.

The local order-one symbols are
\(\sigma_1(\mathcal A_B)=\Phi|\xi|\) and
\(\sigma_1(\mathcal A_B^\circ)=(\Phi-2\Pi\rho)|\xi|\).
They are diagnostics only. A principal symbol, pointwise real rank,
finite constants, and S15 alone imply no finite-loss inverse.

## Exact outcome

This packet supplies a complete author derivation of the physical
undivided first and mixed variations and a genuine real mixed response,
including optical normalization, zero points and finite legal costs.
It does not prove or refute S14 on the actual frozen source. In particular
it proves neither a spatial bound \(\|\Psi\|=O(e^2)\), a relative inward
trace bound, a residual-decreasing update, nor affordable invariant
renewal. All added conclusions remain AUTHOR until whole native review.

<!-- FILE: real_phase_round1/P.md -->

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

<!-- FILE: real_phase_round1/RESULT.md -->

# Round 1 result

execution_backend: PHAROS.
Status: AUTHOR_RESEARCH_UNVERIFIED; bounded return; no fact_submit.
The current route is worth continuing: uncertain, specifically as an
actual-target finite-loss estimate, not as automatic source renewal.

The deliverable is one complete physical proof candidate in S.md/P.md.
It starts with the actual frozen initial or first-output pair of
ac6edaca56e3ddfa and keeps its finite design, positive h, original k,d,
unit plane, all fluid branches, full inverses and unchanged master X.
No additional source refinement is imported from closureadjoint R2.

The bounded new conclusion is the actual mixed density response
\[
 \mathcal M(a,b)=
 \Im\{C_a\overline{\Lambda(qb)}-b\bar q\Lambda C_a\},
 \quad C_a=E_D(q_Da)|_\Sigma,
\]
with the exact complete FF4 integral
\[
 \int_\Sigma\mathcal M=-2\gamma\Re\int F_{E_D(q_Da)}
                                           \overline{F_{E_B(qb)}} .
\]
The proof includes first material variation, normals, physical areas,
the moving normalization of the optical mean, the centered mixed term,
the real adjoint, and fixed-order legal realization/remainder costs.

For every actual outer point y, one can choose a real smooth inner bump
with C_a(y)≠0 and real outer bumps supported away from y so that
Λ(qb)(y)=iC_a(y). Consequently M(a,b)(y)=-|C_a(y)|².
At every outer q-zero that is present, the optical-centered mixed
response has exactly this value too. This is a physical test of the
mixed term, using a real 2-by-2 system and the complete native kernel.
It refutes a universal cancellation of the mixed term. It is neither a
claim that the accepted outer wall has zeros nor a claim about the
particular fixed polynomial used by ac6.

The full centered first derivative also matters. For
Ψ=Im(conj(q)T)-Π|q|²/m, it is
A-circ=A-rho integral(A)-Π beta_b, with beta_b the derivative of the
normalized physical density |q|² dS/m. Its order-one coefficient is
Φ-2Πrho, rather than Ψ alone. The scalar optical subtraction cannot be
differentiated as though q, area and m were frozen.

No actual finite-loss correction estimate has been proved or refuted.
The precise remaining alternative is:

- Prove an estimate for the actual centered defect and full actual real
  operator, with some declared loss ℓ, together with the stronger source
  norm and C^j prices that make the controls affordable; or
- Construct an actual non-optical dual test violating the corresponding
  price inequality for this frozen source and proposed budget.

Neither principal-symbol inspection nor pointwise rank decides that
alternative. The inner transfer is smoothing across the positive gap.
Its constants retain the full inner inverse. The real bump determinant
can be small, and the high-order bump norms can be large. No inverse
constant, spatial O(e²) phase bound, or relative inward trace estimate
was obtained.

The two direct correction attempts and the counterexample stress test
are recorded in P§10. R45's same-order countersequence is not transferred
to a finite-loss or coupled-wall obstruction. The optical quadratic
scalar is charged exactly and is not rebranded as a non-optical witness.
No reduction of Ψ is equated with descent of the original R.

Recommended next step: main should whole-review this packet if its
mixed term is useful, then select one actual test/estimate for the
centered operator in S13-S15 at the frozen first output. Any subsequent
consumer must pay T's strong norm, non-optical compatibility, control
high derivatives, both nonlinear remainders and the negative master-X
pairing in P§11. Do not reopen a free complex phase inverse, change the
seed, or infer uniform renewal from this local construction.

Operational scope: no mathematical computation, no external theorem
import, no new actor, no verifier invocation, no Goal/model/account
change, no frozen packet edit, no external publication, and no automatic
successor. Native facts retain their existing statuses; every new
assertion in this packet remains AUTHOR.


<!-- FILE: real_phase_round1/PARAMETER_COST_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closurephase",
  "round": 1,
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "native_predecessors": [
    "ac6edaca56e3ddfa",
    "9c6765dbbdd8695f",
    "edce6d1507222d53"
  ],
  "frozen_object": "Either actual initial pair or actual first output of ac6; no reselection of delta, n, positive h, k, d, incident amplitude or master observer.",
  "selection_order": [
    "Freeze the actual first-H pair, all physical fields, complete inverses and positive geometric margins.",
    "Define T,q,Phi,Pi,m,rho,Psi and the complete current two-wall operators before selecting any control.",
    "For a mixed diagnostic at a specified outer point y, select an actual inner source bump from nonzero P_D(y,x)q_D(x).",
    "Select two real outer bumps compactly supported in a punctured neighborhood of y with nonzero real determinant Delta; fix them before choosing displacement amplitudes.",
    "Solve the explicit real two-by-two system for Lambda(qb)(y)=iC_a(y); record every fixed C^j norm.",
    "Choose disjoint ambient cutoff collars from actual reach, channel, gap and observer clearances.",
    "Intersect the finite legal geometry, full inverse, regularity and first-H margin inequalities to choose a nonzero parameter rectangle.",
    "No correction amplitude, invariant trajectory, or affordable inverse has been selected."
  ],
  "definitions": {
    "g": "dist(Gamma,Sigma)>0",
    "K_D": "Norm of the complete fixed-domain outgoing inverse for the actual inner body; all mouths, channels, cavity modes and complement retained.",
    "K_B": "Analogous complete outer inverse.",
    "m": "integral_Sigma |q|^2 dS > 0; may be made at least m/2 along a sufficiently small fixed chart.",
    "C_a": "E_D(q_D a)|Sigma; an actual real shape source propagated through the complete inner exterior.",
    "Delta": "Im(conj(z_1) z_2), z_j=Lambda(q b_j)(y); nonzero after fixed finite smooth bump selection.",
    "rho": "|q|^2/m, normalized by physical area.",
    "beta_b": "(-2 Re(conj(q)Lambda(qb))-H b |q|^2-rho integral[-2 Re(conj(q)Lambda(qb))-H b |q|^2])/m",
    "P23_loss": "A hypothetical finite inverse loss ell means ||u||H^s <= C_(ell,s) e^-1 ||Psi||H^(s-1+ell), plus the approximation condition; no ell or such estimate is proved."
  },
  "actual_costs": {
    "real_outer_profile": "||b||C^j <= |C_a(y)| (|z_2| ||b_1||C^j+|z_1| ||b_2||C^j)/|Delta|.",
    "ambient_extension": "||V_E||C^j <= A_(E,j)||f_E||C^j; A_(E,j) includes the actual collar width, cutoffs, normal derivatives and atlas.",
    "invertibility": "|t_E| ||V_E||C^1 < 1/4; inverse first derivative <=4/3.",
    "full_outgoing_inverse": "K_E c_E |t_E| ||V_E||C^1 < 1/2 gives new inverse <=2 K_E.",
    "positive_gap": "|alpha| ||V_D||C^0 + |beta| ||V_B||C^0 < g/4 gives gap >=3g/4.",
    "reach_and_channels": "Actual positive C^2 Fermi-map/tube-core margins are retained by a finite further parameter shrink; no channel radius sent to zero.",
    "first_H_class": "|alpha|+|beta| < min_i delta_i/(2 max(1,L_i)), actual strict finite margins delta_i and local constants L_i; includes actual residual angle and q-chart stability.",
    "all_order_geometry": "For each fixed j, finite G_(E,j)|t_E|, including inverse displacement, physical normal, area, regraph and path costs; constants may grow with j and chosen bumps.",
    "all_order_field": "For each fixed j, H_(E,j)|t_E| from the full inverse and fixed collar derivative recursion P2; complete K_D retained.",
    "mixed_remainder": "K_s |alpha beta| (|alpha|+|beta|) in H^(s-1), for the pulled raw and centered phase densities on the fixed admissible rectangle.",
    "optical_analysis_debit": "<= gamma e^2 ||Obs E_B(iq)||Yplus / m. Not a real actuator.",
    "inner_transfer": "||C_a||H^(s+1)(Sigma) <= K_(D Sigma,s)||a||L2(Gamma), all kernel derivatives and gap dependence retained.",
    "outer_forward": "||A_B b||H^(s-1) <= c_s ||T||H^s ||b||H^s; centered adds Pi times beta_b.",
    "nonlinear_paid_scope": "Finite fixed-pair Q_s,Q_R in P24 at p=s+8; no uniform affordability or summability."
  },
  "unresolved": [
    "Whether ||Psi|| at the needed stronger order is O(e^2) on the frozen actual source.",
    "An actual-family bound comparing the near-wall T norm with master e.",
    "A full spatial finite-loss correction, or an actual non-optical dual witness against the specified price.",
    "Control norm bounds including every needed C^j and the small determinant dependence.",
    "Nonlinear phase contraction and negative original-master-X residual pairing for the same control.",
    "Renewal on the same finite positive design, nonstagnation, summable geometry, and a distinct exact endpoint."
  ],
  "excluded_inferences": [
    "No global division by q_B; q_B zeros need not be transverse or even present.",
    "No arbitrary complex density or additional physical incident field.",
    "No actual q_B-zero existence inferred from inner conormal zeros.",
    "No whole inverse from a principal symbol or pointwise rank.",
    "No no-go for finite loss from R45's same-order sequence.",
    "No initial parameter refinement imported from the author adjointR2 family.",
    "No uniform-in-h, uniform-in-design or uniform-in-residual constants.",
    "No claimed nonzero coefficient for ac6's particular fixed polynomial."
  ],
  "external_refs": [],
  "fact_submit_calls": 0,
  "mathematical_computations": 0,
  "new_actors": 0,
  "automatic_successor": false,
  "goal_changed": false
}


<!-- FILE: real_phase_round1/SOURCE_LEDGER.md -->

# Source, reading and provenance ledger

Status: documentary reading record, not a correctness verdict.
Only this project, the worker's own files, task-named public packets and
shared native tools were used. The developer-supplied mathematical skills
were read at their explicit paths. No other worker's private memory,
private actor configuration, parent-directory inventory, or another
project was read. No external paper is newly imported as a premise.

## Controlling material

TASK.md was read first and re-read before packaging; it remained the same
bounded R1 assignment. The entire PARALLEL24_COMMON.md was read before
mathematical work. The complete fixed PROBLEM.md, complete pinned
PHAROS_LONG_TERM_TASK.md, relevant SOURCE_INDEX.md sections 1-3 and the
entire READING_LEDGER.json were read. Current OPERATOR.md and
expert_guidance/GUIDANCE.md openings through line 45 were displayed
untruncated; larger initial displays included history but were oversized,
so no full historical-body reading credit is claimed. INTERFACE.md was
read for the unchanged master X/Yplus, full ordinary controls and current
scope. Its older “H open” text is superseded by native ac6 and the present
TASK, not treated as a reset of accepted progress.

The assignment expressly says “NO fact_submit release, NO automatic
successor, no new actors” and “Return without submitting or auto-continuing.”
It also permits the bounded outcome of an explicit actual mixed term.
This controls this round over the generic continue/verify workflow.
No mathematical result was submitted or promoted.

## Native inputs actually retrieved

Fresh fact_get(with_proof=true), without project override, succeeded for
all three IDs below. Their exact result objects are retained as native/ID.json;
native/ID.md is a readable wrapper containing the exact statement and proof
strings. The native old AUTHOR headings inside these accepted objects are
historical payload text; their current fact-graph membership is the source
of their accepted status. Copying is not an independent verification.

| Native ID | Scope actually read and used |
|---|---|
| ac6edaca56e3ddfa | Entire statement, readable copy lines 1-275; complete proof §5 (geometry, complete inverse, full observation, actual conormal and costs), and §9.1 (priced independent inner motion and strict current margins). The actual positive-h initial/first-output pair and complete master observer are used. The whole remaining proof was retrieved but not freshly re-reviewed. |
| 9c6765dbbdd8695f | Entire main statement; entire embedded rank statement; proof Part I §§0-7 (complete inverse, scalar material shape derivative, Green/Poisson transpose and FF4 conventions, smooth imaginary kernel positivity, singular kernel bound, punctured real rank); Part II §§II.3-II.4 (strong differentiability and physical conormal pullback). Part II.1-II.2 and the long later genericity/source-access appendices were not freshly read in full. The m=0 rank extension is proved inside our P§6, not falsely attributed to the old zero-only rank statement. |
| edce6d1507222d53 | Statement part 1 and the original optical identity in part 2; proof §2 in full (complete original Green/source pairing) and the two-outgoing-field identity and diagonal in proof §4. These one-obstacle identities, their signs and gamma=k/(16pi²), are used. No rotational, cosine-collar or global uniqueness conclusion is consumed; the rest of the long retrieved proof is not claimed freshly reviewed. |

fact_search was used before proving, including a targeted search on the
undivided two-wall phase/mixed shape question. It found no existing fact
with this complete centered mixed-response statement. Returned unrelated
fact statements were not adopted as inputs. This is a narrow retrieval
record, not an assertion of worldwide novelty.

The inverse and kernel statements used from native 9c are carrying parts
proved internally in that accepted fact. Its source papers are not newly
used as independent external premises. Accordingly external_refs is empty.

## Author leads and prior failure checks

| Lead | Actual read scope and status |
|---|---|
| Activation EXACT_SOURCE_RENEWAL_METHOD_ADVICE.md | Complete text and ledger. ADVICE_ONLY. Supplied actual-trace transport and optical-error distinction; the needed equations are derived internally here. |
| Activation UPDATED_SOURCE_COUNTERPRESSURE_ADVICE.md | Complete text and ledger. ADVICE_ONLY. Supplied the changing-kernel/conormal and real-source warning. No assertion about its particular transported profile is imported. |
| Activation UNDIVIDED_PHASE_TRANSPORT_ADVICE.md | Exact returned filename located by a filename-only search in the named activation; complete text and ledger read. ADVICE_ONLY. Its first derivative and real-adjoint ideas are credited and rederived here, then extended to moving centering and the mixed response. |
| closureadjoint/actual_adjoint_round2 | Native gm_get(148d36414e8418e4) retrieved the full public author evidence; metadata, links and selected returned text inspected. Direct S.md lines 1-245 and P.md §7's optical/retuned opening through line 382 read. Its later near-annihilator/selection quantifiers are treated as author context, not accepted estimates on this frozen pair. No whole-proof reading claim. |
| Activation R45_NORMALIZED_PHASE_WHOLE_ADVICE.md | Relevant mathematical scope portions read, with the opening through line 65 restored untruncated. The original R45 S/P were not re-read. The review and R45 remain AUTHOR/ADVICE; the same-order countersequence is not a finite-loss or coupled-wall no-go. |
| GM bbc4d94362fa6afe | Full main receipt read. Shared awareness of optical/mixed/renewal tests, not a mathematical predecessor. |
| Other gm_search hits | Summaries only, including verification/failure hits. No proof is built on them and no unreturned whole evidence is credited as read. |

Oversized tool returns occurred early in source discovery. The carrying
proof and statement portions listed above were subsequently displayed in
bounded reads. A truncated display is not credited as an entire source.

## Methods and actual operations

Skills applied: query-memory, obtain-immediate-conclusions, direct-proving,
construct-counterexamples. The internal cancellation test is refuted at
the raw mixed level and at a q-zero for the centered mixed level; the
actual full correction question remains inconclusive. The direct attempts
and the precise missing bounds are in P§10-P§11.

No mathematical machine computation was run. File creation, text extraction,
JSON serialization, exact string comparisons and SHA-256 manifests are
documentary operations only. No bare Python, pharos compute, new actor,
verifier call, Goal/model/account operation or external publication occurred.

The full packet is shared as one GM proof_attempt with exact WHOLE.md
readback. Its receipt, exact comparison and hashes are saved separately
after publication. These records do not turn an author proof into a fact.
The main agent retains the whole-review and sole-gate decision.


<!-- FILE: real_phase_round1/SELF_AUDIT.md -->

# Internal stress tests

This is an author self-audit, not independent verification.

1. The residue sign is R=U_B-U_D. Thus R=-E_BT,
   R_D=+E_D(q_Da), R_B=-E_B(qb), and the mixed optical integral has
   the minus sign -2 gamma Re integral F_Dprime-source conj(F_Bprime-source).
2. The material scalar conormal derivative has -H b q; the density adds
   +H b Phi. Curvature cancels in the phase density but remains in
   the |q|^2 density as -H b |q|^2.
3. All kernels use physical area. Transpose reciprocity is bilinear,
   not a Hermitian self-adjoint outgoing DtN assumption.
4. The optical mean is +Pi for Phi and -Pi for ell_B(R).
   The centered analysis source T-i(Pi/m)q is not a legal real velocity.
5. The normalized density rho moves. A-circ includes -Pi beta_b.
   Its order-one symbol is Phi-2Pi rho, not simply Psi.
6. The mixed field derivative of the independent Eulerian residual is
   zero. Its squared radiation norm has a nonzero cross term; no
   contradiction exists between these two facts.
7. At q=0, rho=beta_b=0. Thus centering cannot remove M at that point.
   At q=T=0 the first local phase derivative vanishes, while the
   constructed mixed coefficient does not.
8. Outer zeros are never assumed to exist on ac6's first output.
   The theorem includes every zero present, and its corresponding
   nonvanishing statement is conditional on choosing such a point.
9. The real outer bumps come from the complete singular-plus-radiative
   kernel argument. The m=0 extension is proved internally. The two
   coefficients in the linear combination are real and have the
   explicit determinant cost P14.
10. The inner bump is physical: a source product P_D(y,x)q_D(x)
    is first shown nonzero. No free complex phase is prescribed.
11. The supported outer bumps vanish near their evaluation point.
    The material surface is stationary there; its conormal can still
    change because the full outgoing solver is nonlocal.
12. The newly selected diagnostic b is not the accepted polynomial f.
    There is no claimed computation of that polynomial's mixed value.
13. Full K_D and the small positive inner scales enter the geometric
    and field costs. A tiny permissible parameter rectangle is not
    an affordable residual correction or a nonstagnating step.
14. The finite-loss inverse is open. Forward one-derivative estimates
    and S15 are not upper price bounds. A master-X residual does not
    by itself pay a near-wall Sobolev trace.
15. Full original residual descent additionally needs the negative
    real pairing in P§11's discussion; phase reduction alone does
    not establish it.
16. No symbolic/numerical computation, new literature theorem, verifier
    call, subagent, Goal change, frozen edit or automatic successor.

<!-- FILE: real_phase_round1/STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closurephase",
  "round": 1,
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "native_first_H": "ac6edaca56e3ddfa",
  "plan_gm": "6069b7878f8c1d53",
  "new_result": "Complete undivided physical phase first/mixed variation; moving optical centering, real adjoint, genuine real supported mixed response and finite legal germ costs.",
  "correction_estimate": "Neither proved nor refuted for the actual frozen full source; finite-loss/price alternatives stated.",
  "new_nonoptical_full_dual_witness": false,
  "mixed_nonvanishing": "Raw at every outer point; centered at any actual q_B zero present. Existence of such zeros on first H is not asserted.",
  "route_worth_continuing": "uncertain",
  "next_step": "Whole review if useful, then an actual strong-source/centered-adjoint estimate or a true separating price witness at the frozen first output.",
  "fact_submit_calls": 0,
  "native_fact_created": false,
  "mathematical_computations": 0,
  "new_actors": 0,
  "goal_changed": false,
  "automatic_successor": false
}


<!-- FILE: real_phase_round1/DEPENDENCY_GRAPH.mmd -->

flowchart TD
 H["ac6: actual frozen positive pair, full observer, strict first margins"] --> F["AUTHOR: actual two-wall material and density derivatives"]
 N["9c: complete inverse, shape, physical kernels and rank"] --> F
 E["edce: complete source and FF4 optical/Green identities"] --> O["AUTHOR: moving optical centering"]
 F --> O
 F --> M["AUTHOR: full mixed density and finite rectangle"]
 E --> M
 N --> K["AUTHOR: real supported nonzero mixed controls"]
 M --> K
 O --> K
 F --> A["AUTHOR: exact centered real adjoint and forward costs"]
 O --> A
 H --> G["AUTHOR: legal finite germs with full inverse/geometry costs"]
 K --> G
 A --> U["OPEN: actual finite-loss affordable correction"]
 G --> U
 U --> V["OPEN: original residual descent, renewal and exact pair"]



