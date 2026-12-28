import Mathlib.Analysis.InnerProductSpace.Laplacian
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Analytic.Composition
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Single-wave sound-soft scattering in three real dimensions.
    All fields are total Lean functions. The domain conditions below specify
    where each of them has to satisfy its analytic obligations. -/
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian
namespace SingleWave

abbrev Space := EuclideanSpace ℝ (Fin 3)
abbrev Wave := Space → ℂ
abbrev Body := Set Space
abbrev Direction := {θ : Space // ‖θ‖ = 1}
abbrev Pattern := Direction → ℂ

def plane (k : ℝ) (d : Direction) : Wave := fun x =>
  Complex.exp (Complex.I * ((k * inner ℝ d.val x : ℝ) : ℂ))

def Exterior (D : Body) : Body := (closure D)ᶜ

/-- Near each boundary point D is the negative side of an analytic submersion. -/
def Wall (D : Body) : Prop :=
  ∀ x ∈ frontier D, ∃ f : Space → ℝ, AnalyticAt ℝ f x ∧ f x = 0 ∧
    fderiv ℝ f x ≠ 0 ∧ ∀ᶠ y in 𝓝 x, y ∈ D ↔ f y < 0

structure Admissible (D : Body) : Prop where
  nonempty : D.Nonempty
  bounded : Bornology.IsBounded D
  open_set : IsOpen D
  analytic : Wall D
  connected : IsConnected (Exterior D)

def Helmholtz (k : ℝ) (u : Wave) (x : Space) : Prop :=
  ContDiffAt ℝ 2 u x ∧ (Δ u) x + (k^2 : ℝ) • u x = 0

def radiationError (k : ℝ) (u : Wave) (r : ℝ) (θ : Direction) : ℂ :=
  r • (fderiv ℝ u (r • θ.val) θ.val - Complex.I * (k : ℂ) * u (r • θ.val))

/-- The limit is uniform in direction. -/
def Sommerfeld (k : ℝ) (u : Wave) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℝ in atTop, ∀ θ : Direction, ‖radiationError k u r θ‖ < ε

/-- Remove exp(ikr)/(4πr) from the scattered wave. -/
def amplitude (k : ℝ) (u : Wave) (r : ℝ) (θ : Direction) : ℂ :=
  (4 * Real.pi * r : ℝ) • (Complex.exp (-Complex.I * ((k*r : ℝ) : ℂ)) * u (r • θ.val))

/-- A uniform O(1/r) remainder in the amplitude, i.e. O(1/r²) in the field. -/
def Far (k : ℝ) (u : Wave) (f : Pattern) : Prop :=
  ∃ C : ℝ, ∀ᶠ r : ℝ in atTop, ∀ θ : Direction, r * ‖amplitude k u r θ - f θ‖ ≤ C

structure ExteriorWave (k : ℝ) (D : Body) (u : Wave) (f : Pattern) : Prop where
  trace : ContinuousOn u Dᶜ
  pde : ∀ x ∈ Exterior D, Helmholtz k u x
  outgoing : Sommerfeld k u
  far : Far k u f

def Solves (k : ℝ) (d : Direction) (D : Body) (u : Wave) (f : Pattern) : Prop :=
  ExteriorWave k D u f ∧ ∀ x ∈ frontier D, plane k d x + u x = 0

variable {k : ℝ} {u v : Wave} {f g : Pattern} {A B : Body}

theorem Far.limit (h : Far k u f) (θ : Direction) :
    Tendsto (fun r : ℝ => amplitude k u r θ) atTop (𝓝 (f θ)) := by
  obtain ⟨C, hC⟩ := h
  rw [tendsto_iff_norm_sub_tendsto_zero]
  refine squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _) ?_
    ((tendsto_const_nhds (x := C)).div_atTop (tendsto_id (α := ℝ)))
  filter_upwards [hC, eventually_gt_atTop (0:ℝ)] with r hr hp
  exact (le_div_iff₀' hp).mpr (hr θ)

theorem Far.unique (h : Far k u f) (h' : Far k v g)
    (e : ∀ᶠ r : ℝ in atTop, ∀ θ : Direction, u (r • θ.val) = v (r • θ.val)) : f = g := by
  funext θ
  apply tendsto_nhds_unique _ (h'.limit θ)
  apply (h.limit θ).congr'
  filter_upwards [e] with r hr
  simp only [amplitude, hr θ]

theorem Far.add (hu : Far k u f) (hv : Far k v g) : Far k (u+v) (f+g) := by
  obtain ⟨M,hm⟩ := hu
  obtain ⟨N,hn⟩ := hv
  refine ⟨M+N, ?_⟩
  filter_upwards [hm, hn, eventually_ge_atTop (0:ℝ)] with r hm hn hr
  intro θ
  have eqn : amplitude k (u+v) r θ - (f+g) θ =
      (amplitude k u r θ - f θ) + (amplitude k v r θ - g θ) := by
    simp only [amplitude, Pi.add_apply, mul_add, smul_add]
    abel
  rw [eqn]
  exact (mul_le_mul_of_nonneg_left (norm_add_le _ _) hr).trans
    (by rw [mul_add]; exact add_le_add (hm θ) (hn θ))

lemma at_infinity (h : Bornology.IsBounded A) :
    ∀ᶠ r : ℝ in atTop, ∀ θ : Direction, r • θ.val ∈ Exterior A := by
  obtain ⟨C,hC⟩ := isBounded_iff_forall_norm_le.mp h.closure
  filter_upwards [eventually_gt_atTop C, eventually_ge_atTop (0:ℝ)] with r hr h0
  intro θ hbad
  have hh := hC _ hbad
  rw [norm_smul, θ.property, mul_one, Real.norm_eq_abs, abs_of_nonneg h0] at hh
  exact hr.not_ge hh

theorem ExteriorWave.add (hu : ExteriorWave k A u f) (hv : ExteriorWave k B v g)
    (ha : Bornology.IsBounded A) (hb : Bornology.IsBounded B) :
    ExteriorWave k (A ∪ B) (u+v) (f+g) := by
  refine ⟨(hu.trace.mono (compl_subset_compl.mpr subset_union_left)).add
    (hv.trace.mono (compl_subset_compl.mpr subset_union_right)), ?_, ?_, hu.far.add hv.far⟩
  · intro x hx
    rw [Exterior, closure_union, compl_union] at hx
    obtain ⟨du, eu⟩ := hu.pde x hx.1
    obtain ⟨dv, ev⟩ := hv.pde x hx.2
    refine ⟨du.add dv, ?_⟩
    rw [du.laplacian_add dv, Pi.add_apply, smul_add, add_add_add_comm, eu, ev, add_zero]
  · intro ε hε
    filter_upwards [hu.outgoing (ε/2) (half_pos hε), hv.outgoing (ε/2) (half_pos hε),
      at_infinity ha, at_infinity hb] with r hru hrv hra hrb
    intro θ
    have du := (hu.pde _ (hra θ)).1.differentiableAt (by norm_num)
    have dv := (hv.pde _ (hrb θ)).1.differentiableAt (by norm_num)
    have e : radiationError k (u+v) r θ =
        radiationError k u r θ + radiationError k v r θ := by
      simp only [radiationError, fderiv_add du dv, add_apply, Pi.add_apply,
        mul_add, smul_sub, smul_add]
      abel
    rw [e]
    exact (norm_add_le _ _).trans_lt ((add_lt_add (hru θ) (hrv θ)).trans_eq (add_halves ε))

theorem ExteriorWave.restrict (hu : ExteriorWave k A u f) (h : A ⊆ B) : ExteriorWave k B u f :=
  ⟨hu.trace.mono (compl_subset_compl.mpr h), fun x hx =>
    hu.pde x ((compl_subset_compl.mpr (closure_mono h)) hx), hu.outgoing, hu.far⟩

end SingleWave
