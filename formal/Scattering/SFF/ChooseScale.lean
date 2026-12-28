import SFF.UniformMargin
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

/-- Actual endpoint systems at the two exact rational radii. -/
structure Systems where
  left : Seed.Columns (2/25)
  right : Seed.Columns (9/100)
  left_valid : 0 < left.matrix.det
  right_valid : right.matrix.det < 0

def Controls := ℝ → Modes × ℂ → ℂ

structure FirstOrder (S : Systems) (c : Controls) (τ C : ℝ) : Prop where
  positive : 0 < τ
  major : 0 ≤ C
  inner : ∀ t ∈ Ioo (0:ℝ) τ, ∀ χ,
    ‖c t (0,point innerU χ) - (t:ℂ)*S.left.matrix.loop χ‖ ≤ C*t^2
  outer : ∀ t ∈ Ioo (0:ℝ) τ, ∀ χ,
    ‖c t (0,point outerU χ) - (t:ℂ)*S.right.matrix.loop χ‖ ≤ C*t^2

variable {S : Systems} {c : Controls} {τ C : ℝ}

lemma FirstOrder.choose (h : FirstOrder S c τ C) :
    ∃ t ∈ Ioo (0:ℝ) τ, (∀ χ,
      ‖c t (0,point innerU χ) - (t:ℂ)*S.left.matrix.loop χ‖ < ‖(t:ℂ)*S.left.matrix.loop χ‖) ∧
      ∀ χ, ‖c t (0,point outerU χ) - (t:ℂ)*S.right.matrix.loop χ‖ < ‖(t:ℂ)*S.right.matrix.loop χ‖ := by
  obtain ⟨u,hu,lu⟩ := Mat.loop_gap S.left_valid.ne'
  obtain ⟨v,hv,lv⟩ := Mat.loop_gap S.right_valid.ne
  have hc := h.major
  have p : 0 < C+1 := by positivity
  obtain ⟨t,ht,th⟩ := exists_between (lt_min h.positive
    (div_pos (lt_min hu hv) p))
  have mt := lt_min_iff.mp th
  have small : C*t < min u v := by linarith [(lt_div_iff₀ p).mp mt.2]
  have cmp (z : ℂ) (hz : min u v ≤ ‖z‖) : C*t^2 < ‖(t:ℂ)*z‖ := by
    rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos ht]
    linarith only [mul_lt_mul_of_pos_left (small.trans_le hz) ht]
  have hh : t ∈ Ioo (0:ℝ) τ := ⟨ht,mt.1⟩
  exact ⟨t,hh,fun χ => (h.inner t hh χ).trans_lt (cmp _ ((min_le_left _ _).trans (lu χ))),
    fun χ => (h.outer t hh χ).trans_lt (cmp _ ((min_le_right _ _).trans (lv χ)))⟩

/-- All small-parameter choices precede the finite device and projection. -/
structure Selected (S : Systems) (c : Controls) (τ δ : ℝ) where
  t : ℝ
  ρ : ℝ
  time : t ∈ Ioo (0:ℝ) τ
  size : ρ ∈ Ioc (0:ℝ) δ
  inner : ∀ χ, ‖c t (0,point innerU χ) - (t:ℂ)*S.left.matrix.loop χ‖ <
    ‖(t:ℂ)*S.left.matrix.loop χ‖
  outer : ∀ χ, ‖c t (0,point outerU χ) - (t:ℂ)*S.right.matrix.loop χ‖ <
    ‖(t:ℂ)*S.right.matrix.loop χ‖
  controls : ContinuousOn (c t) (Domain ρ annulus)
  margin : ∀ p ∈ Domain ρ annulus, p.2 ∈ frontier annulus →
    ‖c t p - c t (0,p.2)‖ < ‖c t (0,p.2)‖

theorem FirstOrder.select (h : FirstOrder S c τ C) {δ : ℝ} (hd : 0 < δ)
    (cont : ∀ t ∈ Ioo (0:ℝ) τ, ContinuousOn (c t) (Domain δ annulus)) :
    Nonempty (Selected S c τ δ) := by
  obtain ⟨t,ht,l,r⟩ := h.choose
  let a : LoopData (c t) :=
    ⟨S.left.matrix,S.right.matrix,t,S.left_valid,S.right_valid,ht.1.ne',l,r⟩
  obtain ⟨ρ,hp,hle,m⟩ := control_margin hd (cont t ht) a
  exact ⟨⟨t,ρ,ht,⟨hp,hle⟩,l,r,(cont t ht).mono (fun _ hx =>
    mem_domain.mpr ⟨(mem_domain.mp hx).1.trans hle,hx.2⟩),m⟩⟩

end SingleWave
