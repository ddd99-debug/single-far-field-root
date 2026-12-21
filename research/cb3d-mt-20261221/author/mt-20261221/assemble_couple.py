from serve_review import O, stage, digest
def base():
 old=(O/'review-kelvin-02/manuscript.md').read_bytes()
 assert digest(old)=='ceedc8e09cb54122708fa3e239c69179b3d41b325c708145a068a4b9761b1b8c'
 parts=old.decode().split("## proof\n",1)[1]
 front=parts.split("**kelvin.md**")[0].replace("§4 of kelvin.md","§3 of coupled.md")
 k=parts.split('**kelvin.md**',1)[1]
 a=(O/'arbitrary.md').read_text('utf8')
 front+='\n**kelvin.md finite geometry**\n\n'+k[k.index('## 4. Finite regular'):k.index('Use the finite illumination and positive-width')]
 front+='\nUse the finite illumination and positive-width construction on this receiver, with the finite pressure prescription, endpoints and arc specified below. Make the finite calibration at a regular point, then the following analytic approximation and recalibration.\n\n'+k[k.index('Here the smooth finite family agrees with'):k.index('For a real displacement parameter')]
 front+='\n**arbitrary.md finite arc addition**\n\n'+a[a.index('In addition to the complex prefix'):a.index('Conversely for a smooth wall')].replace('complex prefix minus readings','complex prefix readings').replace('finite complex pressure and point coordinates','finite complex pressure and point coordinates')
 return front
def prepare(tag="review-couple"):
 st=(O/'couple-statement.md').read_text('utf8').strip()+'\n'
 intro="""We first supply the necessary physical, analytic and geometric constructions, with the finite marked chart (K8) and independent arc. The last chapter coupled.md specifies the finite prescriptions and proves the new coupled induction. All symbols for fields, radii and indices are local to the chapter. In particular the letter F in coupled.md denotes the real total, distinct from the FF4 column with subscript A. The original radial examples in the sector proof are only preliminaries. The finite shape is kept fixed in size after calibration.\n"""
 p='# theorem thm:coupled-true-jets\n\n## statement\n'+st+'\n## proof\n'+intro+base()+'\n**coupled.md**\n\n'+(O/'coupled.md').read_text('utf8').strip()+'\n'
 stage(tag,'Actual simultaneous complex mirror jet to every order and exact complex two-endpoint blocks at a genuine transverse seam. Single real shape, full room doublet, nonconstant pressure phase slope, two scales, exact retained rows, unequal far fields. Entire proof included.',st,p)
if __name__=='__main__':prepare()
