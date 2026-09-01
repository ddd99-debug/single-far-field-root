# Lane B — Radon transform of the affine physical cross-wall equation

## Isolated verdict

LANE_B_CLASSIFICATION = CHECKPOINT_NO_NEW_THEOREM

TRANSFORM_STRENGTH = ALGEBRAICALLY_EQUIVALENT_TO_div(1_G_J)=0

This first report was completed without using another lane's conclusion.  The
exact Radon/Fourier-slice system retains both source walls and the unknown
pocket indicator, but creates no new obstruction.  After localization, the
singleton incident atom is no longer a singular spectral atom.

## Statement audit and sign convention

Fix

\[
k>0,\qquad d\in S^2,\qquad p(x)=e^{ikd\cdot x}.
\]

Let \(\nu_D\) point outward from \(D\) into \(X_D\), set
\(q=q_D=\partial_{\nu_D}u_D\), and freeze

\[
\Phi_k^+(z)=\frac{e^{ik|z|}}{4\pi|z|},\qquad
(\Delta+k^2)\Phi_k^+=-\delta.
\]

Write

\[
w=S_{\partial D}q,\qquad
u=u_D=p-w,\qquad
V_{\partial D}q=p|_{\partial D}.
\tag{B1}
\]

For a hypothetical pocket put

\[
\chi=1_G,\qquad
U=E_0(u|_G)=\chi(p-w)\in H_c^1(\mathbb R^3),\qquad U\ne0.
\tag{B2}
\]

No regularity or positive separation is assumed for \(\partial G\).  If
\(\partial G\) is Lipschitz and separated from \(\partial D\), (B2) has the
familiar trace form

\[
\gamma_{\partial G}S_{\partial D}q=p|_{\partial G},
\]

but that extra form is not used in the derivation.

## Both source distributions are retained

Let \(\mu_q=q\,dS_{\partial D}\).  Globally in tempered distributions,

\[
(\Delta+k^2)w=-\mu_q.
\tag{B3}
\]

The zero-extended pocket field is not globally homogeneous.  Define

\[
T_G=(\Delta+k^2)U\in H_c^{-1}(\mathbb R^3),
\qquad
\operatorname{supp}T_G\subset\partial G.
\tag{B4}
\]

For \(C^1\) pocket boundary this specializes to

\[
T_G=-(\partial_{\nu_G}u)\,\delta_{\partial G}.
\tag{B5}
\]

Thus

\[
(k^2-|\xi|^2)\widehat U(\xi)=\widehat T_G(\xi),
\qquad
\widehat U(\xi)=\widehat\chi(\xi-kd)-\widehat{\chi w}(\xi).
\tag{B6}
\]

Because \(U\in H_c^1\),

\[
\nabla U=\chi(\nabla p-\nabla w)\quad\text{a.e.},
\]

with no illicit product involving \(\nabla\chi\).  Hence

\[
K:=J[U]
=\operatorname{Im}(\overline U\nabla U)
=\chi J[u]\in L_c^1(\mathbb R^3;\mathbb R^3).
\tag{B7}
\]

## Exact plane/cross/scattered decomposition

From \(u=p-w\),

\[
\begin{aligned}
J[u]
&=\operatorname{Im}\bigl((\bar p-\bar w)(\nabla p-\nabla w)\bigr)\\
&=\underbrace{kd}_{J_{pp}}
-\underbrace{\operatorname{Im}
 \bigl(\bar p\nabla w+\bar w\nabla p\bigr)}_{J_{ps}\text{ before its sign}}
+\underbrace{\operatorname{Im}(\bar w\nabla w)}_{J_{ss}}.
\end{aligned}
\tag{B8}
\]

For \(e\in S^2\), put \(\alpha=e\cdot d\).  Since
\(\partial_ep=ik\alpha p\),

\[
e\cdot J[u]
=k\alpha
-\operatorname{Im}(\bar p\,\partial_e w)
-k\alpha\operatorname{Re}(\bar w p)
+\operatorname{Im}(\bar w\,\partial_e w).
\tag{B9}
\]

The sign is checked on a regular pocket wall: when \(w=p\), all four terms
cancel pointwise.

## Physical-space Radon identity

For \(f\in L^1(\mathbb R^3)\), define

\[
R_ef(t)=\int_{\{e\cdot x=t\}}f(x)\,d\mathcal H^2(x).
\]

For almost every \(t\), let

\[
\begin{aligned}
A_e(t)&=R_e\chi(t),\\
B_e(t)&=R_e(\chi\bar p\,\partial_e w)(t),\\
C_e(t)&=R_e(\chi\bar w p)(t),\\
H_e(t)&=R_e(\chi\bar w\,\partial_e w)(t).
\end{aligned}
\tag{B10}
\]

These quantities belong to \(L_c^1(\mathbb R_t)\).  The repaired B1 identity
becomes exactly

\[
\boxed{
k\alpha A_e(t)
-\operatorname{Im}B_e(t)
-k\alpha\operatorname{Re}C_e(t)
+\operatorname{Im}H_e(t)=0
}
\quad\text{for a.e. }t.
\tag{B11}
\]

This separates the plane-plane term, both plane-scattered terms, the
scattered-scattered current, the unknown indicator in every term, and the
boundary density through \(w=S_{\partial D}q\).

The rigorous derivation is short.  The weak Helmholtz equation gives

\[
\operatorname{div}K=0\quad\text{in }\mathcal D'(\mathbb R^3).
\tag{B12}
\]

For \(\psi\in C_c^\infty(\mathbb R)\), a transverse cutoff that equals one
on \(\operatorname{supp}K\) justifies the test
\(\psi(e\cdot x)\).  Coarea gives

\[
\int_{\mathbb R}R_e(e\cdot K)(t)\psi'(t)\,dt=0.
\]

The sliced flux is an \(L_c^1\) distribution with derivative zero, so it is
zero.  Expanding it by (B9) proves (B11).  No normal trace or
finite-perimeter derivative of \(\chi\) appears.

## Exact \(q\)-resolved Fourier-slice system

Use

\[
\widehat f(\xi)=\int_{\mathbb R^3}e^{-i\xi\cdot x}f(x)\,dx,
\qquad
\mathcal F_tg(\sigma)=\int_{\mathbb R}e^{-i\sigma t}g(t)\,dt.
\]

Fubini gives

\[
\mathcal F_t(R_ef)(\sigma)=\widehat f(\sigma e).
\tag{B13}
\]

For a transformed quantity \(Z_e\), define

\[
Z_e^\#(\sigma)=\overline{Z_e(-\sigma)}.
\]

This involution cannot be omitted:

\[
\mathcal F_t(\operatorname{Im}g)
=\frac{\widehat g-\widehat g^\#}{2i},
\qquad
\mathcal F_t(\operatorname{Re}g)
=\frac{\widehat g+\widehat g^\#}{2}.
\tag{B14}
\]

Define

\[
\begin{aligned}
\mathsf B_e(\sigma)
&=\int_{\partial D}q(y)
 \int_{\mathbb R^3}\chi(x)e^{-i(\sigma e+kd)\cdot x}
 \partial_{e,x}\Phi_k^+(x-y)\,dx\,dS_y,\\
\mathsf C_e(\sigma)
&=\int_{\partial D}\bar q(y)
 \int_{\mathbb R^3}\chi(x)e^{-i(\sigma e-kd)\cdot x}
 \overline{\Phi_k^+(x-y)}\,dx\,dS_y,\\
\mathsf H_e(\sigma)
&=\iint_{\partial D\times\partial D}\bar q(y)q(z)
 \int_{\mathbb R^3}\chi(x)e^{-i\sigma e\cdot x}
 \overline{\Phi_k^+(x-y)}
 \partial_{e,x}\Phi_k^+(x-z)\,dx\,dS_y\,dS_z.
\end{aligned}
\tag{B15}
\]

Then

\[
\boxed{
\begin{aligned}
0={}&k\alpha\,\widehat\chi(\sigma e)
-\frac{\mathsf B_e(\sigma)-\mathsf B_e^\#(\sigma)}{2i}\\
&-\frac{k\alpha}{2}
 \bigl(\mathsf C_e(\sigma)+\mathsf C_e^\#(\sigma)\bigr)
+\frac{\mathsf H_e(\sigma)-\mathsf H_e^\#(\sigma)}{2i}.
\end{aligned}}
\tag{B16}
\]

This holds for every \(e\in S^2\) and every real \(\sigma\).  The complete
coupled system is (B1), (B2), and (B16), with \(\chi=1_G\).

Smoothness of \(D\) gives smooth \(q\).  In local surface coordinates,

\[
\int_{\partial D}|\Phi_k^+(x-y)|\,dS_y\le C,
\]

and

\[
\int_{\partial D}|\nabla_x\Phi_k^+(x-y)|\,dS_y
\le C\bigl(1+|\log\operatorname{dist}(x,\partial D)|\bigr).
\]

The logarithm is locally integrable.  Thus the \(x,y,z\) changes of order in
(B15) are justified even when \(\operatorname{dist}(G,\partial D)=0\).

## Equivalence theorem

### Statement

For every \(K\in L_c^1(\mathbb R^3;\mathbb R^3)\), the following are
equivalent:

1. \(\operatorname{div}K=0\) in distributions;
2. \(R_e(e\cdot K)=0\) almost everywhere for every \(e\in S^2\);
3. \(e\cdot\widehat K(\sigma e)=0\) for every
   \(e\in S^2,\sigma\in\mathbb R\).

### Proof

The implication 1 to 2 is the coarea argument above.  The implication 2 to 3
is (B13).  For 3 to 1, given \(\xi\ne0\), take
\(e=\xi/|\xi|\) and \(\sigma=|\xi|\).  Then

\[
\xi\cdot\widehat K(\xi)
=|\xi|e\cdot\widehat K(|\xi|e)=0.
\]

The Fourier symbol of divergence vanishes automatically at \(\xi=0\).
Therefore \(\widehat{\operatorname{div}K}=0\), proving 1.

For \(K=\chi J[u]\), the all-direction Radon system (B11), the transform
(B16), and the longitudinal moments are therefore algebraically equivalent
to frozen current conservation.  The single family \(e=d\) is weaker; the
complete family is exactly equivalent.

## Singleton atom audit

The coefficient-one incidence remains

\[
p(x)=\int_{S^2}e^{ik\theta\cdot x}\,d\delta_d(\theta),
\qquad
\widehat p=(2\pi)^3\delta_{kd}.
\tag{B17}
\]

It is never replaced by an \(L^2\) Herglotz density, and no square of a delta
distribution is formed.  For the uncut single layer,

\[
\widehat w(\xi)
=\frac{\widehat{\mu_q}(\xi)}{|\xi|^2-k^2-i0},
\qquad
(u^s)^\infty(\widehat x)
=-\frac1{4\pi}\widehat{\mu_q}(k\widehat x),
\tag{B18}
\]

where \(\widehat{\mu_q}\) is entire.  In the uncut linear representation the
analytic shell density cannot become \(\delta_{kd}\).

That support separation does not survive B1's unknown cutoff:

\[
\widehat{\chi p}(\xi)=\widehat\chi(\xi-kd),
\qquad
\widehat{\chi J_{pp}}(\xi)=kd\,\widehat\chi(\xi).
\tag{B19}
\]

Since \(G\) is bounded, these are ordinary entire functions.  Every cross
and scattered-scattered term in (B16) is likewise the Fourier transform of a
compactly supported \(L^1\) function.  The scattered terms also contain the
full near field, not only the analytic far-field density.

Therefore the singleton incoming atom produces no uncancellable atom in the
transformed B1 identity.

## Hostile checks

1. The delta incidence is retained exactly in (B17)--(B19).
2. The obstacle source \(\mu_q\) and pocket source \(T_G\) remain in
   (B3)--(B6); no source wall is crossed analytically.
3. The unknown \(\chi\) appears in every kernel in (B15); no division or
   deconvolution by \(\widehat\chi\) is attempted.
4. No homogeneous Fredholm kernel is used to decide an affine range.  If
   \(q_0\in\ker V_{\partial D}\), exterior uniqueness gives
   \(S_{\partial D}q_0=0\) in \(X_D\), so every form on \(G\) is unchanged by
   \(q\mapsto q+q_0\).
5. At \(\sigma=0\), (B16) is the frozen total-current integral.
6. If \(e\perp d\), the plane-plane term vanishes and a valid
   cross/scattered balance remains; no contradiction follows.
7. Current products are formed in physical space before transformation, so
   no product of shell distributions is invoked.

## Three proof plans and verifier

1. Physical-space expansion plus coarea succeeds, but only gives (B11).
2. Fourier-slice support separation fails because (B19) smears the atom by
   the unknown cutoff.
3. Eliminating \(q\) using \(Vq=p\) fails at the second affine range
   condition; a homogeneous Fredholm kernel cannot decide it.

ADVERSARIAL_VERIFIER = ACCEPT_FOR_IDENTITIES_AND_EQUIVALENCE

ADVERSARIAL_VERIFIER = REJECT_FOR_ANY_CLAIM_THAT_G_IS_EMPTY

## Lane conclusion

The \(q\)-expanded identity is a useful explicit presentation of B1, not a
new theorem.  The first missing non-tautological input is an affine,
radiation-aware coercivity or range-exclusion theorem that uses

\[
V_{\partial D}q=p|_{\partial D}
\]

to prove that the \(q\)-dependent terms in (B16) cannot cancel
\(k(e\cdot d)\widehat\chi(\sigma e)\) for every nonzero admissible
\(\chi\).  Far-field analyticity, Radon conservation, and Fredholm kernels do
not provide it.

LANE_B_FINAL = CHECKPOINT_NO_NEW_THEOREM

FIRST_MISSING_INPUT = COEFFICIENT_ONE_AFFINE_RANGE_EXCLUSION_AFTER_UNKNOWN_CUTOFF
