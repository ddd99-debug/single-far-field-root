# C146 input011: explicit null-divisor geometry in the ACTUAL support tube

AUTHOR_RESEARCH proposal; independently check before use. This is a concrete calculation for your current paid-arc mechanism, not a request to count another standard lemma. It may determine the root-lift issue on the same actual source domain.

Use source null coordinates (a,b,s) centered at A, so T_A={Re a>0, Re b>0, Re a Re b>(Im s)^2}, and target Y_*=(a0,0,0), a0=2B_*. Then
  q(Y_*,v)=b(a-a0)+s^2.
Since Re b>0, b never vanishes on this entire tube.

The explicit homotopy
  H_lambda(a,b,s)=(a+(1-lambda^2)s^2/b, b, lambda s), 0<=lambda<=1,
preserves q and should remain in T_A. To check it write b=x+i y, s=u+i v:
  Re(s^2/b)+(Im s)^2/x = (x u+y v)^2/(x |b|^2).
In the (q,b,s) coordinates the tube inequality becomes
  x*(a0+Re(q/b)) > (x u+y v)^2/|b|^2.
At H_lambda the right side is multiplied by lambda^2 while the left stays fixed. This also pays Re a>0. Thus the full pair (T_A, {q=0}) has an explicit retraction to s=0, not merely pointwise path connectivity. At q=0 the divisor itself is contractible; at q!=0 the retract is a punctured right half-plane in a times the b half-plane.

More importantly lift H_lambda with the SAME root w, w^2=q. On the ramified double cover, after s=0 choose the fixed holomorphic sqrt(b) from Re b>0 and set z=w/sqrt(b). Then a=a0+z^2 and the remaining z domain is
  Re(z^2)>-a0, equivalently |Im z|<sqrt(a0+(Re z)^2).
This real strip-like domain is contractible, as is the b half-plane. Check the entire lift/domain, not just a local branch. It suggests that the completed root cover over the support tube has no compact 2-cycle class. This is not yet a statement about the full source domain A0 union A1 union G or about the field period.

If this calculation is correct, use it on the FULL Green form and actual trace data: q is globally a coordinate since partial_a q=b!=0. Determine whether the second-kind primitive can be made globally consistent here, retain all root sides and prove exactly which lifted compact periods vanish. Do NOT infer a zero period just from contractibility while a meromorphic singularity remains. A closed regularized form would need the full eta=d beta+H accounting, and every seam/outer face retained. Do not drop the nonzero contact compensation from a chain that is not closed in this cover.

Also compare TARGET TRANSPORT, not only a static endpoint cycle. When the target moves into T_A, the source critical point v=Y is itself inside the paid tube; at Y_* it is on its boundary. A static surgery eliminating intersections at the endpoint can therefore lose the original Cauchy cycle/normal charge. The old endpoint ball G includes the missing target neighborhood and can pay a local Cauchy cycle, but this alone does not move it beyond all old zero domains. Explicitly check whether your arc surgery preserves the original complete initial germ in a target neighborhood, or only its zero Q value. The proof must not replace source-root continuity by a fresh branch selection.

Use this only if it gives actual new control of the proposed full cycle. If it merely makes the same local missing-face obstruction more explicit, state that terminal limitation; it does not prove no other source history is possible. Main T0 and hard end unchanged; no new roles, no new verification from author, no new batch.

