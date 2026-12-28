import SFF.ArrayWave
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal
open Superposition
namespace ArrayData
variable {N : ℕ} (D : ArrayData N)
open Singular Jump Disk

lemma surface_injective : Function.Injective D.surface := by
  rintro ⟨i,p⟩ ⟨j,q⟩ e
  by_cases h : i = j
  · subst j
    have v : p = q := point_injective (D.size i).1 (D.size i).2 (D.z i) e
    rw [v]
  · exact (disjoint_left.mp (D.separated h) (D.sits i p)
      (show D.surface (i,p) ∈ closure (D.component j) from e.symm ▸ D.sits j q)).elim

def unroll : Density N →ₗ[ℂ] (Fin N → Turn → ℂ) where
  toFun f i a := f i a
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

lemma retraction : ∃ P : (Fin N → Turn → ℂ) →ₗ[ℂ] Density N,
    Function.LeftInverse P unroll := by
  obtain ⟨P,hP⟩ := LinearMap.exists_leftInverse_of_injective unroll (LinearMap.ker_eq_bot.mpr
    (fun _ _ h => funext fun i => ContinuousMap.ext (congrFun (congrFun h i))))
  exact ⟨P,fun f => DFunLike.congr_fun hP f⟩

def sample : Wave →ₗ[ℂ] (Fin N → Turn → ℂ) where
  toFun f i a := f (D.surface (i,a,0))
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

def restrictLoad : Wave →ₗ[ℂ] Density N := (Classical.choose retraction).comp D.sample

open Classical in
def boundary : Density N →ₗ[ℂ] Wave where
  toFun σ x := if hx : x ∈ range D.surface then σ hx.choose.1 hx.choose.2.1 else 0
  map_add' f g := by
    funext x;rw [Pi.add_apply];split <;> simp
  map_smul' c f := by
    funext x;rw [Pi.smul_apply];split <;> simp

lemma boundary_value_at (σ : Density N) (p : Param N) :
    D.boundary σ (D.surface p) = σ p.1 p.2.1 := by
  classical
  have h : D.surface p ∈ range D.surface := ⟨p,rfl⟩
  change (if hx : D.surface p ∈ range D.surface then σ hx.choose.1 hx.choose.2.1 else 0) = _
  rw [dif_pos h,D.surface_injective h.choose_spec]

lemma restrict_actual {f : Wave} {σ : Density N}
    (v : ∀ p : Param N, f (D.surface p) = σ p.1 p.2.1) :
    D.restrictLoad f = σ ∧ EqOn (D.boundary σ) f (frontier D.body) := by
  constructor
  · have e : D.sample f = unroll σ := funext fun i => funext fun a => v (i,a,0)
    rw [restrictLoad,LinearMap.comp_apply,e]
    exact (Classical.choose_spec retraction) σ
  · rw [← D.support]
    rintro _ ⟨p,rfl⟩
    rw [D.boundary_value_at,v]

theorem plane_trace : EqOn (D.boundary (D.restrictLoad (plane 1 axis)))
    (plane 1 axis) (frontier D.body) := by
  obtain ⟨e,h⟩ := D.restrict_actual (σ:=D.planeLoad) D.plane_load
  rwa [e]

theorem jump (σ : Density N) :
    EqOn (D.outgoing σ) (D.boundary (D.equation σ)) (frontier D.body) := by
  rw [← D.support]
  rintro _ ⟨⟨i,p⟩,rfl⟩
  rw [D.full_jump,D.boundary_value_at]

end ArrayData
end Toroidal
end SingleWave.Physics
