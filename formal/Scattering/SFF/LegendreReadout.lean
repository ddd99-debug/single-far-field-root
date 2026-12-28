import SFF.Outer
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def readLeg (v : Seq) (x : ℝ) := ∑' i, v i * leg i x

variable {x : ℝ} {v w : Seq}

lemma Rapid.leg_terms (hv : Rapid v) (hx : |x| ≤ 1) {f : ℕ → ℝ} {j : ℕ → ℕ}
    (hf : ∀ n : ℕ, |f n| ≤ 1) : Summable (fun n => f n*v n*leg (j n) x) := by
  have a : Summable (fun n => |v n|) := by simpa using hv 1 le_rfl
  refine a.of_norm_bounded (fun n => ?_)
  rw [Real.norm_eq_abs,abs_mul,abs_mul]
  exact (mul_le_of_le_one_right (by positivity) (leg_bound hx _)).trans
    (mul_le_of_le_one_left (abs_nonneg _) (hf n))

lemma Rapid.leg_sum (hv : Rapid v) (hx : |x| ≤ 1) :
    HasSum (fun n => v n*leg n x) (readLeg v x) := by
  apply Summable.hasSum
  simpa using hv.leg_terms hx (f := fun _ => 1) (j := id) (fun _ => by norm_num)

lemma readMix (hv : Rapid v) (hw : Rapid w) (hx : |x| ≤ 1) (a b : ℝ) :
    readLeg (mix a b v w) x = a*readLeg v x + b*readLeg w x := by
  have t := ((hv.leg_sum hx).mul_left a).add ((hw.leg_sum hx).mul_left b)
  exact (t.congr_fun (g := fun n => mix a b v w n * leg n x)
    (fun n => by unfold mix;ring)).tsum_eq

lemma pushLeg {a : ℝ} {f : ℕ → ℝ} {d : ℕ} (h : HasSum (fun n => f n * leg (n+d) x) a) :
    HasSum (fun n => (if d ≤ n then f (n-d) else 0)*leg n x) a := by
  rw [←hasSum_nat_add_iff' d]
  have z : ∑ i ∈ Finset.range d, (if d ≤ i then f (i-d) else 0) * leg i x = 0 :=
    Finset.sum_eq_zero (fun i hi => by rw [if_neg (Finset.mem_range.mp hi).not_ge,zero_mul])
  rw [z,sub_zero]
  simpa using h

lemma pullLeg {a : ℝ} {f : ℕ → ℝ} {d : ℕ} (h : HasSum (fun n => f n * leg (n-d) x) a)
    (z : ∀ i, i < d → f i = 0) : HasSum (fun n => f (n+d)*leg n x) a := by
  have q := (hasSum_nat_add_iff' d).mpr h
  have l : ∑ i ∈ Finset.range d, f i * leg (i-d) x = 0 :=
    Finset.sum_eq_zero (fun i hi => by rw [z i (Finset.mem_range.mp hi),zero_mul])
  simpa [l] using q

/-- Both directions of the infinite cubic band, including rows 0, 1 and 2. -/
theorem read_M (hv : Rapid v) (hx : |x| ≤ 1) :
    readLeg (M v) x = P₃ x * readLeg v x := by
  have a := (hv.leg_terms hx (f := fun n => up3 n) (j := fun i => i+3)
    (fun i => (factors i).1)).hasSum
  have b := (hv.leg_terms hx (f := fun n => up1 n) (j := fun i => i+1)
    (fun i => (factors i).2.1)).hasSum
  have c := (hv.leg_terms hx (f := fun n => dn1 n) (j := fun i => i-1)
    (fun i => (factors i).2.2.1)).hasSum
  have d := (hv.leg_terms hx (f := fun n => dn3 n) (j := fun i => i-3)
    (fun i => (factors i).2.2.2)).hasSum
  have e := (((pushLeg a).add (pushLeg b)).add (pullLeg c
    (fun i hi => by interval_cases i;norm_num [dn1]))).add
      (pullLeg d (fun i hi => by interval_cases i <;> norm_num [dn3]))
  have t := (((a.add b).add c).add d)
  have r := (hv.leg_sum hx).mul_left (P₃ x)
  calc
    _ = _ := ((hv.band.leg_sum hx).unique (e.congr_fun (fun i => by unfold M;ring)))
    _ = _ := t.unique (r.congr_fun (fun i => by
      rw [mul_left_comm,product_column]
      ring))

end SingleWave.Seed
