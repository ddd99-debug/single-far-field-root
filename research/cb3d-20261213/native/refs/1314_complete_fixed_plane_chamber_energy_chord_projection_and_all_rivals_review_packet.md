# Scattered energy and longitudinal oscillation in the bounded chambers of a single physical plane

## Statement

Fix \(k>0,d\in S^2,\ p=e^{ikd\cdot x}\) with coefficient one. For an original smooth bounded three-dimensional sound-soft solid \(A\) write \(G=\mathbb R^3\setminus\bar A,\ U=p+s\), where \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\) is the actual outgoing field. The material, its entire compact embedded one-sided smooth wall and its own exterior are connected. No assumption is made on genus or on joint-fluid pockets of any comparison. Let \(T\) be the union of the bounded connected components of \(\{U\ne0\}\) in \(G\). Write \(m_k=8\pi^4/(3k^3)\).

For each such component \(\Omega\), and each complex scalar \(c\),
\[
 \int_\Omega |1-c\,\bar p U|^2\,dx\ \ge\ {|\Omega|\over 1+\eta_\Omega}
              >\tfrac12|\Omega|,\qquad
 \eta_\Omega=\max_{0\ne v\in E_\Omega}
       {\|\partial_d v\|_2^2\over k^2\|v\|_2^2}<1,                     \tag{1}
\]
where \(E_\Omega=\ker(-\Delta_\Omega^D-k^2)\) is complexified. In particular, the measured-plane scattered field itself satisfies \(\int_\Omega |s|^2>|\Omega|/2\). If an open bounded planar set \(P\subset d^\perp\) contains \(\pi_d\bar\Omega\), one may use \(\eta_\Omega\le1-\lambda_1^D(P)/k^2\). For a nonempty chamber the latter quantity is positive.

There is a spatially resolved version of (1). Slice \(\Omega\) by lines parallel to \(d\). Each open interval \(I\) of a slice is treated separately, even when other intervals on the same line belong to the same chamber. Let \(\langle w\rangle_I\) be the ordinary interval average and \(w=\bar p U=1+\bar p s\). For \(I_x\) the interval containing \(x\) and \(\eta_U=\|\partial_d U\|_{L^2(\Omega)}^2/(k^2\|U\|_{L^2(\Omega)}^2)\), one has
\[
 \int_\Omega |\langle w\rangle_{I_x}|^2\,dx
 \ \le\ \eta_U\int_\Omega |w(x)-\langle w\rangle_{I_x}|^2\,dx .         \tag{2}
\]
In particular
\[
 \int_\Omega {1\over |I_x|}\int_{I_x}
 \big|(\bar p s)(x)-(\bar p s)(y)\big|^2\,d\ell(y)\,dx
 \ \ge\ {2\over 1+\eta_U}\int_\Omega |U|^2\,dx .                       \tag{3}
\]
The one-dimensional oscillations on the left use values of the scattered field alone. They ignore any constant on an individual incident chord.

At the fixed experiment, set
\[
 M(A;k,d)=\inf_{\substack{c\in\mathbb C\\ |1-c|^2<t<1/2}}
  {1\over 1/2-t}\int_G\big(|1-c\,\bar p U|^2-t\big)_+\,dx .           \tag{4}
\]
Every integral has bounded spatial support. The observable is determined by the reference and its single complete column, equivalently by solving its single forward problem. Then
\[
   m_k\,\#\{\text{bounded nonzero components}\}\ \le |T|\le M(A;k,d).
                                                                         \tag{5}
\]
In particular, up to sets of three-dimensional measure zero, the union of the parts outside \(\bar A\) of **all** original realizers of this column is contained in \(T\). If \(M(A;k,d)<m_k\), no distinct rival has material outside \(\bar A\), and every distinct rival satisfies \(\bar B\subset A\) with positive clearance. The reference is consequently identified against **all** original competitors whenever in addition one of the following holds: its wall has a nonanalytic germ, \(|A|<m_k\), or the third Dirichlet eigenvalue of its material satisfies \(\lambda_3^D(A)>k^2\). The nested alternatives can also be checked independently. One entirely scalar sufficient test for the absence of a protrusion is
\[
 \sup_{\tau>0}\ \tau\,|\{x\in G: |s(x)|>\tau\}|^{1/3}
                         <m_k^{1/3}/\sqrt6 .                            \tag{6}
\]
It uses the scale-invariant quantity obtained upon multiplying the left side by \(k\). No derivatives of the near or far field enter (1), (3) on its left, (4), or (6), apart from the optional sharper constants.

## Proof

**Physical entrance.** The total is analytic and nontrivial in the connected fluid and is smooth up to its own wall. It has no real zeros outside some ball since \(|p|=1\) and \(s=O(1/|x|)\) uniformly. There is exactly one unbounded nonzero component. Every other such component lies in that ball. Real and imaginary parts of \(U|_\Omega\) are Dirichlet eigenfunctions on \(\Omega\). To see the zero trace without regularity of the zero set, each part is continuous to its boundary and vanishes there, including on any physical wall. Truncate that real part to \(\operatorname{sgn}(v)(|v|-\epsilon)_+\) inside \(\Omega\). The truncated function has compact support inside \(\Omega\), belongs to \(H^1_0(\Omega)\), and approaches \(v\) in \(H^1(\Omega)\), since its gradient agrees off the small-level set and \(\nabla v=0\) almost everywhere on \(\{v=0\}\). Interior smoothing justifies the compact-support assertion. The same argument applies to the imaginary part. Their restrictions are linearly independent over the reals: a vanishing real quadrature on \(\Omega\) would vanish in all of \(G\) by unique continuation, contradicting the two real phases of the prescribed unit plane at infinity. Any bounded open set has compact Dirichlet resolvent by zero extension to an enclosing cube.

A real linear combination of the two nonzero modes is orthogonal to the positive first eigenfunction of the connected domain. It changes sign. Its two sign parts have Rayleigh quotient \(k^2\) on their nonzero sets by testing the weak equation with the sign part. The Faber--Krahn inequality in three dimensions with first ball eigenvalue \(\pi^2/R^2\) gives volume at least \(|B_{\pi/k}|\) for each part, and hence \(|\Omega|\ge m_k\). One can apply the inequality by rearrangement of each zero-extended sign part without any smooth-domain approximation of the sign sets. The source papers in the packet include the prior equivalent two-nodal-domain bound.

**Plane profiles on individual chords.** In fact let \(\Omega\) be any bounded open set with nonzero eigenspace \(E=\ker(-\Delta_\Omega^D-k^2)\). Work in \(L^2(\Omega)\) with inner product conjugate-linear in its first slot. For \(v\in E\), put \(Lv=-i\partial_d v/k\). For \(g,v\in E\) one has \(\langle g,Lv\rangle=0\). Multiplication by \(d\cdot x\) preserves \(H^1_0(\Omega)\), with distributional Laplacian satisfying
\[
 (-\Delta-k^2)((d\cdot x)v)=-2\partial_d v\in L^2(\Omega).
\]
It therefore belongs to the domain of the Dirichlet Laplacian and testing by \(g\) gives the identity. This zero-momentum calculation is explicitly present in the earlier proof H1, Section 7.3, enclosing git blob 80fe6fdb44fa003adb3bc7029a19ff6a1a563245. There it gives a gap involving both the scattered field and its directional derivative. The next projection is the additional step.

Let \(\mathcal L\) consist of all square integrable functions of the form \(p(x)a_I\) on almost every component interval \(I\) of the slices by \(d\); \(a_I\) may depend measurably on the transverse point and the component. Its orthogonal projection \(Q\) is \(Qf(x)=p(x)\langle\bar p f\rangle_{I_x}\). For measurability the two endpoints of \(I_x\) are Borel functions of \(x\in\Omega\): the condition that a positive-length closed line segment from \(x\) is contained in the open set can be tested by positive distance from the closed complement. The interval integrals are thus measurable by Fubini. On every slice this is the orthogonal projection onto the direct sum of the one-dimensional constant profiles after demodulation. Integrating these identities gives \(Q^*=Q=Q^2\) on \(L^2(\Omega)\), so its range is closed.

Integration by parts on the intervals gives
\[
                          Q Lv=Qv,\qquad v\in E .                        \tag{7}
\]
For precision this holds for every \(v\in H^1_0(\Omega)\). For \(C_c^\infty(\Omega)\) the endpoint terms in \(\int_I \bar p\,\partial_d v=ik\int_I\bar p v\) vanish on each interval, regardless of how an irregular boundary meets the line. Then approximate in \(H^1_0(\Omega)\) using the bounded projection \(Q\); thus no slicing assertion about traces at capacity-zero endpoints is needed.

For nonzero \(v\in E\) write \(\eta_v=\|Lv\|^2/\|v\|^2\). It lies strictly between zero and one. The energy identity gives \(\|\nabla v\|^2=k^2\|v\|^2\); equality at the upper endpoint would make both transverse distributional derivatives zero after zero extension to \(\mathbb R^3\). Such an \(L^2\) function must vanish (e.g. by its Fourier transform). The same argument with the longitudinal derivative rules out zero. Compactness of the finite-dimensional unit sphere gives \(\eta_\Omega<1\). Applying the two-dimensional Dirichlet Poincaré inequality to the zero extension on the slices normal to \(d\) gives the bound using \(P\), first for compactly supported smooth approximants.

Since \(Q(v-Lv)=0\), the line spanned by \(v-Lv\) is orthogonal to \(\mathcal L\). By the exact momentum identity \(v\perp Lv\); hence
\[
 \|Qv\|^2\le\|v\|^2-
       {|\langle v-Lv,v\rangle|^2\over\|v-Lv\|^2}
        ={\eta_v\over 1+\eta_v}\|v\|^2 .                               \tag{8}
\]
Writing \(\|v\|^2=\|Qv\|^2+\|(I-Q)v\|^2\) proves (2) for \(v=U|_\Omega\). On each interval the mean squared pairwise difference is twice the variance. Adding the constant 1 to \(\bar p s\) leaves the variance unchanged, proving (3).

There is also a reciprocal bound on approximating any \(g\in\mathcal L\) by chamber modes. Duality of orthogonal projections, or
\[
 \|P_E g\|=\sup_{v\in E,\,\|v\|=1}|\langle Qv,g\rangle|
       \le \sqrt{\eta_\Omega/(1+\eta_\Omega)}\,\|g\|,
\]
gives \(\operatorname{dist}(g,E)^2\ge\|g\|^2/(1+\eta_\Omega)\). Each chord can carry its own unrelated complex amplitude. Taking \(g=p,\ v=cU\) gives (1), including \(c=1\). The strict comparison with \(1/2\) uses boundedness in the transverse directions, not convexity of any wall.

**All rival chambers at the fixed experiment.** For any distinct original \(B\), let \(E_\infty\) be the unbounded common fluid. The true fields agree there by Rellich and continuation. The portion of its boundary inside \(G\) belongs to the complete smooth wall of \(B\), where \(U=0\) by the trace from \(E_\infty\). A path in the unbounded nonzero component of \(G\) joins any of its points to the far exterior without ever meeting this boundary, hence this whole component lies in \(E_\infty\). Consequently \(B\cap (G\cap\{U\ne0\})\subset T\), simultaneously for every competitor. The possible omitted set is a subset of the single fixed analytic zero set \(\{U=0\}\) in \(G\), of three-dimensional measure zero; uncountable unions introduce no new exceptional points. If \(B\) has any material outside \(\bar A\), this gives a nonempty bounded component with the volume lower bound above. This argument never identifies the fields inside a hidden joint pocket.

For each admissible \(c,t\), the integrand in (4) vanishes far out since \(\bar p U\to1\). Applying (1) on the disjoint bounded components and discarding only negative contributions bounds its integral from below by \((1/2-t)|T|\). There are finitely many bounded components by their minimum volume in the common enclosing ball. This proves (5). For (6) let \(K=\sup_{\tau>0}\tau|\{|s|>\tau\}|^{1/3}\). The distribution function on a set of volume \(v\) is at most \(\min(v,K^3/\tau^3)\); integrating \(2\tau\) times this bound below and above \(\tau=K/v^{1/3}\) gives \(\int_\Omega |s|^2\le3 K^2 v^{1/3}\). If \(\Omega\) exists, (1) forces \(K>v^{1/3}/\sqrt6\). Finiteness of \(K\) follows also directly from smooth bounded near field and outgoing \(1/r\) decay.

If all material of \(B\) lies in \(\bar A\), regular openness gives \(B\subset A\). At a nested tangency the two smooth outward normals agree; the original exposed-contact theorem in the packet forces the complete oriented connected boundaries, hence the materials, to coincide. In a strict inclusion \(\bar B\subset A\) the \(B\)-total is analytic through the outer wall. Every smooth wall germ contained in the zero set of a nontrivial real analytic Helmholtz quadrature is real analytic there, as established by the attached original exposed-wall theorem (one can also use smooth subanalytic hypersurface regularity on the local zero branches). Thus even one nonanalytic germ excludes this alternative. The shell inside \(A\) has an independent pair of real Dirichlet modes on a bounded nonzero component of its physical \(B\)-field: it has a nonzero point, its enclosing true wall is zero, and such a component cannot cross that wall. Its volume is already at least \(m_k\). Its positive first mode has eigenvalue strictly less than \(k^2\) by simplicity on the connected component. Together with the two physical modes this gives a three-dimensional subspace of \(H^1_0(A)\) with Rayleigh quotients at most \(k^2\) by zero extension. This proves the remaining alternatives.

## Comparison with the archive

The archived H1 inequality contains \(\|s\|_{L^2(W)}+k^{-1}\|(\partial_d-ik)s\|_{L^2(W)}\); it cannot directly supply a lower bound on its first term. The phase-current volume test uses the true current, normalized phase and a nonlocal vorticity integral and allows large invariant tori even for identifiable references. Here (7) holds on every individual interval of every incident slice, and its orthogonality with the stationary eigenspace gives a derivative-free scalar energy gap and the raywise variance of the actual scattered wave. These are necessary conditions on fixed, unperturbed obstacles. The possibility of a pair satisfying them remains open.



# Complete earlier H1, git blob 80fe6fdb44fa003adb3bc7029a19ff6a1a563245

# H1 — C043 weighted-cutoff source debt and a finite complete-source uniqueness criterion

**Status:** one complete UNVERIFIED helper candidate. No fact_submit, no accepted-fact claim, no descendants. The first localization formula was saved at 03:18:42 UTC, before this integrated body. Sections 2–6 compute the first exact coefficient preventing the specific substitution of vanishing field-weighted cutoff energy for C043's unweighted test-recovery estimate. Section 7 repairs that interface with an explicit finite whole-source sufficient uniqueness criterion and a complete original-competitor consumer. It does **not** prohibit different source-weighted arguments or establish general uniqueness. Work after the former cutoff follows the recorded latest human cancellation in H1/FOLLOWUP.md.

## 1. Question, fixed source and the C043 interface

Fix k>0, d∈S² and p(x)=exp(ik d·x), with coefficient exactly one. Let D be any nonempty admissible smooth obstacle, with its complete own exterior G connected, ν pointing from material to fluid, actual total field U=p+s, complete zero wall Γ, and q=∂νU. Let u be U extended by zero in D. Put L=Δ+k². The accepted source convention is

    Lu=μ,  μ=q δΓ,
    s=-S_k q in G,   S_k q=p in D,
    F(ω)=-∫Γ exp(-ikω·y)q(y)dS.                         (1.1)

No freely chosen density, extra illumination, or interior inverse is used. Source (1.1), smoothness at the complete wall and the optical identity below are accepted statement components of edce6d1507222d53; its relevant actual proof sections were read. The original C043 phase031 S/P was read in full, including foundation F and §§1–7, as historical carrying literature, not reclassified as a new native fact.

C043 proves small-capacity reference uniqueness by the following specific mechanism: an **unweighted** H¹-small cutoff gives recovery of every ambient H¹ test; this yields a uniform outgoing variational inverse; the actual coefficient-one total field approaches p; a complete second zero wall forces a nonzero compact restriction and contradicts the unnormalized plane gap. Its cutoff is small as a multiplication error on arbitrary tests, not merely on U.

The proposed replacement studied here is the natural actual-field energy

    E_U(η)=∫G |U|²|∇η|²,

for cutoffs η equal to one at the whole original wall. We compute both this cost and the **entire** commutator source it leaves.

## 2. Precise candidate proposition

Choose once and for all a real χ∈C∞([0,∞)), 0≤χ≤1, equal to one near 0 and zero for y≥1. For each fixed D, take ε smaller than its tubular radius. Set ηε=1 throughout D and ηε(x)=χ(t(x)/ε) in its fluid normal collar, where t is signed distance, positive in G; set ηε=0 farther out. This is a globally smooth compactly supported function. Define

    vε=ηε u,
    Cε=[L,ηε]u=2∇ηε·∇u+(Δηε)u.                       (2.1)

Cε is a smooth volume source in the fluid transition collar: χ is constant near the wall. Let κ1,κ2 be the principal curvatures in the convention Dν has eigenvalues κi; H=κ1+κ2. Define

    Q=∫Γ |q|² >0,
    aχ=∫₀∞ y²χ'(y)²dy >0,
    cχ=∫₀∞ y⁴χ'(y)²dy,
    bχ=∫₀∞ y²χ(y)²dy,
    m1=∫₀∞ yχ(y)dy,
    BΓ(q)=(1/3)∫Γ |∇Γq|²
            -∫Γ [k²/3+(κ1-κ2)²/12]|q|².             (2.2)

For this fixed actual field and geometry, as ε↓0,

    E_U(ηε)=ε aχ Q+ε³ cχ BΓ(q)+O(ε⁴),
    ||vε||²_L²=ε³ bχ Q+O(ε⁵),
    ||∇vε||²_L²-k²||vε||²_L²=E_U(ηε).              (2.3)

In particular vε→0 in H¹ and the actual-field weighted cutoff energy tends to zero **for every fixed nonempty obstacle**, without any geometric small-capacity condition. Nevertheless,

    Lvε=μ+Cε,
    Cε→-μ strongly in H⁻¹(Ω),                       (2.4)

for any fixed ball Ω containing D and all sufficiently small collars, with error O(ε¹ᐟ²). For every entire Helmholtz test φ (Lφ=0), its pairing is exactly

    ⟨Cε,φ⟩=-∫Γ qφ,                                (2.5)

for every allowed ε, not merely in the limit. In particular

    ⟨Cε,exp(-ikω·x)⟩=F(ω),
    Im⟨Cε,conjugate(p)⟩=k/(16π²)||F||²_L²(S²)>0. (2.6)

The outgoing solution generated by Cε has far field -F for every ε. Thus the full opposite radiation remains while its parent field-weighted cutoff cost vanishes.

The first exact normal commutator coefficient is as follows. For x=y+εν(y)z, 0≤z≤1, put βχ(z)=2χ'(z)+zχ''(z). Then uniformly on the compact complete wall,

    Cε(y+εzν)=q(y)βχ(z)/ε
                  -(H(y)q(y)/2)zβχ(z)+O(ε),
    ∫₀∞ βχ dz=-1,      ∫₀∞ zβχ dz=0.               (2.7)

The coefficient -1 in the first moment is the exact unsuppressed wall source. For every compactly supported smooth ψ there is also the weak expansion

    ⟨Cε,ψ⟩=-∫Γqψ+ε²m1∫ΓqLψ+Oψ(ε³).              (2.8)

There is no order-ε weak correction. All constants may depend on the fixed geometry, its actual field, k and χ; no uniform reach or curvature estimate is asserted.

## 3. Proof of the energy and curvature coefficients

The normal parametrization is x=y+tν(y). Its Jacobian and logarithmic derivative are

    J(y,t)=1+Ht+Kt²,  K=κ1κ2,
    H_t=∂t log J,  H_0=H,
    (∂tH_t)|₀=-(κ1²+κ2²).

The Helmholtz equation in these coordinates is

    U_tt+H_t U_t+ΔΓ_t U+k²U=0.

Since U(y,0)=0 identically on the whole smooth wall, its tangential derivatives there vanish. Evaluating the equation and then its normal derivative gives

    U_t|₀=q,
    U_tt|₀=-Hq,
    U_ttt|₀=(H²+κ1²+κ2²-k²)q-ΔΓq.                 (3.1)

Indeed the derivative of ΔΓ_t applied to U(·,0)=0 contributes zero, and the remaining differentiated tangential term is ΔΓq. Thus

    U(y,t)=tq-(H/2)t²q
       +(t³/6)[(H²+κ1²+κ2²-k²)q-ΔΓq]+O(t⁴).     (3.2)

The Taylor remainders and the finite derivatives used here are uniform on the compact wall for this fixed actual solution. Multiplying |U|² by J yields

    |U(y,t)|²J(y,t)=t²|q|²+t⁴ b(y)+O(t⁵),
    b(y)=-[k²/3+(κ1-κ2)²/12]|q|²
                       -(1/3)Re(conjugate(q)ΔΓq). (3.3)

The t³ coefficient is exactly -H|q|²+H|q|²=0. To check the curvature coefficient before simplification it is

    K-3H²/4+(H²+κ1²+κ2²)/3
      =K/3-H²/12=-(κ1-κ2)²/12.

The complete wall has no boundary, so integration by parts gives ∫Γb=BΓ(q). Since |∇ηε|²=χ'(t/ε)²/ε², substitution t=εz in (3.3) proves the first formula (2.3). Replacing χ'²/ε² by χ² proves its L² formula.

For the last identity in (2.3), test LU=0 in G with ηε²U. This test is compactly supported and has zero trace on Γ. The real part of Green's identity gives

    ∫ηε²(|∇U|²-k²|U|²)
       +2Re∫ηε conjugate(U)∇ηε·∇U=0.

Expansion of |∇(ηεU)|² proves the displayed identity. The zero extension produces no H¹ jump because U has zero trace. Combining all three formulas gives

    ||vε||²_H¹=εaχQ+O(ε³).

Finally Q>0: if q were identically zero, the exact interior source identity S_kq=p on the nonempty open D would contradict |p|=1. No nonvanishing of q pointwise or at critical points was assumed.

## 4. The exact source consumer and its coefficient

The distributional product rule applied to Lu=μ gives

    L(ηεu)=ηεμ+[L,ηε]u=μ+Cε,

because ηε is exactly one near Γ. For a fixed enclosing ball, L:H¹→H⁻¹ is continuous. The H¹ estimate just proved therefore gives (2.4), including its rate.

For any entire Helmholtz φ, the compact support of vε permits distributional integration by parts without an infinity term:

    ⟨μ+Cε,φ⟩=⟨Lvε,φ⟩=⟨vε,Lφ⟩=0.

One may equivalently insert a compact cutoff equal to one near supp(vε) before pairing. This proves (2.5). Formula (1.1) gives the first part of (2.6). The accepted optical identity ImF(d)=k||F||²/(16π²), with its original coefficient-one normalization, gives the second. Its strictness follows because zero F would force s=0 in the connected own exterior and hence p=0 on Γ, impossible.

For completeness, the sign of the radiation statement can be checked without conventions hidden in words. With Φk=e^{ik|x|}/(4π|x|), LΦk=-δ. The outgoing solution to Lz=Cε is -Φk*Cε. Since Lvε=μ+Cε and vε is compactly supported,

    -Φk*Cε=vε+S_kq.

Outside the collar this is S_kq=-s, and its full FF4 far field is -F.

To compute (2.7), use

    [L,ηε]U=2χ'(t/ε)U_t/ε
               +[χ''(t/ε)/ε²+H_tχ'(t/ε)/ε]U.

Insert U=εzq-(H/2)ε²z²q+O(ε³) and U_t=q-Hεzq+O(ε²). The result is precisely (2.7). Integration by parts, using χ(0)=1 and compact support, gives

    ∫(2χ'+zχ'')=-2+1=-1,
    ∫z(2χ'+zχ'')=0.

This calculation also exposes why a pointwise large collar term cannot be omitted just because ∫|U|²|∇ηε|² is small.

For (2.8), pair the exact identity with ψ and write

    ⟨Cε,ψ⟩=-⟨μ,ψ⟩+∫vεLψ.

Normal coordinates and (3.2) give

    ∫vεLψ=ε²m1∫ΓqLψ+Oψ(ε³),

which proves the claim. On a Helmholtz test the correction is exactly zero to every order by (2.5).

A quantitative consequence useful for assessing a proposed estimate is the following. Fix a smooth ψ₀∈H¹₀(Ω) equal to conjugate(p) on a neighborhood of the whole obstacle and all the small collars. Then

    ||Cε||_H⁻¹(Ω) ≥ |F(d)|/||ψ₀||_H¹₀(Ω)>0,
    liminf_{ε→0} sqrt(ε) ||Cε||_H⁻¹/sqrt(E_U(ηε))
       ≥ |F(d)|/[||ψ₀||_H¹₀ sqrt(aχQ)] >0.          (4.1)

Thus a bound of the complete commutator-source norm by a fixed multiple of sqrt(E_U) fails already for each individual actual obstacle. This is a logical test of that proposed estimate, not a physical counterpair construction.

There is also an exact comparison with the **particular original-plane test** used in C043, not just with an arbitrary unspecified test. Put

    A_r=∫₀∞ z^r χ'(z)²dz,  B_r=∫₀∞ z^r χ(z)²dz.

Because ηε is real and ∇p=ikdp,

    |∇(ηεp)|²=|∇ηε|²+k²ηε²

pointwise; the mixed term is purely imaginary and has zero real part. The exact tubular Jacobian therefore gives

    ||ηεp||²_H¹
      = A_0|Γ|/ε + A_1∫ΓH + εA_2∫ΓK
        +(1+k²)[|D|+εB_0|Γ|+ε²B_1∫ΓH+ε³B_2∫ΓK].  (4.2)

This equality holds for every sufficiently small ε. In particular the error in the same comparison p_D=(1-ηε)p diverges as A_0|Γ|/ε in squared H¹ norm, while the actual-field cutoff cost is εA_2Q+O(ε³). Thus the mismatch occurs already on the exact coefficient-one plane used by C043. No selection of an additional physical incident field is involved. Formula (4.2) is specific to the shrinking normal collar family under consideration and is not a statement about every possible cutoff family.

## 5. Nested original pairs and the full CB difference

First suppose the actual pair is strictly nested, closure(D1)⊂D2, and F1=F2. Rellich and connectedness give U1=U2 on G2. The compact relative field

    h=u1-u2

is U1 on the full shell D2\closure(D1), zero elsewhere, and has zero trace on both complete shell walls. Its source is

    Lh=μ1-μ2=q1δΓ1-q2δΓ2.                          (5.1)

Both signs are physical: the normal into the shell is ν1 on Γ1 and -ν2 on Γ2, so its inward derivatives are q1 and -q2. Choose the same χ cutoffs in the two disjoint shell collars, obtaining ζε=1 near both shell walls. Then the exact analogue of (2.3)–(2.5) is

    ∫shell |h|²|∇ζε|²
       =εaχ(Q1+Q2)+ε³cχ[BΓ1(q1)+BΓ2(q2)]+O(ε⁴),
    [L,ζε]h→-(μ1-μ2) in H⁻¹,
    ⟨[L,ζε]h,φ⟩=-⟨μ1-μ2,φ⟩  for Lφ=0.          (5.2)

The curvature-square term and |∇Γq|² are unchanged when the normal and q both reverse at Γ2. Hence the formula has exactly the displayed signs and coefficients. The surface moments vanish for every real plane test because F1=F2, but the retained distribution μ1-μ2 does not vanish if the obstacles differ.

Here is the last assertion without any spectral simplicity or shell regularity shortcut. If μ1-μ2=0, then Lh=0 globally, and h is compactly supported. Interior elliptic regularity and analytic continuation imply h=0 everywhere. If the two regular open obstacles differ, one has a nonempty open ball in one material but the other's own exterior. On that ball h=0 would force the other's actual U to vanish. Connected own-exterior continuation would force that U to vanish everywhere, incompatible with its coefficient-one incoming plane and outgoing scattered field. Thus μ1-μ2≠0 for every hypothetical distinct pair.

For arbitrary full CB geometry, including crossing walls and hidden common fluid, use **separate own-wall cutoffs** ηj,ε and set

    vrel,ε=η1,εu1-η2,εu2,
    Crel,ε=[L,η1,ε]u1-[L,η2,ε]u2.

Then, with no identification of the two fields on hidden fluid,

    Lvrel,ε=μ1-μ2+Crel,ε,
    ||vrel,ε||_H¹=O(sqrt(ε)),
    E_U1(η1,ε)+E_U2(η2,ε)=εaχ(Q1+Q2)+O(ε³),
    Crel,ε→-(μ1-μ2) strongly in H⁻¹(Ω).             (5.3)

For a hypothetical distinct same-data pair the limit is a nonzero distribution, although every radiation-shell plane pairing of Crel,ε is zero. The nonzero conclusion follows by the same compact h argument, since u1=u2 only on the unbounded common exterior and h includes both original own fields on all bounded common-fluid components. Independent collars can overlap; the separate distributional identities remain valid and no smooth distance to Γ1∪Γ2 is invoked.

Formula (5.3) is a sum of two own-field weighted costs, **not** an unsupported claim that h vanishes on every crossing wall. In general h need not have zero trace there. This distinction is essential for the full CB scope.

## 6. Relation to the saved first formula and the remaining arrow

The first saved formula concerned C043's exact compact nonzero restriction w=1_Mu_A for an ordered actual pair with B not contained in A, including selected hidden-fluid components. For every real Lipschitz η,

    ∫(|∇(ηw)|²-k²|ηw|²)=∫|w|²|∇η|².              (6.1)

With f=p⁻¹w it becomes

    ∫|∇(ηf)|²+2k Im∫η²(d·∇f)conjugate(f)
       =∫|f|²|∇η|².                               (6.2)

The current term has coefficient 2k and no general favorable sign. It follows directly by expanding ∇(pηf); testing the weak Helmholtz equation inside M proves (6.1), without declaring the zero extension globally source free. Sections 2–5 identify the more basic source term that a vanishing-cost wall cutoff retains, without needing smoothness of the nodal boundary M.

**First unpaid arrow:** a new actual-source criterion must control or cancel the entire retained commutator μ+Cε (or the paired μ1-μ2+Crel,ε) against the particular arbitrary tests needed by the outgoing variational inverse, while preserving the coefficient-one source. Small E_U alone does not do so: its cutoff limit is zero for every obstacle and the missing source has exact coefficient -1. C043's arbitrary-test recovery therefore cannot be replaced by this weighted cost alone. Equation (5.2) gives the complete nested consumer; (5.3) gives the complete CB consumer with hidden fluid retained. No strict weakening of the uniqueness theorem has been proved here. General N, X, CB and SC remain open.

This is one complete source-debt calculation, with an additional curvature-sensitive coefficient, offered to the main thread as an unverified candidate. It is not a general impossibility result for weighted methods and it introduces no new geometric hypothesis into the original problem.

## 7. Positive repair: a finite complete-source uniqueness criterion

The calculation above shows that weighting the collar by U does not pay the plane-comparison error. A different actual-source norm avoids that collar and permits an entire original-pair consumer. This section is part of the same unverified candidate, not a new fact submission.

For a single actual reference D, retain the global actual error

    e=u-p=-S_kq  on R³.

The interior equality is essential: e=-p on all D. For a point o∈R³ define r=|x-o| and θo=(x-o)/r away from the single point o, assigning any bounded value at o. Define the finite directional Sommerfeld remainder and source quantities

    Ro e = d·∇e-ik(d·θo)e,
    Ao(D)=||e||_L⁶(R³)+||(1-d·θo)e||_L⁶(R³),
    Bo(D)=||Ro e||_L²(R³)/k.                        (7.1)

All derivatives are weak derivatives of the global actual source potential. These quantities use the single coefficient-one physical solution. The second term in Ao is an angular weight on its complete source field, not a new illumination.

Let

    V*(k)=6π²(3/5)^(3/2) k^(-3),  τ=V*(k)^(1/6).     (7.2)

**Candidate sufficient condition.** If, for at least one center o,

    Ao(D)+Bo(D)/V*(k)^(1/3) < V*(k)^(1/6),           (7.3)

then D is uniquely determined among all original admissible competitors by its one complete complex far field at (k,d). In particular it is unique among full CB competitors. There is no bound on the competitor, no small-capacity hypothesis, no restriction on hidden common fluid, no resonance omission and no boundary-connectedness requirement beyond those the original class imposes.

This is an explicit actual-source **sufficient criterion**. It is not claimed here that every CB obstacle satisfies it, nor that it is a strict enlargement of the largest possible geometric-capacity class in C043. The condition does not require knowledge of a hypothetical second obstacle.

### 7.1 Finiteness and exact full-source entrance

The accepted source formula gives e=-S_kq globally and e=-p in D. Therefore e∈H¹_loc(R³). On the unbounded exterior it is the physical outgoing scattered field. Its centered full expansion, with the corresponding fixed derivatives, has

    e(o+rθ)=exp(ikr)F_o(θ)/(4πr)+O(r⁻²),
    (∇-ikθ)e=O(r⁻²).

Hence e∈L⁶(R³) and Ro e∈L²(R³). The bounded angular multiplier at o creates no singular distribution because it is only multiplied, not differentiated. No all-space L² claim for e or for (∂d-ik)e is made; those generally have a radiating 1/r tail. Formula (7.1) removes that tail at the operator level and keeps its full angular coefficient in Ao.

### 7.2 A support bound with an elementary full proof

Let 0≠w∈H¹₀(M), extended by zero, be a compact actual Helmholtz restriction on a bounded open M, with

    ∫|∇w|²=k²∫|w|².

Put m=|M| and normalize ||w||₂=1 only for this calculation. For the unitary Fourier transform,

    g(ξ)=|w-hat(ξ)|²,
    ∫g=1,  ∫|ξ|²g=k²,
    0≤g≤m/(2π)³=:C.

The pointwise bound follows from ||w||₁≤sqrt(m). Let R satisfy C|B_R|=1, so R³=6π²/m. Since |ξ|²-R² and g-C1_(B_R) have the same sign at every ξ,

    ∫(|ξ|²-R²)[g-C1_(B_R)]≥0.

The zero total mass of the square bracket gives

    k²≥C∫_(B_R)|ξ|²=3R²/5.

Consequently

    |M|≥V*(k).                                      (7.4)

This uses no boundary regularity, first-eigenvalue assumption or spectral truncation. It is an elementary uncertainty estimate, not a novelty claim for a general uncertainty principle. The improvement over C043's deliberately crude support constant is used only to enlarge the explicit sufficient threshold (7.3).

### 7.3 Exact zero momentum and a radius-free plane gap

For such an actual restriction, multiplication by the bounded smooth function d·x preserves H¹₀(M), and in the weak Dirichlet operator domain

    L[(d·x)w]=2∂d w.

Testing against w, using Lw=0 and the weak self-adjoint Dirichlet form, gives

    ∫ conjugate(w)∂d w=0.                          (7.5)

This is a complex zero, not just the real divergence identity. The argument is valid on arbitrary bounded open M: (d·x)w has zero trace in the H¹₀ sense and the displayed distributional Laplacian belongs to L². Set T=∂d-ik. Then (7.5) implies

    ||Tw||²₂=||∂d w||²₂+k²||w||²₂,
    ||w||₂≤||Tw||₂/k.                              (7.6)

For C043's full actual restriction M associated with an ordered pair A,B with B not contained in A, w=1_MU_A and ∇w=1_M∇U_A. Thus Tp=0 gives Tw=1_MTe_A and

    sqrt(m)=||p||_L²(M)
       ≤||e_A||_L²(M)+||w||₂
       ≤||e_A||_L²(M)+||Te_A||_L²(M)/k.             (7.7)

No normalization of the actual field is used in (7.5)–(7.7). The coefficient-one plane is the source of the exact sqrt(m) term.

Now split the actual derivative, retaining every term,

    Te_A=Ro e_A+ik(d·θo-1)e_A.

Hölder on M, followed by the global norm only for the square-integrable remainder, turns (7.7) into

    sqrt(m)≤m^(1/3)Ao(A)+Bo(A).                     (7.8)

Writing t=m^(1/6) and using (7.4) gives the exact necessary inequality

    τ≤t≤Ao(A)+Bo(A)/t²≤Ao(A)+Bo(A)/τ².              (7.9)

This proves that (7.3) excludes every same-data B not contained in A, regardless of the size of B. No separate far-field confinement step is necessary.

### 7.4 The contained competitor is also covered

The global interior source was not dropped: |e_A|=1 throughout A. Hence

    Ao(A)≥||e_A||₆≥|A|^(1/6).

Condition (7.3) therefore implies |A|<V*(k). Suppose instead a distinct competitor B is contained in A. Its complete exterior G_B contains G_A, and their unbounded common component is exactly the connected G_A. Apply C043's restriction construction in the opposite order, with reference B and other obstacle A. It produces a nonzero compact restriction whose selected region M is contained in A and obeys (7.4). This would give

    V*(k)≤|M|≤|A|<V*(k),

a contradiction. This argument includes boundary contact and does not require strict separation. The regular-open property of the original smooth one-sided obstacles guarantees that a proper inclusion yields a nonempty open material difference as required in C043.

Together with §7.3, this proves the candidate sufficient criterion (7.3) for every original competitor. All hidden common-fluid components in the first ordering remain inside the complete C043 restriction; they were never identified between the two fields. In the contained case the common exterior is the smaller-obstacle-free connected G_A itself, so no hidden component is silently removed.

### 7.5 What has and has not been upgraded

The positive result is a computable formula in the complete actual source q of a single reference: e=-S_kq, Ro e=-d·∇S_kq+ik(d·θo)S_kq. It replaces the use of a uniformly small geometric cutoff with a **finite, global, source-sensitive sufficient inequality** and removes both the chosen containing radius and an independent competitor-confinement argument from its consumer.

Strictness relative to C043's geometric subclass has not been established. In particular no assertion is made that arbitrary small-capacity families have small L⁶ norms of their physical gradients; that false shortcut was deliberately avoided by using only the finite L² Sommerfeld remainder. Section 8 checks the precise compatible small-capacity entrance, including its far tail. General CB requires a new physical reason for (7.3) or a different mechanism. The exact collar-source obstruction in §§2–6 remains valid and is not erased by this positive conditional result.

## 8. Compatibility with C043's actual small-capacity entrance

This section verifies that (7.3) is nonvacuous through the already successful C043 mechanism, rather than treating all-space finiteness as enough for smallness. Fix k,R and center o, suppose closure(D)⊂B_R(o), and let cap(closure D) tend to zero over actual admissible obstacles. Choose fixed radii

    R<r1<r2<L.

C043 P §2 proves for the actual globally zero-extended total field

    ||e||_H¹(B_L(o))≤C sqrt(cap(closure D)),         (8.1)

uniformly in the original incidence direction. On a fixed collar of S_r2 lying outside the obstacle ball, e solves Helmholtz. The fixed interior estimates in that same proof bound its Cauchy data on S_r2, with every fixed derivative needed below, by C sqrt(cap). These constants depend only on the chosen fixed radii and k, not moving-wall chart norms.

Inside B_L(o), the fixed-ball Sobolev inequality and the boundedness of d·θo give

    ||e||₆+||(1-d·θo)e||₆+||Ro e||₂
       ≤C sqrt(cap(closure D)).                    (8.2)

Only the H¹→L⁶ embedding for e is used; no such estimate is asserted for ∇e.

For r=|x-o|≥2r2, write the actual outgoing Green representation on S_r2. For y on that fixed sphere, ρ=|x-y| and θo=(x-o)/r satisfy

    |(x-y)/ρ-θo|≤C r2/r,
    Φk(x-y)=O(1/r),
    [d·∇x-ik(d·θo)]Φk(x-y)=O(1/r²).               (8.3)

The last estimate follows directly by differentiating the kernel:

    [d·∇x-ik(d·θo)]Φk
      ={ik d·[(x-y)/ρ-θo]-(d·(x-y))/ρ²}Φk.

The same O(r⁻²) bound holds after one fixed normal y derivative. It follows by differentiating this displayed smooth kernel expression: y remains on a fixed sphere, ρ≥r/2, and the derivative of the unit-vector difference is O(1/r). The factor Ro depends only on x and therefore commutes with the y derivative. Thus the representation and the complete Cauchy-data bound give

    |e(x)|≤C sqrt(cap)/r,
    |Ro e(x)|≤C sqrt(cap)/r².                       (8.4)

The intermediate fixed annulus is already controlled by (8.1) and fixed interior estimates. Integrating r⁻⁶ against r²dr for the L⁶ tail and r⁻⁴ against r²dr for the remainder's L² tail proves

    Ao(D)+Bo(D)/V*(k)^(1/3)
       ≤C(k,R,r1,r2,L) sqrt(cap(closure D)).        (8.5)

Consequently every sufficiently small-capacity actual reference in the fixed ball satisfies (7.3). This does not assert that the constant is numerically optimal or that C043's existential threshold was computed. It demonstrates a paid entrance for the new actual-source criterion, with the full radiation tail included. The criterion itself remains independent of a containing radius and may be checked directly from the single full physical source without a capacity assumption; whether this is a strict enlargement of the historical geometric theorem's range has not been established in this task.


# Supporting full proof spectral-budget-of-the-entire-single-column-fiber-v2.md

# A spectral bound linear in the number of distinct realizers of one full column

## Statement

Fix \(k>0,d\in S^2\) and the single coefficient-one plane \(p=e^{ikd\cdot x}\). Consider every original smooth three-dimensional sound-soft CB material giving a specified attainable complete complex far field, with connected material, connected full one-sided compact smooth wall, connected own exterior, and arbitrary topology. Let \(H\) be any fixed bounded connected smooth open housing with connected exterior. Write \(n_H(k^2)\) for the number of its Dirichlet eigenvalues strictly below \(k^2\), counted with multiplicity. If \(m\) distinct realizers have closures in \(\bar H\), then
\[
           3(m-1)\ \le\ n_H(k^2),\qquad
           (m-1)\frac{8\pi^4}{3 k^3}\ \le\ |H|-\min_{1\le i\le m}|D_i|.       \tag{1}
\]
In particular every entire data fiber in \(H\) has at most \(1+\lfloor n_H(k^2)/3\rfloor\) original members, regardless of hidden common fluid or possible intersections. For example at \(k^2\le\lambda_6(H)\) it has at most two. A housing ball for the unrestricted fiber can be specified from the single far field: any radius beyond which the exterior spherical outgoing expansion determined by the data converges locally smoothly and its scattered value has modulus strictly less than one throughout the open exterior ball suffices. Such radii exist. Thus (1) gives a finite bound directly from a single attainable column. On each bounded frequency interval the fiber sizes of all experiments of any fixed original body are bounded uniformly also over direction.

There is a more local form. For any finite family choose a direction \(e\), arbitrarily close to any preassigned support direction, for which their support heights are all distinct. Number them in increasing order, and anchor at \(D_1\). In its true exterior the measured physical field \(U_1\) then has at least \(m-1\) different bounded connected components of \(\{U_1\ne0\}\). One can select disjoint bounded open connected sets \(W_2,\ldots,W_m\subset H\setminus\bar D_1\), each meeting the material added at its step and each supporting two independent real physical Dirichlet eigenfunctions at \(k^2\), as well as a strictly lower ground mode. The volume in (1) can be replaced by \(|H|-|D_1|\) for each such order. For any fixed anchor and almost every \(e\), the number of other realizers whose support height strictly exceeds its own in direction \(e\) is at most the number of its bounded nonzero fluid components. These cardinality bounds allow an isolated pair.

## Proof

We use the exposed contact result of C033 and the original Pharos proof: distinct matching CB materials cannot share a point on the boundary of their unbounded common fluid with the same outward unit normal. The scope includes crossing walls and bounded components of any other overlap. Recall its local argument. At co-oriented contact write both walls as smooth graphs with upper exterior. The connected local epigraph above the maximum meets the unbounded common fluid there, so it lies in that component. If a strict graph separation has an open set accumulating at the contact, the lower body's nonzero real Dirichlet field vanishes also on the upper graph there. A smooth extension through the lower graph factors as its signed vertical distance times a smooth function. This latter function restricted to the upper graph has all jets zero at the contact, by continuity from the open set. Formal substitution therefore gives a repeated linear tangent-plane factor for the first nonzero homogeneous boundary Taylor term. That term exists by the boundary finite-order result in C033 and is harmonic by the equation. A harmonic polynomial divisible by the square of a real linear form is zero, by zero Cauchy data and the elementary normal Taylor recursion. Either possible strict separation gives this contradiction. Local identical co-oriented accessible wall germs form an open and closed set of either connected wall: at a limit point their normals still agree and the upper epigraph still meets the given common fluid. The same local argument applies. Hence such a contact forces equality of the complete walls and bounded materials. [C033, complete source and boundary finite-order proof](https://github.com/ddd99-debug/single-far-field-root/blob/b745d6a2764287594f39b27269f88a81f9a5359c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md), [Pharos actual-pair proof](upstream-rethlas/agents/generation/data/cb3d/original.refs/27_Pharos_original_NX_full.md)

For a compact closure \(D\) write \(h_D(e)=\max_{\bar D} e\cdot x\). These functions are Lipschitz on \(S^2\). At a point of differentiability the supporting point is unique and is \(h_D(e)e+\nabla_{S^2}h_D(e)\). Indeed each maximizing point supplies the same directional supporting inequality; taking its derivatives in both signs identifies its two tangential coordinates, and its height fixes the third. If two heights coincide on a positive-area set then at a density point where both are differentiable their tangential gradients agree: the differential of a Lipschitz difference vanishes at differentiability points of density one in its zero set, as follows from the derivative definition on cones of positive density. The two materials would then have the same maximizing point, necessarily a wall point with outward normal \(e\) on both surfaces. Its outward ray approaches from the unbounded common fluid. This is the forbidden contact. Thus equal heights occur on a null set for each distinct pair. Outside their finite union we may order the entire family by strict increasing height; the support direction need not coincide with the incident direction.

Write \(E_j\) for the unbounded component of \(\bigcap_{i=1}^j G_{D_i}\). These are open and nested with \(E_1=G_{D_1}\). On \(E_j\), all the first \(j\) actual fields equal \(U_1\), by Rellich and continuation from infinity in that open set. Every boundary point of \(E_j\) belongs to the wall of at least one of those bodies: it is not in any material interior and a ball entirely in their common fluid meeting \(E_j\) lies in \(E_j\). Hence \(U_1\) tends to zero from within \(E_j\) at its whole boundary, by comparison with the appropriate true Dirichlet field. We never identify fields across a bounded joint-fluid chamber.

For \(j\ge2\) set \(L_j=E_{j-1}\setminus\overline{E_j}\). These are disjoint bounded open sets. The common exterior of the housing, \(\mathbb R^3\setminus\bar H\), is connected, unbounded and contained in every \(E_j\). Thus \(L_j\subset H\setminus\bar D_1\), using regular openness of the smooth housing. The cap of \(D_j\) strictly above the maximum height of all earlier bodies has nonempty interior. Its upward rays avoid the earlier bodies, so it lies in \(E_{j-1}\); being interior to \(D_j\), it is disjoint from \(\overline{E_j}\). Choose one component \(W_j\) of \(L_j\) meeting that cap. If \(x\in\partial W_j\) is in \(\partial E_{j-1}\), then \(U_1\) tends to zero from \(W_j\) by the preceding boundary fact. Otherwise \(x\in E_{j-1}\cap\partial E_j\), where the same fact from \(E_j\) makes the value zero by interior continuity of \(U_1\) on \(E_{j-1}\). We used here that connected components of an open set in Euclidean space are open and relatively closed, and the boundary of a difference \(E_{j-1}\setminus\bar E_j\) in \(E_{j-1}\) lies in \(\partial E_j\).

The nonzero set of \(U_1\) in \(W_j\) is nonempty by unique continuation. It has a point in a connected component of \(\{U_1\ne0\}\subset G_{D_1}\) that cannot exit \(W_j\), because any path in that nonzero set leaving \(W_j\) would meet its zero boundary within \(G_{D_1}\). Thus different \(j\) give different bounded nonzero components. The argument applies with any specified anchor first if only those with larger support height are subsequently listed.

Both real physical phases restricted to \(W_j\) belong to \(H^1_0(W_j)\). They and their gradients are bounded on this compact housing on the fluid side up to the fixed smooth anchor wall. For a real phase \(v\), truncate its positive and negative parts at levels \(\pm\epsilon\); the resulting functions have compact support in \(W_j\) by the full continuous zero limit on its boundary. Smooth interior approximation followed by \(\epsilon\downarrow0\) gives the claim, using that the gradient of a Sobolev function vanishes almost everywhere on its zero level. They solve the Dirichlet eigen-equation there by the local equation and this density. They are real-linearly independent: otherwise a nontrivial \(\Re(\zeta U_1)\) vanishes on an open set, hence throughout the connected own exterior, contradicting the plane-plus-decaying-wave behavior at infinity. The connected bounded open set \(W_j\) has a simple first Dirichlet eigenvalue, strictly below \(k^2\) by this independence and ground-state simplicity. Its real positive normalized ground state and the two real phases give a three-dimensional real space of Rayleigh quotients at most \(k^2\).

Extending by zero and taking the direct sum over the disjoint \(W_j\) gives a \(3(m-1)\)-dimensional subspace in \(H^1_0(H)\) with this Rayleigh bound. The forms on different components are orthogonal, including if their closures touch, by zero extension and the zero-level gradient property. Every vector vanishes throughout the nonempty open \(D_1\). If \(n_H(k^2)<3(m-1)\), some nonzero vector in this sum is orthogonal to all lower eigenmodes of \(H\). Its Rayleigh quotient forces it into the \(k^2\) eigenspace of \(H\) by spectral expansion. It would vanish on \(D_1\subset H\), violating interior unique continuation in the connected \(H\). This proves the strict-count version of (1).

Any nontrivial real physical phase on \(W_j\) changes sign by orthogonality to its positive ground state. Testing the equation with each sign part gives eigenvalue Rayleigh quotient \(k^2\) on that sign set, with zero-trace membership again by truncations. The Faber–Krahn inequality makes each sign set at least the volume of a ball of radius \(\pi/k\), since its first Dirichlet eigenvalue is at most \(k^2\). Summing the two sign volumes over the disjoint \(W_j\)'s proves the second bound. All bounds apply to arbitrary finite subfamilies, hence give unconditional cardinal bounds without presupposing C023 finiteness.

Finally, the coefficients of the outgoing spherical Hankel expansion about the chosen origin are fixed by the measured real-sphere angular coefficients. For a true attainable column the series equals the physical scattered field outside a sufficiently large ball, where it has modulus smaller than one. If any other realizer exceeded a proposed data-derived radius with the stated convergence and strict bound, approach its largest-radius point from larger radii. In the exterior of that outer sphere the reconstructed scattered wave equals the true one by Rellich (equivalently by the outgoing radial coefficients), and its continuation to the point is continuous. There the Dirichlet trace requires modulus one, a contradiction. Thus the open-ball estimate indeed puts all closures in the closed housing. Uniformity for a fixed \(A\) and \(0<k\le K\) also follows without an inverse series test: the verified fixed-template all-directions enclosure bounds the radii of all its possible competitors by \(C_A(1+K)\), even with trapping. Insert this fixed ball and the count below \(K^2\) in (1). [C023, full qualitative finiteness and physical zero-component proof](https://github.com/ddd99-debug/single-far-field-root/blob/1bc1f1b5c3f710a6e8e904b095733426ce0031ef/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/P.md), [fixed-reference enclosure](trapping-templates-and-single-column-transverse-extent.md)


# Supporting full proof 27_Pharos_original_NX_full.md

---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.


# Supporting real analytic germ proof exact-convex-source-faces-nonanalytic-wall.md

# The complete exposed faces of the measured convex scattering support

## Statement

Let \(A\) be any original three-dimensional CB material. Its material, complete embedded smooth compact one-sided wall, and own fluid are connected, without a convexity, topology or size assumption. Fix any \(k>0\), \(d\in S^2\) and the sole coefficient-one plane \(p=e^{ikd\cdot x}\). Use the complete complex FF4 of its sound-soft scattered field. Let \(K_A=\operatorname{conv}\bar A\), and let \(N_A\subset\partial A\) be the closed set of points at which the germ of the actual smooth wall is not a real analytic embedded hypersurface. Use the Kusiak--Sylvester convex scattering support \(C_F\), the intersection of the closed convex hulls of all compactly supported distributional sources of the outgoing column \(F\).

For every supporting plane \(\Pi\) of \(K_A\), including support along complicated sets of contacts,
\[
                         C_F\cap\Pi=\operatorname{conv}(N_A\cap\Pi).
\tag{1}
\]
Use an empty convex hull for the empty set. This determines the *whole* intersection with the plane, not only the extremal height. In particular \(h_{C_F}(n)=h_{K_A}(n)\) precisely when the actual supporting plane of oriented normal \(n\) contains a nonanalytic wall germ. All the contact sets in (1) are independent of the prescribed frequency and incidence. For strictly convex \(A\), \(C_F\cap\partial A=N_A\).

There is a data-only three-dimensional formula, valid for **every** direction, regardless of saturation. For \(1\le q\le\infty\), putting \(\ell(t,e)=k^{-1}(\sqrt{k^2+t^2}\,e+itn)\), \(e\in S^1(n^\perp)\),
\[
 h_{C_F}(n)=\limsup_{t\to\infty} t^{-1}\log\|F(\ell(t,\cdot))\|_{L^q(S^1)} .
\tag{2}
\]
The holomorphic restriction to the characteristic quadric is fixed by the real FF4. Formula (2) also equals the infimum of heights \(s\) for which the far-exterior scattered germ extends as one Helmholtz function on \(n\cdot x>s\), agreeing with the measured germ in the far part of that halfspace.

The following original-class consequences hold.

* For distinct original bodies producing the same datum, the sets of outward support directions containing nonanalytic wall germs are disjoint. At every such direction of \(A\) an arbitrary distinct match \(B\) must strictly exceed \(A\)'s height.
* \(C_F=K_A\) if and only if every extreme point of \(K_A\) belongs to \(N_A\), equivalently \(K_A=\operatorname{conv}(N_A\cap\partial K_A)\). In this class (2) gives the entire convex hull of each material. **No two different original bodies in this class can give the same prescribed column**, even when both are nonconvex of unknown genus. Every different unrestricted match would have \(K_A+\epsilon\bar B_3\subset K_B\) for a pair-dependent \(\epsilon>0\). In particular the reference is unique among arbitrary original competitors of convex-hull volume at most \(|K_A|\).
* An everywhere real analytic original wall has \(C_F\Subset\operatorname{int}K_A\). For a smooth strictly convex material whose wall has no open real analytic patch the opposite extreme holds: (2) explicitly reconstructs the entire closed material.

The convex scattering support and its neighborhood-source property are classical (Kusiak--Sylvester, “The Scattering Support”; Potthast--Sylvester--Kusiak, DOI 10.1088/0266-5611/19/3/304). Honda--Nakamura--Sini, DOI 10.1007/s00208-012-0786-0, exploit nonanalytic wall pieces for single-measurement Dirichlet reconstruction. Here the pointwise smooth-germ obstruction and a local source relocation on the complementary analytic patches give the equality of mixed exposed faces in (1); exposed tangency on two true solids is also needed for the strict overshoot conclusions. General uniqueness for unrestricted pairs is open.

## Proof

**Continuation carried by the data.** Rellich fixes the scattered germ outside a ball. Every radiating compactly supported distribution \(\sigma\) supplies a Helmholtz solution off \(K_\sigma=\operatorname{conv}\operatorname{supp}\sigma\). The complements of two such convex compacts have connected intersection in \(\mathbb R^3\). Indeed from any point outside both, strictly separate the point from each compact by a plane, then follow a line through the point parallel to both separating planes until beyond both compacts. The exterior of a containing ball connects all such rays. Thus these solutions agree on overlaps and glue on \(\mathbb R^3\setminus C_F\). The physical conormal of \(A\) is one of the sources, so \(C_F\subset K_A\). The column is nonzero because a zero far field would imply \(U_A=p\) in the connected fluid, contradicting the wall condition. Hence \(C_F\) is nonempty: if empty the glued field is entire and outgoing, necessarily zero. It is compact and convex. For every open neighborhood \(O\) of \(C_F\), cut the glued scattered field smoothly to zero near \(C_F\), leaving it unchanged off \(O\), with transition compactly contained in \(O\). The negative Helmholtz residual of the resulting smooth global field is a compactly supported smooth volume source in \(O\) with the same far field, by entire outgoing uniqueness. The classical neighborhood-carrier property in the exact distribution convention used here follows.

For completeness, let \(a(n)\) be the continuation threshold in the statement. For every \(s>h_{C_F}(n)\), the glued field provides the required continuation. Conversely a continuation on \(H_s=\{n\cdot x>s\}\) glues with the physical far exterior outside a sufficiently large closed ball, since their overlap is connected and they agree at infinity. The complement of this union is a compact subset of \(\{n\cdot x\le s\}\). For any \(\eta>0\) a compactly supported smooth cutoff around that complement, equal to one on a neighborhood of it and supported in \(n\cdot x<s+\eta\), can be used as above (multiply the field by one minus that cutoff). Hence a compact source lies in the latter halfspace, giving \(h_{C_F}(n)\le s+\eta\). This proves \(a(n)=h_{C_F}(n)\).

The characteristic restriction \(F(\zeta)=\langle\sigma,e^{-ik\zeta\cdot x}\rangle\) is the same for every equivalent source by holomorphic uniqueness on the connected quadric from its real sphere. For compact distributions, the usual finite-order estimate, testing with cutoffs in an arbitrarily small neighborhood of the support, yields an upper bound for the logarithmic rate in (2) of \(h_{K_\sigma}(n)\). In particular using the smooth volume sources in shrinking neighborhoods of \(C_F\) gives the upper bound \(h_{C_F}(n)\). For the opposite inequality rotate \(n=e_3\), write \(x=(y,z)\), and let \(\gamma=\sqrt{k^2-|\xi|^2}\) with nonnegative imaginary part and the positive propagating root. Above the physical material the outgoing Weyl representation is
\[
 s(y,z)=(2\pi)^{-2}\int_{\mathbb R^2}
 e^{i\xi\cdot y}\frac{i e^{i\gamma z}}{2\gamma}
 F((\xi+\gamma n)/k)\,d\xi .
\]
It follows by horizontally Fourier transforming \(\Phi^+\): the one-dimensional Green derivative jump \(-1\) gives \(i e^{i\gamma |z-z'|}/(2\gamma)\). This is the outgoing limit; the square-root singularity on the finite grazing circle is integrable. The physical compact smooth conormal gives the formula above its support. If the displayed rate were below any \(s_0<h_{C_F}(n)\), chosen above that rate, the same integral would solve Helmholtz on \(z>s_0\). Indeed in the evanescent part \(d\xi=t\,dt\,de,\ \gamma=it\), the \(L^1(de)\) norm is controlled by the stipulated \(L^q(de)\) norm, and all differentiated integrals converge on compact subsets by exponential decay in \(t(z-s_0)\). This contradicts the threshold just proved, and establishes (2).

**The nonanalytic contact points.** Write \(M=\partial A\cap\Pi=\bar A\cap\Pi\). If \(x\in M\setminus C_F\), the glued wave plus \(p\) is analytic in a ball at \(x\). On the open support halfspace beyond \(\Pi\) it agrees with the physical wave by Rellich; in a small one-sided boundary chart at \(x\) the fluid is connected and contains some of this halfspace, so it agrees throughout that chart by unique continuation. Its trace vanishes on the actual smooth surface germ. The analytic wave is nontrivial on the ball, and at least one real quadrature is a nontrivial analytic germ. Its real zero variety has local dimension at most two and contains the two-dimensional smooth wall germ, hence has dimension exactly two. Malgrange's equal-dimension theorem says that a smooth embedded manifold germ contained in a real analytic subvariety germ of the same dimension is real analytic, including at singular points of the variety (see Lebl, “Levi-flat hypersurfaces with real analytic boundary”, arXiv:0710.3801, introduction and Theorem 2.2 for the version with boundary). Thus \(x\notin N_A\). This gives \(N_A\cap\Pi\subset C_F\) and one inclusion of (1) by convexity.

**Removing analytic wall portions from a carrier.** A compact subset \(J\) of the analytic part of the true wall has a neighborhood in that wall on which the actual solution continues analytically through it to a positive inner collar, after shrinking to a slightly smaller neighborhood of \(J\). Local analytic boundary regularity for the homogeneous elliptic Dirichlet problem gives convergent boundary-centered power series, both real quadratures separately. For instance Costabel--Dauge--Nicaise, “Corner Singularities and Analytic Regularity for Linear Elliptic Systems”, Part I, Theorem 2.7.1(i), applies in analytic charts to the constant-coefficient Helmholtz operator with homogeneous Dirichlet boundary and analytic data. Its analytic derivative bounds give the genuine extension across the chart by Taylor series. Overlaps of sufficiently small collar charts agree by analytic uniqueness from their exterior portions; compactness of \(J\) gives the positive local thickness. No continuation through \(N_A\) is used.

Choose a smooth nonnegative wall function \(\chi\) supported inside such an analytic neighborhood, identically one near \(J\). Push the wall inward along its unit normal by \(t\chi\) for a small positive \(t\), using tubular normal coordinates. The resulting material \(A'\subset A\) loses every point of \(J\) from its closure, and only a thin layer inside the analytic collar has been removed. The corresponding **continued function**, obtained from the actual scattered field and these analytic extensions, solves Helmholtz on the exterior of \(\bar A'\), agrees with the given field at infinity and is smooth up to the modified boundary. Extending this scattered function by zero inside \(A'\) defines a compactly sourced global distributional solution; its negative Helmholtz residual is supported on \(\partial A'\), with far field \(F\). There is no Dirichlet condition on the new wall and no claim that \(A'\) is a physically equivalent obstacle.

If \(N_A\cap\Pi=\varnothing\), apply the preceding construction to \(J=M\), compact. Then \(h_{\bar A'}(n)<h_{\bar A}(n)\) and \(C_F\cap\Pi\) is empty. Otherwise take \(x\in (K_A\cap\Pi)\setminus\operatorname{conv}(N_A\cap\Pi)\). There is a tangential linear form \(e\cdot y\) and a number \(b\) with \(\max_{N_A\cap\Pi}e\cdot y<b<e\cdot x\), since the set of nonanalytic contacts is compact. Put \(J=\{y\in M:e\cdot y\ge b\}\); it is compact and all its points have analytic wall germ. If \(J\) is empty use the original wall carrier. Otherwise remove \(J\) by the construction. Since \(\bar A'\subset\bar A\), no new contacts have been created on \(\Pi\), and every remaining contact has \(e\cdot y<b\). The section of \(\operatorname{conv}\bar A'\) with a supporting plane is the convex hull of its actual contacts with that plane (a convex combination on the plane can use only points on the plane). It therefore misses \(x\). Since \(C_F\subset\operatorname{conv}\bar A'\), this proves (1).

**Original competitors.** If \(x\in N_A\cap\Pi\) and an original matching \(B\) lies in the same closed support halfspace, its actual field equals that of \(A\) on the open side. Were \(x\notin\bar B\), its analytic field near \(x\) would make the wall germ of \(A\) analytic by exactly the local argument above. Thus \(x\) belongs to both true walls and has identical outward normal on both, pointing into the unbounded open halfspace. The original exposed-contact theorem, project fact e069ec44db95bf21 conclusion 1, forces equality of the complete bodies. This proves strict overshoot. If each body has a nonanalytic supporting contact in the same oriented direction and they have the same data, (1) identifies both heights with \(h_{C_F}(n)\). Thus they agree.

Every extreme point of \(K_A\) has a supporting plane. If \(K_A=C_F\), (1) and extremality put each extreme point in the compact set \(N_A\cap\Pi\), by finite-dimensional convex combinations. Conversely, a compact convex body is the convex hull of its extreme points, and every such nonanalytic extreme belongs to \(C_F\) by (1). The equivalent convex-hull criterion follows in the same way. In this saturated case every oriented support plane contains a nonanalytic germ by (1), so for any distinct matching \(B\) the continuous support-height difference is positive on the compact sphere. Its positive minimum gives the asserted uniform ball inclusion and the strict convex-volume increase. Any other member of the saturated class with the same datum would have \(K_B=C_F=K_A\), impossible if distinct. For a strictly convex material every boundary point is a unique support contact for a supporting plane, so (1) gives the pointwise equality \(C_F\cap\partial A=N_A\). If \(N_A=\varnothing\), the compact \(C_F\) meets none of the support planes of \(K_A\), giving positive interior clearance. If the strictly convex wall has no analytic open patch then \(N_A=\partial A\), which yields the stated exact reconstruction.
