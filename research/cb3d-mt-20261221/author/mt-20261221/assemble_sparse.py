from pathlib import Path
from hashlib import sha256
from serve_review import O,stage
def read(name):return (O/(name+'.md')).read_text('utf8').strip()
def prepare(tag='review-sparse'):
 s=read('sparse-statement')+'\n'
 p='# theorem thm:actual-mirror-sparse\n\n## statement\n'+s+'\n## proof\n\n'
 p+='The following sections retain file handles to make the cross-references unambiguous. The coordinate $N$ is distinguished from an integer truncation count by context. A "pair" passes if the product of its two real readings is nonpositive. All substantive scattering and planar estimates used below are included. For orientation, the planar symbol and its rotated real part agree with S. N. Chandler-Wilde and D. P. Hewett, Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens (paper_id and arXiv id 1407.6863, theorem_id 3.1 and 1.7). In the three-dimensional wave-number-one setting the exact multiplier on test densities and the energy bound used here are stated and derived in illumination.md. The differentiated exterior equation and boundary condition are derived in induction.md, compare A. Kirsch, The domain derivative and two applications in inverse scattering theory (paper_id DOI 10.1088/0266-5611/9/1/005, theorem_id 2.1, no arXiv identifier used). Neither supplies the calibration or an extrapolation to an infinite block.\n\n'
 for n in ['mirror','sector','tail','illumination','receiver','induction']:
  x=read(n)
  if n=='mirror':
   x=x.replace('the exact hypotheses of problem.md','the exact hypotheses of the statement').split(' For the present numerical coordinates')[0].strip()
  if n=='sector':
   x=x.split(' In particular the separate finite blocks of FIX')[0].strip()
  p+='\n\n**'+n+'.md**\n\n'+x+'\n'
 p+='\nThe prefix in the construction uses the first alternative (complex derivative zero at each minus endpoint). The choice of $b$ and the local chart for $D$ precede that step. In all later perturbations we keep the uniform clearance by the strict slope margin. In the absence of the stated point-remainder hypothesis an infinite formal symmetry alone has not been promoted to a mirror match. This proves the asserted simultaneous example and the finite-block bound.\n'
 stage(tag,'One physical solid with all real parity jets, exact complex pressure zero, complete double room level, infinite prescribed-length sparse blocks and failed mirror test. Includes nonlinear costs and the full-prefix far-field power estimate.',s,p)
if __name__=='__main__':prepare()
