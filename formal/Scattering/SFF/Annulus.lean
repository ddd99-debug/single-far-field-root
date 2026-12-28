import SFF.Cylinder
import SFF.Rescale

/-! The annular parameter and the actual finite-dimensional subspaces. -/
noncomputable section
open Set
open scoped Real
namespace SingleWave

def annulus : Set ℂ := {z | ‖z‖ ∈ parameter}
def point (u : ↥parameter) (t : ℝ) : ℂ := (u.val:ℂ) * Complex.exp (t * Complex.I)

lemma point_norm (u : ↥parameter) (t : ℝ) : ‖point u t‖ = u.val := by
  have h : 0 < u.val := lt_of_lt_of_le (by norm_num : (0:ℝ) < 2/25) u.property.1
  rw [point,norm_mul,Complex.norm_exp_ofReal_mul_I,mul_one,Complex.norm_real,Real.norm_eq_abs,
      abs_of_pos h]

lemma point_mem (u : ↥parameter) (t : ℝ) : point u t ∈ annulus := by
  show ‖point u t‖ ∈ parameter
  rw [point_norm]
  exact u.property

lemma point_per (u : ↥parameter) : Function.Periodic (point u) (2*π) := by
  intro t
  simp only [point,Complex.ofReal_add,Complex.ofReal_mul,Complex.ofReal_ofNat,add_mul,
    Complex.exp_add,Complex.exp_two_pi_mul_I,mul_one]

def Edges (g : ℂ → ℂ) :=
  Winds (g ∘ point innerU) 1 ∧ Winds (g ∘ point outerU) (-1)

theorem Edges.zero {g : ℂ → ℂ} (h : Edges g) (c : ContinuousOn g annulus) :
    ∃ z ∈ annulus, g z = 0 := by
  let f (u : ↥parameter) (t : ℝ) := g (point u t)
  have cc : Continuous fun z : ↥parameter × ℝ => f z.1 z.2 :=
    c.comp_continuous (f := fun z : ↥parameter × ℝ => point z.1 z.2)
      (by unfold point; fun_prop) (fun _ => point_mem _ _)
  obtain ⟨u,_,t,ht⟩ := cylinder_zero (F := f) cc (fun u t => congrArg g (point_per u t)) h.1 h.2
  exact ⟨point u t,point_mem u t,ht⟩

/-- The finite coordinates form a real subspace of the same normed space
    used in the limit. No equivalence of norms is needed. -/
def slots (n : ℕ) : Submodule ℝ Modes where
  carrier := {x | ∀ i : ℕ, n < i → x i = 0}
  zero_mem' := fun _ _ => rfl
  add_mem' := by
    intro x y hx hy i hi
    simp [hx i hi,hy i hi]
  smul_mem' := by
    intro c x hx i hi
    simp [hx i hi]

def coords (n : ℕ) : ↥(slots n) →ₗ[ℝ] (Fin (n+1) → ℂ) where
  toFun x := fun i => x.val i.val
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

instance finite_slots (n : ℕ) : FiniteDimensional ℝ ↥(slots n) := by
  apply FiniteDimensional.of_injective (coords n)
  intro x y hxy
  apply Subtype.ext
  apply lp.ext
  funext i
  by_cases hi : i ≤ n
  · exact congrFun hxy ⟨i,Nat.lt_succ_of_le hi⟩
  · exact (x.property i (lt_of_not_ge hi)).trans (y.property i (lt_of_not_ge hi)).symm

def project (n : ℕ) (x : Modes) : ↥(slots n) :=
  ⟨cut n x,fun i hi => by simp [hi.not_ge]⟩

lemma continuous_project (n : ℕ) : Continuous (project n) :=
  (continuous_cut n).subtype_mk _

def zone (V : Type) [NormedAddCommGroup V] (ρ : ℝ) : Set (V × ℂ) :=
  {p | ‖p.1‖ ≤ ρ ∧ p.2 ∈ annulus}

def face {V : Type} [NormedAddCommGroup V] (ρ : ℝ) (p : V × ℂ) :=
  ‖p.1‖ = ρ ∨ p.2 ∈ frontier annulus

/-- Still required: the finite-dimensional product-degree implication for
    a ball and an annulus. Its proof appears in Continuation. -/
def AnnularContinuation : Prop :=
  ∀ (V : Type) [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]
    (ρ : ℝ), 0 < ρ → ∀ (g : ℂ → ℂ), ContinuousOn g annulus → Edges g →
    ∀ F : ℝ × (V × ℂ) → V × ℂ,
      ContinuousOn F (Icc 0 1 ×ˢ zone V ρ) →
      (∀ s ∈ Icc (0:ℝ) 1, ∀ p ∈ zone V ρ, face ρ p → F (s,p) ≠ 0) →
      (∀ p ∈ zone V ρ, F (1,p) = (p.1,g p.2)) →
      ∃ p ∈ zone V ρ, F (0,p) = 0

variable {ρ K : ℝ} {T : Modes × ℂ → Modes} {c : Modes × ℂ → ℂ}

lemma Bounds.zero_slice (h : Bounds ρ K annulus T c) :
    ContinuousOn (fun z => c (0,z)) annulus := by
  apply h.controls.comp (f := fun z => ((0 : Modes),z)) (by fun_prop)
  intro z hz
  exact mem_domain.mpr ⟨by simpa using h.pos.le,hz⟩

/-- The two endpoint matrix boxes need only enclose the actual endpoint
    matrices. The control error is tested on both complete circles. -/
structure LoopData (c : Modes × ℂ → ℂ) where
  L : Mat
  R : Mat
  t : ℝ
  left : 0 < L.det
  right : R.det < 0
  active : t ≠ 0
  inner : ∀ χ, ‖c (0,point innerU χ) - t * L.loop χ‖ < ‖(t:ℂ) * L.loop χ‖
  outer : ∀ χ, ‖c (0,point outerU χ) - t * R.loop χ‖ < ‖(t:ℂ) * R.loop χ‖

theorem Bounds.edges (h : Bounds ρ K annulus T c) (data : LoopData c) :
    Edges (fun z => c (0,z)) := by
  have cc (u : ↥parameter) : Continuous ((fun z => c (0,z)) ∘ point u) :=
    h.zero_slice.comp_continuous (by unfold point; fun_prop) (point_mem u)
  have per (u : ↥parameter) : Function.Periodic ((fun z => c (0,z)) ∘ point u) (2*π) :=
    fun χ => congrArg (fun z => c (0,z)) (point_per u χ)
  exact boundary_windings data.left data.right data.active (cc _) (cc _) (per _) (per _)
    data.inner data.outer

end SingleWave
