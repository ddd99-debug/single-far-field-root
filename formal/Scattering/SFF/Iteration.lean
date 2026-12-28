import SFF.Quadratic
import SFF.DeviceReturn
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

namespace Newton

def loss : ℝ := 2^40

theorem rate_of_width {A : ℝ} {e : ℕ → ℝ} (p : 0 < A) (nn : ∀ n, 0 ≤ e n)
    (s : (A*loss^2)*e 0 ≤ 1/2)
    (step : ∀ n, e (n+1) ≤ A*loss^(n+1)*e n^2) :
    Rate (A*loss^2) loss e := by
  have l : 1 ≤ loss := one_le_pow₀ (by norm_num)
  have l' := zero_lt_one.trans_le l
  refine ⟨by positivity,l,nn,s,?_⟩
  intro n
  apply (mul_le_mul_of_nonneg_left (step n) l'.le).trans
  rw [pow_succ]
  exact le_of_eq (by ring)

lemma tail_controls {A b K H t : ℝ} {e : ℕ → ℝ} (h : Rate A b e)
    {d : ℕ → ℂ} (hk : 0 ≤ K) (size : ∀ n, ‖d n‖ ≤ K*e n)
    (init : e 0 ≤ H*t) {z : ℂ} (first : ‖d 0-z‖ ≤ K*t^2) :
    ‖(∑' n, d n)-z‖ ≤ (K+2*K*A*H^2)*t^2 := by
  have a := h.pos
  have b₁ := h.width
  have c : e 1 ≤ A*(H*t)^2 := by
    have p := h.step 0
    rw [pow_zero,mul_one,zero_add] at p
    exact ((le_mul_of_one_le_left (h.nn _) b₁).trans p).trans
      (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (h.nn _) init _) a.le)
  have g := ((hasSum_geometric_of_lt_one (r := (1/2:ℝ)) (by norm_num) (by norm_num)).mul_right
    (e 1)).mul_left K
  have le (n) : ‖d (n+1)‖ ≤ K*((1/2:ℝ)^n*e 1) :=
    (size _).trans (mul_le_mul_of_nonneg_left (h.decay 1 n) hk)
  have sn := g.summable.of_nonneg_of_le (fun n => norm_nonneg (d (n+1))) le
  have te := (norm_tsum_le_tsum_norm sn).trans (sn.tsum_le_tsum le g.summable)
  rw [g.tsum_eq] at te
  have all := (h.updates d h.width zero_le_one hk (by simpa using size)).1
  rw [all.tsum_eq_zero_add,add_sub_right_comm]
  apply (norm_add_le ..).trans
  linarith only [first,te,mul_le_mul_of_nonneg_left c hk]

/-- Estimates still required of the iterates of the actual shell problem.
    The endpoint inequality concerns just the first correction. -/
structure Iterates (S : Systems) (τ δ A K H : ℝ) where
  d : ℝ → Parameter → ℕ → ℂ
  e : ℝ → Parameter → ℕ → ℝ
  ap : 0 < A
  kp : 0 ≤ K
  tp : 0 < τ
  dp : 0 < δ
  step : ∀ t ∈ Ioo (0:ℝ) τ, ∀ p ∈ Domain δ annulus, Rate A loss (e t p)
  changes : ∀ t ∈ Ioo (0:ℝ) τ, ∀ p ∈ Domain δ annulus, ∀ n, ‖d t p n‖ ≤ K*e t p n
  regular : ∀ t ∈ Ioo (0:ℝ) τ, ∀ n, ContinuousOn (fun p => d t p n) (Domain δ annulus)
  initial : ∀ t ∈ Ioo (0:ℝ) τ, ∀ z ∈ annulus, e t (0,z) 0 ≤ H*t
  inner : ∀ t ∈ Ioo (0:ℝ) τ, ∀ χ,
    ‖d t (0,point innerU χ) 0 - (t:ℂ)*S.left.matrix.loop χ‖ ≤ K*t^2
  outer : ∀ t ∈ Ioo (0:ℝ) τ, ∀ χ,
    ‖d t (0,point outerU χ) 0 - (t:ℂ)*S.right.matrix.loop χ‖ ≤ K*t^2

namespace Iterates
variable {S : Systems} {τ δ A K H : ℝ} (w : Iterates S τ δ A K H)

def control : Controls := fun t p => ∑' n, w.d t p n

theorem continuous (t) (ht : t ∈ Ioo (0:ℝ) τ) :
    ContinuousOn (w.control t) (Domain δ annulus) := by
  have ha := w.ap
  have hk := w.kp
  have g := ((summable_geometric_of_lt_one (r := (1/2:ℝ)) (by norm_num) (by norm_num)).mul_right
    (1/2/A)).mul_left K
  refine continuousOn_tsum (f := fun n p => w.d t p n) (w.regular t ht) g ?_
  intro n p hp
  have e := w.step t ht p hp
  have ini : w.e t p 0 ≤ 1/2/A := (le_div_iff₀ ha).mpr (by rw [mul_comm];exact e.start)
  apply (w.changes t ht p hp n).trans
  apply mul_le_mul_of_nonneg_left _ hk
  apply le_trans _ (mul_le_mul_of_nonneg_left ini (by positivity))
  simpa using e.decay 0 n

theorem expansion : FirstOrder S w.control τ (K+2*K*A*H^2) := by
  have ha := w.ap
  have hk := w.kp
  have mem (u χ) : ((0:Modes),point u χ) ∈ Domain δ annulus :=
    mem_domain.mpr ⟨by simpa using w.dp.le,point_mem u χ⟩
  refine ⟨w.tp,by positivity,?_,?_⟩
  · intro t ht χ
    exact tail_controls (w.step t ht _ (mem _ _)) hk (w.changes t ht _ (mem _ _))
      (w.initial t ht _ (point_mem _ _)) (w.inner t ht χ)
  · intro t ht χ
    exact tail_controls (w.step t ht _ (mem _ _)) hk (w.changes t ht _ (mem _ _))
      (w.initial t ht _ (point_mem _ _)) (w.outer t ht χ)

theorem conclusion {L : ℝ} (hL : 0 < L)
    (device : ∀ t ∈ Ioo (0:ℝ) τ, ∀ ρ ∈ Ioc (0:ℝ) δ, Nonempty (Device L ρ (w.control t))) :
    MainStatement :=
  from_device hL w.dp w.expansion w.continuous device

end Iterates
end Newton
end SingleWave
