import SFF.Outgoing
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

variable {u v : Wave} {A B : ChartSpace → ℂ} {δ : ℝ} {x y : Space}

theorem Chart.lin (g : Chart u A δ) (h : Chart v B δ) (a b : ℂ) :
    Chart (a • u + b • v) (a • A + b • B) δ := by
  refine ⟨g.pos,fun p hp => ((g.smooth p hp).const_smul a).add
    ((h.smooth p hp).const_smul b),fun r hr θ =>
    ((g.deriv r hr θ).const_smul a).add ((h.deriv r hr θ).const_smul b),?_⟩
  intro r hr θ
  simp only [Pi.add_apply,Pi.smul_apply,g.eqn r hr,h.eqn r hr,ray,smul_eq_mul]
  ring

theorem pde_lin (g : Helmholtz 1 u x) (h : Helmholtz 1 v x) (a b : ℂ) :
    Helmholtz 1 (a • u + b • v) x := by
  obtain ⟨c,e⟩ := g
  obtain ⟨d,f⟩ := h
  refine ⟨(c.const_smul a).add (d.const_smul b),?_⟩
  have ca : ContDiffAt ℝ 2 (a • u) x := c.const_smul a
  have db : ContDiffAt ℝ 2 (b • v) x := d.const_smul b
  rw [ca.laplacian_add db,laplacian_smul a c,laplacian_smul b d]
  simp only [_root_.one_pow,one_smul,Pi.add_apply,Pi.smul_apply,smul_eq_mul] at e f ⊢
  linear_combination a*e+b*f

theorem off_source (p : ∀ x, x ≠ y → Helmholtz 1 u x) (h : Chart u A δ) :
    ExteriorWave 1 {y} u (patternAt A) :=
  ⟨fun x hx => (p x hx).1.continuousAt.continuousWithinAt,
    fun x hx => p x (fun e => hx (subset_closure (mem_singleton_iff.mpr e))),
    h.outgoing,h.far⟩

end SingleWave.Physics
