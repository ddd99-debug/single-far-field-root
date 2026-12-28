import SFF.ComplexMeasure
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Superposition
abbrev Coordinates := ℂ × ℂ
abbrev Kernel := ℂ × Coordinates → ℂ
def first (K : Kernel) (z : ℂ × Coordinates) :=
  (fderiv ℂ K z).comp (ContinuousLinearMap.inl ℂ ℂ Coordinates)

variable {P : Type} [TopologicalSpace P] [CompactSpace P] [T2Space P]
  [MeasurableSpace P] [BorelSpace P]

variable {K : Kernel} {Y : P → Coordinates} (c : Continuous Y)
  (ν : Measure P) [IsFiniteMeasure ν]
def regular (K : Kernel) (Y : P → Coordinates) (z : ℂ) :=
  ∀ p, ContDiffAt ℂ 1 K (z,Y p)

omit [T2Space P] [MeasurableSpace P] [BorelSpace P] in
lemma regular_open (c : Continuous Y) : IsOpen {z | regular K Y z} := by
  let Ω : Set (ℂ × P) := {a | ContDiffAt ℂ 1 K (a.1,Y a.2)}
  have o : IsOpen Ω := by
    apply IsOpen.preimage (continuous_fst.prodMk (c.comp continuous_snd))
      (t:={a | ContDiffAt ℂ 1 K a})
    exact isOpen_iff_mem_nhds.mpr fun a ha => ContDiffAt.eventually ha (by simp)
  refine isOpen_iff_mem_nhds.mpr fun z h => ?_
  obtain ⟨u,v,ou,_,hu,hv,huv⟩ := generalized_tube_lemma (isCompact_singleton (x:=z))
    (isCompact_univ (X:=P)) o (by
      rintro ⟨y,p⟩ ⟨hy,_⟩
      change y = z at hy
      subst y;exact h p)
  filter_upwards [ou.mem_nhds (hu rfl)] with t ht
  exact fun p => huv (a:=(t,p)) ⟨ht,hv (mem_univ p)⟩

include c
omit [T2Space P] in
lemma analytic_integral {x : ℂ} (h : regular K Y x) :
    AnalyticAt ℂ (pot ν Y K) x := by
  refine DifferentiableOn.analyticAt (s:={z | regular K Y z}) (fun z hz => ?_)
    ((regular_open c).mem_nhds h)
  have a : Smooth Y K 1 z := fun p => (hz p).restrict_scalars ℝ
  have d : Smooth Y (first K) 0 z := fun p =>
    (((hz p).fderiv_right (m:=0) (by simp)).clm_comp contDiffAt_const).restrict_scalars ℝ
  obtain ⟨s,hs,M,b⟩ := d.bound c
  have e := (regular_open (K:=K) c).mem_nhds hz
  suffices HasFDerivAt (pot ν Y K) (pot ν Y (first K) z) z from
    this.differentiableAt.differentiableWithinAt
  apply hasFDerivAt_integral_of_dominated_of_fderiv_le
    (F:=fun u p => K (u,Y p)) (F':=fun u p => first K (u,Y p)) (μ:=ν)
    (bound:=fun _ => M) (inter_mem hs e)
  · filter_upwards [a.near c] with u hu using (hu.integrable ν c).aestronglyMeasurable
  · exact a.integrable ν c
  · exact (d.integrable ν c).aestronglyMeasurable
  · exact .of_forall fun p u hu => b u hu.1 p
  · exact integrable_const _
  · exact .of_forall fun p u hu => ((hu.2 p).differentiableAt (by simp)).hasFDerivAt.comp u
      ((hasFDerivAt_id u).prodMk (hasFDerivAt_const (Y p) u))

end Duality
end Toroidal
end SingleWave.Physics
