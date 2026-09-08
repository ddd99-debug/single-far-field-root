import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Analysis.Normed.Module.Multilinear.Basic
import Mathlib.Tactic

/-!
# Leading terms above an arbitrarily flat positive gap

The analytic producer in N18, `lem:factor-at-a-positive-gap-disk`:
entry into a tangent ball, rescaling a gap with derivative zero, and extraction
of the homogeneous trace from a one-sided Taylor expansion. Natural degree zero
is included. No finite vanishing order of the gap is required.

The PDE production of these analytic inputs, graph flattening, harmonic
square-factor obstruction, visibility and global geometry are external.
Source: `references/rethlas/n18-flat-gap-20260908/blueprint_verified.md`.
-/

open Filter Set Asymptotics
open scoped Topology

namespace RHNative.N18FlatGap

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A positive ray pointing into a tangent ball eventually enters it. -/
theorem eventually_smul_mem_tangent_ball (x ξ : E) (r : ℝ)
    (hr : 0 < r) (hxr : ‖x‖ = r) (hξ : 0 < inner ℝ x ξ) :
    ∀ᶠ s : ℝ in 𝓝[>] 0, s • ξ ∈ Metric.ball x r := by
  have ht : Tendsto (fun s : ℝ => s * ‖ξ‖ ^ 2) (𝓝[>] 0) (𝓝 0) := by
    simpa using (show Tendsto (fun s : ℝ => s) (𝓝[>] 0) (𝓝 (0 : ℝ)) from
      tendsto_id.mono_left nhdsWithin_le_nhds).mul_const (‖ξ‖ ^ 2)
  have he := ht.eventually_lt_const (show 0 < 2 * inner ℝ x ξ by positivity)
  filter_upwards [self_mem_nhdsWithin, he] with s hs hsb
  have hspos : 0 < s := hs
  have hid : ‖s • ξ - x‖ ^ 2 = s ^ 2 * ‖ξ‖ ^ 2 - 2 * s * inner ℝ x ξ + r ^ 2 := by
    rw [norm_sub_sq_real, norm_smul, Real.norm_eq_abs, abs_of_pos hspos,
      real_inner_smul_left, real_inner_comm ξ x, hxr]
    ring
  rw [Metric.mem_ball, dist_eq_norm]
  nlinarith [mul_pos hspos (sub_pos.mpr hsb), norm_nonneg (s • ξ - x)]

/-- A gap that is little-o of distance has zero quotient along each nonzero ray. -/
theorem tendsto_gap_div (w : E → ℝ)
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖)) (ξ : E) (hξ : ξ ≠ 0) :
    Tendsto (fun s : ℝ => w (s • ξ) / s) (𝓝[>] 0) (𝓝 0) := by
  have ht : Tendsto (fun s : ℝ => s • ξ) (𝓝[>] 0) (𝓝 (0 : E)) := by
    simpa using (show Tendsto (fun s : ℝ => s) (𝓝[>] 0) (𝓝 (0 : ℝ)) from
      tendsto_id.mono_left nhdsWithin_le_nhds).smul_const ξ
  have hq := (hw.tendsto_div_nhds_zero.comp ht).mul_const ‖ξ‖
  have hn : ‖ξ‖ ≠ 0 := norm_ne_zero_iff.mpr hξ
  apply (show Tendsto (fun s : ℝ => w (s • ξ) / ‖s • ξ‖ * ‖ξ‖)
    (𝓝[>] 0) (𝓝 0) by simpa using hq).congr'
  filter_upwards [self_mem_nhdsWithin] with s hs
  have hspos : 0 < s := hs
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos hspos]
  field_simp

/-- The rescaled graph point converges to the tangent direction. -/
theorem tendsto_rescaled_graph (w : E → ℝ)
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖)) (ξ : E) (hξ : ξ ≠ 0) :
    Tendsto (fun s : ℝ => (ξ, w (s • ξ) / s)) (𝓝[>] 0) (𝓝 (ξ, 0)) :=
  tendsto_const_nhds.prodMk_nhds (tendsto_gap_div w hw ξ hξ)

private theorem graph_eq_smul (w : E → ℝ) (ξ : E) {s : ℝ} (hs : s ≠ 0) :
    (s • ξ, w (s • ξ)) = s • (ξ, w (s • ξ) / s) := by
  ext <;> simp [smul_eq_mul, mul_div_cancel₀ _ hs]

/-- The unscaled graph point tends to the tangent endpoint. -/
theorem tendsto_graph (w : E → ℝ)
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖)) (ξ : E) (hξ : ξ ≠ 0) :
    Tendsto (fun s : ℝ => (s • ξ, w (s • ξ))) (𝓝[>] 0) (𝓝 (0 : E × ℝ)) := by
  have h := (show Tendsto (fun s : ℝ => s) (𝓝[>] 0) (𝓝 (0 : ℝ)) from
      tendsto_id.mono_left nhdsWithin_le_nhds).smul
    (tendsto_rescaled_graph w hw ξ hξ)
  apply (show Tendsto (fun s : ℝ => s • (ξ, w (s • ξ) / s))
    (𝓝[>] 0) (𝓝 (0 : E × ℝ)) by simpa using h).congr'
  filter_upwards [self_mem_nhdsWithin] with s hs
  exact (graph_eq_smul w ξ (ne_of_gt hs)).symm

/-- Actual little-o Taylor data imply that the remainder divided by `s ^ n`
vanishes along the graph; no rescaled Taylor limit is assumed. -/
theorem tendsto_normalized_remainder (n : ℕ) (a A : E × ℝ → ℝ)
    (w : E → ℝ)
    (ha : (fun v => a v - A v) =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)]
      (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖)) (ξ : E) (hξ : ξ ≠ 0)
    (hupper : ∀ᶠ s : ℝ in 𝓝[>] 0, 0 ≤ w (s • ξ)) :
    Tendsto (fun s : ℝ => (a (s • ξ, w (s • ξ)) - A (s • ξ, w (s • ξ))) / s ^ n)
      (𝓝[>] 0) (𝓝 0) := by
  have hv : Tendsto (fun s : ℝ => (s • ξ, w (s • ξ))) (𝓝[>] 0)
      (𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨tendsto_graph w hw ξ hξ, ?_⟩
    filter_upwards [self_mem_nhdsWithin, hupper] with s hs hu
    refine ⟨hu, ?_⟩
    simp only [mem_singleton_iff]
    intro he
    have hz : s • ξ = 0 := congrArg Prod.fst he
    exact (smul_ne_zero (ne_of_gt hs) hξ) hz
  have hq := ha.tendsto_div_nhds_zero.comp hv
  have hb := (tendsto_rescaled_graph w hw ξ hξ).norm.pow n
  have hp := hq.mul hb
  apply (show Tendsto (fun s : ℝ =>
      ((a (s • ξ, w (s • ξ)) - A (s • ξ, w (s • ξ))) /
        ‖(s • ξ, w (s • ξ))‖ ^ n) * ‖(ξ, w (s • ξ) / s)‖ ^ n)
      (𝓝[>] 0) (𝓝 0) by simpa using hp).congr'
  filter_upwards [self_mem_nhdsWithin] with s hs
  have hspos : 0 < s := hs
  have hbne : (ξ, w (s • ξ) / s) ≠ (0 : E × ℝ) := by
    intro he
    exact hξ (congrArg Prod.fst he)
  have hn : ‖(ξ, w (s • ξ) / s)‖ ≠ 0 := norm_ne_zero_iff.mpr hbne
  have he : ‖(s • ξ, w (s • ξ))‖ = s * ‖(ξ, w (s • ξ) / s)‖ := by
    rw [graph_eq_smul w ξ (ne_of_gt hspos), norm_smul, Real.norm_eq_abs, abs_of_pos hspos]
  rw [he, mul_pow]
  field_simp

/-- A homogeneous leading term vanishes in every direction pointing into a
positive tangent disk on which the graph is a zero of the actual function. -/
theorem trace_eq_zero_of_positive_tangent_disk
    (n : ℕ) (a A : E × ℝ → ℝ) (w : E → ℝ)
    (hAcont : Continuous A)
    (hAhom : ∀ (s : ℝ) (v : E × ℝ), A (s • v) = s ^ n * A v)
    (ha : (fun v => a v - A v) =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)]
      (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖))
    (x : E) (r : ℝ) (hr : 0 < r) (hxr : ‖x‖ = r)
    (hgap : ∀ᶠ y in 𝓝 (0 : E), y ∈ Metric.ball x r →
      0 < w y ∧ a (y, w y) = 0)
    (ξ : E) (hξ : 0 < inner ℝ x ξ) : A (ξ, 0) = 0 := by
  have hξne : ξ ≠ 0 := by
    intro he
    simp [he] at hξ
  have ht : Tendsto (fun s : ℝ => s • ξ) (𝓝[>] 0) (𝓝 (0 : E)) := by
    simpa using (show Tendsto (fun s : ℝ => s) (𝓝[>] 0) (𝓝 (0 : ℝ)) from
      tendsto_id.mono_left nhdsWithin_le_nhds).smul_const ξ
  have hg : ∀ᶠ s : ℝ in 𝓝[>] 0, 0 < w (s • ξ) ∧ a (s • ξ, w (s • ξ)) = 0 := by
    filter_upwards [ht.eventually hgap, eventually_smul_mem_tangent_ball x ξ r hr hxr hξ]
      with s hloc hdisk
    exact hloc hdisk
  have hrem := tendsto_normalized_remainder n a A w ha hw ξ hξne
    (hg.mono fun _ h => le_of_lt h.1)
  have hlead : Tendsto (fun s : ℝ => A (s • ξ, w (s • ξ)) / s ^ n)
      (𝓝[>] 0) (𝓝 (A (ξ, 0))) := by
    apply (hAcont.tendsto (ξ, 0) |>.comp (tendsto_rescaled_graph w hw ξ hξne)).congr'
    filter_upwards [self_mem_nhdsWithin] with s hs
    rw [graph_eq_smul w ξ (ne_of_gt hs), hAhom]
    simp [ne_of_gt (show 0 < s from hs)]
  have htotal : Tendsto (fun s : ℝ => a (s • ξ, w (s • ξ)) / s ^ n)
      (𝓝[>] 0) (𝓝 (A (ξ, 0))) := by
    convert hrem.add hlead using 1 <;> simp [sub_div]
  have hzero : Tendsto (fun s : ℝ => a (s • ξ, w (s • ξ)) / s ^ n)
      (𝓝[>] 0) (𝓝 0) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [hg] with s hs
    simp [hs.2]
  exact tendsto_nhds_unique htotal hzero

/-- Continuity and real homogeneity extend the produced vanishing to the whole trace. -/
theorem trace_eq_zero
    (n : ℕ) (a A : E × ℝ → ℝ) (w : E → ℝ)
    (hAcont : Continuous A)
    (hAhom : ∀ (s : ℝ) (v : E × ℝ), A (s • v) = s ^ n * A v)
    (ha : (fun v => a v - A v) =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)]
      (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖))
    (x : E) (r : ℝ) (hr : 0 < r) (hxr : ‖x‖ = r)
    (hgap : ∀ᶠ y in 𝓝 (0 : E), y ∈ Metric.ball x r →
      0 < w y ∧ a (y, w y) = 0)
    (ξ : E) : A (ξ, 0) = 0 := by
  have hpos := trace_eq_zero_of_positive_tangent_disk n a A w hAcont hAhom ha hw
    x r hr hxr hgap
  have hxx : 0 < inner ℝ x x := by
    rw [real_inner_self_eq_norm_sq, hxr]
    positivity
  have hnonneg (y : E) (hy : 0 ≤ inner ℝ x y) : A (y, 0) = 0 := by
    have ht : Tendsto (fun s : ℝ => (y + s • x, (0 : ℝ)))
        (𝓝[>] 0) (𝓝 (y, 0)) := by
      have hs : Tendsto (fun s : ℝ => s) (𝓝[>] 0) (𝓝 (0 : ℝ)) :=
        tendsto_id.mono_left nhdsWithin_le_nhds
      simpa using (tendsto_const_nhds.add (hs.smul_const x)).prodMk_nhds
        (tendsto_const_nhds (x := (0 : ℝ)))
    have hz : Tendsto (fun s : ℝ => A (y + s • x, 0)) (𝓝[>] 0) (𝓝 0) := by
      apply tendsto_const_nhds.congr'
      filter_upwards [self_mem_nhdsWithin] with s hs
      apply Eq.symm
      apply hpos
      rw [inner_add_right, inner_smul_right]
      exact add_pos_of_nonneg_of_pos hy (mul_pos hs hxx)
    exact tendsto_nhds_unique ((hAcont.tendsto (y, 0)).comp ht) hz
  by_cases hξ : 0 ≤ inner ℝ x ξ
  · exact hnonneg ξ hξ
  · have hm : A (-ξ, 0) = 0 := hnonneg (-ξ) (by
      rw [inner_neg_right]
      linarith)
    have he := hAhom (-1) (ξ, 0)
    have he' : (-1 : ℝ) ^ n * A (ξ, 0) = 0 := by
      exact he.symm.trans (by simpa using hm)
    exact (mul_eq_zero.mp he').resolve_left (pow_ne_zero n (by norm_num))

/-- The whole-trace theorem specialized to the diagonal of a continuous
multilinear map, a homogeneous polynomial of degree `n`. -/
theorem multilinear_trace_eq_zero (n : ℕ) (a : E × ℝ → ℝ)
    (P : ContinuousMultilinearMap ℝ (fun _ : Fin n => E × ℝ) ℝ)
    (w : E → ℝ)
    (ha : (fun v => a v - P (fun _ => v))
      =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)] (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖))
    (x : E) (r : ℝ) (hr : 0 < r) (hxr : ‖x‖ = r)
    (hgap : ∀ᶠ y in 𝓝 (0 : E), y ∈ Metric.ball x r →
      0 < w y ∧ a (y, w y) = 0)
    (ξ : E) : P (fun _ => (ξ, 0)) = 0 := by
  apply trace_eq_zero n a (fun v => P (fun _ => v)) w
    (P.cont.comp (continuous_pi fun _ => continuous_id)) ?_ ha hw x r hr hxr hgap ξ
  intro s v
  simpa using P.map_smul_univ (fun _ => s) (fun _ => v)

end RHNative.N18FlatGap
