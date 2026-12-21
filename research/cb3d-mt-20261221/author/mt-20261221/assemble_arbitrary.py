from serve_review import O, stage, digest
def prepare(tag='review-arbitrary'):
 old=(O/'review-square/manuscript.md').read_bytes()
 assert digest(old)=='b6dd647c21536b71436b22b2f21ed50d79ac62e46364d724ecd75ea3c4bb253b'
 parts=old.decode().split("## proof\n",1)[1]
 intro="""The first five sections, through the analytic-kernel estimates in square.md, develop the physical receiver and the estimates used below. The more specialized node lists in lattice.md and square.md are preliminary constructions on their own materials. The new construction replaces these lists in arbitrary.md. All previous statements about a pressure, a nonzero check or a sample list are for their expressly specified construction. In particular for the final material on the arc we need the strict inequality, without specifying an exact central value. The test-space assertion is in edge-thick-divergent.md.\n"""
 last=(O.parent/'mt-edge-20261221/edge-thick-divergent.md').read_bytes()
 assert digest(last)=='cb60c7285dd1a50cb634b89870e923990e868e72363e25181bb45850a2a0f038'
 st=(O/'arbitrary-statement.md').read_text('utf8').strip()+'\n'
 p='# theorem thm:oblique-physical-interpolation\n\n## statement\n'+st+'\n## proof\n'+intro+parts+'\n**arbitrary.md**\n\n'+(O/'arbitrary.md').read_text('utf8').strip()+'\n\n**edge-thick-divergent.md**\n\n'+last.decode().strip()+'\n'
 stage(tag,"Physical realization of arbitrary tails on all scheduled directions exactly up to the separate angular Blaschke sums for a material with a nonzero arc, plus strong test-space obstruction on a divergent direction. Complete standalone chain including authentic underlying proofs.",st,p)
if __name__=='__main__':prepare()
