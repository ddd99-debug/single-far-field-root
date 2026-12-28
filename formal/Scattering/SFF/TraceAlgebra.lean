import SFF.EqualTraces
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

lemma bounded : Bornology.IsBounded D.body :=
  Bornology.isBounded_iUnion.mpr (fun i =>
    RingArray.tube_bounded (D.size i).1 axis (D.M i) (D.z i))

open Module
variable {A : Body} {u v : Wave} {f g : Pattern}
lemma zero : ExteriorWave 1 A 0 0 := by
  refine ⟨continuous_const.continuousOn,fun x _ => ⟨contDiffAt_const,?_⟩,
    fun ε he => .of_forall fun r θ => ?_,0,.of_forall fun r θ => ?_⟩
  · simp [Pi.zero_def]
  · simpa [radiationError] using he
  simp [amplitude]

lemma add (bo : Bornology.IsBounded A) (a : ExteriorWave 1 A u f)
    (b : ExteriorWave 1 A v g) : ExteriorWave 1 A (u+v) (f+g) := by
  simpa only [union_self] using a.add b bo bo

lemma scale (bo : Bornology.IsBounded A) (h : ExteriorWave 1 A u f) (c : ℂ) :
    ExteriorWave 1 A (c • u) (c • f) := by
  refine ⟨continuousOn_const.smul h.trace,fun x hx => ?_,fun ε he => ?_,?_⟩
  · simpa using pde_lin (h.pde x hx) (h.pde x hx) c 0
  · have p : 0 < ‖c‖+1 := by positivity
    filter_upwards [at_infinity bo,h.outgoing _ (div_pos he p)] with r hr t
    intro θ
    have d := (h.pde _ (hr θ)).1.differentiableAt (by norm_num)
    have e : radiationError 1 (c • u) r θ = c * radiationError 1 u r θ := by
      simp only [radiationError,fderiv_const_smul d,Pi.smul_apply,smul_apply,
        smul_eq_mul,real_smul]
      ring
    rw [e,norm_mul]
    exact (mul_le_mul_of_nonneg_right (le_add_of_nonneg_right zero_le_one)
      (norm_nonneg _)).trans_lt ((lt_div_iff₀' p).mp (t θ))
  obtain ⟨M,b⟩ := h.far
  refine ⟨‖c‖*M,?_⟩
  filter_upwards [b] with r hr
  intro θ
  have e : amplitude 1 (c • u) r θ - (c • f) θ =
      c * (amplitude 1 u r θ - f θ) := by
    simp only [amplitude,Pi.smul_apply,smul_eq_mul,real_smul]
    ring
  rw [e,norm_mul,mul_left_comm]
  exact mul_le_mul_of_nonneg_left (hr θ) (norm_nonneg _)

end Duality
end Toroidal
end SingleWave.Physics
