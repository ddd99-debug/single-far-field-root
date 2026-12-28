import SFF.WidthChange
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def patch (d : ℝ × ℝ) (n : ℕ) := if n = 0 then d.1 else if n = 1 then d.2 else 0
def augmented (u : ℝ) (v : Seq) (d : ℝ × ℝ) (n : ℕ) :=
  wallRow u v (n+1) - patch d n
def strip (u : ℝ) (f : Seq) (n : ℕ) := f (n+2) / divisor u n

variable {u R : ℝ} {f v : Seq}

lemma normalize_tail (h : u ∈ parameter) (p : 1 < R) :
    Hilbert (outBase R) f ↔ Hilbert R (strip u f) := by
  rw [drop_two (out_gt p),←change_width p h (v := strip u f)]
  simp only [strip,mul_div_cancel₀ _ (divisor_nonzero (small_u h) _)]

lemma strip_full (u v d) : strip u (augmented u v d) = shiftedRow u v := by
  funext i
  simp [strip,augmented,patch,shiftedRow]

lemma full_energy (h : u ∈ parameter) (p : 1 < R) (s : Hilbert R v) (d) :
    Hilbert (outBase R) (augmented u v d) :=
  (normalize_tail h p).mpr (by rw [strip_full];exact weighted_direct h p s)

def controlsFor (u : ℝ) (v f : Seq) :=
  (wallRow u v 1 - f 0,wallRow u v 2 - f 1)

theorem augmented_unique (h : u ∈ parameter) (p : 1 < R) (s : Hilbert (outBase R) f) :
    ∃! z : Seq × ℝ × ℝ, Hilbert R z.1 ∧ augmented u z.1 z.2 = f := by
  obtain ⟨v,⟨hs,eq⟩,uniq⟩ := shifted_bijective p h ((normalize_tail h p).mp s)
  refine ⟨(v,controlsFor u v f),⟨hs,?_⟩,?_⟩
  · funext i
    match i with
    | 0 => simp [augmented,controlsFor,patch]
    | 1 => simp [augmented,controlsFor,patch]
    | i+2 =>
      apply (div_left_inj' (divisor_nonzero (small_u h) i)).mp
      change strip u (augmented _ _ _) i = strip u f i
      rw [strip_full,eq]
  · rintro ⟨w,a,b⟩ ⟨hw,ew⟩
    have t : w = v := uniq w ⟨hw,by rw [←ew,strip_full]⟩
    subst w
    have a₀ := congrFun ew 0
    have a₁ := congrFun ew 1
    simp only [augmented,patch,↓reduceIte,one_ne_zero] at a₀ a₁
    exact Prod.ext rfl (Prod.ext (by simp [controlsFor];linarith) (by simp [controlsFor];linarith))

/-- The nonconstant output is indexed from 0, so its zeroth entry
    is the physical coefficient at degree 1. -/
abbrev AugSpace := CoeffSpace × ℝ × ℝ

def activeOp (p : 1 < R) (h : u ∈ parameter) (x : AugSpace) :=
  encode (out_gt p) (full_energy h p (decode_energy p x.1) x.2)

lemma active_eq (p : 1 < R) (h : u ∈ parameter) (x : AugSpace) :
    decode (outBase R) (activeOp p h x) = augmented u (decode R x.1) x.2 := decode_encode _ _

lemma active_mix (p : 1 < R) (h : u ∈ parameter) (a b : ℝ) (x y : AugSpace) :
    activeOp p h (a • x+b • y) = a • activeOp p h x+b • activeOp p h y := by
  apply decode_inj (out_gt p)
  rw [active_eq,decode_mix,active_eq,active_eq]
  simp only [Prod.fst_add,Prod.snd_add,Prod.smul_fst,Prod.smul_snd,decode_mix]
  funext n
  simp only [augmented,patch,wall_mix,mix,Prod.fst_add,Prod.snd_add,Prod.smul_fst,Prod.smul_snd,
    smul_eq_mul]
  split_ifs <;> ring

def activeLinear (p : 1 < R) (h : u ∈ parameter) : AugSpace →ₗ[ℝ] CoeffSpace where
  toFun := activeOp p h
  map_add' x y := by simpa using active_mix p h 1 1 x y
  map_smul' c x := by simpa using active_mix p h c 0 x x

end SingleWave.Seed
