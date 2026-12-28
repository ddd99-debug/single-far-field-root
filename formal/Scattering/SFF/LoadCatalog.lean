import SFF.LoadSpace
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

lemma allowed {F : TestSpace N} {q : Wave} (h : orbit F ∈ attainable D)
    (f : ∀ p, F p = q (D.surface p))
    (s : ∀ i a b z, q (D.surface (i,a,b)) = q (D.surface (i,a,z))) :
    q ∈ loads D := by
  obtain ⟨u,g,k,m,b⟩ := (attainable D).neg_mem h
  refine (feasible D q).mpr ⟨(u,g),k,m,?_⟩
  rw [← D.support]
  rintro _ ⟨⟨i,a,t⟩,rfl⟩
  change u _ = -q _
  rw [b,Pi.neg_apply,ContinuousMap.neg_apply,orbit_val]
  have e (z) : F (i,a,z) = q (D.surface (i,a,t)) := (f _).trans (s i a z t)
  simp_rw [e]
  simp

lemma longitude (i : Fin N) (a b z : Turn) :
    ‖D.surface (i,a,b)‖ = ‖D.surface (i,a,z)‖ ∧
    inner ℝ axis.val (D.surface (i,a,b)) = inner ℝ axis.val (D.surface (i,a,z)) := by
  let r := rho (D.M i) (D.h i) a
  let t := D.z i + D.h i * sn a
  exact ⟨(sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    ((cyl_sq r t b).trans (cyl_sq r t z).symm),(components r t b).trans (components r t z).symm⟩

theorem seed_load (u χ : ℝ) : w 0 axis u χ ∈ loads D := by
  apply allowed D (seed_mem D u χ) (seed_values D u χ)
  intro i a b z
  have ne (v) : D.surface (i,a,v) ≠ 0 := by
    simpa using (away_axis D 0 (i,a,v)).symm
  obtain ⟨k,t⟩ := longitude D i a b z
  rw [outgoing_formula (ne b),outgoing_formula (ne z)]
  simp only [cosine,R,sub_zero,k,t]

theorem control_load {j : ℕ} (h : j = 1 ∨ j = 2) (u χ : ℝ) : Qfield j u χ ∈ loads D := by
  apply allowed D (controls_mem D h u χ) (control_values D h u χ)
  intro i a b z
  obtain ⟨k,t⟩ := longitude D i a b z
  rw [Qfield,Qfield,k,t]

theorem plane_load : plane 1 axis ∈ loads D := by
  obtain ⟨u,f,h,m,b⟩ := (attainable D).neg_mem (on_axis D)
  refine (feasible D _).mpr ⟨(u,f),h,m,?_⟩
  rw [← D.support]
  rintro _ ⟨p,rfl⟩
  change u _ = -plane _ _ _
  rw [b,D.plane_load]
  rfl

end Duality
end Toroidal
end SingleWave.Physics
