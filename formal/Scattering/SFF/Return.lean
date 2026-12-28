import SFF.Tail
import Mathlib.Tactic.Module

/-! The two boundary estimates and passage from finite roots to a full root.
    Existence of the projected roots is a separate obligation. -/
noncomputable section
open Filter Set Topology
namespace SingleWave

variable {P : Type} [MetricSpace P]

def Domain (ρ : ℝ) (A : Set P) : Set (Modes × P) :=
  Metric.closedBall (0 : Modes) ρ ×ˢ A

omit [MetricSpace P] in
lemma mem_domain {p : Modes × P} {ρ : ℝ} {A : Set P} :
    p ∈ Domain ρ A ↔ ‖p.1‖ ≤ ρ ∧ p.2 ∈ A := by simp [Domain, Metric.mem_closedBall]

/-- Complex controls are the ordered pair of real controls. -/
structure Bounds (ρ K : ℝ) (A : Set P) (T : Modes × P → Modes)
    (c : Modes × P → ℂ) : Prop where
  pos : 0 < ρ
  compact : IsCompact A
  regular : ContinuousOn T (Domain ρ A)
  controls : ContinuousOn c (Domain ρ A)
  small : ∀ p ∈ Domain ρ A, ‖T p‖ ≤ ρ / 2
  wide : ∀ p ∈ Domain ρ A, Wide K (T p)
  margin : ∀ p ∈ Domain ρ A, p.2 ∈ frontier A →
    ‖c p - c (0, p.2)‖ < ‖c (0, p.2)‖

def deformation (T : Modes × P → Modes) (c : Modes × P → ℂ) (n : ℕ) (s : ℝ)
    (p : Modes × P) : Modes × ℂ :=
  (p.1 - (1-s) • cut n (T p), (1-s) • c p + s • c (0,p.2))

def OnBoundary (ρ : ℝ) (A : Set P) (p : Modes × P) :=
  ‖p.1‖ = ρ ∨ p.2 ∈ frontier A

def Projected (ρ : ℝ) (A : Set P) (T : Modes × P → Modes) (c : Modes × P → ℂ) :=
  ∀ n : ℕ, ∃ p ∈ Domain ρ A, p.1 = cut n (T p) ∧ c p = 0

variable {ρ K : ℝ} {A : Set P} {T : Modes × P → Modes} {c : Modes × P → ℂ}

theorem Bounds.no_boundary_zero (h : Bounds ρ K A T c)
    (n : ℕ) {s : ℝ} (hs : s ∈ Icc (0:ℝ) 1)
    {p : Modes × P} (hp : p ∈ Domain ρ A) (hb : OnBoundary ρ A p) :
    deformation T c n s p ≠ 0 := by
  have small : ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] (x : E),
      ‖(1-s) • x‖ ≤ ‖x‖ := by
    intro E _ _ x
    rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (sub_nonneg.mpr hs.2)]
    exact mul_le_of_le_one_left (norm_nonneg x) (sub_le_self _ hs.1)
  intro hz
  rcases hb with he | he
  · have a : p.1 - (1-s) • cut n (T p) = 0 := congrArg Prod.fst hz
    have b := (small (cut n (T p))).trans ((norm_cut_le n (T p)).trans (h.small p hp))
    rw [← sub_eq_zero.mp a, he] at b
    linarith [h.pos]
  · have a : (1-s) • c p + s • c (0,p.2) = 0 := congrArg Prod.snd hz
    have e : (1-s) • (c p - c (0,p.2)) = -c (0,p.2) := by
      calc
        _ = (1-s) • c p + s • c (0,p.2) - c (0,p.2) := by module
        _ = _ := by rw [a, zero_sub]
    have b := (small (c p - c (0,p.2))).trans_lt (h.margin p hp he)
    rw [e, norm_neg] at b
    exact lt_irrefl _ b

/-- The controlled map and the parameter set are fixed before choosing n. -/
theorem Bounds.full_root (h : Bounds ρ K A T c) (roots : Projected ρ A T c) :
    ∃ p ∈ Domain ρ A, p.2 ∈ interior A ∧ ‖p.1‖ ≤ ρ/2 ∧ p.1 = T p ∧ c p = 0 := by
  choose p hp eqn hc using roots
  obtain ⟨v, φ, hφ, hcv⟩ := wide_subseq (fun n => T (p n)) (fun n => h.wide _ (hp n))
  obtain ⟨a, ha, ψ, hψ, hca⟩ := h.compact.tendsto_subseq
    (x := fun j => (p (φ j)).2) (fun j => (mem_domain.mp (hp _)).2)
  let u := φ ∘ ψ
  have hu : Tendsto u atTop atTop := (hφ.comp hψ).tendsto_atTop
  have lim : Tendsto (fun j => T (p (u j))) atTop (𝓝 v) := hcv.comp hψ.tendsto_atTop
  have eps : Tendsto (fun j => (1/2 : ℝ) ^ (u j + 1) * K) atTop (𝓝 0) := by
    have huv : Tendsto (fun j => u j + 1) atTop atTop :=
      tendsto_atTop_mono (fun j => Nat.le_succ _) hu
    simpa using ((tendsto_pow_atTop_nhds_zero_of_lt_one
      (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)).comp huv).mul_const K
  have err : Tendsto (fun j => T (p (u j)) - (p (u j)).1) atTop (𝓝 0) := by
    rw [tendsto_zero_iff_norm_tendsto_zero]
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds eps
      (fun j => norm_nonneg _) ?_
    intro j
    dsimp only
    rw [eqn]
    exact exact_tail (h.wide _ (hp _)) _
  have fst : Tendsto (fun j => (p (u j)).1) atTop (𝓝 v) := by
    simpa only [sub_sub_cancel, sub_zero] using lim.sub err
  have all : Tendsto (fun j => p (u j)) atTop (𝓝 (v,a)) := fst.prodMk_nhds hca
  have hv : ‖v‖ ≤ ρ/2 := le_of_tendsto lim.norm (Eventually.of_forall fun _ => h.small _ (hp _))
  have dom : (v,a) ∈ Domain ρ A := mem_domain.mpr ⟨hv.trans (half_le_self h.pos.le),ha⟩
  have inside : Tendsto (fun j => p (u j)) atTop (𝓝[Domain ρ A] (v,a)) :=
    tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ all
      (Eventually.of_forall fun j => hp _)
  have fx : v = T (v,a) := tendsto_nhds_unique lim ((h.regular _ dom).tendsto.comp inside)
  have zero : c (v,a) = 0 := tendsto_nhds_unique ((h.controls _ dom).tendsto.comp inside)
    (show Tendsto (fun j => c (p (u j))) atTop (𝓝 0) by simp [hc])
  refine ⟨(v,a), dom, ?_, hv, fx, zero⟩
  by_contra notin
  have bad := h.margin _ dom (show a ∈ frontier A from ⟨subset_closure ha, notin⟩)
  rw [zero, zero_sub, norm_neg] at bad
  exact lt_irrefl _ bad

end SingleWave
