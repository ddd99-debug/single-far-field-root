import SFF.WeightedSpace
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

variable {R u : ℝ}

def weightedOp (p : 1 < R) (h : u ∈ parameter) (v : CoeffSpace) :=
  encode p (weighted_direct h p (decode_energy p v))

lemma decode_op (p : 1 < R) (h : u ∈ parameter) (v : CoeffSpace) :
    decode R (weightedOp p h v) = shiftedRow u (decode R v) := decode_encode p _

lemma op_mix (p : 1 < R) (h : u ∈ parameter) (a b : ℝ) (v w : CoeffSpace) :
    weightedOp p h (a • v + b • w) = a • weightedOp p h v + b • weightedOp p h w := by
  apply decode_inj p
  rw [decode_op,decode_mix,decode_mix,decode_op,decode_op]
  funext i
  simp only [shiftedRow,wall_mix,mix]
  ring

def weightedLinear (p : 1 < R) (h : u ∈ parameter) : CoeffSpace →ₗ[ℝ] CoeffSpace where
  toFun := weightedOp p h
  map_add' x y := by simpa using op_mix p h 1 1 x y
  map_smul' c x := by simpa using op_mix p h c 0 x x

lemma m_pi (i) : Continuous (fun v : Seq => M v i) := by
  unfold M
  split_ifs <;> fun_prop

lemma shift_ct (u : ℝ) : Continuous (shiftedRow u) := by
  have d : Continuous M := continuous_pi m_pi
  have t : Continuous Er := continuous_pi (fun n => continuous_const.mul (continuous_apply n))
  have e : Continuous Ei := continuous_pi (fun n => continuous_const.mul (continuous_apply n))
  apply continuous_pi
  intro i
  unfold shiftedRow wallRow
  fun_prop

lemma closed_weighted (p : 1 < R) (h : u ∈ parameter) :
    IsClosed ((weightedLinear p h).graph : Set (CoeffSpace × CoeffSpace)) := by
  have e : ((weightedLinear p h).graph : Set (CoeffSpace × CoeffSpace)) =
      {z | decode R z.2 = shiftedRow u (decode R z.1)} := by
    ext z
    change z.2 = weightedOp p h z.1 ↔ _
    rw [←(decode_inj p).eq_iff,decode_op]
    rfl
  rw [e]
  exact isClosed_eq ((decode_ct _).comp continuous_snd)
    ((shift_ct u).comp ((decode_ct _).comp continuous_fst))

def onWeighted (p : 1 < R) (h : u ∈ parameter) : CoeffSpace →L[ℝ] CoeffSpace :=
  ⟨weightedLinear p h, (weightedLinear p h).continuous_of_isClosed_graph (closed_weighted p h)⟩

lemma weighted_bij (p : 1 < R) (h : u ∈ parameter) : Function.Bijective (onWeighted p h) := by
  constructor
  · intro x y eq
    have e := congrArg (decode R) (show weightedOp p h x = weightedOp p h y from eq)
    rw [decode_op,decode_op] at e
    have t := shifted_bijective p h (weighted_direct h p (decode_energy p y))
    exact decode_inj p (t.unique ⟨decode_energy p x,e⟩ ⟨decode_energy p y,rfl⟩)
  · intro y
    obtain ⟨v,⟨a,b⟩,_⟩ := shifted_bijective p h (decode_energy p y)
    refine ⟨encode p a,decode_inj p ?_⟩
    change decode R (weightedOp p h _) = _
    rw [decode_op,decode_encode,b]

def hilbertEquiv (p : 1 < R) (h : u ∈ parameter) : CoeffSpace ≃L[ℝ] CoeffSpace :=
  (LinearEquiv.ofBijective (weightedLinear p h) (weighted_bij p h)).toContinuousLinearEquivOfContinuous
    (onWeighted p h).continuous

/-- Conjugation by the square root of exp(2σn)/sqrt(n+1).
    The left and right inverses are bounded on the whole Hilbert space. -/
theorem weighted_equivalence (p : 1 < R) (h : u ∈ parameter) :
    ∃ B : CoeffSpace ≃L[ℝ] CoeffSpace, ∀ v i,
      decode R (B v) i = wallRow u (decode R v) (i+3) / divisor u i :=
  ⟨hilbertEquiv p h,fun v i => congrFun (decode_op p h v) i⟩
end SingleWave.Seed
