import Mathlib.Analysis.Normed.Module.HahnBanach
import Mathlib.Analysis.LocallyConvex.SeparatingDual
import Mathlib.Topology.ContinuousMap.Weierstrass
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.Normed.Group.InfiniteSum
open Set Filter Topology
open scoped Nat
/-! Density of interior-angle beams on an imaginary sphere of radius 2a.
    The polar variable y is minus the axial direction cosine of the beam. -/
noncomputable section
namespace Illumination

abbrev I := Icc (-1:ℝ) 1
abbrev V := C(I,ℝ)
abbrev Index := ℕ × ℕ

def feature (i : Index) : V :=
  ⟨fun x => x.val^i.1 * (1-x.val^2)^i.2,by fun_prop⟩

def weight (a : ℝ) (i : Index) := (2*a)^i.1 / ↑(i.1 !) * ((a^2)^i.2 / (↑(i.2 !):ℝ)^2)

lemma positive {a : ℝ} (h : 0 < a) (i : Index) : 0 < weight a i := by
  rw [weight]
  positivity

lemma control (i : Index) (x : I) : ‖feature i x‖ ≤ 1 := by
  have m : |x.val| ≤ 1 := abs_le.mpr x.property
  have b : |1-x.val^2| ≤ 1 := by
    rw [abs_le]
    constructor <;> nlinarith [sq_nonneg x.val,sq_abs x.val,mul_self_le_mul_self (abs_nonneg _) m]
  change ‖x.val^i.1 * (1-x.val^2)^i.2‖ ≤ 1
  rw [Real.norm_eq_abs,abs_mul,abs_pow,abs_pow]
  exact mul_le_one₀ (pow_le_one₀ (abs_nonneg _) m) (by positivity)
    (pow_le_one₀ (abs_nonneg _) b)

lemma exponential (t : ℝ) : HasSum (fun k : ℕ => t^k / ↑(k !)) (Real.exp t) := by
  rw [Real.exp_eq_exp_ℝ]
  exact NormedSpace.expSeries_div_hasSum_exp _

lemma summable_B (t : ℝ) : Summable (fun m : ℕ => t^m / (↑(m !):ℝ)^2) := by
  apply (exponential |t|).summable.of_norm_bounded
  intro m
  rw [Real.norm_eq_abs,abs_div,abs_pow,abs_of_nonneg (sq_nonneg (↑(m !):ℝ))]
  exact div_le_div_of_nonneg_left (by positivity) (by positivity)
    (le_self_pow₀ (by exact_mod_cast Nat.factorial_pos m) (by decide))

lemma summable_weight {a : ℝ} (p : 0 < a) : Summable (weight a) :=
  (exponential (2*a)).summable.mul_of_nonneg (summable_B (a^2))
    (fun _ => by dsimp;positivity) (fun _ => by dsimp;positivity)

def beam (a : ℝ) (y : I) : V := ∑' i, (weight a i * feature i y) • feature i

variable {a : ℝ} (p : 0 < a)
include p

lemma major (y : I) : Summable (fun i => (weight a i * feature i y) • feature i) := by
  apply (summable_weight p).of_norm_bounded
  intro i
  rw [norm_smul,norm_mul,Real.norm_eq_abs (weight _ _),abs_of_pos (positive p _)]
  exact (mul_le_of_le_one_right (mul_nonneg (positive p _).le (norm_nonneg _))
    (((feature i).norm_le zero_le_one).mpr (control i))).trans
    (mul_le_of_le_one_right (positive p _).le (control i y))

def cylinder (t : ℝ) := ∑' m : ℕ, t^m / (↑(m !):ℝ)^2

theorem beam_eq (y x : I) : beam a y x =
    Real.exp (2*a*y.val*x.val) * cylinder (a^2*(1-y.val^2)*(1-x.val^2)) := by
  let t := 2*a*y.val*x.val
  let u := a^2*(1-y.val^2)*(1-x.val^2)
  have e := exponential t
  have g := (summable_B u).hasSum
  have w : Summable (fun n : ℕ => ‖t^n / (↑(n !):ℝ)‖) := by
    simpa only [Real.norm_eq_abs,abs_div,abs_pow,Nat.abs_cast] using
      (exponential |t|).summable
  have g' : Summable (fun n : ℕ => ‖u^n / (↑(n !):ℝ)^2‖) := by
    simpa only [Real.norm_eq_abs,abs_div,abs_pow,Nat.abs_cast] using summable_B |u|
  have m := e.mul g (w.mul_norm g').of_norm
  rw [beam,← ContinuousMap.tsum_apply (major p y)]
  apply HasSum.tsum_eq
  apply m.congr_fun
  intro i
  simp only [ContinuousMap.smul_apply,smul_eq_mul,feature,weight,t,u,
    ContinuousMap.coe_mk,mul_pow]
  ring

end Illumination
