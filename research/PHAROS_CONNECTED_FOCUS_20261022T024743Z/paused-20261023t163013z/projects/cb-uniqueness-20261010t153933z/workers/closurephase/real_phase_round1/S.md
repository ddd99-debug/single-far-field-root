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
