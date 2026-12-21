from serve_review import O, stage
def prepare(tag='review-critical'):
 s=(O.parent/"mt-edge-20261221/edge-critical.md").read_text('utf8')
 st=(O/'kelvin-statement.md').read_text('utf8').split('Use only')[0]+"""Every compared material is legal. Use any fixed real wave number $K>0$ and unit direction $d$, the single incident wave $e^{iK d\\cdot X}$ of coefficient one and the outgoing far field normalized by $e^{iK|X|}/(4\\pi|X|)$. Use fluid-side jets only. In the special mirror formulation assume $P$ is on the fixed plane of $M$ and $Md=d$.\n\n"""
 st+=s.split('## 1. Statement and physical role')[1].split('**Claim.**')[0].strip()+'\n\n'
 st+=s.split('**Claim.**')[1].split('For the mirror')[0].strip()+'\n\nIn the mirror case the criterion is the vanishing of all rows (A2) of the proof for one fixed phase.\n'
 p='# theorem thm:one-real-jet-at-the-logarithmic-threshold\n\n## statement\n'+st+'\n## proof\n'+s.strip()+'\n'
 stage(tag,"Both directions of the real-jet test at a smooth exposed transverse crossing at the critical logarithmic wall remainder, arbitrary opening and the special true mirror.",st,p)
if __name__=='__main__':prepare()
