# A five-jet precheck on the proposed radial mirror

Author calculation for MT, at the prescribed unit plane, model wavenumber 1 and incidence \(e_z\). This uses the edge recurrence of HT/author/edge.md (equations 22–25, also R1401 Proposition 177). The particular angular polynomial, signs, and choice of a different five-jet below concern the one-mirror problem. No half-turn endpoint condition is imposed.

## The room and the genuine phases

Write \(v=u_x\), \(a(u)=b\exp(v+v^2h(u))\) with \(\|h\|_\infty<1\). Reflection \(M\) changes \(x\) to \(-x\). Both open radial bodies are diffeomorphic to a ball, with smooth single radial graph, connected smooth boundary and connected own exterior. The logarithmic radius difference has the sign of \(v\), since it is \(2v+v^2(h(u)-h(Mu))\). The room \(Q=MA\setminus\bar A\) is the open radial strip over \(v<0\) between the two radii. In particular it is connected with strictly positive volume. It has two smooth faces meeting along \(x=0,\rho=\sqrt{y^2+z^2}=b\), transversally at a right angle. Indeed the actual wall has \(\rho-b=x+O(x^2)\), uniformly along the circle. This proves the Lipschitz assertion needed for its zero-trace space. The unbounded common fluid \(E\) lies outside the maximum of the two radii and has no other components. On the mirror it contains all \(\rho>b\). For a uniform margin \(\|h\|_\infty\le c<1\), a fixed \(b\), and \(v\ge1/2\), one has \(a(Mu)\ge be^{-1-c}\) and the log-ratio at least \(1-c\). Thus
\[
 |A\triangle MA|\ge (2\pi/3)b^3 e^{-3-3c}(e^{3(1-c)}-1).
\]
For the proposed \(h=(u_y+u_z+u_yu_z+vu_y)/8\) the norm is at most \((\sqrt2+1)/8\). At the polar pair the radial width is \(4(e-e^{-1})>\pi\), well above the lower edge of the HT tilted-integrated test. The fixed-patch, incidence, and symmetry obstructions have to be checked separately.

If the whole complex far fields match, exterior uniqueness gives \(U_A=U_A\circ M\) in \(E\). The common one-sided jets agree on the circle by passage to limits from the wedge. The jets have zero traces on both walls, so the two nonparallel normals force the entire gradient and the pressure \(q_A\) to vanish there. The physical field on \(Q\) has zero trace on both faces by the actual wall and by exterior equality on the exposed face of \(MA\). Its real and imaginary parts belong to \(H^1_0(Q)\) and solve the Dirichlet eigenproblem at 1. No nontrivial real linear combination can vanish on \(Q\): by interior continuation it would vanish on the whole connected \(G_A\), contradicting the prescribed unit sinusoid plus \(O(1/|X|)\) along the positive \(z\)-axis. All these requirements apply even if the readout uses just one real projection.

## A necessary order on the initial material

The following is a finite-order obstruction independent of the room computation. Use dimensionless meridian coordinates \(T=\rho/b-1,\ X=x/b\) and \(u_y=\sqrt{1-v^2}\sin s,\ u_z=\sqrt{1-v^2}\cos s\). Distinguish the unit direction \(u\) from a field. The field \(F=\sqrt{1+T}\,\Re(\gamma U_A)\), for any fixed nonzero complex \(\gamma\), satisfies in jets
\[
 F_{TT}+F_{XX}+[b^2+(1+T)^{-2}(\partial_s^2+1/4)]F=0 .
\]
This keeps the three-dimensional radial term. In the analytic proposed seed, analyticity up to the smooth analytic wall with zero data gives finite order for each nonzero phase. In the smooth case the same conclusion follows by the boundary frequency proof in HT/author/edge.md §1: lift by multiplying with \(\exp(bz')\) in scaled coordinates, reflect oddly in a normal chart, and use the Lipschitz reflected metric. The weighted spherical trace \(H_f\) and energy \(D_f\) there satisfy \((\log(rD_f/H_f))'\ge-C\) and \((\log H_f)'=(n-1)/r+O(1)+2D_f/H_f\), ruling out infinite order.

Take the least transverse degree \(m\) with nonzero coefficient *as a function on the circle*. The leading harmonic must be even in \(X\), and vanish on \(T=\pm X\). Hence \(m\equiv2\bmod 4\) and the leading term is \(A(s)\Re(T+iX)^m\). If \(n_A=(-e_x+e_\rho)/\sqrt2\) denotes the outward wall normal at the edge, the corresponding projected pressure at signed dimensionless meridian length \(r\) on the \(A\)-wall toward positive \(X\) starts with
\[
  b^{-1}m\sin(m\pi/4) A(s)r^{m-1}.
\]
This coefficient can vanish at individual azimuths.

Let the positive \(X\) branch have angle \(\pi/4+\delta\) from the \(T\)-axis, with \(\delta=a_1 l+a_2 l^2+a_3 l^3+a_4 l^4+O(l^5)\) and \(l=r/\sqrt2\). The reflected branch has the negative angle. In this normalization define
\[
 H=-4a_1^2+4a_1-2a_2-1,\quad K=-a_1^2-a_2/2,\quad
 J=-a_1^4/6+a_1 a_3+a_4/2-(a_1')^2/2.
\]
The HT edge equation gives
\[
 H(A''+A/4)-(m+1)(H'A'+H''A/2)+4[b^2 K+(m+1)(m+3)J]A=0 .
\]
For reproduction, in the HT convention \(B=-b_0=a_1/\sqrt2,\ c_1=-c_0=a_2/2,\ D=-d_0=a_3/\sqrt8,\ E=-e_0=a_4/4\). One can also obtain the displayed identity by setting \(T=r\cos\theta,\ X=r\sin\theta\), writing \(F=\sum_{j\ge0}r^{m+j}P_j(\theta,s)\), and solving through \(j=4\). The angular source for \(\partial_\theta^2+(m+j)^2\) is
\[
 -(b^2+\mathcal T)P_{j-2}+2\cos\theta\,\mathcal T P_{j-3}
 -3\cos^2\theta\,\mathcal T P_{j-4},\qquad \mathcal T=\partial_s^2+1/4 .
\]
Here negative subscripts are zero. Divide each cosine frequency \(w\) by \((m+j)^2-w^2\). The complementary cosine at \(m+j\) is fixed by the positive-wall trace for \(j=1,2,3\). At \(j=4\) that cosine vanishes on the leading ray and the next compatibility is the displayed equation. This recurrence uses the even mirror jets, with no parity assumption in \(s\).

For positive \(H\) the substitution \(A=H^{(m+1)/2}V\) gives \(V''+C_m V=0\), where
\[
 C_m=\tfrac14+4 b^2 K/H+(m+1)(m+3)(16JH-H'^2)/(4H^2).
\]
A strictly negative \(C_m\) rules out that order by integrating against the periodic \(V\).

For the proposed polynomial put \(y=\sin s,\ z=\cos s\), \(U=(y+z)/8,\ V_0=yz/8,\ W=y/8\). With \(R^2=(1+T)^2+X^2\), solve
\[
 \log R-X/R-(X/R)^2\big[U(1+T)/R+V_0(1+T)^2/R^2+W X(1+T)/R^2\big]=0
\]
where \(T=l(\cos\delta-\sin\delta)\), \(X=l(\cos\delta+\sin\delta)\). At degree \(j+1\), the coefficient of \(a_j\) is \(-2\), so this needs only rational operations. In particular
\[
 a_1=(1-U-V_0)/2,\qquad a_2=(6(U+V_0)^2-6W-1)/12.
\]
The accompanying **sp-seam.py** computes the next two and proves \(H>1/100,\ K<0,\ C_2<0,\ C_6<0\) for \(b=4\). The exact check substitutes \(y=2u/(1+u^2), z=\pm(1-u^2)/(1+u^2)\), takes numerators of \(H-1/100,\ -K,\ -4H^2 C_m\) with positive denominators, and tests positive Bernstein coefficients on the 32 subintervals \([j/16,(j+1)/16]\) of \([-1,1]\). Its polynomial degrees are \(8,8,24\). The test also works at larger \(b\). Consequently a match would force **both** pressure phases to vanish to at least order nine along the entire circle. This computation alone does not exclude \(m\ge10\). The accompanying **sp-ritz.py** merely estimates the first 14 ordered eigenvalues by positive-quadrature Ritz in the whole three-dimensional room. Its output is diagnostic. No spectral enclosure follows from this calculation.

## Preventing a false spectral target

There is an easy all-orders trap. For constant \(h=c\) the same formulas give
\[
 H=1/6-2c^2,\qquad K=-c^2/2+c/2-5/24,\qquad
 J=(60c^4-65c^2+1)/120 .
\]
At \(c=-1/5\), \(H>0,\ K<0,\ 1/4+60J/H<0\). By the strict inequalities this excludes every \(m\) for every positive \(b\), even under small non-axisymmetric perturbations of the relevant edge jets and arbitrary changes beyond them. This is a direct application of the earlier recurrence.

To avoid that obstruction one may keep only the five-jet
\[
 h(v,s)=1/2+v/3+v^2/4+v^3/5+O(v^4).
\]
Then \(R=1/(1-v)+O(v^6)\), and \((1+T)^2=1+2X+O(X^6)\). Equating coefficients in \(-4\sin\delta+l(1-\sin2\delta)=O(l^5)\) gives \((a_1,a_2,a_3,a_4)=(1/4,-1/8,25/384,-1/32)\), hence \(H=K=J=0\). An actual parabolic patch is not retained. This removes just the indicated compatibility equation. In particular it does not ensure the missing odd-reflection part of a true room eigenfunction vanishes, or that the physical pressure is correct.
