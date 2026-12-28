import JetChart
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
namespace Toroidal
namespace Duality
open Metric

def atInfinity (n : ℕ) (t : ℝ) (p : ChartSpace) := jetPhase n p t

theorem point_chart (n : ℕ) (t : ℝ) :
    Chart (pointLoad n t) (atInfinity n t) (Physics.scale ‖t • axis.val‖) := by
  refine ⟨scale_pos (norm_nonneg _),fun p hp => ?_,fun r hr θ => ?_,fun r hr θ =>
    phase_value n θ (scale_lt (le_refl _) hr)⟩
  · have h := offset_ne (scale_bound (le_refl ‖t • axis.val‖)) hp
    exact (phase_smooth n 1 h).comp p (f:=fun z => (z,t)) (contDiffAt_id.prodMk contDiffAt_const)
  exact (jet_pde n (ray_off (scale_lt (le_refl _) hr) θ)).1.differentiableAt (by norm_num)

theorem point_exterior (n : ℕ) (t : ℝ) :
    ExteriorWave 1 {t • axis.val} (pointLoad n t) (patternAt (atInfinity n t)) :=
  off_source (fun _ h => jet_pde n h) (point_chart n t)

def core : Body := ball 0 (2/5)

def emission : Submodule ℂ Wave where
  carrier := {q | ∃ f, ExteriorWave 1 core q f}
  zero_mem' := ⟨0,zero⟩
  add_mem' := by
    rintro _ _ ⟨f,h⟩ ⟨g,k⟩
    exact ⟨_,add isBounded_ball h k⟩
  smul_mem' := by
    rintro c _ ⟨f,h⟩
    exact ⟨_,scale isBounded_ball h c⟩

def emitters : Submodule ℂ Wave :=
  Submodule.span ℂ {q | ∃ n t, |t| < (2/5:ℝ) ∧ q = pointLoad n t}

theorem emitted : emitters ≤ emission ⊓ generated := by
  rw [emitters,Submodule.span_le]
  rintro _ ⟨n,t,k,rfl⟩
  refine ⟨⟨_,(point_exterior n t).restrict (singleton_subset_iff.mpr ?_)⟩,
    (le_sup_right (a:=sources) (b:=Submodule.span ℂ {q | ∃ n t, q = pointLoad n t}))
      (Submodule.subset_span ⟨n,t,rfl⟩)⟩
  simpa [core,mem_ball,norm_smul,axis.property] using k

lemma wave_mem (u χ : ℝ) : w 0 axis u χ ∈ emission ⊓ generated := by
  have g : w 0 axis u χ ∈ sources := by
    apply Submodule.subset_span
    exact .inr (.inr ⟨0,u,χ,by rw [zero_smul]⟩)
  exact ⟨⟨_,(seed_exterior 0 axis u χ).restrict (singleton_subset_iff.mpr
    (mem_ball_self (by norm_num)))⟩,(show sources ≤ generated from le_sup_left) g⟩

end Duality
end Toroidal
end SingleWave.Physics
