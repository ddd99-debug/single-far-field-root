import SFF.StableResponse
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

def admissibleLoads : Submodule ℂ Wave where
  carrier := {q | ∃ σ ∈ attainable D, ∀ p : Param N, q (D.surface p) = σ p.1 p.2.1}
  zero_mem' := ⟨0,(attainable D).zero_mem,fun _ => rfl⟩
  add_mem' := by
    rintro q r ⟨σ,s,f⟩ ⟨τ,t,g⟩
    exact ⟨σ+τ,(attainable D).add_mem s t,fun p => by rw [Pi.add_apply,f,g];rfl⟩
  smul_mem' := by
    rintro c q ⟨σ,s,f⟩
    exact ⟨c • σ,(attainable D).smul_mem c s,fun p => by rw [Pi.smul_apply,f];rfl⟩

lemma orbit_load {F : TestSpace N} {q : Wave} (h : orbit F ∈ attainable D)
    (f : ∀ p, F p = q (D.surface p))
    (s : ∀ i a b z, q (D.surface (i,a,b)) = q (D.surface (i,a,z))) :
    q ∈ admissibleLoads D := by
  refine ⟨_,h,?_⟩
  rintro ⟨i,a,t⟩
  change q _ = orbit F i a
  rw [orbit_val]
  have e (z) : F (i,a,z) = q (D.surface (i,a,t)) := (f _).trans (s i a z t)
  simp_rw [e]
  simp

theorem seed_admissible (u χ : ℝ) : w 0 axis u χ ∈ admissibleLoads D := by
  apply orbit_load D (seed_mem D u χ) (seed_values D u χ)
  intro i a b z
  have ne (v) : D.surface (i,a,v) ≠ 0 := by
    simpa using (away_axis D 0 (i,a,v)).symm
  obtain ⟨k,t⟩ := longitude D i a b z
  rw [outgoing_formula (ne b),outgoing_formula (ne z)]
  simp only [cosine,R,sub_zero,k,t]

theorem control_admissible {j : ℕ} (h : j = 1 ∨ j = 2) (u χ : ℝ) : Qfield j u χ ∈ admissibleLoads D := by
  apply orbit_load D (controls_mem D h u χ) (control_values D h u χ)
  intro i a b z
  obtain ⟨k,t⟩ := longitude D i a b z
  rw [Qfield,Qfield,k,t]

theorem plane_admissible : plane 1 axis ∈ admissibleLoads D :=
  ⟨_,on_axis D,D.plane_load⟩

lemma admissible_real {q : Wave} (hq : q ∈ admissibleLoads D) (c : ℝ) : c • q ∈ admissibleLoads D := by
  have e : c • q = (c:ℂ) • q := by
    funext x
    rw [Pi.smul_apply,Pi.smul_apply,real_smul,smul_eq_mul]
  rw [e]
  exact (admissibleLoads D).smul_mem _ hq

lemma joint_admissible (u χ : ℝ) (c : ℂ) : controlled u χ c ∈ admissibleLoads D :=
  (admissibleLoads D).add_mem ((admissibleLoads D).add_mem (seed_admissible D u χ)
    (admissible_real D (control_admissible D (.inl rfl) u χ) _))
    (admissible_real D (control_admissible D (.inr rfl) u χ) _)


end Duality
end Toroidal
end SingleWave.Physics
