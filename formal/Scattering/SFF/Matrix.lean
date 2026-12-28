import SFF.Legendre
import SFF.Inverse

/-! The real wall equation on sequences. Rows are written without a cutoff,
    including the two successive multiplications by the Legendre cubic. -/
noncomputable section
open Complex
namespace SingleWave.Seed

abbrev Seq := ℕ → ℝ

def M (v : Seq) (r : ℕ) : ℝ :=
  (if 3 ≤ r then up3 (r-3:ℕ) * v (r-3) else 0) +
  (if 1 ≤ r then up1 (r-1:ℕ) * v (r-1) else 0) +
  dn1 (r+1:ℕ) * v (r+1) + dn3 (r+3:ℕ) * v (r+3)

def Er (v : Seq) (i : ℕ) := (ratio i).re * v i
def Ei (v : Seq) (i : ℕ) := (ratio i).im * v i

def wallRow (u : ℝ) (h : Seq) (i : ℕ) :=
  alpha * Ei h i +
  1/10 * (alpha * Er (M h) i - beta * M (Er h) i) +
  u * (alpha * Ei (M h) i + beta * M (Ei h) i) +
  (u^2 + (1/10)^2)*beta * M (Ei (M h)) i

def mismatchLoad (i : ℕ) : ℂ := (2*i+1 : ℂ) * I^i * mismatch i

def forcingRow (u : ℝ) (g : ℕ → ℂ) (i : ℕ) :=
  gamma⁻¹ * (alpha * (g i).im + u * beta * M (fun j => (g j).im) i -
    1/10 * beta * M (fun j => (g j).re) i)

lemma M_zero (v : Seq) : M v 0 = (1/7)*v 3 := by
  norm_num [M,dn1,dn3]

theorem wall_zero (u : ℝ) (h : Seq) : wallRow u h 0 = 0 := by
  have e := row_cancellation.1.trans row_cancellation.2.symm
  simp only [wallRow,Er,Ei,M_zero,ratio₀,ratio₃,ofReal_im,ofReal_re]
  linear_combination (h 3 / 70) * e

theorem forcing_zero (u : ℝ) (z : ℂ) :
    forcingRow u (fun i => z*mismatchLoad i) 0 = 0 := by
  have a := (mismatch_zero 0).mpr (Or.inl rfl)
  have b := (mismatch_zero 3).mpr (Or.inr rfl)
  simp [forcingRow,M_zero,mismatchLoad,a,b]

def delta (i : ℕ) (j : ℕ) : ℝ := if j = i then 1 else 0
def divisor (u : ℝ) (n : ℕ) :=
  wallRow (if n < 32 then 0 else u) (delta n) (n+3)

def readRow (v : Rows) (n : ℕ) := if h : n < 32 then v.1 ⟨n,h⟩ else v.2 (n-32)

theorem readRow_injective : Function.Injective readRow := by
  intro v w he
  refine Prod.ext ?_ ?_
  · funext i
    simpa [readRow,i.isLt] using congrFun he i.val
  · apply lp.ext
    funext i
    simpa [readRow] using congrFun he (i + 32)

/-- Data that must be verified about the actual infinite operator. In
    particular, a truncated matrix enclosure is insufficient here. -/
structure Shifted (u : ℝ) where
  B : Operator
  R : Core
  bounds : Enclosures B R
  nonzero : ∀ n, divisor u n ≠ 0
  full : ∀ (v : Rows) (n : ℕ), readRow (B v) n = wallRow u (readRow v) (n+3) / divisor u n

namespace Shifted

variable {u : ℝ} (S : Shifted u)
def solve (y : Rows) := Ring.inverse S.B y

theorem rows (y : Rows) (n : ℕ) :
    wallRow u (readRow (S.solve y)) (n+3) = divisor u n * readRow y n := by
  have he : S.B (S.solve y) = y := DFunLike.congr_fun
    (Ring.mul_inverse_cancel _ S.bounds.unit) y
  have e := S.full (S.solve y) n
  rw [he] at e
  exact (div_eq_iff (S.nonzero n)).mp e.symm |>.trans (mul_comm _ _)

theorem unique (y v : Rows) (h : ∀ n, wallRow u (readRow v) (n+3) =
    divisor u n * readRow y n) : v = S.solve y := by
  have he : S.B v = y := by
    apply readRow_injective
    funext n
    rw [S.full,h,mul_div_cancel_left₀ _ (S.nonzero n)]
  rw [← he,solve]
  exact (DFunLike.congr_fun (Ring.inverse_mul_cancel _ S.bounds.unit) v).symm

def residual (y : Rows) (r : Seq) (i : ℕ) :=
  wallRow u (readRow (S.solve y)) i - r i

/-- Solving the shifted rows leaves exactly two compatibility equations. -/
theorem compatible_iff (y : Rows) (r : Seq) (hz : r 0 = 0)
    (lift : ∀ n, readRow y n = r (n+3) / divisor u n) :
    (∃ v : Rows, ∀ i, wallRow u (readRow v) i = r i) ↔
    S.residual y r 1 = 0 ∧ S.residual y r 2 = 0 := by
  have high (n : ℕ) : divisor u n * readRow y n = r (n+3) := by
    rw [lift,mul_div_cancel₀ _ (S.nonzero n)]
  constructor
  · rintro ⟨v,hv⟩
    have ev := S.unique y v (fun n => (hv _).trans (high n).symm)
    unfold residual
    rw [← ev,hv,hv,sub_self,sub_self]
    trivial
  · rintro ⟨h₁,h₂⟩
    refine ⟨S.solve y, ?_⟩
    intro i
    match i with
    | 0 => exact (wall_zero _ _).trans hz.symm
    | 1 => exact sub_eq_zero.mp h₁
    | 2 => exact sub_eq_zero.mp h₂
    | n+3 => exact (S.rows y n).trans (high n)

end Shifted
end SingleWave.Seed
