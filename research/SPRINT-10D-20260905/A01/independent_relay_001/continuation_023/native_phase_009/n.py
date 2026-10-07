from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
s='''# Additional downstream application checks

Author-only checks while the actual req1 is pending; not part of that submitted theorem.

The older canonical affine/exponential-gap family is not an infinite subset of one fixed original fiber: its auxiliary incidence changes, and its common outgoing far field also changes with the parameter. Even a continuation with the plane held fixed could consist of two branches D_1(t),D_2(t) with a varying F(t), and finite fibers at each t would not rule it out. The finiteness candidate therefore supplies no missing all-radius estimate or plane endpoint for those families. No canonical coefficient or old F/core verdict is imported here.

There is a genuine elementary physical use of finiteness when a datum has a continuous symmetry, but it does not settle the general pair. For a rotation R fixing d, p(R^{-1}x)=p(x) exactly, and the physical field transforms as U_(RD)(x)=U_D(R^{-1}x). Its scattered far field is F_(RD)(hat x)=F_D(R^{-1}hat x), with no change of amplitude or k. If F_D is invariant under a connected group of these rotations, the whole rotation orbit of closure(D) lies in its fixed fiber. A rotation orbit is continuous in Hausdorff distance for compact sets. If that fiber is finite, the continuous image of a connected group in this finite Hausdorff metric space is one point. Thus the actual obstacle inherits that connected rotational symmetry. This proof has no application when the datum lacks the symmetry. It is recorded as a downstream use, not as a newly verified theorem or as a uniqueness claim for the full class.

A pairwise interpolation using rotations does not avoid the issue: for a nonsymmetric datum the transformed F changes, so the orbit is not in one fixed fiber. Prescribing rotational symmetry for a proposed counterpair would add an optional construction constraint; it is not forced on arbitrary original data. No such counterpair was produced here.

The first remaining physical arrow stays exactly the one in ATTACK: exclude or exactly realize a distinct pair in the finite same-plane fiber, including separated nested whole zero walls for one actual p+s.
'''
(p/'PAIR.md').write_bytes(s.encode('utf-8'))
print('saved parameter and symmetry applicability checks')
