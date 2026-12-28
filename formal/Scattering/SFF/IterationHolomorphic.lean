import SFF.ReflectedIteration
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open scoped ComplexConjugate
namespace Collar

def mirror (f : ℂ → ℂ) (m : ℂ) := conj (f (conj m))

lemma holomorphic_mirror {f : ℂ → ℂ} (d : DifferentiableOn ℂ f region) :
    DifferentiableOn ℂ (mirror f) region := by
  intro m hm
  have a := (d.differentiableAt (isOpen_ball.mem_nhds (flip hm))).conj_conj
  rw [starRingEnd_self_apply] at a
  exact a.differentiableWithinAt


variable {L u s : ℝ} {v : Modes} {m : ℂ}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)
  (hm : m ∈ region)

include hl hs
lemma travel {f : ℂ → ℂ} (v : Modes) (d : DifferentiableOn ℂ f region)
    (e : ∀ m ∈ region, ‖f m‖ ≤ 1/4) :
    DifferentiableOn ℂ (fun m => extension L v m (s+f m)) region := by
  let z := fun m : ℂ => (s:ℂ)+f m
  have dz : DifferentiableOn ℂ z region := (differentiableOn_const _).add d
  have b (m) (h : m ∈ region) := point_bounds h ((shifted_norm hs (e m h)).trans
      (by norm_num : (8:ℝ) ≤ 19/2))
  have k := curve (L:=L) (M:=10) (by linarith) (by linarith) v
    (t:=fun m : ℂ => z m * m) (q:=fun m => z m ^ 2) (show IsOpen region from isOpen_ball)
    (dz.mul differentiableOn_id) (dz.pow 2) (fun m h => (b m h).1) (fun m h => (b m h).2)
  exact ((differentiableOn_const _).mul dz).mul k

include hu hv
lemma analytic_steps (n : ℕ) : DifferentiableOn ℂ (iterate L u s v n) region := by
  induction n with
  | zero => exact differentiableOn_const _
  | succ n ih =>
    have b (m) (h : m ∈ region) := stays hl hu hs hv h n
    have d := travel hl hs v ih b
    have k := holomorphic_mirror (travel hl hs v (holomorphic_mirror ih)
      (fun m h => by simpa [mirror] using b (conj m) (flip h)))
    unfold mirror at k
    simp only [starRingEnd_self_apply] at k
    simp only [funext (advance L u s v n),move,drift,project]
    exact (ih.sub (Complex.differentiable_sin.comp_differentiableOn ih)).add
      (((d.add k).add ((differentiableOn_const _).mul (d.sub k))).div_const _)

end Collar

end Deform
end Central
end SingleWave.Physics
