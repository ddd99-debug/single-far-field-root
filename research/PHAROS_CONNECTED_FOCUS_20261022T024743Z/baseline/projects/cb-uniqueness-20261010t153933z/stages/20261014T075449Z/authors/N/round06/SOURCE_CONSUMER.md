# Exact physical consumer of the source/domain theorem

N round04, same activation 20261014T075449Z.
**AUTHOR_UNVERIFIED.** This file explains the one theorem in
STATEMENT.md and PROOF.md; it is not another fact or a pair exclusion.

For the original \(a\)-weighted residual, keep exactly
\[
f_a=a(I-P_a)(p-e_a),\qquad
v_a=R_-f_a,\qquad t_a=\operatorname{Tr}_+v_a.
\]
The actual unit plane, both source conormals \(q,r\), all shell
eigenvalues, the whole \(\mathcal E\), and the actual outgoing inner
Dirichlet correction remain fixed.

The source construction now has a self-contained entrance inside the
same proof: \(e_a\) is unique, \(\psi_a\) is bounded, \(\delta_a^2>0\),
\(F_a(\mathcal E)=0\), and \(F_a\) is one literal functional on all
\(H^1(\Omega)\). The complete positive amplitude measure controls its
variation on every ball. Its actual response is locally
\(h(1+|\log h|)\)-continuous, including the entire outer wall. No source
\(f_\mu\) and no global \(C^1\) claim is used.

The exact optimized leading cost is
\[
\lim_{\varepsilon\downarrow0}\varepsilon
 \min_{z\in\mathcal E}\mathscr E_\varepsilon(v_a+z)
 =\frac\pi4\left[
 \underbrace{\int_{\Gamma_+}|r||t_a|^2}_{B_a}
 +\underbrace{c_{\mathcal R}(v_a)
       -b(v_a)^*G^\dagger b(v_a)}_{D_a}\right].          \tag{1}
\]
Here \(G\) is the full regular-sheet Gram matrix from the theorem.
Its kernel is retained. Equation (1) is proved over actual
\(\varepsilon\)-dependent minimizers; it does not assume that their
coefficients stay bounded.

There are three distinct conditions.

1. \(B_a=0\) is exactly \(t_a=0\) on the entire wall, hence actual
   exterior nonradiation \(\mathcal A_a\equiv0\). Continuity and the
   dense nonzero set of the original \(r\) give the complete-wall
   implication without dividing by \(r\) at its critical zeros.
2. \(D_a=0\) means
   \(\operatorname{Tr}_{\mathcal R}v_a\in
        \operatorname{Tr}_{\mathcal R}\mathcal E\).
   This additional nodal distance is explicit. The proof does not
   derive it from nonradiation. It is automatic if the regular-sheet
   measure is zero.
3. Optimized \(o(1/\varepsilon)\) energy is equivalent to **both**
   conditions above. It is not asserted here. Even if it held, this
   leading-order statement would not give finite unregularized energy.

The earlier logarithmic-control criterion fits exactly the first
condition. With
\[
N_\rho(H)^2=\int a|H|^2+\int\rho|\nabla H|^2,\quad
\mathcal J_a=v_a\nabla\overline U-\overline U\nabla v_a,
\]
the complete source/current functional for real smooth \(H\) vanishing
near the inner wall is
\[
\mathcal L_a(H)=\int Hf_a\overline U+\int\nabla H\cdot\mathcal J_a
              =\int_{\Gamma_+}H\overline r\,t_a.
\]
The current proof reconstructs
\[
|\mathcal L_a(H)|\le C_aN_\rho(H)\ \hbox{for all such }H
 \quad\Longleftrightarrow\quad B_a=0.
\]
Logarithmic collar functions retain any fixed outer trace while their
\(N_\rho\) norm tends to zero. Thus this continuity estimate would
already establish nonradiation; the small norms do not prove the
estimate. No failed small-extension argument is restored.

The actual positive inner-plane calibration remains
\[
\langle q_{v_a},p|_{\Gamma_-}\rangle
                      =\delta_a^2-\mathcal A_a(d).     \tag{2}
\]
If nonradiation were paid, (2) would give the strictly positive real
return \(\delta_a^2\). A separate inequality forcing its real part
to be nonpositive would then contradict the same original source.
The present theorem proves neither that opposite inequality nor the
nonradiation needed to reach this positive-return branch.

The real source/response form remains
\[
Q(v_a)=\operatorname{Re}F_a(v_a)+
 \operatorname{Re}\langle\Lambda_+^{\rm out}t_a,t_a\rangle.
\]
It is the finite difference of two positive regulated terms with
the same leading cost. Their positivity supplies no independent upper
bound. Every lower eigenvalue remains in the signed reduced expansion,
and the full resonant component is selected by the original outgoing
matching equation.

A variational shell shift does not create another response to \(f_a\):
its global zero extension carries
\(q_z\delta_{\Gamma_-}-r_z\delta_{\Gamma_+}\).
Thus neither the fixed-\(H^1\) extension nor the minimization prescribes
new physical data or continues the field through material.

Classification: **necessary source/domain cost and resonance interface**.
It resolves the weak-trace and varying-minimizer issues at the stated
scope. It is not a new source separator or an N exclusion.
General N/X/CB/SC remain independently OPEN.

