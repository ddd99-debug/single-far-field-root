import SFF
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk


def jet : ℕ → Space → ℝ → ℂ
  | 0, y, t => exp (I*↑(dist (t • axis.val) y)) / ↑(dist (t • axis.val) y)
  | n+1, y, t => deriv (jet n y) t

lemma smooth_jet (n : ℕ) {y : Space} {t : ℝ} (h : t • axis.val ≠ y) (m : ℕ) :
    ContDiffAt ℝ m (Function.uncurry (jet n)) (y,t) := by
  induction n generalizing m with
  | zero =>
    have g : ContDiffAt ℝ m (fun v : Space × ℝ => dist (v.2 • axis.val) v.1) (y,t) := by
      simp_rw [dist_eq_norm]
      exact ((contDiffAt_snd.smul contDiffAt_const).sub contDiffAt_fst).norm ℝ (sub_ne_zero.mpr h)
    have a := ofRealCLM.contDiff.contDiffAt.comp (y,t) g
    have w := ((contDiffAt_const (c:=I)).mul a).cexp
    simp only [jet,div_eq_mul_inv,← ofReal_inv]
    exact w.mul (ofRealCLM.contDiff.contDiffAt.comp (y,t) (g.inv (dist_ne_zero.mpr h)))
  | succ n ih =>
    let f (v : Space × ℝ) := jet n v.1
    have k : ContDiffAt ℝ (m+1 : ℕ) (Function.uncurry f) ((y,t),t) :=
      (ih (m+1)).comp ((y,t),t) (f:=fun q : (Space × ℝ) × ℝ => (q.1.1,q.2))
        (by fun_prop)
    have p := k.fderiv (g:=fun v : Space × ℝ => v.2) (x₀:=(y,t))
      (m:=m) contDiffAt_snd (by simp)
    exact p.clm_apply (contDiffAt_const (c:=(1:ℝ)))

variable {N : ℕ} (D : ArrayData N)

def jetData (n : ℕ) : Family N := ContinuousMap.curry (⟨fun p => jet n (D.surface p.2) p.1,by
  apply continuous_iff_continuousAt.mpr
  intro p
  exact (smooth_jet n (away_axis D p.1 p.2) 0).continuousAt.comp
    (f:=fun q : ℝ × Param N => (D.surface q.2,q.1)) (x:=p)
    (((surface_c D).comp continuous_snd).prodMk continuous_fst).continuousAt⟩ :
      C(ℝ × Param N, ℂ))

lemma jet_attainable (n : ℕ) (t : ℝ) : orbit (jetData D n t) ∈ attainable D := by
  induction n generalizing t with
  | zero => exact monopoles_attainable D t
  | succ n ih =>
    refine derive D (jetData D n) (jetData D (n+1)) (fun x p => ?_) ih t
    have g : ContDiffAt ℝ 1 (jet n (D.surface p)) x :=
      (smooth_jet n (away_axis D x p) 1).comp x (contDiffAt_const.prodMk contDiffAt_id)
    exact (g.differentiableAt (by simp)).hasDerivAt

def pointLoad (n : ℕ) (t : ℝ) : Wave := fun y => jet n y t

lemma angular_jet (i : Fin N) (a b z : Turn) (n : ℕ) :
    jet n (D.surface (i,a,b)) = jet n (D.surface (i,a,z)) := by
  induction n with
  | zero =>
    funext t
    obtain ⟨k,l⟩ := longitude D i a b z
    have e : dist (t • axis.val) (D.surface (i,a,b)) =
        dist (t • axis.val) (D.surface (i,a,z)) := by
      apply (sq_eq_sq₀ dist_nonneg dist_nonneg).mp
      simp only [dist_eq_norm,norm_sub_sq_real,k,real_inner_smul_left,l]
    rw [jet,jet,e]
  | succ n ih => funext t;rw [jet,jet,ih]

lemma point_mem (n : ℕ) (t : ℝ) : pointLoad n t ∈ admissibleLoads D := by
  apply orbit_load D (jet_attainable D n t) (fun _ => rfl)
  intro i a b z
  exact congrFun (angular_jet D i a b z n) t

def generated : Submodule ℂ Wave :=
  sources ⊔ Submodule.span ℂ {q | ∃ n t, q = pointLoad n t}

lemma generated_mem : generated ≤ admissibleLoads D := by
  refine sup_le (source_loads D) ?_
  rw [Submodule.span_le]
  rintro _ ⟨n,t,rfl⟩
  exact point_mem D n t

def inClass (C : Body) (q : Wave) : Prop :=
  q ∈ generated ∨ (ContinuousOn q (frontier C) ∧ ∀ ε : ℝ, 0 < ε →
    ∃ g ∈ generated, ∀ x ∈ frontier C, ‖q x - g x‖ ≤ ε)

lemma class_mem {q : Wave} (h : inClass D.body q) : q ∈ admissibleLoads D := by
  rcases h with t|⟨t,a⟩
  · exact generated_mem D t
  apply admissible_limit D t
  intro ε he
  obtain ⟨g,m,b⟩ := a ε he
  exact ⟨g,generated_mem D m,b⟩

theorem all_orders {C : Body} (r : Rings axis C) :
    ∃ S : Solver C, (∀ q, inClass C q → Response C q (S.S q)) ∧
    ∀ U : Body, IsCompact U → U ⊆ Exterior C → ∃ M : ℝ, 0 ≤ M ∧
      ∀ q, inClass C q → Estimate C S.S U M q := by
  obtain ⟨_,_,A,rfl⟩ := array_of_rings r
  obtain ⟨T,h,b⟩ := selected_array A
  let S : Solver A.body := ⟨T,h _ (plane_admissible A),fun u χ c => h _ (joint_admissible A u χ c),
    fun u χ c => h _ ((admissibleLoads A).add_mem (plane_admissible A) (joint_admissible A u χ c))⟩
  refine ⟨S,fun q t => h q (class_mem A t),fun U c a => ?_⟩
  obtain ⟨M,p,k⟩ := b U c a
  exact ⟨M,p,fun q t => k q (class_mem A t)⟩

end Duality
end Toroidal
end SingleWave.Physics
