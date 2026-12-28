import SFF.Similarity
import SFF.Endpoint

/-! Geometric transport, including analyticity of local defining functions,
    tube radii, strict separation and the connected exterior of each obstacle. -/
noncomputable section
open Set Filter Topology InnerProductSpace
namespace SingleWave
variable (Q : Orthogonal) {k : ℝ} (hk : 0 < k) {A B C : Body} {d e : Direction}

theorem BallLike.pull (a : BallLike A) : BallLike (change Q hk ⁻¹' A) := by
  obtain ⟨f,rfl⟩ := a
  exact ⟨(change Q hk).toHomeomorph.trans f,rfl⟩

theorem Wall.pull (a : Wall A) : Wall (change Q hk ⁻¹' A) := by
  intro x hx
  rw [← change_frontier] at hx
  let E := change Q hk
  obtain ⟨f,hf,hz,hne,hside⟩ := a (E x) hx
  refine ⟨f ∘ E, hf.comp (E.analyticAt x), hz, ?_, E.continuous.continuousAt.eventually hside⟩
  rw [E.comp_right_fderiv]
  intro h
  apply hne
  apply ContinuousLinearMap.ext
  intro y
  obtain ⟨v,rfl⟩ := E.surjective y
  exact DFunLike.congr_fun h v

theorem Gap.pull (a : Gap A B) : Gap (change Q hk ⁻¹' A) (change Q hk ⁻¹' B) := by
  obtain ⟨δ,hδ,h⟩ := a
  refine ⟨δ / k, div_pos hδ hk, ?_⟩
  intro x hx y hy
  rw [div_le_iff₀' hk, ← change_norm Q hk, map_sub]
  exact h _ hx _ hy

theorem Admissible.pull (a : Admissible A) : Admissible (change Q hk ⁻¹' A) := by
  refine ⟨a.nonempty.preimage (change Q hk).surjective, ?_,
    a.open_set.preimage (change Q hk).continuous, a.analytic.pull Q hk, ?_⟩
  · obtain ⟨M,hM⟩ := isBounded_iff_forall_norm_le.mp a.bounded
    refine isBounded_iff_forall_norm_le.mpr ⟨M / k, ?_⟩
    intro x hx
    rw [le_div_iff₀' hk, ← change_norm Q hk]
    exact hM _ hx
  · rw [← change_ext]
    exact (change Q hk).toHomeomorph.isConnected_preimage.mpr a.connected

lemma tube_pull (he : Q d.val = e.val) (R h z : ℝ) :
    change Q hk ⁻¹' tube e R h z = tube d (R/k) (h/k) (z/k) := by
  ext x
  have axis : inner ℝ e.val (change Q hk x) = k * inner ℝ d.val x := by
    rw [change_apply, ← he, real_inner_smul_right, Q.inner_map_map]
  have proj : change Q hk x - (k * inner ℝ d.val x) • e.val =
      change Q hk (x - inner ℝ d.val x • d.val) := by
    rw [map_sub, map_smul, change_apply Q hk d.val, he, smul_smul, mul_comm k]
  simp only [tube, mem_preimage, mem_ofPred_eq, axis, proj, change_norm]
  conv_rhs => rw [← mul_lt_mul_iff_right₀ (sq_pos_of_pos hk)]
  have scale : ∀ a b : ℝ, k^2 * (a - b/k)^2 = (k*a-b)^2 := by
    intro a b
    rw [← mul_pow, mul_sub, mul_div_cancel₀ _ hk.ne']
  rw [mul_add, scale, scale, ← mul_pow, mul_div_cancel₀ _ hk.ne']

theorem Rings.pull (he : Q d.val = e.val) (a : Rings e C) :
    Rings d (change Q hk ⁻¹' C) := by
  obtain ⟨n,hn,R,h,z,hpos,rfl,hdis⟩ := a
  refine ⟨n,hn,fun i => R i / k,fun i => h i / k,fun i => z i / k,
    fun i => ⟨div_pos (hpos i).1 hk, (div_lt_div_iff_of_pos_right hk).mpr (hpos i).2⟩, ?_, ?_⟩
  · simp only [preimage_iUnion, tube_pull Q hk he]
  · intro i j hij
    have h := (hdis hij).preimage (change Q hk)
    simp only [change_closure, tube_pull Q hk he] at h
    exact h

theorem Shape.pull (he : Q d.val = e.val) (a : Shape e A B C) :
    Shape d (change Q hk ⁻¹' A) (change Q hk ⁻¹' B) (change Q hk ⁻¹' C) := by
  refine ⟨a.inner.pull Q hk, a.outer.pull Q hk, a.wallA.pull Q hk, a.wallB.pull Q hk,
    ?_, ?_, a.rings.pull Q hk he, ?_, a.first.pull Q hk, a.second.pull Q hk⟩
  · rw [← change_closure]
    exact preimage_mono a.nested
  · rw [← change_frontier, ← change_frontier]
    exact a.clearance.pull Q hk
  · rw [← change_closure, ← change_closure]
    exact a.remote.pull Q hk

theorem Witness.rescale (w : Witness 1 e) (k : ℝ) (hk : 0 < k) (d : Direction) :
    Witness k d := by
  obtain ⟨Q,he⟩ := align d e
  obtain ⟨A,B,C,s,_,u,f,hA,hB⟩ := w
  have t := s.pull Q hk he
  exact ⟨_,_,_,t,t.distinct,_,_, hA.pull Q hk he, hB.pull Q hk he⟩

/-- A conditional reduction. The hypotheses are not instances or axioms. -/
theorem reduce_to_normalized {P : Type} [MetricSpace P] {ρ K : ℝ} {Λ : Set P}
    {T : Modes × P → Modes} {c : Modes × P → ℂ} (b : Bounds ρ K Λ T c)
    (roots : Projected ρ Λ T c) (eval : Modes → Wave)
    (realize : ∀ p ∈ Domain ρ Λ, ∃ D : Components 1 e, Feedback D eval p.1 (T p) (c p))
    (unique : ∀ k : ℝ, 0 < k → ∀ d : Direction, ExteriorUniqueness k d) :
    MainStatement := by
  intro k hk d
  exact ((b.witness roots eval realize).rescale k hk d).physical (unique k hk d)

end SingleWave
