import SFF.CombinedKernel
import Mathlib.Analysis.Calculus.ParametricIntegral
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Superposition
variable {P E Z F : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup Z] [NormedSpace ℝ Z] [NormedAddCommGroup F] [NormedSpace ℝ F]
  {x : E} {Y : P → Z} {K : E × Z → F} {m : ℕ}

def slice (K : E × Z → F) (z : Z) : E → F := fun u => K (u,z)

def D₁ (K : E × Z → F) (p : E × Z) : E →L[ℝ] F :=
  (fderiv ℝ K p).comp (ContinuousLinearMap.inl ℝ E Z)

def Smooth (Y : P → Z) (K : E × Z → F) (m : ℕ) (x : E) :=
  ∀ p, ContDiffAt ℝ m K (x,Y p)

lemma slice_d {z : Z} (h : DifferentiableAt ℝ K (x,z)) :
    HasFDerivAt (slice K z) (D₁ K (x,z)) x :=
  h.hasFDerivAt.comp x ((hasFDerivAt_id x).prodMk (hasFDerivAt_const z x))

lemma Smooth.next (h : Smooth Y K (m+1) x) : Smooth Y (D₁ K) m x := fun p =>
  ((h p).fderiv_right (m:=m) (by simp)).clm_comp contDiffAt_const

variable [TopologicalSpace P] [CompactSpace P]

lemma Smooth.near (h : Smooth Y K m x) (c : Continuous Y) :
    ∀ᶠ u in 𝓝 x, Smooth Y K m u := by
  let Ω : Set (E × P) := {a | ContDiffAt ℝ m K (a.1,Y a.2)}
  have o : IsOpen Ω := by
    apply IsOpen.preimage (continuous_fst.prodMk (c.comp continuous_snd))
      (t:={a | ContDiffAt ℝ m K a})
    exact isOpen_iff_mem_nhds.mpr fun a ha => ContDiffAt.eventually ha (by simp)
  obtain ⟨u,v,ou,_,hu,hv,huv⟩ := generalized_tube_lemma (isCompact_singleton (x:=x))
    (isCompact_univ (X:=P)) o (by
      rintro ⟨z,p⟩ ⟨hz,_⟩
      change z = x at hz
      subst z;exact h p)
  filter_upwards [ou.mem_nhds (hu rfl)] with z hz
  exact fun p => huv (a:=(z,p)) ⟨hz,hv (mem_univ p)⟩

omit [CompactSpace P] in
lemma Smooth.cont (h : Smooth Y K m x) (c : Continuous Y) :
    Continuous (fun p => K (x,Y p)) :=
  continuous_iff_continuousAt.mpr fun p =>
    (h p).continuousAt.comp (f:=fun a => (x,Y a)) (continuous_const.prodMk c).continuousAt

variable [ProperSpace E]

lemma Smooth.bound (h : Smooth Y K m x) (c : Continuous Y) :
    ∃ s ∈ 𝓝 x, ∃ M : ℝ, ∀ u ∈ s, ∀ p, ‖K (u,Y p)‖ ≤ M := by
  obtain ⟨r,hr,hs⟩ := Metric.nhds_basis_closedBall.mem_iff.mp (h.near c)
  have hf : ContinuousOn (fun a : E × P => K (a.1,Y a.2))
      (Metric.closedBall x r ×ˢ univ) := by
    intro a ha
    exact ((hs ha.1 a.2).continuousAt.comp (f:=fun a : E × P => (a.1,Y a.2))
      (continuous_fst.prodMk (c.comp continuous_snd)).continuousAt).continuousWithinAt
  obtain ⟨M,b⟩ := ((isCompact_closedBall x r).prod isCompact_univ).exists_bound_of_continuousOn hf
  exact ⟨_,Metric.closedBall_mem_nhds x hr,M,fun u hu p => b (u,p) ⟨hu,mem_univ _⟩⟩

end Superposition
end SingleWave.Physics
