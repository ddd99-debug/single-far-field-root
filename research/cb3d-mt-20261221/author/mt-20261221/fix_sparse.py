from pathlib import Path
O=Path('results/cb3d/mt-20261221')
for stem in ('receiver','induction'):
 p=O/(stem+'.md')
 orig=p.read_text('utf8')
 (O/(stem+'-01.md')).write_bytes(p.read_bytes())
 if stem=='receiver':
  a=orig.index('A rotation field tangent on an open patch')
  b=orig.index('Such a rotation',a)
  s=orig[:a]+r"""Suppose a nonzero infinitesimal rotation is tangent on a nonempty open patch of that exposed face. The analytic tangency identity extends over the entire connected open face. For each point of the rim the identity and all its derivatives in both wall variables therefore vanish from the exposed side. Since the parametrization agrees to infinite order with the paraboloid there, the tangency function for the analytic paraboloid has identically zero jet, and by analyticity vanishes on the whole paraboloid. Tangency at the rim alone would not suffice: $(z,0,b-x)$ is tangent to the parabolic tangent planes along the circle. Having obtained tangency everywhere on the paraboloid, the rotation flow preserves that closed surface by local invariance and continuation of the flow. It fixes the unique vertex of maximal Gaussian curvature, since for the graph $x=(y^2+z^2-b^2)/(2b)$ that curvature is $b^{-2}(1+(y^2+z^2)/b^2)^{-2}$. It also preserves the normal line there. This forces a rotation about the $x$ axis. """+orig[b:]
  s=s.replace('We also give an obstruction via the actual unfitted wall value independent of this choice of exposed flat term.','Separately, the unfitted wall value obstructs a physical mirror match independently of this choice of exposed flat term.')
 else:
  s=orig.replace('use the old Dirichlet energy space with the localized map and its reflection, which move the two room sides on disjoint scaled collars.',r"""pull back the old room with the localized map on its inner face, taking the identity on the outer face. More precisely the map from the old room to the new one agrees with the height change at the buried part of the $A$ wall and is cut off a small fixed multiple of $r$ into the room. It is the identity away from that collar. The reflected patch is at $x>0$ strictly inside $A$, hence does not move the boundary of $Q=MA\setminus\overline A$. The uniform angular separation on the support ensures such a collar fits.""")
  a=s.index('For (10), if the formal')
  b=s.index('Neither the fixed-stage',a)
  s=s[:a]+r"""In this proof (10) means the following estimate in tangent graph coordinates at $P$, with one constant $C>0$, on one fixed disk for all integers $N\ge1$:
$$
 |H(Y)-T_{N-1}H(Y)|\le C^{N+1}\sqrt{N!\,(\log(e+N))^N}\, |Y|^N.     \tag{10}
$$
Here $T_{N-1}$ is the Taylor polynomial at zero through degree $N-1$. Put $r=|Y|$ and $N=\lfloor c/(r^2\log(1/r))\rfloor$. For all sufficiently small $r$, $N\ge c/(2r^2\log(1/r))$ and $\log(e+N)\le3\log(1/r)$. With $N!\le N^N$ the bound is at most $C(C\sqrt{3c})^N$, hence at most $C2^{-N}$ if $c$ is small enough. The convergent paraboloid graph has Taylor tail bounded by $C_0(C_0 r)^N$ on a smaller disk by analyticity. Its jet is identical to this wall's. Thus (10) would force a bound $C'\exp[-c'/(r^2\log(1/r))]$ for their difference. Along the positive meridian $r$ is comparable with $v$ by the immersion and the difference has a lower bound $c_0\exp(-1/\sqrt v)$ by the nonzero normal component proved in receiver.md. This contradicts the forced bound. Only this direct proof of failure of (10) on the constructed body is used here. """+s[b:]
 assert s!=orig
 p.write_bytes(s.encode())
