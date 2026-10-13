# A1 frontier — 2026-10-13, before 03:15:50 UTC

For every hypothetical original strictly nested CB pair D_-⊂⊂D_+, let Ω=D_+\overline{D_-}, E=ker(−Δ_D,Ω−k²), and retain a real orthonormal basis φ_1,…,φ_m of the WHOLE E. Original p=exp(ikd·x), coefficient one. Both actual source normals are material-outward: q_-=∂ν−U, q_+=∂ν+U.

First saved Green identity:

    ∫Γ+ conjugate(p)q_+ − ∫Γ− conjugate(p)q_- = 0.

It is automatic, with the same identity for every shell mode; it excludes no original source.

Concrete response annihilator and retained original plane:

    T=p−Σ_l⟨φ_l,p⟩φ_l,
    ⟨T,e⟩=0 (every e∈E),
    ⟨T,p⟩=C_p=|Ω|−Σ_l|⟨φ_l,p⟩|²>0.

Complete complementary correction: z=(k²−A)^−1_Q T, with zero complete Dirichlet trace, Πz=0, Lz=T. Its exact full conormal residual is

    ∫Γ+ conjugate(p)∂ν+z − ∫Γ− conjugate(p)∂ν−z = C_p.

For the actual s=U−p, ⟨T,s⟩=−C_p. Thus the test really annihilates every compatible shell response while retaining p; its nonzero residue is exactly paid by the complementary conormal on BOTH original walls. No inverse on resonant modes, no zero density division, no mode truncation, no added incident data.

First gap: an independent outgoing/source restriction defeating this computed compensation. These formulas alone give no source exclusion. Continuing by inserting both actual layer sources and computing their matrix coefficients, rather than defining a distance to a matching range.

Status: unverified helper derivation, no native submission. Dependencies read at scoped interfaces: ccec61f8b1a236b2 (original nested shell and Green identities); cebbd3205314890e / Stage07 max2 round32 (complete spectral and conormal bookkeeping; its special X conclusions are NOT imported into N); edce6d1507222d53 §2 (actual sources and distributional signs). Native fact_search/get returned tool errors; direct accepted bodies used.
