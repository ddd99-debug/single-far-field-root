from pathlib import Path
from serve_review import O,stage
from assemble_axis import read as read_original
def read(n):
 z=read_original(n)
 if n=='axis-frequency':
  z=z[:z.index('## 2.')]+z[z.index('## 3.'):]
 if n=='edge-ray-base':
  z=z[:z.index('## 1.')]+z[z.index('## 2.'):]
 if n=='cost3-ball':
  z=z[:z.index('## 1.')]+z[z.index('## 2.'):z.index('## 4.')]
 if n=='sp4-jets':
  z=z[:z.index('## 5.')]+z[z.index('## 6.'):]
 if n=='edge-ray-reflection':
  z=z[:z.index('## 3.')]
 return z
def prepare(tag='review-multi'):
 st=(O/'multi-statement.md').read_text('utf8')
 p='# theorem thm:mt-multi\n\n## statement\n'+st+'\n## proof\n'
 p+='The claim to audit is precisely the theorem in the statement. All essential proofs are supplied, including the analytic estimates used for the infinite-dimensional part. Chapter labels such as (M1) are local to the named chapter. We use these excerpts as follows.\n'
 p+='* For the physical receiver and its geometry use edge-ray-multi and multi-base, with the regular finite calibration argument supplied by the edge-ray-base excerpt. In that supporting chapter the single-line coordinates, long disk, three specific pressure columns and reference angles are illustrations only. We use its paired-chord and control arguments for the actual common geometry, finite even pressure list, track triples and open cap specified in the multi chapters. The isolated-plate and multiple-scattering proofs are in illumination, and the thickening estimate in receiver. The forward bound sometimes called sector or sp-screen is given in lines-base.\n'
 p+='* Use the full local wall frequency proof and pit lemma, the transposition argument from cost3-cokernel, measure and detour arguments in cost3-ball, and the actual common-region transfer in cost3-transfer. The continuation is (R6)–(R8) in edge-ray-reflection with the common geometry, not the older short disk.\n'
 p+='* Use the linear and nonlinear estimates sp3-fold through sp4-moving, including translation bootstrap. Only the local charts, metric, transversality and radial signs of sp3-kelvin are needed, with the common geometry confirming them. No short-disk example or static paired-jet formula is used.\n'
 p+='* The static and lifting chapters prove the low frequency dimension bound. The excerpt from axis-frequency supplies the proof of analytic dependence, square augmentation and dual testing for the point columns. Its single-axis two-dimensional count and location of the coordinate origin are replaced by multi-rows, cost3-static and cost3-lift. For spherical projection the common vertex in this proof is the origin, so each torus has the axis through it and the ball center projects into every torus. The phrase “through it” refers to the vertex. The axis is disjoint from its closed torus.\n'
 p+='* multi-close combines them at one positive model frequency and pays the actual prescribed plane and wall controls. Nonzero quotient and its sign use the orientation in sp4-jets section 8. References to files identify these included arguments and do not delegate any of their audit to previous verdicts. The static Green kernel in cost3-static and cost3-lift is scaled by 4π relative to axis-frequency, irrelevant to annihilation.\n'
 p+=''.join(read(n) for n in ('lines-base','illumination','receiver','cost2-normal','cost3-annuli','cost3-cokernel','edge-ray-reflection','edge-ray-multi','sp4-jets','edge-ray-base','multi-base','sp3-fold','sp3-symbol','sp3-cross','sp3-inverse','sp3-kelvin','sp3-linear','sp4-moving','cost3-ball','cost3-transfer','cost3-static','cost3-lift','axis-frequency','multi-rows','multi-close'))
 stage(tag,'Arbitrary finite sets of whole mirror lines at ONE physical wall crossing, full angular inverse, pressure and independent signed quotient',st,p)
