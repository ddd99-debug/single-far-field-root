import SFF.Cubic
noncomputable section
open Set Filter Topology Complex
open scoped Real ComplexConjugate
namespace SingleWave.CircleModel

lemma ca : IsCompact annulus := by
  have closed : IsClosed annulus := isClosed_Icc.preimage continuous_norm
  apply (isCompact_closedBall (0:ℂ) (9/100)).of_isClosed_subset closed
  intro z hz
  rw [Metric.mem_closedBall,dist_zero_right]
  exact hz.2

lemma edge_radius {z : ℂ} (hz : z ∈ frontier annulus) :
    ‖z‖ = 2/25 ∨ ‖z‖ = 9/100 := by
  rw [ca.isClosed.frontier_eq] at hz
  by_contra! hn
  have h₁ := lt_of_le_of_ne hz.1.1 hn.1.symm
  have h₂ := lt_of_le_of_ne hz.1.2 hn.2
  apply hz.2
  apply mem_interior_iff_mem_nhds.mpr
  filter_upwards [continuousAt_id.norm.eventually (lt_mem_nhds h₁),
    continuousAt_id.norm.eventually (gt_mem_nhds h₂)] with y hy hy'
  exact ⟨le_of_lt hy, le_of_lt hy'⟩

def blend (s : ℝ) (z k w : ℂ) :=
  exp (-(s:ℂ)*k) * ((1-(s:ℂ))*w + s*(conj (cubic z)*exp k))

lemma blend_zero (z k w : ℂ) : blend 0 z k w = w := by simp [blend]
lemma blend_one (z k w : ℂ) : blend 1 z k w = conj (cubic z) := by
  simp [blend,exp_neg,mul_comm (exp k)⁻¹,exp_ne_zero]

lemma blend_avoid {s : ℝ} {z k w a : ℂ} (hs : s ∈ Icc (0:ℝ) 1)
    (hw : w = a * exp k)
    (side : (‖z‖ = 2/25 ∧ a = z) ∨ (‖z‖ = 9/100 ∧ a = conj z)) :
    blend s z k w ≠ 0 := by
  rw [blend,hw,← mul_assoc (1-(s:ℂ)),←mul_assoc (s:ℂ),←add_mul]
  exact mul_ne_zero (exp_ne_zero _) (mul_ne_zero (segment hs side) (exp_ne_zero _))

lemma close_edges {g : ℂ → ℂ} (hg : Edges g) :
    ∃ k : ℂ → ℂ, ContinuousOn k annulus ∧
      ∀ s ∈ Icc (0:ℝ) 1, ∀ z ∈ frontier annulus, blend s z (k z) (g z) ≠ 0 := by
  obtain ⟨k,c,l,r⟩ := boundary hg
  refine ⟨k,c,fun s hs z hz => ?_⟩
  rcases edge_radius hz with e|e
  · exact blend_avoid hs (l z e) (.inl ⟨e,rfl⟩)
  · exact blend_avoid hs (r z e) (.inr ⟨e,rfl⟩)

variable {V : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]
  [FiniteDimensional ℝ V] {ρ : ℝ}

lemma zone_compact : IsCompact (zone V ρ) := by
  have e : zone V ρ = Metric.closedBall (0:V) ρ ×ˢ annulus := by
    ext p
    simp [zone,Metric.mem_closedBall]
  rw [e]
  exact (isCompact_closedBall ..).prod ca

lemma face_of_frontier {p : V × ℂ} (hp : p ∈ frontier (zone V ρ)) :
    p ∈ zone V ρ ∧ face ρ p := by
  rw [zone_compact.isClosed.frontier_eq] at hp
  refine ⟨hp.1,?_⟩
  by_cases h : ‖p.1‖ = ρ
  · exact Or.inl h
  right
  rw [ca.isClosed.frontier_eq]
  refine ⟨hp.1.2,fun m => hp.2 (mem_interior_iff_mem_nhds.mpr ?_)⟩
  have ht := lt_of_le_of_ne hp.1.1 h
  filter_upwards [continuousAt_fst.norm.eventually (gt_mem_nhds ht),
    continuousAt_snd.eventually (mem_interior_iff_mem_nhds.mp m)] with y hy hy'
  exact ⟨le_of_lt hy,hy'⟩

end SingleWave.CircleModel
