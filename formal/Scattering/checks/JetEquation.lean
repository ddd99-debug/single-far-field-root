import DirectionalPDE
import Mathlib.Analysis.Calculus.Deriv.Shift
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
namespace Toroidal
namespace Duality
open Metric

lemma translated (n : ℕ) (x : Space) (s : ℝ) :
    jet n (x+s • (-axis.val)) = fun t => jet n x (t+s) := by
  induction n with
  | zero =>
    funext t
    have e : dist (t • axis.val) (x+s • (-axis.val)) = dist ((t+s) • axis.val) x := by
      rw [dist_eq_norm,dist_eq_norm,add_smul,smul_neg]
      congr 1
      abel
    rw [jet,e,jet]
  | succ n ih =>
    funext t
    rw [jet,ih,deriv_comp_add_const,jet]

variable {x : Space} {t : ℝ}
lemma source_smooth (h : x ≠ t • axis.val) (n m : ℕ) :
    ContDiffAt ℝ m (pointLoad n t) x :=
  (smooth_jet n h.symm m).comp x (f:=fun x : Space => (x,t)) (contDiffAt_id.prodMk contDiffAt_const)

lemma point_next (h : x ≠ t • axis.val) (n : ℕ) :
    pointLoad (n+1) t x = Energy.slope (pointLoad n t) (-axis.val) x := by
  let g := fun s : ℝ => x + s • (-axis.val)
  have e : g 0 = x := by simp [g]
  have d : HasDerivAt g (-axis.val) 0 := by
    simpa only [one_smul] using (((hasDerivAt_id' (0:ℝ)).smul_const (-axis.val)).const_add x)
  have f : DifferentiableAt ℝ (pointLoad n t) (g 0) :=
    (source_smooth (by rwa [e]) n 1).differentiableAt (by simp)
  have r := (f.hasFDerivAt.comp_hasDerivAt 0 d).deriv
  rw [show pointLoad n t ∘ g = fun s => jet n x (t+s) by funext s; exact congrFun (translated n x s) t,
    deriv_comp_const_add,add_zero,e] at r
  exact r

lemma monopole_eq (t : ℝ) : pointLoad 0 t = I • multipole (t • axis.val) 0 unitMode := by
  funext x
  simp only [pointLoad,jet,dist_comm (t • axis.val),dist_eq_norm,Pi.smul_apply,smul_eq_mul,
    multipole,unitMode,lift,Function.comp_apply,Pi.mul_apply,one_mul,radialMode,ric_wave,
    blade,R,Nat.zero_add,pow_one]
  linear_combination (exp (I*↑‖x-t • axis.val‖) / ↑‖x-t • axis.val‖) * I_sq

theorem jet_pde (n : ℕ) (h : x ≠ t • axis.val) : Helmholtz 1 (pointLoad n t) x := by
  induction n generalizing x with
  | zero =>
    rw [monopole_eq]
    have p := multipole_pde (solid_zero _) h
    simpa using pde_lin p p I 0
  | succ n ih =>
    have a := isClosed_singleton.isOpen_compl.mem_nhds (show x ∈ ({t • axis.val} : Set Space)ᶜ from h)
    have e : pointLoad (n+1) t =ᶠ[𝓝 x] Energy.slope (pointLoad n t) (-axis.val) :=
      Filter.eventually_of_mem a fun _ hx => point_next hx n
    have w := differentiated_pde (source_smooth h n 3)
      (Filter.eventually_of_mem a fun _ hx => ih hx) (-axis.val)
    exact ⟨w.1.congr_of_eventuallyEq e,by rw [(laplacian_congr_nhds e).eq_of_nhds,e.eq_of_nhds,w.2]⟩

end Duality
end Toroidal
end SingleWave.Physics
