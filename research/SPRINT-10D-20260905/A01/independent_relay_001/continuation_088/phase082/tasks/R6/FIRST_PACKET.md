# R6 first mathematical packet: physical flux selection and a phase countertest

RH_MODE=RETHLAS_ONLY. History-aware new context; configured Astra/ultra, effective backend UNVERIFIED. Author derivations only; no fresh verifier or formalization was launched. The original unrestricted single-unit-plane problem remains UNRESOLVED.

## 1. What the primary proof actually supplies

Primary source: Olha Ivanyshyn, Rainer Kress, Pedro Serranho, *Huygens' principle and iterative methods in inverse obstacle scattering*, Advances in Computational Mathematics 33 (2010), 413–429. `paper_id=IKS-2010-Huygens`; DOI `10.1007/s10444-009-9135-6`; no arXiv id used. Publisher PDF downloaded and extracted locally; definitions in Sections 1–2 and the complete proofs in Section 3 were read. Local source files are `downloads/c018/C088_R6/Ivanyshyn_Kress_Serranho_2010.pdf` and `.txt`.

Here is the complete operative statement of Theorem 3.3 in disambiguated notation. The paper parameterizes the complete wall as an injective smooth map X:S^(m-1)→R^m, m=2 or 3. Its incident field is u^i. Let A(X,ψ) be the trace of the outgoing single-layer potential on the wall and A∞(X,ψ) its far field, with ψ including the surface Jacobian and with physical density −∂νu. Assume k² is not an interior Dirichlet eigenvalue, and set ψ=−A(X,·)^(-1)(u^i∘X). Let F(X)=A∞(X,ψ). Then a displacement Q solves

    F'(X;Q)=f_measured−F(X)

if and only if Q together with

    χ=−A(X,·)^(-1)[A'(X,ψ;Q)+(∇u^i∘X)·Q]

solves the simultaneous equations

    A∞'(X,ψ;Q)+A∞(X,χ)=f_measured−A∞(X,ψ),
    A'(X,ψ;Q)+(∇u^i∘X)·Q+A(X,χ)=−A(X,ψ)−u^i∘X.

The complete proof is block elimination: the second equation determines χ, and substitution into the first is the product/chain-rule expression for F'. Conversely that expression and the displayed χ satisfy both equations. Corollary 3.4 adds the interior Neumann nonresonance assumption for its injectivity/dense-range conclusion at the exact solution. Neither statement supplies a finite-displacement uniqueness implication. The restriction to a wall globally parameterized by a sphere is also narrower than the original arbitrary topology/components.

This is a targeted proof audit, not a claim that the literature theorem fails. In particular, its Dirichlet nonresonance assumption prevents the exact ambiguity below. Its local role must not be promoted to an unrestricted two-obstacle result.

## 2. Exact physical-density selector, including every material component

### Statement and hypotheses

Let D be any original admissible obstacle, Γ=∂D, p(x)=exp(ikx·d), and q=∂νU_D the actual physical trace. Let

    (Sφ)(x)=∫Γ exp(ik|x−y|)/(4π|x−y|) φ(y) dS_y,
    Vφ=γSφ,
    ∂ν^±Sφ=(K'∓1/2 I)φ,

where + is the exterior side and ν points from material into fluid. All identities can be read in H^(-1/2)→H^(1/2) and the corresponding normal-trace spaces. Smooth densities suffice for the explicit countertest.

Define the interior Dirichlet eigenspace

    E_D={e∈H¹_0(D):(Δ+k²)e=0 in D}.

Then every solution φ of Vφ=p|Γ is of the form

    φ=q−∂νe,     e∈E_D.

Every such φ gives the same exterior physical field p−Sφ=U_D and hence the same far field. Among them, the actual flux is selected exactly by

    (1/2 I+K')φ=∂νp.                         (P)

Thus merely solving the Huygens field and data equations does not make an arbitrary density the actual induced normal trace at an interior Dirichlet resonance. Adding (P) restores that interpretation but adds no new geometric restriction to actual physical data.

### Dependencies and proof

The only scattering ingredients are exterior Dirichlet uniqueness, the outgoing Green representation, and the single-layer jump relation. They apply to the full obstacle with connected exterior, without a connected-material hypothesis. Their uses are explicit:

1. The outgoing representation of the physical field is U_D=p−Sq in G_D. Green's formula component by component gives Sq=p in D. Hence Vq=p and the own-solid zero extension is precisely p−Sq.
2. If Vφ=p, p−Sφ has the required zero boundary and outgoing scattered part −Sφ, so exterior uniqueness gives p−Sφ=U_D throughout G_D. Put e=(p−Sφ)|D. This solves the interior Helmholtz equation and has zero Dirichlet trace, so e∈E_D.
3. Taking the two normal traces yields

       q=∂νp−(K'−1/2 I)φ,
       ∂νe=∂νp−(K'+1/2 I)φ,

   whence q=φ+∂νe. This proves the asserted representation.
4. Conversely, Green's formula for any e∈E_D with η=∂νe gives Sη=e in D and Sη=0 in G_D. Therefore φ=q−η solves Vφ=p and has the same exterior field.
5. Equation (P) is equivalent to ∂νe=0. If e has both traces zero, its zero extension solves Helmholtz across Γ distributionally. It vanishes on an exterior open set, and unique continuation gives e=0 on each connected material component. Consequently φ=q. Conversely q satisfies (P) by step 1 and the interior normal trace.

No source sheet or interior eigenspace has been discarded. This is the material-interior kernel E_D, not the shell eigenspace E from C087 REQ3, and the distinction matters.

### Exact fixed-plane sphere hostile test

For the original arbitrary k choose the legal ball D=B_a(0), a=π/k, and retain p=exp(ikx·d) with coefficient one and the original d. Let

    e(x)=j₀(k|x|)=sin(k|x|)/(k|x|),
    η=∂νe|Γ=−1/a.

Here e is regular at the origin, e=0 on Γ, and η is nonzero. Direct integration over the sphere gives

    S1(r)=a exp(ika) j₀(kr)               for r<a,
    S1(r)=a² j₀(ka) exp(ikr)/r            for r>a.

Since ka=π, Sη=e inside and zero outside. Therefore all densities q+tη, t∈C, have the same Huygens boundary equation and the same physical plane-wave far field; only t=0 is the actual induced flux. Their selector defect is

    [(1/2+K')(q+tη)−∂νp]=tη.

This is an exact ambiguity of representation at one unchanged physical obstacle. It is neither a physical density freedom nor a second obstacle nor a counterexample to the original problem.

### Original-terminal effect and limitation

For an actual pair (D₁,D₂), both actual q_j already satisfy (P) on their own complete walls. Consequently (P) cannot by itself make the joint-trace annihilation condition stricter. The first unsupported implication in importing the IKS simultaneous system would be: "its separately represented flux variables are automatically actual physical traces at all k." The displayed correction closes that interpretation gap only. The remaining original arrow is geometric: exclude or realize a distinct pair of actual walls after both selectors and full far-field equality hold.

## 3. The local phase constraint and its exact mean cancellation

### Statement and hypotheses

Let Γ₀ be one complete smooth wall component of an original obstacle and U its actual unit-plane total field on the fluid side. Let q=∂νU. For sufficiently small positive t, use the normal tube x=y+tν(y), with H=κ₁+κ₂ and |A|²=κ₁²+κ₂², using the convention κ_j=1/a on an outward sphere of radius a.

Then uniformly on Γ₀,

    U(y+tν)=tq−(t²/2)Hq
       +(t³/6)[(H²+|A|²−k²)q−ΔΓq]+O(t⁴).       (N)

In particular

    Im(U(y+tν) conjugate(q))
       =−(t³/6) Im((ΔΓq) conjugate(q))+O(t⁴),
    ∫Γ₀ Im((ΔΓq) conjugate(q)) dS=0.              (C)

Zeros of q are retained; no division by q is used.

### Derivation

In normal coordinates Δ=∂t²+H_t∂t+ΔΓ_t, with H'_0=−|A|². The zero Dirichlet trace gives all tangential derivatives of U at t=0 equal to zero. Helmholtz therefore first gives U_tt(0)=−Hq. Differentiating once in t gives

    U_ttt(0)=−H'_0q−H U_tt(0)−ΔΓq−k²q
             =(H²+|A|²−k²)q−ΔΓq.

The derivative of the tangential operator acting on U contributes zero at t=0 because U|Γ₀ is identically zero. Taylor's theorem gives (N). The first two coefficients and the scalar geometric part of the third become real after multiplication by conjugate(q). This proves the pointwise part of (C). Finally integration by parts on the complete boundary component gives

    ∫Γ₀ (ΔΓq) conjugate(q)=−∫Γ₀ |∇Γq|²,

which is real and proves the last assertion.

### Failed attempted implication

I tested whether a strict common sign of the first phase mismatch could supply a two-wall obstruction. Equation (C) prevents a nonzero one-sign cubic coefficient on any complete wall component. It is a divergence effect, not a scattering positivity theorem. Moreover, (N) is a tube expansion; extending it across finite nonnested geometry, focal points, or hidden fluid would be unsupported.

## 4. A full fixed-plane, finite-displacement countertest to phase averaging

### Exact statement

Let a>0, b>a, and retain the original k,d. Let U_a be the actual physical total field for B_a(0) under the original unit plane, and q_a=∂rU_a at r=a. Then

    Im ∫S² U_a(bω) conjugate(q_a(aω)) dω=0        (A)

for every b>a. Nevertheless the complete complex far fields of B_a and B_b are different whenever a≠b. Thus the averaged phase compatibility (A) gives no separation even for these actual legal nested geometries.

### Complete proof of (A)

Write the smooth angular expansions of U_a(r,ω) and q_a(aω) in orthonormal spherical harmonics. Each harmonic coefficient satisfies the real radial equation

    u''+(2/r)u'+[k²−l(l+1)/r²]u=0,
    u(a)=0,    u'(a)=q_lm.

By uniqueness of this ordinary differential equation,

    u_lm(r)=f_l(r) q_lm,
    f_l(r)=k a²[j_l(ka)y_l(kr)−y_l(ka)j_l(kr)].

The real spherical Bessel functions have Wronskian j_l(z)y_l'(z)−j_l'(z)y_l(z)=1/z², so f_l(a)=0 and f_l'(a)=1. All f_l(r) are real for real r. Parseval now gives

    ∫S² U_a(bω) conjugate(q_a(aω))dω
        =Σ_lm f_l(b)|q_lm|² ∈R.

This use of Parseval is justified by Cauchy–Schwarz for the two smooth angular traces; it does not require interchanging a large-radius limit with an infinite-degree expansion. Equation (A) follows. The same argument applies to an arbitrary incident entire field, but here the field is specifically the required unit plane.

### Complete proof that the two balls have distinct far fields

Rotate coordinates for computation so that μ=ω·d; no physical incident direction is changed. For z=ka the unit-plane partial-wave coefficients of the scattered field are

    −i^l(2l+1) [j_l(z)/h_l^(1)(z)] h_l^(1)(kr)P_l(μ).

All incident coefficients are nonzero. Equality of the entire far fields therefore requires equality of j_l(z)/h_l^(1)(z) for every l at z=ka and z=kb.

For l=0,

    j₀(z)/h₀^(1)(z)=(1−exp(−2iz))/2.

Thus kb−ka=nπ for an integer n. Put z=ka and c=nπ. For l=1 use

    j₁(z)=(sin z−z cos z)/z²,
    h₁^(1)(z)=−exp(iz)(z+i)/z².

After cancellation of the common signs at z+c, equality would require

    [sin z−(z+c)cos z](z+i)
       =[sin z−z cos z](z+c+i).

Subtracting yields −c(sin z+i cos z)=0. Since sin z+i cos z=i exp(−iz) is nonzero, c=0. Hence a=b, contradiction.

An especially transparent exact test chooses a=π/k and b=2π/k. Then both l=0 ratios vanish, but the difference of the l=1 scattering ratios is

    −iπ/[(2π+i)(π+i)] ≠ 0.

The continued U_a has a nonzero l=1 coefficient on r=b. Thus b is not a zero wall; its averaged phase with the actual q_a nevertheless vanishes exactly.

### What this tests and what it does not

This rejects the specific scalar collapse from a full trace condition to one integrated continuation phase. It does not refute the full complex polarized B_d(h), which detects the full far-field difference. It is different from the C087 real-relative-energy zero example: (A) is an imaginary cross-phase functional, it vanishes for every concentric evaluation radius, and it uses the original plane rather than an auxiliary Herglotz shell resonance.

## 5. Actual executable test and first remaining obligation

`check.py` was executed with the permitted existing interpreter. It checks the exact radial identities using standard-library floating-point functions, retains the infinite-series proof above as the mathematical basis, and prints finite truncations l≤16,24,32. The output is explicitly non-certified. For k=1,a=π,b=2π it found the integrated imaginary value about −1.30e−16 while the l=1 scattering-ratio difference was about 0.14977. Pointwise phase samples had both signs (approximately −1.34978 at μ=−1 and +0.63336 at μ=0), as expected from cancellation. These decimals are diagnostics, not proof premises.

Reproduce from the workspace:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_082/tasks/R6/check.py

The exact equations above require no runtime. The local tools had no numpy/scipy/sympy/pypdf; no installation was attempted. Existing `D:/texlive/2023/bin/windows/pdftotext.exe` extracted the public primary source.

Exactly one first original open arrow remains in this lane:

> Exclude or realize a distinct complete second smooth wall for the same unit-plane physical field while retaining the pointwise complex continuation constraint and the actual physical flux selectors on both full geometries.

The strongest next executable obligation is a **pointwise**, resonance-safe return test on the same geometry: first recompute actual q from the direct exterior problem (or impose both Vq=p and (P)); then solve the real normal-displacement residual Re U=Im U=0 on the entire trial wall, retaining every mode and a validated tail. The scalar mean in (A) must not be used as the objective or stopping criterion. A finite residual alone remains insufficient for either original alternative. This is a concrete discriminator for a proposed implementation, not a promise of an admissible pair and not the claimed closure of the open arrow.

Terminal verdict for this packet: CHECKPOINT.

## Additive preparation-path correction (2026-09-27)
The six primary-source PDF/text files formerly recorded under `downloads/c018/C088_R6/` have been relocated byte-for-byte to this task's `sources/` subdirectory. All six old references in this packet now resolve through `PREPARATION_PATH_CORRECTION.json`, which records exact old/new paths and matching SHA-256 values. Original preparation paths are retained as historical provenance only. No older downloads or phase artifacts were changed.
