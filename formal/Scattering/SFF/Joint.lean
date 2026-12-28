import SFF.Annulus

/-! Where finite-dimensional degree is needed in the infinite-dimensional
    construction. All boundary and finite-dimensional restriction arguments
    are separate from the continuation principle proved in Continuation. -/
noncomputable section
open Set
namespace SingleWave

variable {ρ K : ℝ} {T : Modes × ℂ → Modes} {c : Modes × ℂ → ℂ}

def embed {n : ℕ} (x : ↥(slots n) × ℂ) : Modes × ℂ := (x.1.val,x.2)

lemma embed_mem {n : ℕ} {x : ↥(slots n) × ℂ} (hx : x ∈ zone ↥(slots n) ρ) :
    embed x ∈ Domain ρ annulus := mem_domain.mpr hx

def stage (T : Modes × ℂ → Modes) (c : Modes × ℂ → ℂ) (n : ℕ)
    (z : ℝ × (↥(slots n) × ℂ)) : ↥(slots n) × ℂ :=
  (z.2.1 - (1-z.1) • project n (T (embed z.2)),
    (1-z.1) • c (embed z.2) + z.1 • c (0,z.2.2))

theorem Bounds.stage_continuous (h : Bounds ρ K annulus T c) (n : ℕ) :
    ContinuousOn (stage T c n) (Icc 0 1 ×ˢ zone ↥(slots n) ρ) := by
  let S := Icc (0:ℝ) 1 ×ˢ zone ↥(slots n) ρ
  let E : ℝ × (↥(slots n) × ℂ) → Modes × ℂ := fun z => embed z.2
  have ec : ContinuousOn E S := by unfold E embed; fun_prop
  have em : MapsTo E S (Domain ρ annulus) := fun _ hz => embed_mem hz.2
  have pc := (continuous_project n).comp_continuousOn (h.regular.comp ec em)
  have cc := h.controls.comp ec em
  have zc := h.zero_slice.comp (f := fun z : ℝ × (↥(slots n) × ℂ) => z.2.2)
    (s := S) (by fun_prop) (fun _ hz => hz.2.2)
  have sc : ContinuousOn (fun z : ℝ × (↥(slots n) × ℂ) => 1 - z.1) S := by fun_prop
  exact ((continuous_snd.fst.continuousOn).sub (sc.smul pc)).prodMk
    ((sc.smul cc).add (continuous_fst.continuousOn.smul zc))

theorem Bounds.projected (h : Bounds ρ K annulus T c) (edges : Edges (fun z => c (0,z)))
    (degree : AnnularContinuation) : Projected ρ annulus T c := by
  intro n
  have avoid : ∀ s ∈ Icc (0:ℝ) 1, ∀ p ∈ zone ↥(slots n) ρ, face ρ p →
      stage T c n (s,p) ≠ 0 := by
    intro s hs p hp hb eq
    exact h.no_boundary_zero n hs (embed_mem hp) hb (congrArg embed eq)
  have last : ∀ p ∈ zone ↥(slots n) ρ, stage T c n (1,p) = (p.1,c (0,p.2)) := by
    intro p _
    simp [stage]
  obtain ⟨p,hp,hz⟩ := degree ↥(slots n) ρ h.pos _ h.zero_slice edges
    (stage T c n) (h.stage_continuous n) avoid last
  have e : deformation T c n 0 (embed p) = 0 := congrArg embed hz
  simp only [deformation,sub_zero,one_smul,zero_smul,add_zero,Prod.mk_eq_zero,sub_eq_zero] at e
  exact ⟨embed p,embed_mem hp,e⟩

/-- In the absence of the field equation the logarithmic argument suffices. -/
theorem Bounds.control_root (h : Bounds ρ K annulus T c) (data : LoopData c) :
    ∃ z ∈ annulus, c (0,z) = 0 :=
  (h.edges data).zero h.zero_slice

/-- Conditional proof of the exact joint root for one fixed physical device
    family, with the product-degree result explicitly supplied as an input. -/
theorem Bounds.joint_root (h : Bounds ρ K annulus T c) (data : LoopData c)
    (degree : AnnularContinuation) :
    ∃ p ∈ Domain ρ annulus, p.2 ∈ interior annulus ∧ ‖p.1‖ ≤ ρ/2 ∧ p.1 = T p ∧ c p = 0 :=
  h.full_root (h.projected (h.edges data) degree)

/-- Conditional only. None of the solver data, degree or uniqueness
    assumptions have been eliminated from the final statement. -/
theorem conditional_counterpair {e : Direction} (h : Bounds ρ K annulus T c)
    (data : LoopData c) (degree : AnnularContinuation)
    (eval : Modes → Wave)
    (realize : ∀ p ∈ Domain ρ annulus, ∃ D : Components 1 e, Feedback D eval p.1 (T p) (c p))
    (unique : ∀ k : ℝ, 0 < k → ∀ d : Direction, ExteriorUniqueness k d) :
    MainStatement :=
  reduce_to_normalized h (h.projected (h.edges data) degree) eval realize unique

end SingleWave
