import SFF.ChooseScale
import SFF.Projection
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

lemma eval_add {L : ℝ} (hL : 0 < L) (v w : Modes) {x : Space} (hx : ‖x‖ ≤ L) :
    evaluate L (v+w) x = evaluate L v x + evaluate L w x := by
  have h (a) := (mode_sum a).of_norm_bounded (term_bound hL a hx)
  unfold evaluate
  rw [←(h v).tsum_add (h w)]
  exact tsum_congr (fun i => add_mul (v i) (w i) _)

abbrev Parameter := Modes × ℂ

/-- Data for one of the two physical inputs. The step from angular data
    to a uniform coefficient bound is proved in Projection. -/
structure TraceFamily (L ρ : ℝ) where
  value : Parameter → Modes
  angles : Parameter → ℝ → ℂ
  scalar : ∀ n, ContinuousOn (fun p => value p n) (Domain ρ annulus)
  projected : ∀ p ∈ Domain ρ annulus, ProjectedTrace L (value p) (angles p)
  size : ∀ p ∈ Domain ρ annulus, ∀ x ∈ Icc (-1:ℝ) 1, ‖angles p x‖ ≤ ρ/24

/-- The same device must solve the illumination problem and respond to the
    outgoing central solution plus the two controls on the entire product. -/
structure Device (L ρ : ℝ) (c : Parameter → ℂ) where
  light : TraceFamily L ρ
  back : TraceFamily L ρ
  family : Parameter → Components 1 axis
  inside : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (family p).A ∪ frontier (family p).B, ‖x‖ ≤ L
  central : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (family p).A ∪ frontier (family p).B,
    (family p).q x + evaluate L p.1 x + (family p).load (c p) x = 0
  direct : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (family p).A ∪ frontier (family p).B,
    evaluate L (light.value p) x =
      plane 1 axis x + (family p).scatter (plane 1 axis) x - (family p).q x
  bounced : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (family p).A ∪ frontier (family p).B,
    evaluate L (back.value p) x = (family p).scatter ((family p).load (c p)) x

namespace Device
variable {L ρ : ℝ} {c : Parameter → ℂ} (D : Device L ρ c)

def total (p : Parameter) := D.light.value p + D.back.value p

lemma estimate (p) (hp : p ∈ Domain ρ annulus) : Envelope (ρ/24+ρ/24) (D.total p) :=
  ((D.light.projected p hp).decay (D.light.size p hp)).add
    ((D.back.projected p hp).decay (D.back.size p hp))

lemma regular : ContinuousOn D.total (Domain ρ annulus) := by
  apply Envelope.continuous D.estimate
  intro i
  exact (D.light.scalar i).add (D.back.scalar i)

lemma feedback (hL : 0 < L) (p) (hp : p ∈ Domain ρ annulus) :
    Feedback (D.family p) (evaluate L) p.1 (D.total p) (c p) := by
  refine ⟨D.central p hp,?_⟩
  intro x hx
  rw [total,eval_add hL _ _ (D.inside p hp x hx),D.direct p hp x hx,D.bounced p hp x hx]

end Device

variable {L τ δ C : ℝ} {S : Systems} {c : Controls}

/-- Build the original construction, including the unprojected analytic
    bounds and both convergent series. -/
def Selected.assemble (b : Selected S c τ δ) (hL : 0 < L) (D : Device L b.ρ (c b.t)) :
    Construction where
  ρ := b.ρ
  K := 6*(b.ρ/24+b.ρ/24)
  L := L
  Lpos := hL
  T := D.total
  c := c b.t
  analytic_bounds := ⟨b.size.1,CircleModel.ca,D.regular,b.controls,
    fun p hp => (D.estimate p hp).small.trans (by linarith),
    fun p hp => (D.estimate p hp).wide,b.margin⟩
  leftSystem := S.left
  rightSystem := S.right
  left_valid := S.left_valid
  right_valid := S.right_valid
  t := b.t
  active := b.time.1.ne'
  inner_error := b.inner
  outer_error := b.outer
  assemble := fun p hp => ⟨D.family p,converges_on hL _ (D.inside p hp),
    converges_on hL _ (D.inside p hp),D.feedback hL p hp⟩

/-- The analytic and scattering inputs remain hypotheses. No degree,
    uniqueness, projection limit or parameter selection lemma is assumed. -/
theorem from_device (hL : 0 < L) (hd : 0 < δ)
    (linearization : FirstOrder S c τ C)
    (control_cont : ∀ t ∈ Ioo (0:ℝ) τ, ContinuousOn (c t) (Domain δ annulus))
    (realize : ∀ t ∈ Ioo (0:ℝ) τ, ∀ ρ ∈ Ioc (0:ℝ) δ, Nonempty (Device L ρ (c t))) :
    MainStatement := by
  obtain ⟨b⟩ := linearization.select hd control_cont
  obtain ⟨D⟩ := realize b.t b.time b.ρ b.size
  exact from_construction (b.assemble hL D)

end SingleWave
