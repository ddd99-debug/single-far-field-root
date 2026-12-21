from serve_review import O,stage,digest
from assemble_direct import material
from assemble_budget import caps,component
def prepare(tag="review-diagnostic"):
 st0=material('review-sharp')[0].split('Use a real projection')[0]
 ep=material('review-critical')[1]
 bg=component("sp11-budget","7d4ec437c537ec1b")
 s11=bg[bg.index('Keep the true three-dimensional'):bg.index('**Budget criterion on one material.**')]+'\n\n'+bg[bg.index('## 2. One top interval'):bg.index('## 3. Uniform majorants')]
 s11=s11.replace('by the rotation and dilation of **sharp-close**','by rotation and dilation, as in the first chapter')
 ac=component('sp12-center-v2','f623ba7018a69ac0').replace('The atom alone can be saturated on an actual material, as proved in **sp12-critical**.','Saturation examples are outside this verification.')
 af=component('sp12-farfield','12fc02081a08fcc5')
 fs=component('sp13-finite-signs','df41171f162979f7')
 fj=component('sp13-finite-jets','3d3e167f1e8c79df')
 st=st0+r"""
Take a true physical material as above, $A$ and its mirror with an exposed right-angle crossing at $P$, local fluid on the side $a>H(u,s)$, $H(0)=0$, $DH(0)=0$, fixed $|\eta|=1$, and let $\mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)}$. Verify the following quantitative estimates with their stated local control and exterior path hypotheses. The finite tests do **not** require all-order mirror vanishing, a prescribed nonzero reading, or a known far-field discrepancy.

1. Under the additional hypothesis of the full real mirror jet (BG2) and unequal far fields, prove the accounting (AC10), in particular $2^{1/3}\limsup_m W_m^\#\le b_*$, and the outgoing far-field bounds (AF1),(AF5). In these formulas $W_m^\#$ counts the selected true zeros up to multiplicity in the scheduled intervals with weight $j^{-\alpha_m/3}$, $\alpha_m=\pi/(2\arcsin(\cos\lambda_m/\sqrt2))$, and $b_*$ is the infimum of the half-plane singular coefficients of the angular Taylor coefficients, as specified in (AC5),(AC10). Also prove the reflected-point lower estimate (AF6) under its additional clearance and field hypotheses. No construction of a material saturating any inequality is asserted here.
2. With the assumptions of sp13-finite-signs §1, prove the finite weak-sign inequalities including their effective-mass and approximate versions. Here is the precise normalization for the exact test.
"""+fs.split('## 1. Priors and the finite quantitative statement')[1].split('## 2. Uniform radial')[0].strip()+r"""

In particular check the far-field decay under a prefix of $n$ successful tests and its version when each product is only bounded above by $\epsilon^2$, namely the bound by a constant times $[1+\min(n,\log^+(1/\epsilon))]^{-c}$ with some $c>0$ for fixed priors.
3. In place of or together with the finite sign data, prove the explicit finite derivative estimate (FJ3) and the cumulative pointwise Taylor estimates under their respective hypotheses. 
"""+fj.split("## 3. A cumulative inequality using finite geometric remainders")[1].split("### A single polynomial cap")[0].strip()+r"""

These are diagnostics. They do not decide whether a nontrivial matching pair exists.
"""
 intro=r"""
The analytic and propagation lemmas used below are supplied first. Formula labels are scoped by chapter. The conditional full-jet accounting and the finite tests have different assumptions. In particular the latter use only the propagation steps of the preceding argument together with their own initial data. The assertions about costs or saturated families in separate physical construction chapters are not used. All that is needed for the Fourier coefficients at the center is proved here. For scaling, $X_{\rm phys}=k^{-1}P_{\rm rot}X$ with $P_{\rm rot}e_z=d$ preserves the incident coefficient and multiplies the far field by $k^{-1}$ after composition with $P_{\rm rot}^t$.
"""
 p='# theorem thm:finite-physical-far-field-tests\n\n## statement\n'+st+'\n## proof\n'+intro
 for n,t in [('edge-critical',ep),('cost7-rate through (R8)',caps()),('sp11-budget, necessary criterion',s11),("sp12-center-v2",ac),("sp12-farfield",af),("sp13-finite-signs",fs),("sp13-finite-jets",fj)]:
  p+='\n**'+n+'**\n\n'+t
 stage(tag,'Real sign tests and finite-order observations quantitatively bound the actual full complex far-field discrepancy without an independent nonzero arc. All-orders accounting and explicit estimate with path priors. Complete chain.',st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
