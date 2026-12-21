from serve_review import O, stage, digest
from assemble_couple import base
def prepare(tag="review-sharp"):
 z=(O/'couple-statement.md').read_text('utf8')
 st=z[:z.index('There are fixed')]+(O/'sharp-end.md').read_text('utf8').strip()+'\n'
 pre=base().split('**kelvin.md finite geometry**')[0].replace("§3 of coupled.md","§1 of sharp-close.md")
 pre+='\n**arbitrary.md finite arc addition**\n'+base().split('**arbitrary.md finite arc addition**')[1]
 ep=(O/'review-critical/manuscript.md').read_text('utf8').split('## proof\n',1)[1]
 def sub(name,sha):
  f=O.parent/('mt-spectrum-20261221' if name.startswith('sp') else 'mt-cost-20261221')/(name+'.md')
  assert digest(f.read_bytes())==sha
  return f.read_text('utf8')
 pieces=[
 ('edge-critical',ep),('sp7-wedge',sub('sp7-wedge','4fb75c506ac5abcfa286124034595f4b42d160ecdc96a628340898cd9752cddf')),
 ('sp7-helmholtz',sub('sp7-helmholtz','2b4394b6e0e6294296e48be144cefa885eb6fed248b219406a829a7ac1e12f9c')),
 ('sp7-exact-sharp §§1–7',sub('sp7-exact-sharp','3c4000bea91cbcbbe0ea440a40238748acdc4227fba87f5a8405fe441253bd60').split('## 8.')[0]),
 ('cost8-axis',sub('cost8-axis','b208ae6cf3d63deeffd79920798bd66a6b48f40bc063a7b1263870940f1411e9')),
 ('cost8-root',sub('cost8-root','bf1231aba4f274928f37671ed3993c30889e3d4dc951070eae4c4a545a99ba0e'))]
 for n in ['sharp-axis','sharp-high','sharp-close']:
  a=(O/(n+'.md')).read_text('utf8')
  if n=='sharp-close':a=a.replace('Equivalently use (K8) first and flatten a still smaller disk. ','')
  pieces.append((n,a))
 intro="""The preliminary chapters through the arc prescription supply the actual receiver, sector, finite continuation and radiation arguments. Edge-critical proves the necessary implication at the endpoint and includes the general crossing argument. Later chapters build the converse sharpness examples; the operative choices of geometry, incident wave and finite coordinates are specified in sharp-close. All constants and formula numbers are local to chapters. The references to (K2) use the exact series explicitly supplied in sp7-helmholtz, and sharp-plan denotes only the scaled coordinates used here. For the singular tests the statement about failure at the endpoint concerns finite coefficient functionals in §§1–7, not point evaluation. The proofs below use upper and lower bounds at the stated frequency, not a replacement of physical scattering by a static model.\n"""
 p='# theorem thm:sharp-true-plane-logarithm\n\n## statement\n'+st+'\n## proof\n'+intro+pre+''.join('\n\n**'+n+'**\n\n'+a.strip() for n,a in pieces)+'\n'
 stage(tag,'Optimal logarithmic weight at a real physical mirror jet for the true exterior Dirichlet solution, sharp for each lambda>1 on one legal material with isolated chamber doublet, both complex endpoints of an arbitrary finite prefix, and unequal columns. Includes the singular coefficient inverse obstruction. Full standalone chain.',st,p)
if __name__=='__main__':prepare()
