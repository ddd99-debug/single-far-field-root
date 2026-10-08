# Candidate001: a complete commensurate-array source countertest

This is a proposed scoped theorem for independent reconstruction. It is not a CB or SC theorem, an accepted proof, or a claim about all ways of adding material.

Fix k>0, d in S2, and the SAME coefficient-one incident p(x)=exp(ik d.x). Let D1,D2 be any two fixed nonempty bounded one-sided C-infinity materials with connected own exteriors. They may each satisfy CB or SC initially; no nesting, relation of their shapes, or smallness of their original size is required. Let Uj=p+sj be the actual sound-soft solution on its own entire exterior, with zero on every original wall and sj outgoing. Use sj=exp(ikr)Fj/(4pi r)+O(r^-2), and F=F1-F2 in full complex L2(S2).

Put h=pi/k. For R sufficiently large and each finite integer N, place sphere centers xi=-(R+ih)d,1<=i<=N, and positive radii bi. Parametrize the sphere by yi(omega)=xi-bi omega. Every closed sphere is in true common remote fluid and the spheres are pairwise disjoint. No surface mode is truncated.

On real orthonormal spherical harmonics use X=H^(-1/2)(S2) and Y=H^(1/2)(S2) with squared weights (2l+1)^(-1) and (2l+1), respectively. Pairing [f,v]=integral f conjugate(v) is linear in f. Sequence norms are l2. Gj=Phi+Rj is the COMPLETE outgoing Dirichlet Green kernel of the fixed background Dj; Phi(z)=exp(ik|z|)/(4pi|z|). Form the full boundary matrix Kj with diagonal S_(kbi)+bi Rj,ii and offdiagonal bl Gj,il, where Sa has kernel exp(ia|omega-eta|)/(4pi|omega-eta|). Set W_i=(-1)^i sqrt(bi), Aj=W Kj W^-1. These are finite products of infinite-dimensional trace spaces.

## Conclusions

1. There are a cap beta_bar>0 and R0>=h, depending only on k and the fixed complete background forward problems, such that a_bar=pi beta_bar<=1/4 and, for EVERY finite N, EVERY R>=R0, and EVERY 0<bi<=h beta_bar, the complete matrix obeys

   Re[Aj v,v]>=c0||v||²,   ||Aj^-1||_(l2Y to l2X)<=1/c0<=2.

   One precise paid condition is
   c0=1-4a_bar²-2beta_bar log(2)(1+2a_bar²/3)
      -C_sum beta_bar²(1+a_bar)-C_D(h beta_bar)/(hR0)>=1/2.
   C_sum is defined by the compact full-kernel derivative formula in Proof PartsI–II; C_D by both actual fixed-background separated Cauchy maps. The cap is chosen once from these finite constants. No beta_bar log(N) smallness is imposed. For equal fixed positive radii the operator norms grow at least as a positive multiple of log(N), despite this inverse bound.

2. The full radiation maps
   (Qj v)(theta)=sum_i (-1)^i sqrt(bi) integral Uj(yi(eta);-theta)v_i(eta)dS_eta
   satisfy an N- and radius-vector-independent l2X-to-L2 bound on this cap. Here the auxiliary direction is solely the reciprocity kernel, not a changed physical incident. Exactly
   Im[Aj v,v]=k/(16pi²)||Qj v||².
   Solving Aj vj=gj, gj,i=(-1)^i sqrt(bi)Uj(yi), identifies Uj minus its full Green-layer correction with the ACTUAL original-p solution for Dj union all the balls. This imposes all old and new zero walls, not only mean values.

3. Fix ONCE R>=R0 and 0<m_cap<=beta_bar/2. For each N>=max(3,R/h) and every real 0<m<=m_cap set ri=R+ih and bi=m ri/N. The array geometry, matrix, source, and solution are recomputed for each m. There are finite C,Cstar depending only on the fixed backgrounds, k,R and the paid cap, independent of m,N, such that

   ||vj||_l2X<=C sqrt(N/m)(log N)^(-2/3),
   sup_(0<m<=m_cap)||F_N(m)-F||_L2
      <=Cstar[(log N)^(-1/6)+sqrt(log N/N)] ->0.

   FN is the difference of the TWO complete actual sphere-augmented far fields. The estimate is uniform all the way down the open endpoint m=0; it makes no uniform unweighted-density claim there. The proof includes the exact scalar coefficient from the solved density, the source difference and both background returns, and the full radiation output.

4. If ||F||>0, no fixed positive fractional reduction of that residual persists as N tends to infinity anywhere in this paid radius mode. More precisely, for any fixed 0<delta<1, all sufficiently large N and all allowed m satisfy ||FN(m)||>(1-delta)||F||. At the SAME sufficiently large N, no two choices m,m0 in the entire paid interval can satisfy ||FN(m)||<=(1-delta)||FN(m0)||. Both are separately solved actual physical fields, not freely assigned charges.

## Scope and first remaining physical arrow

Every finite augmented material is disconnected from its original background. Support grows with N; there is no limiting legal bounded material or uniformly protected reach. The theorem does not assert failure for arbitrary radius vectors, different center layouts, general signed wall motions, changing backgrounds, larger caps, or useful isolated finite N. It is compatible with a shrinking finite gain at m=(log N)^(-2). No connector theorem, cumulative correction, protected matching region, same-data state, original-p CB pair or full-CB uniqueness is claimed.

The unclosed terminal arrow is a complete original-p two-material correction with all new-wall/source feedback and cumulative legal geometry costs paid. In particular a complex forward inverse and this source countertest are not a real shape-control inverse. The ordinary CB/SC targets remain unchanged.
