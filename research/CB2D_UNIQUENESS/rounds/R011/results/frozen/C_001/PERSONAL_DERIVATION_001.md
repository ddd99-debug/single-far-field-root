# R011 C001 — actual scattered-field phase, curl defects, and a capacitary test

Terminal verdict: **CHECKPOINT**.

Author/challenger C, not a final independent verifier. RH_MODE=RETHLAS_ONLY.
History visibility: the supplied fixed packet and the particular complete sources
listed in READ_LEDGER_001.json. Requested model: gpt-6-astra/ultra; actual backend
weights UNKNOWN. Problem: cb2d/CB2D-R001-20261016. Mathematical baseline:
e09834271dda414b5171718e181b43a9f15e1150. Activation:
CB2D-R011-20261019T112534Z-f3360c5e. T0=2026-10-19T11:25:34Z;
hard end=2026-10-19T17:25:34Z. This is a bounded author-stage handoff, not a
Goal-pause receipt or a claim that the round has ended.

## 1. Result, hypotheses, and dependency boundary

The original target and all its quantifiers remain as in the complete input.
In particular k>0 and d are fixed before choosing the two original smooth Jordan
materials, and p=exp(ik d·x) has coefficient one. Both actual fields and all of
their sources are retained. No physical matching or auxiliary illumination is
performed.

The principal new calculation in this file is an exact regularized Hodge and
capacity identity for the **actual scattered field** on a hypothetical strict
N2 annulus. It includes every zero of that field, every normal zero, and a
nonzero bulk drift term. In the additional zero-free case it gives a discrete
necessary test:

\[
 \boxed{\mathcal R+2\pi m\mathcal C+k\mathcal B=0,
 \qquad |\mathcal R+2\pi m\mathcal C|^2\le k^2\mathcal C\mathcal T.} \tag{1.1}
\]

Here m is an actual relative phase integer, not a chosen parameter;
\(\mathcal R=\|F\|_{L^2(S^1)}^2/(8\pi)>0\); the capacity and bulk quantities
are explicitly defined in Section 6 using the same actual scattered field.
For fields with zeros, (1.1) is **not asserted**: Section 5 retains a smooth
curl correction and a real, not necessarily quantized, potential difference.
Section 7 supplies a full-cell analogue for X0/X2 without merging hidden fields.

This is a new worked diagnostic relative to C002's resonant projection and
MAIN003's Kato-amplitude pairing. It does not exclude complete X0, N2, X2, M,
or the original problem. Historical novelty outside the read packet is UNKNOWN.
An exact two-phase annular pressure test in Section 8 defeats the attempt to
turn positive scattered radiation flux and zero relative phase into a
contradiction without using the complete outgoing Cauchy condition.

Dependencies actually read in full:

1. The original problem, NEXT_TASK, PROJECT_BINDING, EXACT_INPUTS, and
   FAILURE_AND_PERSISTENCE_LIMITS; then R010 REPORT, PROOF_INVENTORY, REVIEW_SCOPE.
2. R010 C002 and MAIN003 complete derivations. They are author calculations.
   We use C002's description of the actual N2 annulus and its full-source
   identities; we do not use projected solvability as an exclusion. MAIN003
   supplies the exact previous failure to be avoided, not an accepted new theorem.
3. R001 PLANAR_STARTING_IDENTITIES and ROOT_FULL_SOURCE_RADIATION_001. The flux
   normalization needed below is also rederived directly in Section 4.
4. For the optional complete-cell application: B/BOUNDARY_JET_PROOF_001,
   C/EXPOSED_GEOMETRY_DRAFT, C/ACTIVE_FILLED_CELLS, ROOT_TWO_PHASE_CONTACT_001,
   and ROOT_ERRATA_001, all completely read. The self-contained B proof supplies
   boundary finite order in place of the older missing-BO wording in C's draft.
   Thus the actual dependency used is B §§1–5 -> exposed geometry §§3–8 ->
   active cells §§3–8, not an old acceptance label. The two-phase gcd restriction
   is background only, not an ingredient of the new capacity test.

Only elementary differentiation, Green's formula, the supplied exterior
uniqueness/regularity, and variational scalar elliptic problems are used below.
The variational constructions and their compatibility conditions are explained
where used. No external paper theorem is imported. No memory/search operation,
nested model, whole-problem verifier, Git, control, Goal, or service operation
was performed.

## 2. X0 challenge: gluing pays exactly a domain statement

Assume the original legal distinct nonnested pair has G1∩G2=E and equal complete
complex far fields. Rellich and continuation give equality on E. The sheaf
gluing of U1 and U2 therefore defines one Helmholtz field V on

\[
 G_1\cup G_2=\mathbb R^2\setminus
      (\overline{D_1}\cap\overline{D_2}). \tag{2.1}
\]

This says nothing about a PDE extension across the remaining closed set.
In particular its boundary may have corners or other contacts; it has not become
another legal smooth obstacle. Interior analyticity applies to (2.1), not through
its boundary. The same warning applies even when part of each original wall is
an interior nodal arc of V.

Use the supplied complete envelope Ω and its zero extension W*. With
\(\mu_j=q_j\,ds_{\Gamma_j}\), \(\mu_*=q_*\,ds_{\partial\Omega}\), put

\[
 Z=W_1+W_2-W_*,\qquad \Sigma=\mu_1+\mu_2-\mu_*.
\]

Then, with the full outgoing kernel \(\Phi=(i/4)H_0^{(1)}\),

\[
 LZ=\Sigma,\qquad Z=p-S\Sigma,\qquad L=\Delta+k^2. \tag{2.2}
\]

Under X0, Z is V on G1∪G2 and zero in the material intersection, with its
continuous zero traces interpreted weakly. Formula (2.2) retains nonexposed
original arcs and any coincident contributions; it does not replace them by a
freely chosen intersection density. The complete source transform is

\[
 F_\Sigma=F+F-F=F\ne0. \tag{2.3}
\]

Indeed F=0 would make each scattered field zero by exterior uniqueness, forcing
p=0 on a nonempty original wall, contrary to |p|=1. Moreover

\[
 \langle\Sigma,\bar p\rangle=-F(d),\qquad
 \Im\langle\Sigma,\bar p\rangle=-\mathcal R<0. \tag{2.4}
\]

Any compactly supported distributional patch ψ satisfies
\(\langle L\psi,\bar p\rangle=0\). Consequently a patch cannot justify
\(\Sigma+L\psi=0\): its full source still has (2.4). This is the old correct
source obstruction, explicitly retained, not a new X0 exclusion.

Constant phase on a nonempty genuine fluid open set would be a powerful
additional condition: a nonzero real projection of V would vanish there and
then in the connected original G_j. But along x=t d+R d-perp, with t arbitrary
and R tending to infinity, the original plane plus decaying scatter forbids
any such real projection from vanishing identically. Double zero walls alone
have not supplied that constant phase. Sections 3 and 5 identify the precise
terms lost in two tempting attempts to supply it.

## 3. First actual attack: the total-phase scalar ratio

Take the true N2 annulus A=D+\overline(D-), or one true complete bounded cell
C carrying an actual U_j, and write its actual total field U=u+iv. Both real
phases have zero trace on the entire boundary and are independent. The latter
follows by the same original-plane argument in Section 2, not by adding a
second illumination.

Away from u=0 set t=v/u and J_U=u∇v−v∇u. Direct differentiation gives

\[
 \operatorname{div}J_U=0,\qquad J_U=u^2\nabla t.
\]

For a regular positive level ε, the set \(A_\epsilon=\{|u|>\epsilon\}\)
lies away from the physical boundary. The exact identity is

\[
 \int_{A_\epsilon}u^2|\nabla t|^2
 =\int_{\partial A_\epsilon}tJ_U\cdot n
 =\int_{\partial A_\epsilon}
     \left(v\partial_n v+\frac{v^2}{\epsilon}|\nabla u|\right). \tag{3.1}
\]

To check the signs, on u=σε, σ=±1, the outward normal of {|u|>ε} has
\(\partial_nu=-\sigma|\nabla u|\). Substitute t=v/(σε). Both level sides
have the displayed positive 1/ε term. At a regular interior arc u=0 with
v≠0, that term cannot be discarded as ε decreases. No limiting regularity or
finite topology of all interior nodal sets is presumed in (3.1).

On a smooth true wall arc where ∂n u≠0, normal division extends t to
(∂n v)/(∂n u), and the weighted flux has zero wall trace. This observation
does not address points where ∂n u=0, or the interior levels in (3.1). The
level formulation retains both automatically. The supplied finite-normal-zero
result does not authorize removing neighborhoods of these zeros without their
boundary contributions.

If t had a sufficiently regular extension across *all* zeros, integration would
force its weighted gradient to vanish, and analytic continuation would force
constant phase. That extension is exactly the unpaid hypothesis. Smooth annular
Dirichlet fields f(r)cos(mθ), f(r)sin(mθ) have t=tan(mθ), with genuine interior
poles despite full zero wall traces. Section 8 constructs such f at the same
fixed k. This is a mathematical counterexample to the dropped-boundary-term
inference, not an original scattering counterexample.

**Outcome of this attack:** the positive quotient integral is balanced by actual
nodal-level flux. It cannot be set to zero from double-wall Dirichlet data.
The next attack changes the field being normalized and the boundary input: the
scattered field never vanishes on either actual wall.

## 4. Different input: normalize the actual scattered field

For strict N2 assume \(\overline{D_-}\Subset D_+\). On the actual annulus A,
use \(U=U_-\), \(s=U-p=-S_-q_-\). Equal exterior data and smoothness across
Γ+ imply U=0 and ∂ν+U=q+ there. Thus on both complete walls

\[
 s=-p,\qquad \nabla s=q_\pm\nu_\pm-ikd\,p.
\]

Define throughout the actual annulus

\[
 z=-\bar p\,s=1-\bar p\,U,\qquad
 \rho=|z|^2=|s|^2,\qquad J=\Im(\bar z\nabla z). \tag{4.1}
\]

These definitions use the complete source, not a truncated kernel. They give

\[
 z|_{\Gamma_\pm}=1,\qquad
 \nabla z|_{\Gamma_\pm}=-\bar p q_\pm\nu_\pm,\qquad
 J|_{\Gamma_\pm}=-\Im(\bar p q_\pm)\nu_\pm. \tag{4.2}
\]

There is no division by q or by its real part. In particular (4.2) remains
valid at every normal zero. Since Ls=0 and p has the fixed coefficient one,

\[
 \Delta z+2ikd\cdot\nabla z=0,\qquad
 \operatorname{div}(J+k\rho d)=0. \tag{4.3}
\]

The second vector field is precisely \(j_s=\Im(\bar s\nabla s)\).
The regular and volume terms have not disappeared under the gauge. In general

\[
 L(ph)=p\Delta h+2ikp\,d\cdot\nabla h
      =pLh+2ikp\,d\cdot\nabla h-k^2ph. \tag{4.4}
\]

Thus even an h satisfying Lh=0 does not make ph homogeneous. Where z≠0 and
\(\log z=a+ib\), the complete equations are

\[
 \Delta a+|\nabla a|^2-|\nabla b|^2-2kd\cdot\nabla b=0,
\quad
 \Delta b+2\nabla a\cdot\nabla b+2kd\cdot\nabla a=0. \tag{4.5}
\]

The forcing \(2kd\cdot\nabla a\) in the phase equation is generally nonzero.
This is not a homogeneous phase maximum principle.

Let \(\gamma=1/(8\pi)\). The given two-dimensional far-field normalization
yields, by direct integration on a large circle,

\[
 \lim_{R\to\infty}\int_{C_R}j_s\cdot n
       =k\left|\frac{e^{i\pi/4}}{\sqrt{8\pi k}}\right|^2
          \int_{S^1}|F|^2=\gamma\|F\|^2=:\mathcal R>0.
\]

Conservation in each actual exterior, and (4.2), therefore give

\[
 \int_{\Gamma_+}j_s\cdot\nu_+=\mathcal R,
 \quad \int_{\Gamma_-}j_s\cdot\nu_-=\mathcal R,
 \quad -\Im\int_{\Gamma_\pm}\bar p q_\pm=\mathcal R. \tag{4.6}
\]

The integral of kd·ν on a closed wall is zero. On A the outward normals are
n=ν+ and n=−ν−, respectively, so the inner-wall outward flux is −R. This
orientation is essential below.

## 5. All zeros retained: a regularized annular Hodge identity

Fix any ε>0. Use different notation from the level cutoff in Section 3:

\[
 t_\epsilon=\rho+\epsilon^2>0,\qquad
 a_\epsilon=J/t_\epsilon,\qquad
 \omega_\epsilon=\operatorname{curl}a_\epsilon.
\]

Write z=x+iy here only for its two real scalar components, and let
\(D_z=\partial_1x\partial_2y-\partial_2x\partial_1y\). Algebra gives

\[
 \boxed{\omega_\epsilon=
        \frac{2\epsilon^2D_z}{(\rho+\epsilon^2)^2}.} \tag{5.1}
\]

Indeed curl J=2D_z and \(\nabla\rho\times J=2\rho D_z\).
The regularization includes every interior zero, including nonisolated or
degenerate zeros. It is not replaced by a finite vortex list. Because z=1 on
each wall, aε has zero tangential trace there; Stokes gives
\(\int_A\omega_\epsilon=0\).

Let ψε be the zero-mean solution of

\[
 \Delta\psi_\epsilon=\omega_\epsilon,
       \qquad \partial_n\psi_\epsilon=0\text{ on }\partial A. \tag{5.2}
\]

This Neumann problem retains its constant kernel by fixing the mean. Its exact
compatibility was just proved. One can construct it by minimizing the
Dirichlet quadratic functional on mean-zero H1(A), using Poincare coercivity;
the weak Euler equation is
\(\int\nabla\psi_\epsilon\cdot\nabla\eta=-\int\omega_\epsilon\eta\).
Smooth annular boundary and smooth data give the usual smooth representative.
This scalar Laplace construction does not invert any Helmholtz resonance.

Set \(\mathsf J(v_1,v_2)=(-v_2,v_1)\). The field
\(a_\epsilon-\mathsf J\nabla\psi_\epsilon\) has zero curl and zero
tangential trace. Its period on a generator of the annulus is zero: move that
loop to a boundary and use the tangential trace and Stokes. Path integration
therefore supplies a single-valued real φε with

\[
 a_\epsilon=\nabla\varphi_\epsilon+\mathsf J\nabla\psi_\epsilon,
 \quad \varphi_\epsilon|_{\Gamma_+}=0,
 \quad \varphi_\epsilon|_{\Gamma_-}=c_\epsilon\in\mathbb R. \tag{5.3}
\]

No integer property of cε is asserted.

Let Hε minimize \(\int_A t_\epsilon|\nabla H|^2\) with H=1 on Γ− and H=0
on Γ+. Its strictly positive coefficient gives the unique weak solution
\(\operatorname{div}(t_\epsilon\nabla H_\epsilon)=0\).
Define the full-domain quantities

\[
 \mathcal C_\epsilon=\int_A t_\epsilon|\nabla H_\epsilon|^2>0,
 \quad \mathcal B_\epsilon=\int_A t_\epsilon d\cdot\nabla H_\epsilon,
 \quad \mathcal V_\epsilon=\int_A t_\epsilon
       \mathsf J\nabla\psi_\epsilon\cdot\nabla H_\epsilon. \tag{5.4}
\]

These are mathematical tests of actual fields, not new physical data. Positivity
of Cε follows because the two fixed trace values differ.

**Regularized full-data identity.** For every ε>0,

\[
 \boxed{\mathcal R+c_\epsilon\mathcal C_\epsilon
                 +k\mathcal B_\epsilon+\mathcal V_\epsilon=0.} \tag{5.5}
\]

Proof. The field
\(t_\epsilon(a_\epsilon+kd)=j_s+k\epsilon^2d\) is divergence free.
Test it against Hε. Only the inner boundary contributes, and its flux is −R;
the constant vector kε²d has zero integral flux on that closed wall. Thus

\[
 -\mathcal R=\int_A t_\epsilon
          (\nabla\varphi_\epsilon+\mathsf J\nabla\psi_\epsilon+kd)
               \cdot\nabla H_\epsilon.
\]

Now \(\varphi_\epsilon-c_\epsilon H_\epsilon\in H^1_0(A)\).
The weak equation for Hε kills its gradient pairing, leaving exactly (5.5).
Every term is finite for fixed ε; no limiting assertion near zeros was used.

One further exact bound records the size of the drift term without giving it
an invented sign. Since
\(\int_A d\cdot\nabla H_\epsilon=\int_{\Gamma_-}d\cdot n=0\), for any
real λ,

\[
 |\mathcal B_\epsilon|^2\le\mathcal C_\epsilon
        \int_A\frac{(t_\epsilon-\lambda)^2}{t_\epsilon}.
\]

The minimizing λ and the corresponding retained nonnegative bulk term are

\[
 \lambda_\epsilon=\frac{|A|}{\int_A t_\epsilon^{-1}},\qquad
 \mathcal T_\epsilon=\int_A t_\epsilon
               -\frac{|A|^2}{\int_A t_\epsilon^{-1}}\ge0.
\]

Consequently

\[
 |\mathcal R+c_\epsilon\mathcal C_\epsilon+
                      \mathcal V_\epsilon|^2
       \le k^2\mathcal C_\epsilon\mathcal T_\epsilon. \tag{5.6}
\]

This is an all-zero test; replacing cε by an integer or Vε by zero without
additional evidence would be a false use of its derivation.

## 6. Exact zero-free specialization and the surviving bulk term

Add, only for this subsection, the explicit condition s≠0 on the entire closed
annulus. Since s=−p on both walls, this is an interior nonvanishing condition.
Now ρ has a positive lower bound, a=J/ρ is smooth and curl free. Its period on
the annular generator is zero because z=1 on a full wall. Hence

\[
 z=\sqrt\rho\,e^{ib},\quad b|_{\Gamma_+}=0,
       \quad b|_{\Gamma_-}=2\pi m,\quad m\in\mathbb Z. \tag{6.1}
\]

The two boundary constants need not be the same. Zero winding around the hole
does not set their difference to zero. A path between the two walls can make
the image of z wind around zero while the generator period remains zero.

Define H, C, B, T by (5.4) and (5.6) with t=ρ. Directly testing
\(\operatorname{div}[\rho(\nabla b+kd)]=0\) against H proves (1.1).
Equivalently, as ε decreases to zero, ωε tends smoothly to zero, ψε tends to
zero by the mean-zero energy estimate, and (5.5) has the same limit. This
limit argument is used only under the positive lower bound.

Thus a hypothetical zero-free strict N2 pair must have

\[
 -\frac{\mathcal R+k\mathcal B}{2\pi\mathcal C}\in\mathbb Z. \tag{6.2}
\]

Violation of (6.2), or absence of an integer m satisfying (1.1)'s inequality,
excludes that **specified additional subclass/data configuration**. Neither
violation has been established for every actual geometry. The scalar phase
still varies in A, and the generally nonzero B exactly carries the forcing
in (4.5). If the stronger condition |U|<1 on the closed annulus holds, then
z=1−bar(p)U lies in the disk centered at 1 of radius less than 1; its principal
logarithm has zero values on both walls, so m=0. The necessary condition then is
\(\mathcal R^2\le k^2\mathcal C\mathcal T\), not R=0.

These are conditional tests, not assumptions added to X0 or N2. No normal-zero
exclusion, spectral simplicity, nonresonance, convexity, or analytic boundary
was used in Sections 4–5. Their only geometric specialization is strict N2.

## 7. Full actual-cell version for X0 and X2

Let C be any complete bounded Jordan comparison cell from the fully read R001
chain. Use the single original physical U_j on C, including any hidden common
fluid inside it. Do not identify it with U_ell there. Its full boundary has
zero trace: original j-wall arcs and the other wall's **exposed** arcs only.
Define z, ρ, J, tε, aε and ωε as above from this U_j and s_j.

The source formula remains
\(s_j=-S_{\Gamma_j}q_j\) with the entire original Γ_j. Other hidden wall arcs
inside C are ordinary curves in this field and are not assigned zero trace or
the other field's normal source. Thus all source arcs remain in their proper
roles even though the boundary of C contains only the specified arcs.

The one boundary component and z=1 give zero integral of ωε. Solve the weak
mean-zero Neumann problem (5.2) on C. The Lipschitz cell has the Poincare
inequality needed for the same variational construction. The curl-free
remainder has zero periods because C is simply connected, so it is an H1
gradient. Zero tangential trace makes its boundary value constant, which we
normalize to zero. These weak facts can be checked by local potential
construction, agreement up to constants on overlapping patches, and contraction
of loops; no smooth extension of the cell across its vertices is required.

Let H be any weak tε-harmonic function on C with an H1 boundary extension.
In particular do not assign discontinuous 0/1 data at adjacent corner arcs:
that would introduce an unpaid infinite-energy boundary test. Write
\(Q_n=\partial_{n_C}U_j\). It equals −q_j on own-wall arcs and +q_ell on
the other wall's exposed arcs, with the corresponding material normals. Then

\[
 \boxed{-\int_{\partial C}H\,\Im(\bar p Q_n)
 =k\int_C(\rho-1)d\cdot\nabla H
   +\int_Ct_\epsilon\mathsf J\nabla\psi_\epsilon\cdot\nabla H.} \tag{7.1}
\]

Proof. Test div[tε(aε+kd)]=0 against H. Its boundary normal trace is
−Im(bar(p)Q_n)+k(1+ε²)d·n. The gradient-potential contribution vanishes by
the weak equation for H and its zero-trace potential. Subtract the constant
vector's boundary integral using the divergence theorem. Since
tε−(1+ε²)=ρ−1, the remaining terms are exactly (7.1).

All vertices are handled by weak traces; no extra point atom is silently
inserted or deleted. The supplied actual regularity provides bounded first
derivatives of U_j on the cell closure. No q denominator occurs. If z is
nonzero on the closed cell, the curl correction can be set to zero by the
same positive-lower-bound argument, and a global phase with zero boundary
trace exists. It still solves the **forced** equation (4.5), not a homogeneous
one. Consequently this global phase is not a global *constant* phase.

For X0, this is a precise test on the two original wall contributions of every
cell of the glued V. For general X2 it is applied separately to each actual
U_j and does not cancel the other field's internal hidden trace. It does not
construct a smooth intersection obstacle or continue V through missing material.

## 8. Exact pressure test: positivity and zero relative phase can coexist

This is a local annular PDE test of a proposed implication, **not** a physical
same-far-field pair and not a search for one. It is useful because it preserves
the fixed k,d, both phases, smooth double closed walls, and the full nonzero
bulk drift in the new test.

Rotate coordinates only for this computation so d=(1,0), keeping k fixed.
Choose an integer l≥1 and a radius a with J_l(ka)≠0, sufficiently large that
\(k^2-(l^2-1/4)/r^2\ge k^2/2\) for r≥a. Let f solve

\[
 f''+r^{-1}f'+(k^2-l^2/r^2)f=0,\qquad f(a)=0,\quad f'(a)=1.
\]

It has a next zero b>a. For a direct check, y=√r f satisfies
y''+Q(r)y=0 with Q≥k²/2. In the continuous polar coordinates of (y',cy),
c=k/√2, its angular derivative is
\(c(y'^2+Qy^2)/(y'^2+c^2y^2)\ge c\). It must reach its next y=0 in finite
distance. At a zero f'≠0 by ODE uniqueness. The Bessel Wronskian gives
\(f\) proportional to
\(Y_l(ka)J_l(kr)-J_l(ka)Y_l(kr)\), so J_l(kb)≠0 as well: otherwise that
formula and J_l(ka)≠0 would force J_l and Y_l to vanish together at kb.

On a<r<b set

\[
 U=t f(r)e^{il\theta},\qquad s=-p+U,\qquad z=1-\bar p U.
\]

The real and imaginary parts of U are independent real Dirichlet eigenfields
on this smooth annulus. Its normal sources are the actual derivatives of this
specified local field, not projected loads. Put

\[
 C_l=2\pi b f'(b)(-i)^l J_l(kb)\ne0.
\]

The usual Fourier coefficient of the plane, equivalently its elementary
Jacobi–Anger expansion, gives the exact outer scattered flux

\[
 R_{\rm loc}=-\Im(t C_l).
\]

Take t=−iδ/C_l with δ>0 small. Then R_loc=δ>0, and taking δ smaller if
necessary ensures |U|<1/2 on the closed annulus. Thus z is zero-free, its
relative phase integer is zero, and the exact capacitary identity reads

\[
 \mathcal B=-\delta/k\ne0.
\]

This supplies the nonzero drift term rather than deleting it. It defeats
the inference “two closed walls plus positive flux plus zero phase integer
force zero radiation.” No density matching or numerical optimization was used.

The test does **not** satisfy the original outgoing scattering condition. This
can be diagnosed on the complete physical outer circle without ambiguity.
For the n-th angular coefficient of s, its exterior outgoing DtN defect at b is

\[
 [\partial_r s-\Lambda_{\rm out}s]_n
 =\frac{2i\,i^n}{\pi bH_n^{(1)}(kb)}
            +t f'(b)\,\mathbf1_{n=l}. \tag{8.1}
\]

Every n≠l is nonzero by the J/Y Wronskian. Equation (8.1) only documents why
the pressure test is nonphysical. It is not offered as a finite-mode proof
for an arbitrary actual annular field, whose full kernel and all outgoing
channels remain intact.

The same f gives the ratio test in Section 3 by taking u=f cos(lθ), v=f sin(lθ).
No external existence theorem for a special resonant annulus is needed.

## 9. What is new, what is reused, and what is still unpaid

| Item | Accurate status |
|---|---|
| X0 gluing, full intersection source, nonzero source plane pairing | Reused starting identities, explicitly reconstructed; not a new exclusion |
| Two independent actual real phases; complete Jordan cells | Supplied proof chain read in full; not a new result |
| Total-phase quotient (3.1) | Executed failure diagnosis; interior nodal-level flux blocks the proposed constant-phase inference |
| Regularized scattered phase (5.1)–(5.6) | New author calculation in this packet; all-zero capacity identity and bound; no independent acceptance |
| Zero-free quantization (6.1)–(6.2) | Conditional necessary test; does not assert zero-freeness or fixed relative integer for actual pairs |
| Complete-cell test (7.1) | New author calculation; both original wall contributions and body/curl terms explicit |
| Smooth annular local pressure test | Exact counterexample to a weakened intermediate inference; explicitly fails outgoing data, not an original counterexample |
| R010 orthogonal violating class | Its documented limited acceptance is preserved; A001/R1 proof was not used or independently re-audited here |

No general qualitative source exclusion I, no newly excluded original geometric
class, and no complete X0/N2/X2/M/original theorem are claimed. Conditional
tests remain author-level. In particular there is no independent review of this
new derivation and no verifier submission.

**Single first unpaid arrow:** the original complete outgoing Cauchy condition
has not been shown to make the exact actual-field compatibility (5.5), or its
complete-cell form (7.1), impossible. Its positive flux alone demonstrably does
not do so. The unpaid quantities are specifically the bulk drift and the
regularized curl correction (and, on an annulus, the relative phase difference).

The next actionable comparison is narrow: for any proposed X0 global-phase
argument, insert its actual U_j into (7.1), state its claimed control of
\(\int(\rho-1)d\cdot\nabla H\) and the ψε term for legitimate continuous
boundary tests, and check that control against (4.5). For a zero-free N2
candidate, retain the measured exterior flux and compute the relative integer
in (6.2); setting m=0 requires an actual lifting argument such as |U|<1.
No all-purpose source-exclusion lemma is recommended without these specific
terms being paid.

## 10. Reproduction and persistence

Read the exact sources in the ledger. Reproduce algebraically: (3.1)'s two level
normal signs; the gauge derivative (4.2); the full drift (4.3)–(4.5); the
two-dimensional flux constant; curl formula (5.1); Neumann mean compatibility;
the zero annular period; the inner-boundary minus sign in (5.5); the optimized
weighted Cauchy inequality; and the cancellation of the constant drift in
(7.1). Finally check the annular ODE, plane coefficient, and nonzero DtN defect
of Section 8. No floating-point estimate or executable mathematical certificate
is part of the argument.

All persistence is ordinary visible files under results/R011_C. The former
memory/search denials and missing receipts remain unchanged. Hash verification
is distinguished from actual reading in READ_LEDGER_001.json. A hash is not
proof verification. The requested four files, lane RESULT.md, STATE_DELTA.json,
DEPENDENCY_GRAPH.mmd, and CHECKSUMS.sha256 accompany this derivation. The
included ledger-generation script and its raw output concern file evidence
only, not numerical mathematical claims.
