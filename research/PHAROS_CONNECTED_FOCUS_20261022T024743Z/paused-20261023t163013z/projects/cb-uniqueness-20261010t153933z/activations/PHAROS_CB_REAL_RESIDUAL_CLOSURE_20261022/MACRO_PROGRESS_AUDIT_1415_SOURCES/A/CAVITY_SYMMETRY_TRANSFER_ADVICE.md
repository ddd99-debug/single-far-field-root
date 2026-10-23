**ADVICE_ONLY — symmetry transfer under ordinary outer motion.** Native helper sub78, 2026-10-23. No submission, new actor, Goal change, or mathematical computation. New deductions below require worker reconstruction and verification.

**Verdict:** R47's exact rotational contradiction does **not** transfer to the accepted nonaxisymmetric outer motion. A bounded-field version has a defensible compactness route, but no presently justified positive floor covers the first-H displacement or its full moving class. The full-source argument below proposes zero unrestricted complex inner-trace distance in the master norm; this new deduction remains ADVICE. Exact nonmembership and a positive approximation floor must remain separate.

I read the complete R47 S/P/RESULT, native ac6edaca56e3ddfa S/P, and native b0d83d237e1e7fff S/P. This is an architectural review, not an independent acceptance of R47's entire physical-realization proof. [The reading and hash ledger](CAVITY_SYMMETRY_TRANSFER_READ_LEDGER.md) states all additional scopes and omissions.

1. **Where symmetry carries the contradiction.** R47 P1–P3 construct an AUTHOR continuation $W_3$ on $G_{3/k}$; accepted b0 reaches only $G_{237/(50k)}$. The latter misses the reference cavity and cannot replace the new depth. R47 P4 assumes a continuation $H$ on the actual connected fluid, containing $K_*=B_{4/k}(x_0)$, with exterior-connected overlap through $G_{3/k}$. For $J=x_1\partial_{x_2}-x_2\partial_{x_1}$, commutation with Helmholtz and **exact** exterior symmetry give $JH=0$ throughout that fluid. The cavity restriction therefore fills the whole $C_{4/k}$. Agreement with $W_3$ on the connected annulus $3/k<r<4/k$ gives an entire field. Its entire outgoing scattered part vanishes, contradicting the original zero wall and nowhere-zero incident plane.

   This identifies no singular point or singular core circle. R47's new radial initial design pays access at one positive $h$; it is not the frozen ac6 design. Its dipping-route example correctly prevents inferring access from connected fluid alone.

2. **The exact defect for the actual accepted profile.** Write $B_a=B_{af}$, $Y_a=Y_0+af\nu_0$, $U_a=U_{B_a}$, and $q_a=\partial_{\nu_a}U_a$, using ac6's once-selected real finite Fourier polynomial. Its proof §4 retains only odd azimuthal frequencies, so $f\ne0$ and $\partial_\phi f\not\equiv0$. At the actual moving wall,

   \[
   \partial_\phi Y_a=J(Y_a)+a(\partial_\phi f)\nu_0,
   \qquad J(Y_a)\cdot\nu_a=-a(\partial_\phi f)(\nu_0\cdot\nu_a).
   \]

   Consequently, with the complete outgoing solver,

   \[
   (\Delta+k^2)JU_a=0,\qquad
   JU_a|_{\partial B_a}=-a q_a(\nu_0\cdot\nu_a)\partial_\phi f,
   \qquad
   JU_a=-aE_{B_a}^+\!\left[q_a(\nu_0\cdot\nu_a)\partial_\phi f\right].
   \tag{1}
   \]

   Here $J(Y_a)$ denotes the rotation vector $e_3\times Y_a$, and $Jp=0$, so $JU_a$ is outgoing. Reference factors in (1) are transported to the moving wall by $Y_a$; $q_a$ is the actual current conormal. For a general graph height $b$, replace $a\partial_\phi f$ by $\partial_\phi b$. The boundary product in (1) is not identically zero for $a\ne0$: the normal dot product stays positive, $\partial_\phi f\ne0$ on an open patch, and $q_a$ cannot vanish on that whole patch without zero Cauchy data forcing $U_a=0$. Hence the homogeneous PDE has a nonzero boundary defect. Smallness is not zero.

   The half-turn supplies only $U_a\circ T=U_{-a}$, since $T B_a=B_{-a}$; it is not a symmetry of a fixed nonzero $a$. A finite Fourier **shape** does not truncate the actual response's angular modes.

3. **Changing coordinates or gluing does not remove the defect.** For $u_a=U_a\circ\Psi_a$ and ac6's full pulled operator
   $L_a=\operatorname{div}(M_a\nabla\cdot)+k^2j_a$,

   \[
   L_a(Ju_a)=[L_a,J]u_a,\qquad Ju_a|_{\Sigma}=0.
   \tag{2}
   \]

   The old tangential generator now has a volume forcing. In physical cylindrical coordinates, $v=\sqrt\rho\,H$ instead satisfies

   \[
   [\partial_\rho^2+\partial_z^2+k^2+(4\rho^2)^{-1}]v
       =-\rho^{-2}\partial_\phi^2v.
   \tag{3}
   \]

   Thus rotating the single meridian slice $H(\rho,0,z)$ produces a forced core field, not R47's homogeneous core. On a cavity azimuthal arc its mismatch is exactly the integral of $JH$. Rotated pieces need not agree on overlaps. A cutoff gluing of two homogeneous pieces $v_1,v_2$ adds
   $2\nabla\chi\cdot\nabla(v_1-v_2)+(\Delta\chi)(v_1-v_2)$.
   An entire *forced* outgoing field need not vanish.

   The complete source identity makes this explicit. With physical zero extension,

   \[
   (\Delta+k^2)\widetilde U_a=q_a\delta_{\partial B_a},\qquad
   (\Delta+k^2)J\widetilde U_a=J(q_a\delta_{\partial B_a}).
   \tag{4}
   \]

   Native edce supplies the complete surface source, including its area and geometry; it cannot be replaced by presumed core singularities. Equally, a proposed subtraction $H-H_0$ already assumes the unavailable continuation $H_0$. Subtracting $W_3$ works only on its paid overlap, not in the cavity core.

4. **Local symmetry and analytic uniqueness do not repair this.** If a hypothetical $H_a$ were exactly axisymmetric on even one nonempty open cavity patch, $JH_a=0$ would propagate through the connected fluid and contradict (1). Analyticity propagates an identity already known; it does not turn approximate symmetry into exact symmetry or guarantee existence of continuation through missing material. No alternative commuting Euclidean symmetry of this actual family has been supplied.

   Even successful moving-$B$ continuation on $G_{3/k}$ would leave the core-filling step unpaid. This distinguishes the present obstruction from closuredeep's constructive task. The imported [Savina Theorem 3.1](https://arxiv.org/pdf/1009.1262v1) is a two-dimensional reflection formula with its integral term; it supplies no three-dimensional perturbative core-filling theorem.

5. **A precise bounded version worth a worker, only with an actual budget.** The following is a proposed consequence of R47, not a fact. Freeze its radial design at positive $h$. Choose a fixed smooth connected fluid domain $\mathcal O\subset G_{D_h}$, equal to full space outside $|x|=44/k$, containing $\overline K_*$, all $G_{8/k}$, and a positive-width version of its access path in $G_{3/k}$. Such a choice uses its strict cavity and channel clearances. R47 P4 applies on this domain without any artificial wall boundary condition.

   For a declared finite $M$, let $\mathcal H_M$ contain all Helmholtz solutions $H$ on $\mathcal O$, with $H-p$ outgoing and
   $\|H\|_{H^1(\mathcal O\cap B_{54/k})}\le M$.
   For $a$ in the paid small outer chart, the candidate is

   \[
   d_M:=\inf_{H\in\mathcal H_M}
        \|\operatorname{Obs}(H-U_0)\|_X>0,
   \qquad
   \inf_{H\in\mathcal H_M}\|\operatorname{Obs}(H-U_a)\|_X
        \ge d_M-C_B|a|.
   \tag{5}
   \]

   For a nonempty class, positivity follows by contradiction: bounded $H^1$ sequences have a weak limit; interior elliptic estimates give strong convergence on the observation annulus and an enclosing sphere. The full outgoing sphere map gives convergence of the FF4 component and preserves the outgoing condition. Zero limiting observation identifies the limit with $U_0$ on the exterior, contradicting R47's cavity argument. The second inequality is ordinary forward continuity, available for this outer profile from ac6 §5. Thus $|a|<d_M/(2C_B)$ yields a genuine bounded-class floor. Possible exact extensions as $a\to0$ must escape every such uniform field bound.

   This is not yet a usable exclusion: $d_M$'s size is unknown. A worker would need a lower certificate compared with the actual displacement budget, a common preserved cavity/corridor, and a complete physical field bound for every admitted inner state. A full inverse bound can pay the field bound after all pullback constants are included; the resonant $h$-dependence remains. Merely proving another existential $d_M>0$ does not settle first H or renewal.

6. **Why no unrestricted master-norm floor follows, even at $a=0$.** Here is a separate checkable ADVICE deduction using the full source. Fix any such $D_h$, put $K_Dg=\operatorname{Obs}E_D^+g$, $g\in H^s(\partial D;\mathbb C)$, and $R_a=\operatorname{Obs}(U_a-U_D)$. Then

   \[
   R_a\in\overline{\operatorname{Ran}K_D}^{X},\qquad
   \inf_g\|R_a-K_Dg\|_X=0.
   \tag{6}
   \]

   Indeed let a continuous complex functional $\lambda$ annihilate that range. For every $y\in D$, the outgoing point kernel $\Phi_k(\cdot-y)$ has smooth complete trace on $\partial D$, so $\lambda(\operatorname{Obs}\Phi_y)=0$. This expression is analytic in $y$ throughout $|y|<50/k$, since both fixed observers are separated from these sources. Analytic uniqueness makes it zero throughout that ball. It therefore annihilates the **entire actual** source integrals
   $R_a=-\int_{\partial B_a}q_a\operatorname{Obs}\Phi_y\,dS+\int_{\partial D}q_D\operatorname{Obs}\Phi_y\,dS$.
   Hahn–Banach gives (6). These kernels are mathematical tests, not additional physical illuminations or realizable real controls.

   With a bound $\|g\|_{H^s}\le N$, the separated observation operator is compact. R47's exact nonmembership would then give a positive bounded-control distance, stable under sufficiently small outer motion, but that distance tends to zero as $N\to\infty$. This explains both the opportunity and the necessary budget in (5).

**Decision for main:** retain R47 as an exact symmetry-dependent AUTHOR obstruction for its paid accessible geometry. Do not transfer it to ac6's frozen routes or moving class. If pursuing stability, assign only the actual bounded-field gap and budget comparison in (5), with R47 reconstructed or accepted first. The existing ac6 finite-step lower estimate $e_+\ge47e_0/64$ (P §7.1) is compatible with its fixed-factor descent; it is not a cavity floor or an unlimited-iteration obstruction. No new lower bound covering ordinary coupled wall motion has been established here.
