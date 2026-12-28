import SFF.Winding
import SFF.Inputs
import Mathlib.Algebra.Field.Periodic
import Mathlib.Topology.Connected.Clopen

/-! Constancy of winding in zero-free families and the two control circles.
    This section has no fixed point or degree hypothesis. -/
noncomputable section
open Set Filter Topology
open scoped Real
namespace SingleWave

theorem Winds.family {S : Type} [TopologicalSpace S] [PreconnectedSpace S]
    {F : S → ℝ → ℂ} (cont : Continuous (fun z : S × ℝ => F z.1 z.2))
    (per : ∀ u, Function.Periodic (F u) (2*π)) (nz : ∀ u t, F u t ≠ 0)
    {x : S} {n : ℤ} (initial : Winds (F x) n) (y : S) : Winds (F y) n := by
  have slice (s : S) : Continuous (F s) := cont.comp (Continuous.prodMk_right s)
  have near (s : S) : ∀ᶠ u in 𝓝 s, Winds (F s) n ↔ Winds (F u) n := by
    let V := {z : S × ℝ | ‖F z.1 z.2 - F s z.2‖ < min ‖F s z.2‖ ‖F z.1 z.2‖}
    have c : Continuous fun z : S × ℝ => F s z.2 := (slice s).comp continuous_snd
    have op : IsOpen V := isOpen_lt (cont.sub c).norm (c.norm.min cont.norm)
    have inc : {s} ×ˢ Icc (0:ℝ) (2*π) ⊆ V := by
      rintro ⟨u,t⟩ ⟨(rfl : u = s),_⟩
      simp [V, nz]
    obtain ⟨U,W,hU,_,hs,hw,hu⟩ :=
      generalized_tube_lemma isCompact_singleton isCompact_Icc op inc
    filter_upwards [hU.mem_nhds (singleton_subset_iff.mp hs)] with u huu
    have small (t : ℝ) : ‖F u t - F s t‖ < min ‖F s t‖ ‖F u t‖ := by
      obtain ⟨m,hm,_⟩ := existsUnique_zsmul_near_of_pos' Real.two_pi_pos t
      have hh : (u,t - m • (2*π)) ∈ V :=
        hu (mk_mem_prod huu (hw (Ico_subset_Icc_self hm)))
      simp only [V, mem_ofPred, (per u).sub_zsmul_eq m, (per s).sub_zsmul_eq m] at hh
      exact hh
    constructor
    · exact fun h => h.perturb (slice u) (per u) (fun t => (lt_min_iff.mp (small t)).1)
    · intro h
      apply h.perturb (slice s) (per s)
      intro t
      rw [norm_sub_rev]
      exact (lt_min_iff.mp (small t)).2
  let U := {s : S | Winds (F s) n}
  have cl : IsClopen U := by
    constructor
    · rw [← isOpen_compl_iff, isOpen_iff_mem_nhds]
      intro s hs
      exact (near s).mono fun _ he => mt he.mpr hs
    · rw [isOpen_iff_mem_nhds]
      intro s hs
      exact (near s).mono fun _ he => he.mp hs
  have eq := cl.eq_univ ⟨x,initial⟩
  exact show y ∈ U from eq.symm ▸ mem_univ y

def innerU : ↥parameter := ⟨2/25,by norm_num [parameter]⟩
def outerU : ↥parameter := ⟨9/100,by norm_num [parameter]⟩

theorem cylinder_zero {F : ↥parameter → ℝ → ℂ}
    (hc : Continuous fun z : ↥parameter × ℝ => F z.1 z.2)
    (hp : ∀ u, Function.Periodic (F u) (2*π))
    (left : Winds (F innerU) 1) (right : Winds (F outerU) (-1)) :
    ∃ u : ↥parameter, u.val ∈ Ioo (2/25:ℝ) (9/100) ∧ ∃ χ, F u χ = 0 := by
  let _ : PreconnectedSpace ↥parameter := isPreconnected_iff_preconnectedSpace.mp isPreconnected_Icc
  have ex : ∃ u χ, F u χ = 0 := by
    by_contra! bad
    have eq := (Winds.family hc hp bad left outerU).unique right
    norm_num at eq
  obtain ⟨u,χ,h⟩ := ex
  refine ⟨u, ⟨u.property.1.lt_of_ne ?_,u.property.2.lt_of_ne ?_⟩,χ,h⟩
  · intro e
    have eu : u = innerU := Subtype.ext e.symm
    rw [eu] at h
    exact left.ne χ h
  · intro e
    have eu : u = outerU := Subtype.ext e
    rw [eu] at h
    exact right.ne χ h

/-- t can have either sign. The smallness requirement is on the actual
    nonlinear error relative to the leading linear control at each angle. -/
theorem boundary_windings {L R : Mat} (hl : 0 < L.det) (hr : R.det < 0)
    {t : ℝ} (ht : t ≠ 0) {f g : ℝ → ℂ} (cf : Continuous f) (cg : Continuous g)
    (pf : Function.Periodic f (2*π)) (pg : Function.Periodic g (2*π))
    (ef : ∀ χ, ‖f χ - t * L.loop χ‖ < ‖(t:ℂ) * L.loop χ‖)
    (eg : ∀ χ, ‖g χ - t * R.loop χ‖ < ‖(t:ℂ) * R.loop χ‖) :
    Winds f 1 ∧ Winds g (-1) := by
  have l := Mat.winds_positive hl
  have r := Mat.winds_negative hr
  have z := Complex.ofReal_ne_zero.mpr ht
  exact ⟨(l.mul_const z).perturb cf pf ef,(r.mul_const z).perturb cg pg eg⟩

end SingleWave
