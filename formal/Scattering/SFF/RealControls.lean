import SFF.Augmented
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

variable {u R : ℝ}

lemma full_ct (u R : ℝ) :
    Continuous (fun x : AugSpace => augmented u (decode R x.1) x.2) := by
  have d : Continuous M := continuous_pi m_pi
  have t : Continuous Er := continuous_pi (fun n => continuous_const.mul (continuous_apply n))
  have e : Continuous Ei := continuous_pi (fun n => continuous_const.mul (continuous_apply n))
  have a := decode_ct R
  apply continuous_pi
  intro n
  unfold augmented patch wallRow
  split_ifs <;> fun_prop

lemma full_closed (p : 1 < R) (h : u ∈ parameter) :
    IsClosed ((activeLinear p h).graph : Set (AugSpace × CoeffSpace)) := by
  have e : ((activeLinear p h).graph : Set (AugSpace × CoeffSpace)) =
      {z | decode (outBase R) z.2 = augmented u (decode R z.1.1) z.1.2} := by
    ext z
    change z.2 = activeOp p h z.1 ↔ _
    rw [←(decode_inj (out_gt p)).eq_iff,active_eq]
    rfl
  rw [e]
  exact isClosed_eq ((decode_ct _).comp continuous_snd) ((full_ct u R).comp continuous_fst)

lemma full_bij (p : 1 < R) (h : u ∈ parameter) : Function.Bijective (activeLinear p h) := by
  constructor
  · intro x y eq
    have e := congrArg (decode (outBase R)) (show activeOp p h x = activeOp p h y from eq)
    rw [active_eq,active_eq] at e
    have t := augmented_unique h p (full_energy h p (decode_energy p y.1) y.2)
    have w := t.unique (y₁ := (decode R x.1,x.2)) (y₂ := (decode R y.1,y.2))
      ⟨decode_energy p x.1,e⟩ ⟨decode_energy p y.1,rfl⟩
    exact Prod.ext (decode_inj p (congrArg Prod.fst w)) (congrArg (Prod.snd (α := Seq)) w)
  · intro y
    obtain ⟨⟨v,d⟩,⟨a,b⟩,_⟩ := augmented_unique h p (decode_energy (out_gt p) y)
    refine ⟨(encode p a,d),decode_inj (out_gt p) ?_⟩
    change decode (outBase R) (activeOp p h _) = _
    rw [active_eq]
    simpa only [decode_encode] using b

def fullEquiv (p : 1 < R) (h : u ∈ parameter) : AugSpace ≃L[ℝ] CoeffSpace :=
  (LinearEquiv.ofBijective (activeLinear p h) (full_bij p h)).toContinuousLinearEquivOfContinuous
    ((activeLinear p h).continuous_of_isClosed_graph (full_closed p h))

/-- The two actual real controls. We use the squared weight of the Legendre
    coefficients; the output lists degrees 1, 2, ... in that order. -/
theorem augmented_equivalence (σ : ℝ) (p : 0 < σ) (h : u ∈ parameter) :
    ∃ B : AugSpace ≃L[ℝ] CoeffSpace, ∀ v d n,
      decode (exp (2*(σ+log (1/q)))) (B (v,d)) n =
      wallRow u (decode (exp (2*σ)) v) (n+1) - patch d n := by
  have t : 1 < exp (2*σ) := Real.one_lt_exp_iff.mpr (by positivity)
  rw [←width_exp]
  exact ⟨fullEquiv t h,fun v d n => congrFun (active_eq t h (v,d)) n⟩

end SingleWave.Seed
