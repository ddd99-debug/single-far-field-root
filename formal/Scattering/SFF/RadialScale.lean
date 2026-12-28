import SFF.RealReadout
import SFF.LinearWalls
import SFF.BoundedArray
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics.Toroidal.Duality
namespace Decay
open Seed Metric

def osc (n : ℕ) (p t : ℂ) := p*blade n t
def correction (n : ℕ) (u μ : ℝ) (p t : ℂ) :=
  (gamma * ζ u / (alpha * (1/10:ℂ) * mismatch n)) * (osc n p t).re * Legendre12 n μ

def scaled (u μ : ℝ) (p t c : ℂ) :=
  (I*j₀ a*osc 0 p t + I*weight u μ*j₃ a*osc 3 p t)
    + c.re * correction 1 u μ p t + c.im * correction 2 u μ p t

lemma control_scale (n : ℕ) (u χ μ r : ℝ) (h : 0 < r) :
    (r:ℂ) * control n u χ μ r = phase χ * correction n u μ (phase r) (r:ℂ)⁻¹ := by
  have e : osc n (phase r) (r:ℂ)⁻¹ = ric n r := (ric_wave n r).symm
  rw [correction,e,Seed.control,controlCoeff,sphJ,ofReal_div]
  have g : (ric n r).re = J n r := by simp [ric,J]
  rw [g]
  have := ofReal_ne_zero.mpr h.ne'
  rw [show (r:ℂ) * (phase χ * gamma * ζ u / (alpha * (1/10:ℂ) * mismatch n) *
    (↑(J n r) / r) * Legendre12 n μ) = (phase χ * gamma * ζ u /
    (alpha * (1/10:ℂ) * mismatch n)) * (↑(J n r) * ((r:ℂ)⁻¹ * r)) * Legendre12 n μ by ring,
    inv_mul_cancel₀ this]
  ring

lemma seed_scale (u χ μ r : ℝ) (h : 0 < r) :
    (r:ℂ) * scattered u χ μ r = phase χ *
      (I*j₀ a*osc 0 (phase r) (r:ℂ)⁻¹ + I*weight u μ*j₃ a*osc 3 (phase r) (r:ℂ)⁻¹) := by
  obtain ⟨j,g,m,n⟩ := explicit_modes _ h
  simp only [scattered,H]
  rw [← j,← g,← m,← n]
  have e (l) : osc l (phase r) (r:ℂ)⁻¹ = ric l r := (ric_wave l r).symm
  simp only [e,ric,sphJ,sphY,J,Y,ofReal_div]
  have := ofReal_ne_zero.mpr h.ne'
  field_simp

theorem scale_exact {x : Space} (hx : x ≠ 0) (u χ : ℝ) (c : ℂ) :
    (‖x‖:ℂ)*controlled u χ c x =
      phase χ * scaled u (SingleWave.Zonal.angle x) (phase ‖x‖) (‖x‖:ℂ)⁻¹ c := by
  have h := norm_pos_iff.mpr hx
  simp only [controlled,Pi.add_apply,Pi.smul_apply,outgoing_formula hx,Qfield,real_smul,
    cosine,R,sub_zero,SingleWave.Zonal.angle,mul_add]
  rw [seed_scale _ _ _ _ h,mul_left_comm (‖x‖:ℂ),control_scale _ _ _ _ _ h,
    mul_left_comm (‖x‖:ℂ),control_scale _ _ _ _ _ h,scaled]
  ring

end Decay
end SingleWave.Physics.Toroidal.Duality
