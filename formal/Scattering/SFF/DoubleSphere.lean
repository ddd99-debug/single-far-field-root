import SFF.Superpose
import SFF.Resonance
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

open Seed Metric
def cosine (y : Space) (d : Direction) (x : Space) := inner ℝ d.val (x-y) / R y x
def q (y : Space) (d : Direction) (u χ : ℝ) : Wave := fun x =>
  regular u χ (cosine y d x) (R y x)
def c₀ (χ : ℝ) : ℂ := phase χ * I * j₀ a
def c₃ (u χ : ℝ) : ℂ := phase χ * I * ζ u * j₃ a
def w (y : Space) (d : Direction) (u χ : ℝ) : Wave :=
  c₀ χ • multipole y 0 unitMode + c₃ u χ • multipole y 3 (third y d)
def farSeed (y : Space) (d : Direction) (u χ : ℝ) :=
  patternAt (c₀ χ • profile y 0 unitMode + c₃ u χ • profile y 3 (third 0 d))

variable {y x : Space}

lemma mono (h : x ≠ y) : multipole y 0 unitMode x = H j₀ y₀ (R y x) := by
  obtain ⟨j,g,_⟩ := explicit_modes _ (rn h)
  rw [H,← j,← g]
  simp only [multipole,Pi.mul_apply,unitMode,lift,Function.comp_apply,radialMode,ric,
    sphJ,sphY,J,Y,ofReal_div]
  ring

lemma octupole (h : x ≠ y) (d : Direction) :
    multipole y 3 (third y d) x = (P₃ (cosine y d x):ℂ) * H j₃ y₃ (R y x) := by
  obtain ⟨_,_,j,g⟩ := explicit_modes _ (rn h)
  rw [H,← j,← g]
  simp only [multipole,Pi.mul_apply,lift,Function.comp_apply,radialMode,ric,sphJ,sphY,J,Y,
    third,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,square_eq,axial,Physics.radial,P₃,cosine]
  push_cast
  have t := ofReal_ne_zero.mpr (rn h).ne'
  field_simp

lemma outgoing_formula (h : x ≠ y) (d : Direction) (u χ : ℝ) :
    w y d u χ x = scattered u χ (cosine y d x) (R y x) := by
  simp only [w,Pi.add_apply,Pi.smul_apply,smul_eq_mul,mono h,octupole h,
    c₀,c₃,scattered,weight]
  ring

theorem seed_exterior (y : Space) (d : Direction) (u χ : ℝ) :
    ExteriorWave 1 {y} (w y d u χ) (farSeed y d u χ) := by
  apply off_source (fun x hx => pde_lin (multipole_pde (solid_zero y) hx)
    (multipole_pde (solid_three y d) hx) _ _)
  exact ((zonal₀ y).chart (le_refl _)).lin ((zonal₃ y d).chart (le_refl _)) _ _

theorem two_spheres (y : Space) (d : Direction) (u χ : ℝ) :
    ExteriorWave 1 (ball y a) (w y d u χ) (farSeed y d u χ) ∧
    ExteriorWave 1 (ball y b) (w y d u χ) (farSeed y d u χ) ∧
    ∀ x ∈ frontier (ball y a) ∪ frontier (ball y b), q y d u χ x + w y d u χ x = 0 := by
  have g := seed_exterior y d u χ
  refine ⟨g.restrict (singleton_subset_iff.mpr (mem_ball_self a_pos)),
    g.restrict (singleton_subset_iff.mpr (mem_ball_self b_pos)),fun x hx => ?_⟩
  rw [frontier_ball y a_pos.ne',frontier_ball y b_pos.ne'] at hx
  have hh : R y x = a ∨ R y x = b := by simpa [mem_sphere,dist_eq_norm,R] using hx
  have hx' : x ≠ y := by
    rintro rfl
    simp [R,a_pos.ne,b_pos.ne] at hh
  rw [q,outgoing_formula hx',← split]
  rcases hh with e|e
  · rw [e];exact (two_zeros _ _ _).1
  · rw [e];exact (two_zeros _ _ _).2

end SingleWave.Physics
