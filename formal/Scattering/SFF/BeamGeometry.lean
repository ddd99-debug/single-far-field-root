import SFF.BeamPlan
noncomputable section
open Set Filter Topology Real
namespace SingleWave.RingArray.Plan
open Disk

variable {J : Type} [Fintype J] {β : J → ℝ} {B : ℝ} (P : Plan β B)

lemma gap {i j : P.Index} (l : P.code i < P.code j) :
    P.κ i + 1 ≤ P.κ j := by
  unfold κ
  have u : (P.code i:ℝ) + 1 ≤ P.code j := by exact_mod_cast (show P.code i+1 ≤ P.code j from l)
  linarith

lemma code_ne {i j : P.Index} (h : i ≠ j) : P.code i ≠ P.code j :=
  fun e => h ((Fintype.equivFin P.Index).injective (Fin.ext e))

lemma reference : Function.Injective (fun i : P.Index => site (P.κ i) (β i.1)) := by
  intro i j e
  have h := congrArg Norm.norm e
  have p (m : P.Index) : 0 < P.κ m := by unfold κ;positivity
  rw [site_norm (p i),site_norm (p j)] at h
  have q : P.code i = P.code j := by
    unfold κ at h
    exact_mod_cast add_right_cancel h
  exact (Fintype.equivFin P.Index).injective (Fin.ext q)

def union (d : Direction) (R : ℝ) (z : J → ℂ) : Body :=
  ⋃ i, donut d (P.r R i z) (β i.1) h

lemma sites (L : ℝ) : ∀ᶠ R : ℝ in atTop, ∀ z,
    (∀ i, 0 < P.r R i z ∧ h < P.r R i z * sin (β i.1) ∧ L+h+1 < P.r R i z) ∧
    (∀ i j, P.code i < P.code j → P.r R i z + 2*h < P.r R j z) := by
  obtain ⟨M,e⟩ := P.offsets
  obtain ⟨K,k⟩ := (Set.finite_range (fun j => h/sin (β j))).bddAbove
  filter_upwards [eventually_gt_atTop (0:ℝ),eventually_gt_atTop (K+M),
    eventually_gt_atTop (L+h+1+M),eventually_gt_atTop (2*M+2*h)] with R p q a b
  intro z
  have w (i : P.Index) := abs_le.mp (e R p.le i z)
  constructor
  · intro i
    have t := sin_pos_of_mem_Ioo (P.angle i.1)
    have g : 1 ≤ P.κ i := by simp [κ]
    have s : R-M ≤ P.r R i z := by linarith [(w i).1,le_mul_of_one_le_left p.le g]
    have f : h/sin (β i.1) < P.r R i z :=
      lt_of_le_of_lt (k (mem_range_self i.1)) (by linarith)
    exact ⟨(div_pos Disk.radius.1 t).trans f,(div_lt_iff₀ t).mp f,by linarith⟩
  · intro i j l
    linarith only [(w i).2,(w j).1,mul_le_mul_of_nonneg_right (P.gap l) p.le,b]

variable [Nonempty J]

omit [Fintype J] in
lemma nonempty_index : Nonempty P.Index := by
  obtain ⟨j⟩ := ‹Nonempty J›
  exact ⟨j,⟨0,P.nonempty j⟩⟩

theorem geometry (d : Direction) (L : ℝ) :
    ∀ᶠ R : ℝ in atTop, ∀ z, Rings d (P.union d R z) ∧
      Gap (Metric.closedBall (0 : Space) L) (closure (P.union d R z)) := by
  filter_upwards [P.sites L] with R hR
  intro z
  obtain ⟨w,g⟩ := hR z
  let e := (Fintype.equivFin P.Index).symm
  refine ⟨⟨Fintype.card P.Index,Fintype.card_pos_iff.mpr P.nonempty_index,
    fun j => P.r R (e j) z * sin (β (e j).1),fun _ => h,
    fun j => -(P.r R (e j) z * cos (β (e j).1)),
    fun j => ⟨Disk.radius.1,(w (e j)).2.1⟩,?_,?_⟩,1,one_pos,?_⟩
  · exact (e.surjective.iUnion_comp
      (fun i => donut d (P.r R i z) (β i.1) h)).symm
  · intro i j hij
    rcases lt_or_gt_of_ne (P.code_ne (e.injective.ne hij)) with l|l
    · exact distinct Disk.radius.1 (w _).1 (g _ _ l) d
    · exact (distinct Disk.radius.1 (w _).1 (g _ _ l) d).symm
  · intro x hx y hy
    rw [union,closure_iUnion_of_finite] at hy
    obtain ⟨i,hi⟩ := mem_iUnion.mp hy
    rw [Metric.mem_closedBall,dist_zero_right] at hx
    linarith only [hx,(w i).2.2,(abs_le.mp (within Disk.radius.1 (w i).1 hi)).1,
      norm_sub_norm_le y x,norm_sub_rev y x]

theorem families {A B' : Body} (a : BallLike A) (b : BallLike B') (wa : Wall A) (wb : Wall B')
    (n : closure A ⊆ B') (m : Gap (frontier A) (frontier B')) (d : Direction) :
    ∀ᶠ R : ℝ in atTop, ∀ z, Shape d A B' (P.union d R z) := by
  obtain ⟨L,hl⟩ := (Metric.isBounded_iff_subset_closedBall (0:Space)).mp b.bounded.closure
  filter_upwards [P.geometry d L] with R hR
  intro z
  obtain ⟨q,δ,p,g⟩ := hR z
  exact makeShape a b wa wb n m q ⟨δ,p,fun x hx => g x (hl hx)⟩

end SingleWave.RingArray.Plan
