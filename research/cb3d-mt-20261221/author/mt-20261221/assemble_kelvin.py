from serve_review import O, stage, digest
def prepare(tag="review-kelvin"):
 old=(O/'review-sparse-02/manuscript.md').read_bytes()
 assert digest(old)=='322f7ddb4fad3cfe88dd03ab6eac6ae28c0e3dbf29dfd94cd20ff8da3340bd7f'
 parts=old.decode().split("## proof\n",1)[1]
 front=parts.split("## Removing local symmetries")[0]
 front=front.split('**tail.md**')[0]+'\n**illumination.md**\n'+front.split('**illumination.md**')[1]
 front=front.replace("Its trace-generating rule is given in induction.md. We shall need only (R1).","The relevant finite prescription will be specified in §4 of kelvin.md.")
 front+='\nUse here a fixed smooth parametrization by the sphere agreeing with the original radial map in a collar of the rim. The tree of additions replaces a disk by a smooth disk. A prescribed collar parametrization can be extended over a disk by interpolating increasing angular lifts to a rotation on a smaller concentric circle. Transport this same parametrization by the control diffeomorphisms.\n'
 front+='\n**induction.md**\n\n## The actual shape derivative'+parts.split('## The actual shape derivative')[1].split('\\tag{D1}')[0]+'\\tag{D1}\n$$\n'
 edge=(O.parent/'mt-edge-20261221/edge-exact.md').read_bytes()
 assert digest(edge)=='4be57231a87bb1039ca4d7ea9860d24815423df6824a492928ecd7500607004a'
 front+='\n**edge-exact.md**\n\n## 1. True Green'+edge.decode().split('## 1. True Green')[1].split('For the imaginary part')[0]+'\n'
 st=(O/'kelvin-statement.md').read_text('utf8').strip()+'\n'
 p='# theorem thm:physical-kelvin-jet\n\n## statement\n'+st+'\n## proof\n'+front+'\n**kelvin.md**\n\n'+(O/'kelvin.md').read_text("utf8").strip()+'\n'
 stage(tag,"Exact simultaneous real mirror jets on the true finite obstacle, with logarithmically sharp interpolation threshold for a planar Taylor wall and unobstructed normal, finite complex prefix, pressure, spectrum and independent nonmatch.",st,p)
if __name__=='__main__':prepare()
