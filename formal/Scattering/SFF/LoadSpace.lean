import SFF.LoadedControls
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

def Response (C : Body) (q : Wave) (r : Wave × Pattern) :=
  ExteriorWave 1 C r.1 r.2 ∧ axialSymm C r.1 ∧
    ∀ x ∈ frontier C, r.1 x = -q x

def states : Submodule ℂ (Wave × Wave × Pattern) where
  carrier := {z | Response D.body z.1 z.2}
  zero_mem' := ⟨zero,fun _ _ _ _ _ _ => rfl,fun x _ => by simp⟩
  add_mem' := by
    rintro z t ⟨a,b,f⟩ ⟨u,v,g⟩
    refine ⟨add (bounded D) a u,symm_add b v,fun x hx => ?_⟩
    change z.2.1 x + t.2.1 x = -(z.1 x + t.1 x)
    rw [f _ hx,g _ hx,neg_add]
  smul_mem' := by
    rintro c z ⟨a,b,f⟩
    refine ⟨scale (bounded D) a c,symm_scale b c,fun x hx => ?_⟩
    change c • z.2.1 x = -(c • z.1 x)
    rw [f _ hx,smul_neg]

def incident : states D →ₗ[ℂ] Wave :=
  (LinearMap.fst ℂ Wave (Wave × Pattern)).comp (states D).subtype
def loads := LinearMap.range (incident D)

lemma feasible (q : Wave) : q ∈ loads D ↔ ∃ r, Response D.body q r := by
  constructor
  · rintro ⟨w,rfl⟩
    exact ⟨w.val.2,w.property⟩
  · rintro ⟨r,h⟩
    exact ⟨⟨(q,r),h⟩,rfl⟩

/-- An algebraic selection. No norm bound on the selection is asserted.
Only loads in the indicated subspace receive a physical guarantee. -/
theorem section_exists :
    ∃ S : Wave →ₗ[ℂ] Wave × Pattern, ∀ q ∈ loads D, Response D.body q (S q) := by
  let E := loads D
  obtain ⟨j,hj⟩ := (incident D).rangeRestrict.exists_rightInverse_of_surjective
    (LinearMap.range_eq_top.mpr (incident D).surjective_rangeRestrict)
  obtain ⟨k,hk⟩ := E.subtype.exists_leftInverse_of_injective
    (LinearMap.ker_eq_bot.mpr E.subtype_injective)
  let P := (LinearMap.snd ℂ Wave (Wave × Pattern)).comp (states D).subtype
  refine ⟨P.comp (j.comp k),fun q hq => ?_⟩
  let y : E := ⟨q,hq⟩
  have s : k q = y := DFunLike.congr_fun hk y
  have e : incident D (j y) = q := congrArg Subtype.val
    (show (incident D).rangeRestrict (j y) = y from DFunLike.congr_fun hj y)
  change Response D.body q (P (j (k q)))
  rw [s,← e]
  exact (j y).property

end Duality
end Toroidal
end SingleWave.Physics
