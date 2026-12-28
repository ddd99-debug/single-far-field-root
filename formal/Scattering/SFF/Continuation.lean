import SFF.ContinuousEscape
import SFF.Blend
noncomputable section
open Set Filter Topology Complex
open scoped Real ComplexConjugate
namespace SingleWave.CircleModel

def t₁ (s : ℝ) := min 1 (2*s)
def t₂ (s : ℝ) := max 0 (2*s-1)

lemma first {s : ℝ} (hs : s ∈ Icc (0:ℝ) 1) : t₁ s ∈ Icc (0:ℝ) 1 :=
  ⟨le_min zero_le_one (mul_nonneg (by norm_num) hs.1), min_le_left ..⟩
lemma second {s : ℝ} (hs : s ∈ Icc (0:ℝ) 1) : t₂ s ∈ Icc (0:ℝ) 1 :=
  ⟨le_max_left ..,max_le zero_le_one (by linarith [hs.2])⟩

variable {V : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]
  {ρ : ℝ} {k : ℂ → ℂ} {F : ℝ × (V × ℂ) → V × ℂ}

def deform (k : ℂ → ℂ) (F : ℝ × (V × ℂ) → V × ℂ)
    (z : ℝ × (V × ℂ)) : V × ℂ :=
  let w := F (t₁ z.1,z.2)
  (w.1,conj (blend (t₂ z.1) z.2.2 (k z.2.2) w.2))

omit [NormedSpace ℝ V] in
lemma deform_cont (ck : ContinuousOn k annulus) (cf : ContinuousOn F (Icc 0 1 ×ˢ zone V ρ)) :
    ContinuousOn (deform k F) (Icc 0 1 ×ˢ zone V ρ) := by
  have h : ContinuousOn (fun z => F (t₁ z.1,z.2)) (Icc (0:ℝ) 1 ×ˢ zone V ρ) :=
    cf.comp (s := Icc (0:ℝ) 1 ×ˢ zone V ρ) (f := fun z : ℝ × (V × ℂ) => (t₁ z.1,z.2)) (by unfold t₁;fun_prop) (fun _ hz => ⟨first hz.1,hz.2⟩)
  have hk : ContinuousOn (fun z => k z.2.2) (Icc (0:ℝ) 1 ×ˢ zone V ρ) :=
    ck.comp (s := Icc (0:ℝ) 1 ×ˢ zone V ρ) (f := fun z : ℝ × (V × ℂ) => z.2.2) (by fun_prop) (fun _ hz => hz.2.2)
  have c : Continuous (fun z : ℝ × (V × ℂ) => cubic z.2.2) := by unfold cubic shift;fun_prop
  have t : ContinuousOn (fun z => ((t₂ z.1:ℝ):ℂ)) (Icc (0:ℝ) 1 ×ˢ zone V ρ) := by
    unfold t₂
    fun_prop
  exact h.fst.prodMk (Complex.continuous_conj.comp_continuousOn
    ((continuous_exp.comp_continuousOn (t.neg.mul hk)).mul
      (((continuousOn_const.sub t).mul h.snd).add
      (t.mul ((Complex.continuous_conj.comp c).continuousOn.mul
        (continuous_exp.comp_continuousOn hk))))))

omit [NormedAddCommGroup V] [NormedSpace ℝ V] in
lemma start (p : V × ℂ) (s : ℝ) (hs : 2*s ≤ 1) :
    deform k F (s,p) = ((F (t₁ s,p)).1,conj (F (t₁ s,p)).2) := by
  simp [deform,t₂,max_eq_left (sub_nonpos.mpr hs),blend_zero]

end SingleWave.CircleModel

namespace SingleWave
open CircleModel

/-- Annular continuation for an arbitrary finite-dimensional real normed space.
    No choice of dimension, norm or number of projected modes is built into it. -/
theorem continuation : AnnularContinuation := by
  intro V _ _ _ ρ hρ g _ edges F cf avoid last
  obtain ⟨k,ck,side⟩ := close_edges edges
  have terminal (p : V × ℂ) (hp : p ∈ zone V ρ) : deform k F (1,p) = model p := by
    rw [model_pair]
    norm_num [deform,t₁,t₂,last p hp,blend_one]
  have lat (s : ℝ) (hs : s ∈ Icc (0:ℝ) 1) (p : V × ℂ)
      (hp : p ∈ frontier (zone V ρ)) : deform k F (s,p) ≠ 0 := by
    obtain ⟨hx,he⟩ := face_of_frontier hp
    intro e
    rcases le_total (2*s) 1 with h|h
    · rw [start _ _ h] at e
      apply avoid _ (first hs) _ hx he
      apply Prod.ext
      · have t := congrArg Prod.fst e
        exact t
      · have : conj (F (t₁ s,p)).2 = 0 := congrArg Prod.snd e
        simpa using this
    have eq : t₁ s = 1 := min_eq_left h
    simp only [deform,eq,last p hx] at e
    rcases he with hb|hb
    · have : p.1 = 0 := congrArg Prod.fst e
      rw [this,norm_zero] at hb
      exact hρ.ne hb
    · have : conj (blend (t₂ s) p.2 (k p.2) (g p.2)) = 0 := congrArg Prod.snd e
      exact side _ (second hs) _ hb (by simpa using this)
  obtain ⟨p,hp,eq⟩ := Degree.persist zone_compact model_c2 model_id (model_root hρ)
    (deform_cont ck cf) terminal lat
  refine ⟨p,hp,?_⟩
  rw [start _ _ (by norm_num),show t₁ 0 = 0 by norm_num [t₁]] at eq
  apply Prod.ext
  · have t := congrArg Prod.fst eq
    exact t
  · have : conj (F (0,p)).2 = 0 := congrArg Prod.snd eq
    simpa using this

/-- This implication now has just the scattering construction as input. -/
theorem from_construction (h : Construction) : MainStatement :=
  reduction h continuation (fun k _ d => Energy.green k d)

end SingleWave
