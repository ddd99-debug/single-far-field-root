from serve_review import O,stage,digest
def prepare(tag="review-ratio"):
 old=O/'review-balance'
 proof=(old/'manuscript.md').read_text('utf8').split("## proof\n",1)[1]
 st=(old/'statement.md').read_text('utf8').split('Suppose $V(a,0,s)')[0]+r"""Assume that $P$ is an exposed transverse crossing with the mirror of this body, $M(a,u,s)=(u,a,s)$, $Md=d$ in the direction variables, and that the two full complex far fields agree. Let the simple slope $V_{au}(P)$ be nonzero.

Then each of $H(u,s)-H(-u,s)$ and $H(u,s)+H(-u,s)$ takes both strictly positive and strictly negative values at $u>0$ in every neighborhood of zero. Moreover, for every finite real number $c$ there is $\epsilon_c>0$ such that in every neighborhood some $u>0,s$ satisfy
$$
               |H(-u,s)-c H(u,s)|>\epsilon_c |H(u,s)|.
$$
If $c=1$ any $0<\epsilon_c<1$ works. No ratio is defined on the zero set. Prove these necessary conditions, not a general uniqueness result.
"""
 front="""By reflection covariance, Rellich and continuation, the fields agree in the unbounded common exterior, so $V$ agrees with its exchange in the local open common sector meeting it. This sector is the positive quadrant in the transverse pair of signed wall heights and is connected in a small coordinate box. Its closure supplies the common jet and the true second wall required below. Since the graph at the point is flat, the formal trace of $V$ on $u=0$ is zero. The two signs for the difference follow from the two signs for $uD$ in balance below by reflection. We include that proof. The relative estimates are derived in the turn and ratio chapters and the sum in the wedge chapter. The reference in ratio to the divergence estimate (T7) uses the displayed components there in polar coordinates, radial and angular: integrate the divergence against the squared function and apply Cauchy–Schwarz, first deleting a small half-disk and then taking its radius to zero. Each chapter has its own labels.\n"""
 p='# theorem thm:physical-offsets\n\n## statement\n'+st+'\n## proof\n'+front+proof
 for part,sha in zip(['turn','ratio','wedge'],['d5fbe779957d96c2cfe694c8fd9168df825ea13427701ad48bc8d40316cd27b5','7c8e6851b5bd9f53fabb78e0be3214b8891749194ff4a50dcf65d7a510888104','f84a4de38c36c1a75c31d475a2cf448bef8afb18cf2dc5fd3c13aebe53d84484']):
  f=O.parent/'mt-edge-20261221'/('edge-plane-'+part+'.md')
  assert digest(f.read_bytes())==sha
  p+='\n\n**'+f.name+'**\n\n'+f.read_text('utf8').strip()+'\n'
 stage(tag,'True flat mirror crossing with simple slope. Reversal of both sum and difference and exclusion of all finite constant relative profiles. Standalone physical proof with all transfer and wedge estimates.',st,p)
if __name__=='__main__':prepare()
