import SFF.DiagonalFamily
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

abbrev angular (u : ℝ) : Prop := |u| ≤ 1/10
lemma middle : angular 0 := by unfold angular;norm_num
lemma plus : angular (1/10) := by unfold angular;norm_num
lemma minus : angular (-1/10) := by unfold angular;norm_num

def interpolate {F : Type} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (f : ∀ u : ℝ, angular u → F) (u : ℝ) : F :=
  (1-100*u^2) • f 0 middle +
    (50*u^2+5*u) • f (1/10) plus + (50*u^2-5*u) • f (-1/10) minus

lemma continuous_interpolate {F : Type} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (f : ∀ u : ℝ, angular u → F) : Continuous (interpolate f) := by
  unfold interpolate
  fun_prop

def rawOp (u : ℝ) (h : angular u) := normalize u * actual h
def rawVec (z : ℂ) (hz : ‖z‖ = 1) (u : ℝ) (h : angular u) := normalize u (actualLoad h hz)

lemma raw_read (u) (h : angular u) (v i) :
    readRow (rawOp u h v) i = wallRow u (readRow v) (i+3) / divisor 0 i := by
  change readRow (normalize u (actual h v)) i = _
  rw [normalize_read,actual_read]
  have := divisor_nonzero h i
  field_simp

lemma vec_read {z : ℂ} (hz : ‖z‖ = 1) (u) (h : angular u) (i) :
    readRow (rawVec z hz u h) i = rhs u z (i+3)/divisor 0 i := by
  rw [rawVec,normalize_read,actual_load]
  have := divisor_nonzero h i
  field_simp

lemma op_poly (u) (h : angular u) : interpolate rawOp u = rawOp u h := by
  apply ContinuousLinearMap.ext
  intro v
  apply readRow_injective
  funext i
  simp only [interpolate,add_apply,smul_apply,read_add,mix,read_mul,raw_read,wallRow]
  ring

lemma vec_poly {z : ℂ} (hz : ‖z‖ = 1) (u) (h : angular u) :
    interpolate (rawVec z hz) u = rawVec z hz u h := by
  apply readRow_injective
  funext i
  simp only [interpolate,read_add,mix,read_mul,vec_read,rhs,forcingRow]
  ring

def fullOp (u : ℝ) := Ring.inverse (normalize u) * interpolate rawOp u
def fullLoad (z : ℂ) (hz : ‖z‖ = 1) (u : ℝ) :=
  Ring.inverse (normalize u) (interpolate (rawVec z hz) u)

lemma fullOp_eq (u) (h : angular u) : fullOp u = actual h := by
  rw [fullOp,op_poly _ h,rawOp,← mul_assoc,Ring.inverse_mul_cancel _ (unit_normalize h),one_mul]

lemma fullLoad_eq {z : ℂ} (hz : ‖z‖ = 1) (u) (h : angular u) :
    fullLoad z hz u = actualLoad h hz := by
  rw [fullLoad,vec_poly hz _ h,rawVec]
  exact DFunLike.congr_fun (Ring.inverse_mul_cancel _ (unit_normalize h)) _

lemma inv_cont {X : Type} [TopologicalSpace X] {A : Set X} {T : X → Operator}
    (h : ContinuousOn T A) (un : ∀ x ∈ A, IsUnit (T x)) :
    ContinuousOn (fun x => Ring.inverse (T x)) A := by
  intro x hx
  have e : ContinuousAt Ring.inverse (T x) := by
    obtain ⟨v,hv⟩ := un x hx
    rw [←hv]
    exact NormedRing.inverse_continuousAt v
  exact e.comp_continuousWithinAt (h x hx)

lemma inv_norm : ContinuousOn (fun u => Ring.inverse (normalize u)) parameter :=
  inv_cont (by unfold normalize;fun_prop) (fun _ h => unit_normalize (small_u h))

theorem fullOp_cont : ContinuousOn fullOp parameter :=
  inv_norm.mul (continuous_interpolate _).continuousOn

theorem vector_cont {z : ℂ} (hz : ‖z‖ = 1) : ContinuousOn (fullLoad z hz) parameter :=
  inv_norm.clm_apply (continuous_interpolate _).continuousOn

theorem inverse_cont : ContinuousOn (fun u => Ring.inverse (fullOp u)) parameter := by
  apply inv_cont fullOp_cont
  intro u h
  rw [fullOp_eq _ (small_u h)]
  exact (actual_inverse h).1

end SingleWave.Seed
