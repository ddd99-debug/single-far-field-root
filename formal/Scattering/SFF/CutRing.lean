import SFF.Revolve
noncomputable section
open Set Metric InnerProductSpace Module Filter Topology
open scoped InnerProductSpace
namespace SingleWave.RingArray

variable {d : Direction} {R z h : ℝ}

lemma tube_iff (q : 0 < h) {x : Space} :
    x ∈ tube d R h z ↔ depth d R z x < h := by
  rw [depth,←sq_lt_sq₀ (norm_nonneg _) q.le,Complex.sq_norm,Complex.normSq_apply]
  simp only [tube,mem_ofPred_eq,meridian,Complex.sub_re,Complex.sub_im,sq]

theorem closed_tube (p : 0 < h) (q : h < R) (x : Space) :
    x ∈ closure (tube d R h z) ↔ depth d R z x ≤ h := by
  constructor
  · exact fun hx => (closure_minimal
      (show tube d R h z ⊆ {x | depth d R z x ≤ h} from fun _ a => ((tube_iff p).mp a).le)
      (isClosed_le (depth_ct ..) continuous_const)) hx
  intro hx
  obtain ⟨v,hv,e⟩ := spin_surj d x (side_pos (show ‖meridian d x - (⟨R,z⟩ : ℂ)‖ < R from hx.trans_lt q))
  let f (t : ℂ) := spin d (v,t)
  have ct : Continuous f := (spin_ct d).comp (continuous_const.prodMk continuous_id)
  have m : MapsTo f (ball (⟨R,z⟩ : ℂ) h) (tube d R h z) := by
    intro y hy
    rw [mem_ball,dist_eq_norm] at hy
    rw [tube_iff p,depth,show meridian d (f y) = y from
      spin_eq d v y hv (side_pos (hy.trans q)).le]
    exact hy
  have l : meridian d x ∈ closure (ball (⟨R,z⟩ : ℂ) h) := by
    rw [closure_ball _ p.ne',mem_closedBall,dist_eq_norm]
    exact hx
  exact e ▸ (show spin d (v,meridian d x) ∈ closure (tube d R h z) from m.closure ct l)

theorem tube_bounded (p : 0 < h) (d : Direction) (R z : ℝ) :
    Bornology.IsBounded (tube d R h z) := by
  refine isBounded_iff_forall_norm_le.mpr ⟨h+‖(⟨R,z⟩ : ℂ)‖,?_⟩
  intro x hx
  have a := (tube_iff p).mp hx
  rw [depth] at a
  rw [←meridian_norm d]
  linarith [norm_sub_norm_le (meridian d x) (⟨R,z⟩ : ℂ)]

theorem avoid_ring {K : Body} (kc : IsCompact K) (kn : K.Nonempty)
    (kp : IsPreconnected Kᶜ) (p : 0 < h) (q : h < R)
    (g : Disjoint K (closure (tube d R h z))) :
    IsPreconnected (K ∪ closure (tube d R h z))ᶜ := by
  let f := depth d R z
  have c := depth_ct d R z
  obtain ⟨a,ha,m⟩ := kc.exists_isMinOn kn c.continuousOn
  have lo : h < f a := not_le.mp fun t => Set.disjoint_left.mp g ha ((closed_tube p q _).mpr t)
  apply isPreconnected_of_forall_pair
  intro x hx y hy
  have e (w : Space) : w ∈ (K ∪ closure (tube d R h z))ᶜ ↔ w ∈ Kᶜ ∧ h < f w := by
    rw [compl_union,mem_inter_iff,mem_compl_iff (s := closure _),closed_tube p q,not_le]
  rw [e] at hx hy
  obtain ⟨t,ht,t'⟩ := exists_between (lt_min q (lt_min lo (lt_min hx.2 hy.2)))
  simp only [lt_min_iff] at t'
  have sub : {w | f w = t} ⊆ Kᶜ := by
    intro w hw h
    have b : f a ≤ f w := m h
    have l : f w = t := hw
    exact (not_le.mpr t'.2.1) (l ▸ b)
  have j : IsPreconnected (Kᶜ ∩ {w | f w = t}) := by
    rw [inter_eq_self_of_subset_right sub]
    exact depth_level d z t'.1
  exact ⟨Kᶜ ∩ {w | t ≤ f w},fun w hw => (e w).mpr ⟨hw.1,ht.trans_le hw.2⟩,⟨hx.1,t'.2.2.1.le⟩,
    ⟨hy.1,t'.2.2.2.le⟩,keep_outer kp c j⟩

end SingleWave.RingArray
