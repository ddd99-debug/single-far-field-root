from serve_review import O, stage, digest
def prepare(tag="review-lattice"):
 old=(O/'review-kelvin-02/manuscript.md').read_bytes()
 assert digest(old)=='ceedc8e09cb54122708fa3e239c69179b3d41b325c708145a068a4b9761b1b8c'
 parts=old.decode().split("## proof\n",1)[1]
 st=(O/"lattice-statement.md").read_text("utf8").strip()+'\n'
 p='# theorem thm:physical-lattice-and-jet\n\n## statement\n'+st+'\n## proof\n'+parts+'\n**lattice.md**\n\n'+(O/'lattice.md').read_text('utf8').strip()+'\n'
 stage(tag,"One actual physical material with power 1/3 count in each direction, true simultaneous pairs on a perturbed lattice, full real jet and log-sharp planar interpolation, prefix, true low pressure and full isolated double spectrum. Exact nonmatch.",st,p)
if __name__=='__main__':prepare()
