Run_id: 20261221T123402Z_32ae1ae02dc5. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 

Assume the buried arm alone is rotational on a full collar of the circular seam as specified in CP1, with no analyticity at the seam. Prove it is impossible for the two materials to have equal complex physical far fields in all directions. This includes the case of a buried arm departing from the confocal parabola by only a smooth flat perturbation. In particular verify the whole FB argument including the complex endpoints, multipliers, asymptotic errors and degenerate angular cases, and all the CP and DA inputs actually used. In CP1 the separate exposed-arm option is not required for this result.
# Exclusion of a smooth rotational buried collar, including a flat error in the confocal parabola

## FB1. Result and the two uses of the physical field

Use the setup and notation of CP1–CP5. Assume only that the **buried** arm of \(A\) is rotational on a whole collar of the circle. There is no corresponding assumption on the exposed arm, on any distant wall, or on the angular variation of the actual field. Then the two full physical far fields cannot agree.

. Proof:
# theorem thm:negative_rotational_collar

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 

Assume the buried arm alone is rotational on a full collar of the circular seam as specified in CP1, with no analyticity at the seam. Prove it is impossible for the two materials to have equal complex physical far fields in all directions. This includes the case of a buried arm departing from the confocal parabola by only a smooth flat perturbation. In particular verify the whole FB argument including the complex endpoints, multipliers, asymptotic errors and degenerate angular cases, and all the CP and DA inputs actually used. In CP1 the separate exposed-arm option is not required for this result.
# Exclusion of a smooth rotational buried collar, including a flat error in the confocal parabola

## FB1. Result and the two uses of the physical field

Use the setup and notation of CP1–CP5. Assume only that the **buried** arm of \(A\) is rotational on a whole collar of the circle. There is no corresponding assumption on the exposed arm, on any distant wall, or on the angular variation of the actual field. Then the two full physical far fields cannot agree.

## proof
# A single rotational arm forces confocal parabolic jets to every order

## CP1. Scope

Use the physical one-room circular mirror geometry at unit wave number. Let $M$ reverse $x$ and illuminate with the sole wave $e^{iz_{\rm phys}}$. Write $\rho e^{i\theta}=z_{\rm phys}+iy_{\rm phys}$ and let the seam be $x=0,\rho=b>0$. Use the right-angle orientation of the question. Thus locally the wall of $A$ is $a=h(u,\theta)$ with $a=(\rho-b-x)/\sqrt2$, $u=(\rho-b+x)/\sqrt2$, fluid $a>h$, and $h(0,\theta)=h_u(0,\theta)=0$. The positive half is exposed, the negative half buried. Assume that, in a neighborhood of the entire circle, **one** half is independent of $\theta$. Either half suffices. There is no rotational hypothesis on the other half or on the distant geometry and no assumed analyticity or five-jet restriction.

If the full far fields of the two materials are equal, the Taylor series of the graph on both sides is forced. More precisely, use the meridian change
$$
      U+iV=\frac{u+ia}{\sqrt2 b}
                 =P(s+i t),\qquad
                 P(w)=w+\tfrac{1-i}4 w^2.                          \tag{CP1}
$$
Then the actual wall $t=H(s,\theta)$ satisfies
$$
                       \partial_s^j H(0,\theta)=0
                      \qquad(j=0,1,2,\ldots).                      \tag{CP2}
$$
The corresponding exact coordinate wall $t=0$ is a paraboloid of revolution. In particular the five-jet proposed in the question, which has no quadratic term, excludes a match under the indicated one-half rotational hypothesis. So does any jet different from (CP2), of arbitrarily high first discrepancy. The conclusion (CP2) alone does not assert equality of a smooth wall with its Taylor series.

## CP2. Two real radial solutions of different finite orders in every cosine channel

Assume matching. The true plane and the two outgoing conditions give identical totals on the unbounded common fluid by Rellich and continuation. When the exposed collar is rotational use this total in $E$. When the buried collar is rotational use instead the glued total in $G_A\cup G_{MA}$. This gluing is legitimate since the whole overlap is $E$, with no hidden common fluid. It is an even function of $x$ by reflection of the physical solutions. In the first case it vanishes on the two exposed walls and in the second on the two buried walls. In both cases it has smooth one-sided jets through the vertex common to the original two fields, by smooth Dirichlet regularity and equality in the open wedge. In the second case each point on a closed local piece is approached in one of the two own exteriors, with common jets at the rim. In particular Taylor remainders in this union of sectors are controlled to every finite order. We have a rotational meridian wedge of angle $\pi/2$ or $3\pi/2$, respectively, with zero data on both sides and leading directions the corresponding signed $U,V$ axes.

For $n=0,1,2,\ldots$ take the real cosine projection in $\theta$ of this complex total on complete circles, using the mean for $n=0$. Its real and imaginary parts are linearly independent on the local meridian wedge. To see this, the plane $x=0,\rho>b$ lies in $E$ since its only boundary in that plane is the given circle and it reaches infinity. Thus complete circles from the local wedge connect to the exterior of a large ball along this plane. Each has a meridian neighborhood of complete fluid circles by compactness. The projected solutions of the real meridian equation continue throughout this connected set of meridian points with $\rho>0$. The cosine projection of the incident wave equals $i^n$ times a nonzero real radial function $P_n(\rho)$, as follows by expanding the exponential or pairing $\theta,\pi-\theta$. Its leading coefficient at zero is nonzero by the $n$th harmonic of $\cos^n\theta$.

If a nonzero real projection of the cosine component vanishes locally, it vanishes also for large $x$ with any fixed $\rho>0$. Since the scattered part decays, that projection kills $i^n$. The scattered cosine component multiplied by $i^{-n}$ is then real valued outside a ball. Multiplying this coefficient by $\cos n\theta$ reconstructs a regular outgoing Helmholtz solution there (equivalently take the even azimuthal projection by rotations and reflection, which commute with the exterior equation outside a ball). A real outgoing solution there vanishes by the imaginary flux identity and Rellich. Thus the total cosine component is precisely the incident one on the local wedge as well. This contradicts its zero boundary trace, since $\rho$ runs through an interval along a side. This establishes independence with the exact physical incoming normalization.

Each nonzero real combination has finite order at the edge. We provide the argument also for the reentrant sector. Reconstruct the real mode by multiplying by $\cos n\theta$, then multiply by $e^\tau$ in a fourth coordinate to get a nontrivial harmonic function $v$. At an edge point, translated to the origin, let $e$ be the unit vector pointing radially outward in the original plane of the circle. For sufficiently small $r$, with $y=A r^2 e$ and $A$ a sufficiently large fixed constant, the vector $X=x-y$ satisfies $X\cdot n_{\rm out}\ge0$ on both faces in $B_r(0)$. Indeed the two exterior-domain outward normals have strictly negative component along $e$ at the point in both cases. On a smooth extended face $x\cdot n_{\rm out}=O(|x|^2)$ there. The center lies in the wedge.

For fixed $y$ and $0<d<r-|y|$ put $w=d^2-|X|^2$, integrating below over the wedge times the extra coordinate inside $B_d(y)$. In dimension $N=4$ set
$$
     H_y=\int v^2 w,\quad I_y=\int|\nabla v|^2 w^2,\quad
                   J_y=\int(X\cdot\nabla v)^2 w .
$$
Integration by parts gives $I_y=4\int v(X\cdot\nabla v)w$, and
$$
 dH_y'=(N+2)H_y+I_y/2,\qquad
 dI_y'=(N+2)I_y+8J_y+
              \int_{\text{faces}} (X\cdot n_{\rm out})|\nabla v|^2 w^2 .
$$
Use the divergences of $Xv^2w$ and $w^2(X|\nabla v|^2-2(X\cdot\nabla v)\nabla v)$, with the latter normal term computed from the Dirichlet data. Bounded first derivatives permit cutting out the edge and taking limits. Hence $I_y/H_y$ is nondecreasing by Cauchy–Schwarz, and $\log H_y$ is convex in $\log d$. For $G(r)=H_0(r)$, compare weights at centers separated by $\epsilon=Ar^2$ via $(d^2-|x-y|^2)_+\le((d+\epsilon)^2-|x|^2)_+$ and its converse with exchanged centers. Apply convexity at $r/4-\epsilon,r/2+\epsilon,r-\epsilon$ to obtain
$$
 \log(G(r/2)/G(r/4))\le (1+Cr)\log(G(r)/G(r/2)).
$$
The factor follows by taking the ratio of successive log spacings, smooth near $\epsilon/r=0$ with value one there. Thus dyadic log ratios are bounded by the convergent product of $1+Cr2^{-j}$, and $G$ has a positive power lower bound. Infinite-order vanishing of the meridian function is impossible.

The least nonzero transverse term of either projected real solution, after multiplication by $\sqrt{\rho/b}$, is harmonic, symmetric under $U,V$ interchange and vanishes on the axes. Therefore it is a real multiple of $\Im(U+iV)^j$ with $j=2\bmod4$. This also follows for negative axes by homogeneity. In each $n$ we have **two distinct** such values of $j$: if necessary cancel the common leading coefficient by real linear combination, and use the finite order just proved.

## CP3. The first resonance

All the following are formal Taylor computations on the rotational half. The other half has the same jets by smoothness. Set $B=b^2,\ A=1/4-n^2$ for the duration of this calculation (these letters here are scalars). The conjugated meridian equation in $U,V$ is
$$
       \Delta Y+2\left(B+\frac A{(1+U+V)^2}\right)Y=0.               \tag{CP3}
$$
This follows by removing the cylindrical first derivative and retaining the full angular eigenvalue. Write $V=\alpha U^2+\gamma U^3+\cdots$ on the chosen half. Set
$$
  C=(-1+i)\alpha,\quad d=\gamma-2\alpha^2,\qquad
  Z(w)=w+C w^2+i d w^3+(1+i)c_4 w^4 .
$$
This change commutes with interchange of the axes. On writing $U+iV=Z(w),\ w=s+it$, the transformed boundary becomes $t=\mu s^5+O(s^6)$ by choice of real $c_4$. Indeed on the real axis the imaginary coefficient at cubic order is $\gamma-2\alpha^2$, and $c_4$ enters the fourth-order trace difference with multiplier one.

In the transformed equation the lower-order coefficient is $2|Z'|^2(B+A/(1+U+V)^2)$. Its pure $w^2$ coefficient is $6i(Bd+AE)$ with $E=d-2\alpha-1/2$. To see this, write $U+V=LZ+\bar L\bar Z$, $L=(1-i)/2$, and use $3id-6CL+3L^2=3iE$. Normalize the leading harmonic to $\Im w^j$. Degree $j+1$ is zero, and degree $j+2$ is a radial multiple of this harmonic by the constant part of the potential and the zero side traces. At degree $j+4$ the symmetric free harmonic has zero trace. Only the pure quadratic monomials of the potential acting on the leading term can contribute to its trace, since radial products give zero trace after radial inversion and degree $j+1$ vanishes. Indeed applying $4\partial_w\partial_{\bar w}$ inversely to the negative of these two source terms gives the imaginary part of
$$
 -\frac{6i(Bd+AE)}{4(j+3)} w^{j+3}\bar w
       +\frac{6i(Bd+AE)}{12(j+1)}w^{j+1}\bar w^3.
$$
The real-axis trace coefficient is $-j(Bd+AE)/((j+1)(j+3))$. The displaced leading term adds $j\mu$. Thus
$$
                  \mu(j+1)(j+3)=Bd+AE.                            \tag{CP4}
$$
This is the constant-coefficient version of MT (PC2) in the present scaling, derived here for either half.

For one $n$ two distinct allowed orders imply $\mu=0$. Since $n$ is arbitrary and $B>0$, $E=d=0$. Consequently $\alpha=-1/4$, and the map $Z$ through degree three agrees with (CP1). In the coordinates of (CP1) the wall is $t=H(s)=O(s^4)$, with the dependence on $\theta$ absent on the chosen side. In these coordinates
$$
 1+U+V=(1+s)(1+t),\qquad
        2|P'|^2=(1+s)^2+(1+t)^2 ,
$$
and (CP3) becomes exactly
$$
 (\mathcal D_s+\mathcal D_t)Y=0,\qquad
 \mathcal D_s=\partial_s^2+V(s),\qquad
 V(s)=B(1+s)^2+A(1+s)^{-2}.                                     \tag{CP5}
$$
The letter $V$ in (CP5) denotes the potential. This separation is the reason the exceptional jet must be considered separately.

## CP4. Higher obstructions without a bound on the first discrepancy

For $f(s)=Y(s,0)$ and $p(s)=Y_t(s,0)$ use the formal jets. Interchange symmetry and (CP5), whose two operators commute, give
$$
           \mathcal D_s^{N/2}f(0)=0\qquad (N=2\bmod4).              \tag{CP6}
$$
Write $V_i=[s^i]V(s)$. Inductively suppose $H=O(s^L)$ with $L\ge4$ a multiple of four. We prove $H=O(s^{L+4})$. At degree $j+L$ in (CP6) the coefficient $[s^{L+1}]H$ must vanish. Indeed $p=j s^{j-1}(1+O(s^2))$ by the leading term and absence of the next harmonic, while $f=-Hp$ through this degree, and the normalized operator has no term of derivative order $N-1$. More precisely the wall condition gives $f=O(s^{j+L-1})$ by Taylor expansion. Since $Y_{tt}(s,0)=-(\mathcal D_s+V_0)f$ and the term with three or more powers of $H$ has order at least $j+3L-3$, we have
$$
       f=-Hp+O(s^{j+3L-3}).
$$
This also holds for $j=2$ using the bound on Taylor degrees. In particular it suffices through degree $j+L+4$. Write
$$
 H=a s^L+c s^{L+2}+d s^{L+3}+e s^{L+4}+h s^{L+5}+O(s^{L+6})
$$
with new coefficient labels. Let $p_k$ be the coefficient of $s^k$ in $p/(j s^{j-1})$ and $\delta$ equal one when $L=4$, zero otherwise. Direct recurrence gives
$$
\begin{split}
 p_1&=0,\qquad p_2=-V_0/(2(j+1)),\\
 p_3&=-V_1/(4(j+1))-\delta a(j+3),\\
 p_5&=\frac{V_0 V_1-(j+2)V_3}{8(j+1)(j+3)}
       +\delta\left(\frac{V_0 a(j-3)}{2(j+1)}+c(j+5)\right).
\end{split}                                                       \tag{CP7}
$$
For replicability here is the complete finite recursion for those entries. Write the term of degree $j+k$ as the imaginary part of $\sum_t A_{kt}w^{j+k-t}\bar w^t$, starting with $A_{00}=1$, missing entries zero. For $k=1,\ldots,5$ and $1\le t<k$ use
$$
 A_{kt}=-\sum_{l+m\le k-2}
  \frac{V_{l+m}{l+m\choose m}(1+(-i)^l i^m) A_{k-l-m-2,t-m-1}}
       {2^{l+m}4t(j+k-t)} .
$$
This inverts the Laplacian term by term and keeps interchange symmetry since radial inversion on a monomial preserves its angular frequency. For $k\ne4$ put
$$
 A_{k0}=(\gamma_k-i)\left(\sum_{t>0}\Im A_{kt}
                                    -[s^{j+k}]f\right),\qquad
 (\gamma_1,\gamma_2,\gamma_3,\gamma_5)=(1,0,-1,1).
$$
These are the symmetric harmonic choices with the required trace, using $w\mapsto i\bar w$. The subtracted trace equals $-\delta ja$ at $k=3$, $-\delta j(c+a p_2)$ at $k=5$, and zero at $k=1,2$. At $k=4$ the symmetric free harmonic cannot affect the displayed derivatives and may be omitted. Now $p_k=j^{-1}\sum_t (j+k-2t)\Re A_{kt}$, giving (CP7).

Put $N=j+L+4$. In $(N!)^{-1}\mathcal D_s^{N/2} f(0)$ the multipliers of $[s^{N-i}]f$ for $i=0,1,2,3,5$ are
$$
 1,\qquad 0,\qquad D_2=\frac{V_0}{2(N-1)},\qquad
 D_3=\frac{V_1}{4(N-1)},\qquad
 D_5=\frac{(N-2)V_3+V_0V_1}{8(N-3)(N-1)} .
$$
The fourth multiplier is unnecessary since $[s^{N-4}]f=0$. To verify the formulas expand the operator words. With $n_0=N/2$, one multiplication by $V_l s^l$ uses the sum of $(2t)(2t-1)\cdots(2t-l+1)$ over $0\le t<n_0$ times $(N-2-l)!/N!$, taking $t$ derivatives **in pairs** to its left. For the additional $V_0 V_1$ term count the constant insertion in $n_0$ positions after forming words of length $n_0-1$ with one linear factor. This gives $n_0(n_0-1)(n_0-2)(N-5)!/N!$.

Thus (CP6) requires
$$
   a(p_5+D_2 p_3+D_3 p_2+D_5)
             +c(p_3+D_3)+d(p_2+D_2)+h=0 .                         \tag{CP8}
$$
Define $D=(j+3)(j+L+1)$, $\widehat h=h+2\delta ac$ and $\widehat d=d+4\delta a^2$. Multiplying (CP8) by $D(D-2L)$ and collecting gives
$$
 \widehat hD(D-2L)
 -\left[\frac{L+2}4(V_1 c+2V_0\widehat d)+\frac{La}8 V_3\right]D
 +\frac{L(L-2)a}8(V_3+V_0V_1)=0.                                 \tag{CP9}
$$
Here $D-2L=(j+1)(j+L+3)$. In particular $V_0=B+A$, $V_1=2(B-A)$, $V_3=-4A$ and $V_3+V_0V_1=2(B^2-A^2-2A)$.

## CP5. An integer obstruction

For every integer $n\ge0$ equation (CP9) must have two distinct allowed $D$ by CP2. We claim that $\widehat h=0$. Suppose otherwise. Then $a\ne0$, since $D=0$ is not allowed. The sum of the two roots is affine in $n^2$, their product a degree-two polynomial in $n^2$ with nonzero leading coefficient. For large $n$ both roots are positive, bounded above by $C n^2$ from the sum and bounded below by $c n^2$ from the product. The discriminant is a polynomial of degree at most two in $n^2$, strictly positive at every nonnegative integer $n$. For either branch, ordered by size,
$$
           D_n=p^2 n^2 +q n+O(1),\qquad p>0 .
$$
Indeed expand the square root of the discriminant at positive infinity. A degree-two discriminant in $n^2$ gives no linear term, a degree-one discriminant contributes the linear term, and a constant needs no expansion. Thus the positive square roots
$$
         \sqrt{D_n+(L/2-1)^2}=j_n+L/2+2
                            =p n+q/(2p)+O(n^{-1})
$$
are integers. Their consecutive differences tend to $p$, hence equal $p$ eventually. Each root is consequently a polynomial $(p n+u)^2-(L/2-1)^2$ for sufficiently large integers, with possibly different constants on the two branches. The sum and product identities hold as polynomial identities in $n$. Both polynomials are therefore roots of (CP9) at **every** $n$.

If the leading coefficients differ, each root has $q=0$, so both have $u=0$. At $n=0$ both roots are nonpositive. If the leading coefficients agree, the positive slopes $p$ agree and the lack of a linear term in their sum forces opposite intercepts $u$. At $n=0$ this gives a repeated root. Both conclusions are impossible by CP2 at $n=0$. This proves the claim.

With $\widehat h=0$ the polynomial in $D$ is linear or constant, and must vanish identically for every $n$. The constant term forces $a=0$ because $B^2-A^2-2A$ is not identically zero. The linear term then gives $(B-A)c+(B+A)d=0$ for all $n$, so $c=d=0$ since $B>0$. Together with the previously vanishing coefficient at degree $L+1$, this proves $H=O(s^{L+4})$. Induction proves (CP2). Notice the need for all $n$ and for the two real orders, which were consequences of the prescribed pure plane.

In physical coordinates $t=0$ means
$$
       \rho=b(1+s),\qquad x=b(s+s^2/2)
                     =\frac{\rho^2-b^2}{2b}.
$$
In particular if the rotational half is analytic at the edge, it is this exact graph on some interval. For the positive half, even an exact open patch of this paraboloid through the edge gives a contradiction. Indeed the positive exposed face $M\Sigma$ is a zero surface of the other physical total in its own fluid. In the one-room disk-face case the entire open face is connected. More generally, the connected component containing the edge collar is closed relative to the open face. Analyticity of an interior smooth zero surface follows from the local analytic graph lemma appended below. Consequently the polynomial defining the paraboloid vanishes on this whole component by analytic continuation on the surface. The component is open in the paraboloid by equal dimension. Its finite limit points with $x>0$ belong to it, since the boundary of the open face in the compact physical wall is on the seam and components are relatively closed. It must then contain the whole connected unbounded part $x>0$ of the paraboloid, contrary to boundedness.

For an exact rotational negative paraboloid patch through the edge the appended negative-germ argument DA1–DA5 gives analytic continuation of the entire field at the analytic negative patch and forces the positive branch to equal the same graph. Hence the same contradiction holds. Without assuming analyticity, (CP2) still allows nonzero flat differences on the rotational half.


### Supporting exact computation for CP7–CP9

```python
from sympy import I,S,symbols,conjugate,expand,im,re,factor,cancel,together,Poly,binomial
j,n,N,A,B,V0,V1,V2,V3,V4=symbols('j n N A B V0 V1 V2 V3 V4',real=True)
V={}
for k,b in enumerate([V0,V1,V2,V3]):
 for p in range(k+1):V[k-p,p]=b*binomial(k,p)*(1+(-I)**(k-p)*I**p)/2**k
a,c,d,h,L=symbols('a c d h L',real=True)
coef={(0,0):1}
for k in range(1,6):
 for t in range(1,k):
  v=0
  for (l,m),val in V.items():v+=val*coef.get((k-l-m-2,t-m-1),0)
  if v!=0:coef[k,t]=cancel(-v/(4*t*(j+k-t)))
 y=cancel(sum(im(a) for (l,t),a in coef.items() if l==k))
 if k==3:y+=a*j
 if k==5:y+=(c+a*p2)*j
 if k%4:coef[k,0]=y*([0,1,0,-1][k%4]-I)
 elif k<8:assert y==0
 pk=factor(sum(re(a)*(j+k-2*t) for (l,t),a in coef.items() if l==k)/j)
 print(k,pk)
 if k==2:p2=pk
 if k==3:p3=pk
 if k==5:p5=pk
import sympy as sy
t=sy.symbols('t',integer=True)
n=N/2
d2=V0/(2*(N-1))
d3=V1/(4*(N-1))
d5=factor((V3*sy.summation(2*t*(2*t-1)*(2*t-2),(t,0,n-1))+V0*V1*n*(n-1)*(n-2))/(N*(N-1)*(N-2)*(N-3)*(N-4)))

print(d5)
z=factor(a*(p5+d2*p3+d3*p2+d5)+c*(p3+d3)+d*(p2+d2)+h)

for case in (0,1):
 # case zero means omit the trace at k=3,5 when L>=8
 p3n=p3 if case else p3.subs(a,0)
 p5n=p5 if case else p5.subs({a:0,c:0})
 z=a*(p5n+d2*p3n+d3*p2+d5)+c*(p3n+d3)+d*(p2+d2)+h
 D=(j+3)*(j+L+1)
 W=D*(D-2*L)
 right=(h+2*case*a*c)*W-((L+2)*(V1*c+2*V0*(d+4*case*a**2))/4+L*a*V3/8)*D+L*(L-2)*a*(V3+V0*V1)/8
 err=W*z.subs(N,j+L+4)-right
 if case:err=err.subs(L,4)
 assert cancel(err)==0
 print('CP9 verified', 'L=4' if case else 'L>=8')


```

# True exterior edge coefficients in the reflected circular geometry

All assertions here concern a single local geometry in the model units $k=1$, $d=e_z$. The exterior of the auxiliary union is denoted by $E$. Its boundary is Dirichlet. Its physical total field $Z$ has incident $e^{iz}$ and outgoing scattered part. The reflection $M$ changes $x$ to $-x$ and preserves $E$ and the incidence. Uniqueness gives $Z\circ M=Z$. Only this symmetry, the field equation, $H^1$ locally up to the boundary and the two Dirichlet traces enter the local expansion. Its free coefficients must be read from the specified physical $Z$.

## Theorem E

Use $z+iy=\rho e^{i\theta}$, $b>0$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Near the entire circle $u=a=0$ suppose
$$
 E=\{a>h(u,\theta),\ u>h(a,\theta)\},
 \qquad h(0,\theta)=h_u(0,\theta)=0.
$$
The two faces are obtained by taking equality in one inequality at a time. Only nonnegative arguments of $h$ on the faces are needed. Use any smooth extension across argument zero when writing the inequalities. Let $h$ be smooth. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad \xi=t+ix=r e^{i\varphi},\qquad
 L(t)=1+(b+t)^{-2}(\partial_\theta^2+1/4).
$$
Use the branch about the positive real axis. The positive-$x$ face is $\xi=e^{i\pi/4}(u-ih(u,\theta))$. On the negative face $\Sigma$ use the reflected expression. In these coordinates
$$
 (\partial_t^2+\partial_x^2+L(t))W=0.                         \tag{E1}
$$
Indeed $\partial_\rho^2+\rho^{-1}\partial_\rho$ conjugates to $\partial_t^2+1/(4\rho^2)$. This retains both circular curvature and all azimuthal modes.

For each integer $N\ge 1$ the actual field admits a finite expansion
$$
 W=\sum_{m=2}^N r^m P_m(\varphi,\theta,\log r)
       +O_{\rm ann}(r^{N+1/2}).                              \tag{E2}
$$
Here $P_m$ is even in $\varphi$, smooth in both angles up to and a little beyond the two limiting sides, polynomial in its last variable and complex valued. The remainder estimate holds for every fixed finite number of applications of $r\partial_r,\partial_\varphi,\partial_\theta$, on the true closed sector at positive radii, uniformly around the circle. The only possible new free amplitudes are one complex smooth periodic function at each
$$
 m=2,6,10,\ldots.
$$
Given all lower orders, the freedom at $m$ adds $c_m(\theta) r^m\cos(m\varphi)$ locally. Fix the other terms at such $m$ by setting their coefficient at $\varphi=0$, log degree zero, equal to zero. This is a normalization of local particular solutions. The physical choice of $c_m$ is unique.

Until the first nonzero obstruction all terms can be taken as ordinary homogeneous polynomials in $(t,x)$. The following algorithm includes the order of the first obstruction. Write $D_l$ for the known polynomial at degree $l$, with $D_0=D_1=0$. Set $L_j=[t^j]L(t)$. Form the unique even polynomial $D_m^*$ of degree $m$, zero at $x=0$, satisfying
$$
 \Delta_{t,x}D_m^*=-\sum_{j+l=m-2}t^j L_j D_l .              \tag{E3}
$$
Use the accumulated trace
$$
 T_m=[u^m]\left(D_m^*+\sum_{l<m}D_l\right)
       \bigg|_{(t,x)=((u+h)/\sqrt2,(u-h)/\sqrt2)}.           \tag{E4}
$$
For $\cos(m\pi/4)\ne0$ set $D_m=D_m^*-(T_m/\cos(m\pi/4))\Re(\xi^m)$. Here $\Re$ acts on the indicated monomial alone. For $m=2\bmod 4$ set $D_m=D_m^*+c_m\Re(\xi^m)$ and include the additional term
$$
 \frac{4T_m}{\pi\sin(m\pi/4)}
 r^m\{\log r\cos(m\varphi)-\varphi\sin(m\varphi)\}.          \tag{E5}
$$
If $T_m=0$, continue the polynomial algorithm. Otherwise higher terms use the logarithmic recurrence below. In particular, through the first such $m$,
$$
 c_m(\theta)=\lim_{t\downarrow0}t^{-m}
 \left(W(0,t,\theta)-\sum_{l<m}D_l(t,0,\theta)
 -\frac{4T_m}{\pi\sin(m\pi/4)}t^m\log t\right).              \tag{E6}
$$
The arguments on $W$ here are $(x,t,\theta)$. Changing the length inside the logarithm affects only the convention for the regular coefficient at and after that order.


## Uniform estimates and dependence


All estimates for a given finite truncation use only finitely many derivatives of the graph, a fixed local tube with $b$ bounded above and away from zero, uniform coordinate bounds and the $H^1$ norm of the field on a slightly larger tube in $E$. Norms for the field and for its expansion coefficients are linear bounds in that $H^1$ norm. They hold uniformly on bounded sets with these controls. One useful low regularity version is as follows.

For integer $j\ge0$, assume the graph has bounded continuous derivatives $\partial_u^i\partial_\theta^l$ for $0\le i\le6$ and $0\le l\le j+18$ with smooth graph as here. The two functions $c_2,c_6$ have bounded $H^{j+1}(S^1)$ norms with the preceding linear bound. If after the flattening below the field is an analytic family into $H^1$ and the graphs are analytic into this mixed space, both extracted coefficients are analytic into $H^{j+1}(S^1)$, hence into $C^j$. Analytic dependence means locally real analytic with Banach space parameters. This also works in the scaled variables $T=t/b,X=x/b$ with fixed tube, where the operator has $L(T)=b^2+(1+T)^{-2}(\partial_\theta^2+1/4)$ and the two center coefficients with logarithms measured in $T$ are $b^2c_2,b^6(c_6+A_6\log b)$ for $b>0$, where $A_6$ is the coefficient of $t^6\log t$ at the center (zero in the compatible case). Indeed $\log t=\log T+\log b$. At $b=0$ use the scaled equation and extract its coefficients directly with $\log T$. In this form a parameter $b$ can tend to zero provided the scaled equation, graph bounds, (scaled) fixed first five coefficients with their continuous $b=0$ values, and field bounds persist. No physical scattering statement at zero frequency is required.

More generally, for $N\ge6$, graph bounds in $C_u^N C_\theta^{j+2N+6}$ (all the indicated mixed derivatives) give the same conclusions for every extracted coefficient through order $N$. This includes the log degree zero free coefficients even in the presence of lower logarithms. The graph jets beyond order one need not be fixed for this estimate. The analytic dependence requires the $H^1$ pullback in the actual collar chart used below. The remainder estimate at this regularity is in scaled transverse $H^2$ with $H^{j+1}$ angular regularity.

## Proof of the expansion

### Flattening and strip estimates

Set
$$
 u=U+h(A,\theta),\qquad a=A+h(U,\theta),\qquad U,A>0.
$$
This map is a diffeomorphism in a uniform collar. Its transverse Jacobian is the identity plus $O(R)$, $R=(U^2+A^2)^{1/2}$. For example the difference $a-h(u,\theta)$ is $A+O(A^2)$, and the other difference is $U+O(U^2)$. Reflection swaps $U,A$. Set
$$
 ((U+A)+i(U-A))/\sqrt2=R e^{i\psi},\qquad
 w=-\log R,\qquad |\psi|<\pi/4.
$$
Write $\widetilde W$ for the pullback. In these variables the PDE takes the form
$$
 (\partial_w^2+\partial_\psi^2)\widetilde W
       ={\cal E}\widetilde W .                              \tag{E9}
$$
The operator on the right has order at most two in $w,\psi,\theta$, with coefficients $O(e^{-w})$. To see this, multiply the flattened nondivergence equation by $R^2$. Transverse second derivative errors have coefficients $O(R)$ before scaling, mixed and pure $\theta$ coefficients are bounded, and first derivative coefficients are bounded. Each transverse derivative costs $R^{-1}$ in passing to $w,\psi$, while $R^2\Delta_{U,A}=\partial_w^2+\partial_\psi^2$. The coefficient bounds hold also after any fixed number of scaled derivatives in the smooth setting and for $\partial_\theta^l$, $l\le j+2N+4$, in the finite version. A pulled back inhomogeneity in (E1) is multiplied by $R^2$.

Here are details of the initial regularity estimates used in (E9).

1. In the Cartesian variables $U,A,\theta$, use the divergence form obtained by changing variables in (E1) in its weak form. Its principal matrix is uniformly positive, the Jacobian and its inverse are bounded, and all lower terms are bounded. Interior cutoffs can meet both faces because the Dirichlet data are zero. For nested smaller collars one obtains
$$
 \|\partial_\theta^l\widetilde W\|_{H^1}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}.   \tag{E10}
$$
Indeed apply one periodic difference quotient to the equation for the derivative of order $l-1$. The coefficient differences in commutators through order $l$ are bounded, multiplying gradients or values of lower derivatives. For terms already containing a coefficient derivative, a new quotient on the field uses at most order $l-1$ in $H^1$. Test by the new quotient times a squared radial cutoff, conjugating the quotient. Ellipticity and Cauchy's inequality absorb half the localized gradient energy. The remaining $L^2$ norm of that quotient is bounded by the previous $H^1$ norm. Taking weak limits gives (E10), including the zero traces. This uses at most $l+1$ angular derivatives of $h$ and proves (E10) through $l=j+2N+5$ in the finite version. The same estimate holds on small complex parameter balls by taking real parts, since accretivity persists there.

2. The transverse energy in (E10) becomes the integral of the squared $w,\psi$ derivatives in $dw\,d\psi\,d\theta$. Poincaré in $\psi$ supplies the unweighted $L^2$ norm of the field. We use $H^d_\perp H^l_\theta$ on strips of length one in $w$, with $d$ derivatives in $(w,\psi)$, $l$ in $\theta$, and mixed derivatives included. On each strip far enough down the collar,
$$
 \|\widetilde W\|_{H^2_\perp H^l_\theta}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}
       \qquad(0\le l\le j+2N+3) .                           \tag{E11}
$$
For clarity, isolate the divergence operator in the two transverse variables on a strip enlarged by a fixed amount. It is uniformly elliptic with bounded Lipschitz coefficients. Mixed terms, pure angular terms and first order terms are in $L^2$ by step 1 after expanding derivatives. One can obtain the divergence form directly on each strip by writing transverse second derivatives of (E9) in divergence form and transferring first derivatives to the right. For almost every $\theta$ the transverse Dirichlet equation then holds weakly. A local estimate on the strip follows by taking a $w$ difference quotient and testing with the negative backward quotient of the cutoff-squared times that quotient. The source pairs with an $L^2$ function bounded by a constant times the localized gradient of the quotient plus the old $H^1$ norm. The matrix commutator is bounded by its Lipschitz constant times this same expression times the old gradient norm. Absorption bounds $\partial_w\nabla_\perp\widetilde W$, and the equation with nonzero $\partial_\psi^2$ coefficient supplies the last second derivative. Integrate in $\theta$. For $l>0$ repeat on the differentiated equation by induction in $l$, using the just established transverse second derivatives at lower orders in all commutators. At most $l+2$ angular derivatives from step 1 are used. In the smooth case the argument gives all higher transverse derivatives as well. Specifically, differentiate tangentially in $w$, use the same estimate with differentiated source, and solve for derivatives with two or more $\psi$ factors successively from the equation. For the mixed terms it suffices to have lower transverse order with additional angular derivatives, known by induction for every angular order. Use nested strips of fixed enlarged width at each finite step.

These proofs also give the usual constant-coefficient strip estimate used below, with a bound in $H^2_\perp H^l_\theta$ by the $L^2_\perp H^l_\theta$ norms of the solution and source on a larger strip, for zero face traces. In this case a cutoff energy test first controls the transverse $H^1$ norm. All angular derivatives commute. The proof by differentiation works for higher transverse regularity with corresponding source bounds.

### Extraction on the straight strip

Let $v$ be even, zero on the two faces, with finite unweighted strip energy and $L^2$ norm on a half-strip $w>w_0$. Suppose
$$
 (\partial_w^2+\partial_\psi^2)v=F,\qquad
 \|F\|_{L^2_\perp H^l_\theta([w,w+1])}=O(e^{-\delta w})
$$
for $\delta>0$ different from all $\nu=2+4p$, $p=0,1,\ldots$. Then after moving $w_0$ in a fixed amount,
$$
 v=\sum_{\nu<\delta} e^{-\nu w}d_\nu(\theta)\cos(\nu\psi)
                       +O(e^{-\delta w})                     \tag{E12}
$$
in $H^2_\perp H^l_\theta$ on unit strips. We assume the angular regularity through $l$ in the energy bound as obtained above. The coefficient norms are controlled by the source bound and the energy near $w_0$.

Indeed the normalized cosines are the even Dirichlet basis. For frequency $\nu$ take the particular solution
$$
 -\frac1{2\nu}\int_{w_0}^\infty
      e^{-\nu|w-\lambda|} F_\nu(\lambda,\theta)\,d\lambda.
$$
The complementary growing solution is excluded by square integrability. For $\nu<\delta$, extract the multiple of $e^{-\nu w}$ obtained by integrating $e^{\nu\lambda}F_\nu$ all the way to infinity in the past part. Both remaining tails are $O(e^{-\delta w})$ by Cauchy on unit intervals and a convergent geometric sum. For the frequencies above $\delta$ use the operator norm bound $C e^{-\nu_*|w-\lambda|}$ on their joint convolution kernel with $\nu_*=\min\{\nu>\delta\}$. This gives the same remainder bound at once in $L^2_\psi H^l_\theta$. The decaying homogeneous terms have coefficients controlled at an initial section by the $H^1$ strip bound and the particular solution there. The high homogeneous terms therefore decay at least as fast as $e^{-\nu_* w}$ up to an initial shift. Apply the preceding constant-coefficient estimate to the remainder. Higher regularity follows with analogous source bounds. This argument is linear and continuous in the indicated norms.

### Physical rather than flattened coefficients

Write $q_0=\log r$ for the formal log variable in this paragraph. Assume degrees below $m$ have been found. Compute the uncancelled coefficient $F_{m-2}(\varphi,\theta,q_0)$ of degree $m-2$ in the left side of (E1), and the coefficient $G_m(\theta,\log u)$ of degree $m$ in the positive face trace, using all known terms. Reflection gives the same trace coefficient on the other face. We need a polynomial in $q_0$ satisfying
$$
 \{(\partial_{q_0}+m)^2+\partial_\varphi^2\}P_m=-F_{m-2},
 \qquad P_m(\pm\pi/4,\theta,q_0)=-G_m(\theta,q_0).
                                                               \tag{E13}
$$
Indeed on that graph $r/u=1+O(u^2)$ and $\varphi-\pi/4=O(u)$. Subtract the constant-in-$\varphi$ lift of the boundary values. On the orthogonal complement of the possible Dirichlet kernel, start with the highest log coefficient and invert $\partial_\varphi^2+m^2$ with zero boundary values and even symmetry, then proceed downwards. When a kernel is present, the projected equation is instead $(2m\partial_{q_0}+\partial_{q_0}^2)p=f$ on polynomials. For $m>0$ this is surjective with the constant free, as follows by integrating once and triangular inversion of $2m+\partial_{q_0}$. The solutions extend smoothly a little past both endpoints by the ordinary differential equation. In fact their angular factors are analytic in $\varphi$ on a common neighborhood for any fixed finite truncation by induction in (E13). They are finite sums of fixed analytic angular factors times functions of $\theta$ and powers of $q_0$. Choose the free constant initially by the zero center convention above.

If the lower terms are polynomials in $(t,x)$, (E3) is solved by determining successively the $x^2,x^4,\ldots$ coefficients, so the polynomial exists uniquely. The missing even harmonic is a multiple of $\Re(\xi^m)$, with trace coefficient $\cos(m\pi/4)$. The expression inside (E5) including $r^m$ is harmonic by differentiation of $r^\lambda\cos(\lambda\varphi)$ in $\lambda$ at $\lambda=m$. Its trace coefficient is $-(\pi/4)\sin(m\pi/4)$ at the resonant degree. This proves the stated formulas for the particular terms and their signs.

It remains to prove that this construction actually expands $\widetilde W$. For $m=0$ apply (E12) with $\delta=1/2$ to (E9) using (E11). There is no term to extract and the remainder is $O(R^{1/2})$. For $m=1$ the same argument gives $O(R^{3/2})$. Suppose after order $m-1$ the remainder is $O(R^{m-1/2})$ in the strip norms. Subtract the pulled back particular solution $r^mP_m$ in (E13) as well. Call the resulting remainder $v_*$. It still has this last bound. The scaled equation (E9) for $v_*$ has right side
$$
 {\cal E}v_*+O(R^{m+1}(1+|\log R|)^K)
             =O(R^{m+1/2})                                  \tag{E14}
$$
in the source norms, for a finite $K$. The first equality follows by cancellation of the physical equation through degree $m-2$ before pulling back and multiplying by $R^2$. The two traces of $v_*$ coincide and are $O(R^{m+1}(1+|\log R|)^K)$ with their scaled derivatives. Subtract this exact trace extended constantly in $\psi$. The lifted function and its two transverse derivatives have the latter bound, so the new zero-trace equation still has source $O(R^{m+1/2})$.

Apply (E12) at $\delta=m+1/2$. No terms with $\nu<m$ can occur, by the old remainder bound. For $\nu=m$ the extracted term is
$$
 d_m R^m\cos(m\psi)=d_m r^m\cos(m\varphi)+O(R^{m+1}).
$$
Thus we obtain exactly the allowed free term, including its true physical normalization. The lift and this replacement error enter the remainder. This proves the induction. In the smooth setting one can use arbitrary finite orders of strip estimates in this induction, since the indicated smooth source bounds follow from the preceding remainder estimates with two more derivatives. Sobolev embedding on fixed-width strips and the uniform changes of variables yield (E2) in the stated pointwise sense.

For the finite version keep $H^2_\perp H^{l_m}_\theta$ after step $m$, with $l_m=j+2N+1-2m$. The loss of two angular derivatives in (E14) is covered by the preceding bound, starting from (E11). In (E13) the source uses physical terms of degrees at most $m-2$, with two angular derivatives. The trace uses terms through $m-1$, without angular derivatives. Hence the particular solution still has at least $l_m+2$ angular derivatives before (E14). The trace remainders use at most the Taylor polynomial of $h$ through degree $N-1$. Indeed the first nonzero field degree is at least two. Replacing $h$ by that polynomial in the face trace creates an error $O(R^{N+1}(1+|\log R|)^K)$ since the wall derivative of each field term starts at degree at least one up to log factors. The same bound holds under up to two applications of $R\partial_R$, by Taylor's estimate for $h$ and its first two derivatives. This proves all claimed finite bounds. For the center limits, the $H^2_\perp$ bound gives transverse point evaluation on a strip into the indicated angular Sobolev space.

For analytic families, complexify locally in the parameter. The equation in the fixed chart, its zero traces and reflection continue as identities from the real family. The estimates above persist on a sufficiently small ball with uniform coefficient bounds and accretivity. For complex graphs the substitutions for $r/R$, $\log(r/R)$ and $\varphi-\psi$ are interpreted by the local analytic formulas near $1,0,0$ respectively, with the square root of the sum of squares in the complexified real coordinates. The harmonic polynomial convention uses $(\xi^m+(t-ix)^m)/2$. The analytic angular extensions just proved make all finite substitutions valid on a sufficiently small collar. The residual identities persist there, or follow directly by the same chain rules. Thus the extracted coefficients are locally bounded in the stated norms also for complex parameters.

Here is one explicit analytic extraction argument. After the lower degrees and the particular term have been subtracted, project the pullback onto $\cos(m\psi)$ at resonant $m$, multiply by $e^{mw}$ and average over a unit strip going to infinity, dividing by the squared angular basis norm. The averages converge to $d_m$ uniformly on the parameter ball with error $O(e^{-w/2})$ in $H^{l_m}_\theta$. For each fixed strip they are holomorphic into $L^2_\theta$ by the $H^1$ family hypothesis and induction. Their limit is holomorphic into $L^2_\theta$ and locally bounded into $H^{l_m}_\theta$. This gives holomorphy into the latter space too. Indeed apply the one-variable Cauchy estimates along every parameter line to finite Fourier projections, in the stronger norm, then pass to the supremum of the projections. The Taylor coefficients have the same bounds in the stronger norm and are continuous homogeneous polynomials by polarization. The series converges there on each smaller ball. This proves the assertion.



### Plan

Work with two independent complex characteristic coordinates. The real analytic side of the wedge becomes a relation between these coordinates with linear part a quarter-turn. A double integral propagates one-variable holomorphic data through the turn. We control two angular derivatives at each iteration, including the term from angular dependence of the side. This gives bounded continuation for a number of turns growing at least quadratically in the logarithm of inverse radius. If the physical expansion has no logarithms, its one-turn difference is both flat and subject to a half-plane uniqueness principle. This yields single-valuedness and convergence.

## 1. Analytic strip estimates uniform at the edge

Put
$$
 z_1=t+ix,\qquad z_2=t-ix .
$$
Here $z_1,z_2$ are independent complex variables with the real transverse plane given by $z_2=\bar z_1$. Write
$$
 S(\gamma,L,r_*)=\{0<|z|<r_*,\ |\arg z-\gamma|<L\}
$$
on a chosen argument sheet with $L<\pi/2$, so the plane image is convex. Angular strips in the complex variable $\theta$ are periodic and denoted by $\Theta_d=\{|\Im\theta|<d\}$. Each narrowing of a strip or angular sector below uses a strictly positive margin.

On a slightly enlarged *real* sector $|\varphi|<\pi/4+\epsilon$ at small positive radii, $W$ continues as a solution and has a bounded holomorphic extension in $\theta\in\Theta_d$, with
$$
                    |W|+r|\nabla_{t,x}W|\le C .               \tag{A1}
$$
The enlargement and $d>0$ are uniform in radius. We prove these bounds since ordinary analytic regularity on compact subsets away from the corner does not by itself give (A1).

Flatten as in Theorem E by $u=U+h(A,\theta)$, $a=A+h(U,\theta)$. Write $V=\widetilde W$ for the pullback. Work first in the straight tube in $(U,A,\theta)$, $U,A>0$. The weak equation is in divergence form with uniformly elliptic analytic principal matrix and analytic potential. Their derivatives of order $l$ are bounded by $K^{l+1}l!$ on a smaller fixed tube. For a fixed integer $n\ge1$ take $n+1$ nested tubes of radii decreasing in equal steps from a small radius to half that radius. Put $B_j=\|\partial_\theta^j V\|_{H^1}$ on tube $j$, $0\le j\le n$.

The differentiated cutoff energy estimate gives, for $j\ge1$,
$$
 B_j\le C n B_{j-1}
       + C\sum_{l=1}^j {j\choose l} K^{l+1} l! B_{j-l}.       \tag{A2}
$$
Indeed the $L^2$ norm at level $j$ on tube $j-1$ is bounded by $B_{j-1}$. The cutoff derivative costs $Cn$. When a differentiated matrix term pairs with the gradient of the test function, the norm of that gradient is controlled by the localized new gradient norm plus $Cn B_{j-1}$. Absorb the former by Cauchy's inequality and ellipticity. Differentiated potential terms obey the same bound. The zero traces permit tests up to the faces. All finite differentiations are justified by the difference quotient proof of (E10). Since $\binom jl l!\le n^l$, induction with a large fixed $C_1$ gives $B_j\le B_0(C_1 n)^j$. On the fixed innermost tube this gives analytic size $C^{j+1}j!$ by taking $n=j$.

Next use the strip variables $(w,\psi,\theta)$ of Theorem E about any sufficiently large $w=w_0$. Write $r_*=e^{-w_0}$ in this paragraph. On $|w-w_0|<2$ the weak form has uniformly elliptic principal part in the weighted gradient
$$
                \nabla_*=(\partial_w,\partial_\psi,r_*\partial_\theta).
$$
The coefficients and potential in this form have uniform analytic-size bounds in the **unweighted** variables. Indeed the volume factor in the real transverse change is $e^{-2w}$, the transverse gradient contributes $e^w$ times an orthogonal matrix, and $e^{-w}/r_*$ is bounded above and below with uniform analytic bounds on the strips. The original analytic matrix is evaluated on the scaled transverse sector. For $\partial_\theta^j V$ the weighted gradient bound follows from the Cartesian energy bound. The $L^2$ estimate follows by Poincaré in $\psi$.

Repeat the cutoff argument on nested strips decreasing in half-width from 2 to 1 for $\partial_w^i\partial_\theta^j V$ with $i+j\le n$, in the norm of the value and weighted gradient. For $i>0$ the $L^2$ norm used at the preceding step is controlled by the $w$ component of the preceding weighted gradient. The commutators satisfy the same sum as (A2) with $i+j$ in place of $j$ by the binomial formula. For $i=0$ the uniform estimates have already been obtained. Thus the norms are at most $C(C_2 n)^{i+j}$. They include one unweighted $\psi$ derivative. Smoothness on each fixed strip has been established in Theorem E.

To recover all remaining derivatives write the equation as
$$
 \partial_\psi^2 V=\sum_{|\alpha|\le2,\ \alpha_\psi\le1}
                      a_\alpha\,\partial^\alpha V .
$$
The uniform analytic bounds on $a_\alpha$ follow from those of the coefficients, the lower bound on the pure $\psi$ coefficient and $r_*\le1$. The $L^2$ estimates on the inner strip for total order $k\le n$ and $\psi$ order $p$ are at most $C(C_3 n)^k D^p$. Indeed use induction in $p$ starting with $p\le1$. If $l$ derivatives hit a coefficient on the right, the field has order at most $k-l$ and $\psi$ order at most $p-1$. The binomial sum times the analytic derivative bound is at most $K_1(K_1 n)^l$. First choose $C_3$ large enough to sum the geometric series and then $D$ to absorb the resulting constant. Taking $n=k$ and allowing two additional orders for Sobolev embedding gives pointwise analytic-size bounds up to both sides, uniform in $w_0$.

The Taylor series in strip coordinates therefore give uniform neighborhoods across the straight faces. To return to physical variables, the inverse flattening divided by the physical radius differs from the identity in the transverse unit variables by $O(r)$ with uniform analytic bounds. This follows from the analytic implicit function theorem at $r=0$ after dividing by $r$, since $h=O(u^2)$. The changes in the logarithmic radius and angle are also analytic and $O(r)$. The extensions therefore agree on overlaps and give (A1). The equation persists by analyticity.

## 2. The characteristic function of the true field

There is a bounded holomorphic function $\mathcal W(z_1,z_2,\theta)$ on
$$
 S_0\times S_0\times\Theta_{d_0},\qquad
 S_0=S(0,L_0,r_0),\qquad \pi/4<L_0<\pi/2 ,                    \tag{A3}
$$
for sufficiently small $L_0-\pi/4,d_0,r_0>0$. It coincides on the real slice with the continuation in (A1), is symmetric in $z_1,z_2$ and has characteristic values
$$
 \mathcal W(z,0,\theta)=\mathcal W(0,z,\theta)=f(z,\theta),
                     \qquad f(0,\theta)=0 .
$$
At this stage the values at zero mean limits on smaller sectors and strips. We give the construction.

Expand (A1) in angular Fourier modes $\ell\in\mathbb Z$. In the enlarged real sector the coefficient $W_\ell$ obeys
$$
 \partial_{z_1}\partial_{z_2}W_\ell+q_\ell(z_1,z_2) W_\ell=0,
 \quad q_\ell(z_1,z_2)=\tfrac14
  \left(1+\frac{1/4-\ell^2}{(b+(z_1+z_2)/2)^2}\right).        \tag{A4}
$$
Here on the real slice the two derivatives are Wirtinger derivatives. The bound for $|W_\ell|+r|\nabla W_\ell|$ is $C e^{-c|\ell|}$ by the uniform strip. On the central real ray $z_1=z_2=r$ it is also $O(r^2)$ by Theorem E uniformly in $\ell$, so there it is at most $Cr e^{-c|\ell|/2}$.

For $\alpha,\beta\in S_0$ let $R(z_1,z_2;\alpha,\beta)$ solve (A4) with characteristic data $R(\alpha,z_2)=R(z_1,\beta)=1$. It is obtained by successive substitution in
$$
 R=1-\int_\alpha^{z_1}\int_\beta^{z_2} q_\ell R .
$$
The $j$th iterated term at radii at most $s$ is bounded by $(C(1+|\ell|)^2s^2)^j/(j!)^2$ by integration along segments. Hence $|R|\le e^{C(1+|\ell|)s}$, and $|\partial_{z_i} R|\le Cs(1+|\ell|)^2 e^{C(1+|\ell|)s}$ by the integral equation. The series is holomorphic in all four variables in a small polydisk.

Put $P=(\bar\beta,\beta)$, $Q=(\alpha,\bar\alpha)$. On the real slice define
$$
 \mathcal W_\ell(\alpha,\beta)=
 \tfrac12\{W_\ell(P)+W_\ell(Q)\}
 +\tfrac12\int_P^Q
 \{(R\,\partial_{z_1}W_\ell-W_\ell\,\partial_{z_1}R)\,dz_1
  -(R\,\partial_{z_2}W_\ell-W_\ell\,\partial_{z_2}R)\,dz_2\}.  \tag{A5}
$$
The integration path lies on the real slice in the sector. The one-form is closed by (A4), so the integral is path independent. Differentiation in $\bar\alpha$ gives zero since the endpoint contribution cancels the derivative of $W_\ell(Q)$ using $R=1$ and $\partial_{z_2}R=0$ at $Q$. The $\bar\beta$ cancellation uses the other characteristic at $P$. This proves holomorphy. Equality with $W_\ell$ when $\beta=\bar\alpha$ implies the complex PDE by uniqueness on the totally real slice, or directly by equating Taylor coefficients there. The same argument gives symmetry from $M$ evenness.

For estimates take angular arcs at the endpoint radii joining each to the positive axis and the central ray in between. The arcs have lengths $O(r)$ at their respective radii and the preceding improved estimate controls the radial integral. Equations (A4)–(A5) thus give $|\mathcal W_\ell|\le C e^{-c_1|\ell|}$ on taking $r_0$ smaller, with $c_1>0$. Along the central ray the endpoint value of (A5) at $\beta=0$ exists by the improved estimate and smooth dependence of $R$ on the endpoints. The corresponding data on both axes agree. Their common value tends to zero as $\alpha\downarrow0$ there. Summing the Fourier series gives the claimed holomorphic function and the limits along the positive real axis.

For nonradial limits, the functions $W_\ell$ and $r\nabla W_\ell$ at each fixed mode tend to zero on every closed angular subsector of the enlarged real sector. This follows by scaling $r$ on annuli and using the uniform analytic estimates of §1. Every subsequential limit in scaled variables is analytic, and zero on the interior real wedge by Theorem E. Therefore any arc joining a small endpoint to the central ray contributes $o(1)$ in (A5) at that mode. The exponential majorant permits summation on smaller angular strips. This proves the stated limits at zero.

Write
$$
 \mathcal L(z_1,z_2)
   =\tfrac14\left(1+\frac{\partial_\theta^2+1/4}
                               {(b+(z_1+z_2)/2)^2}\right).
$$
In particular $\mathcal W$ is the solution of the Goursat equation
$$
 \mathcal W(z_1,z_2)
   = f(z_1)+f(z_2)-
       \int_0^{z_1}\int_0^{z_2}\mathcal L(s,t)\mathcal W(s,t)
                            \,dt\,ds .                         \tag{A6}
$$
Here the angular argument is suppressed. Integrate (A4) with the just established limits to obtain this formula. Conversely, for bounded holomorphic $f$ on a sector times a strip, tending to zero at the vertex on smaller sets, (A6) defines the symmetric solution on the sector product after a small strip loss if the radius is sufficiently small. The Fourier construction for each mode has the same denominator $(j!)^2$ as for $R$. If the strip is narrowed by $\delta$, a radius $r_0\le c\delta$ suffices for summation on the narrower strip by the exponential bound. Uniqueness follows for each mode by iteration of the homogeneous integral equation. This construction also works in a full disk for holomorphic data at zero. Only the characteristic data, and not the norms of these reconstructed two-variable solutions, will be iterated.

## 3. The exact quarter-turn

Complexify the positive wall by
$$
 z=e^{i\pi/4}(u-ih(u,\theta)),\qquad
 g(z,\theta)=e^{-i\pi/4}(u+ih(u,\theta)).
$$
It is analytic with $g(z,\theta)=-iz+O(z^2)$. The inverse in $z$ is also analytic uniformly on a fixed disk and fixed angular strip. On smaller disks and strips
$$
 g_z\ne0,\qquad
 g_\theta/g_z=O(z^2),\qquad
 g^{-1}(\zeta,\theta)=i\zeta+O(\zeta^2).                     \tag{A7}
$$
The inverse corresponds to the reflected face by symmetry. The Dirichlet equality gives
$$
                \mathcal W(z,g(z,\theta),\theta)=0            \tag{A8}
$$
near the ray $\arg z=\pi/4$. Indeed both arguments are inside $S_0$ in a fixed angular band about that ray at small radius. For real $\theta$ the holomorphic function in $z$ is zero on the real parameter curve of the face. Continue first in $z$, then in $\theta$. This uses no presupposition about a buried wall.

We describe one rotation to the sector centered a quarter-turn clockwise. Let $S=S(\gamma,L,r_*)$ have $L$ in a fixed closed subinterval of $(\pi/4,\pi/2)$ containing all widths to be used. Suppose the bounded data $f$ are known on $S\times\Theta_d$, and their (A6) solution satisfies (A8) on the overlap about $\arg z=\gamma+\pi/4$. Take
$$
 Y(z,w,\theta)=\mathcal W(z,g(w,\theta),\theta)
$$
where both arguments are initially defined. At fixed second physical argument the angular derivative becomes
$$
       D_\theta=\partial_\theta-\frac{g_\theta(w,\theta)}
                                       {g_w(w,\theta)}\partial_w .
$$
Consequently
$$
 Y_{zw}=-\mathcal P(z,w) Y,\qquad
 \mathcal P(z,w)=\frac{g_w(w,\theta)}4
 \left(1+\frac{D_\theta^2+1/4}{(b+(z+g(w,\theta))/2)^2}\right).
$$
The fraction denotes multiplication by the reciprocal after applying the numerator. We have $Y(z,0)=f(z)$ and $Y(w,w)=0$ for $w$ in the overlap band. Integrating over the two independent segments gives
$$
 Y(z,w)=f(z)-f(w)+\mathcal K Y(z,w),\qquad
 \mathcal K Y(z,w)=-\int_0^w\int_w^z
                     \mathcal P(s,t)Y(s,t)\,ds\,dt .           \tag{A9}
$$
For $w$ in a slightly narrower overlap band, $g(t,\theta)$ stays in $S$ for the entire radial segment to $w$ by (A7). The lower bound on the $s$ integral is the **outer parameter $w$**, independent of $t$.

### Estimate for the integral operator

A narrowing by $\delta$ means decreasing the sector half-width and strip half-width by $\delta$ and multiplying the radial bound by $1-\delta$, where $0<\delta<\delta_0$ is small. Constants in what follows are uniform for all the rotated sectors. If $F$ is bounded holomorphic on $S\times S\times\Theta_d$, write $D(z,w)=|w|+|z-w|$. On a narrowing by $\delta$,
$$
 |\mathcal K^j F(z,w,\theta)|
 \le \|F\|_\infty
       \frac{(C j^2/\delta^2)^j}{(j!)^2}
                   |w|^j D(z,w)^j,\qquad j\ge1 .              \tag{A10}
$$
To see this, take $j$ successive intermediate domains with losses $\delta/j$ in the angular widths and $\delta r_*/j$ in the radius at each step. On the smaller domain Cauchy circles in $t$ of radius $c\delta |t|/j$ and in $\theta$ of radius $c\delta/j$ fit inside the preceding one. If $|t' - t|\le c\delta |t|/j$, then
$$
 |t'|\le(1+c\delta/j)|t|,\qquad
 D(s,t')\le(1+2c\delta/j) D(s,t).
$$
Thus the previous weight $|t|^l D(s,t)^l$ for $0\le l<j$ grows by at most a uniform factor on these circles. By (A7), in the expansion of $D_\theta^2$ the coefficients multiplying $\partial_t,\partial_t\partial_\theta$ are $O(|t|^2)$ and that multiplying $\partial_t^2$ is $O(|t|^4)$. All other coefficients are bounded. The resulting derivative cost of $\mathcal P$ is at most $C j^2/\delta^2$ times the previous weighted bound. The segments lie in the convex sector, and on them
$$
 D(s,t)=|t|+|s-t|
       \le |w|+|s-w|.
$$
The $t$ integration of $|t|^l$ gives $|w|^{l+1}/(l+1)$ and the $s$ integration of $(|w|+|s-w|)^l$ is at most $D(z,w)^{l+1}/(l+1)$. This proves (A10). Integrals touching zero are understood by a limit. Local uniform convergence there follows from the same bounds, and holomorphy follows by parameterizing the segments on fixed real intervals. The estimate uses both factorials. A one-variable Volterra estimate with a single factorial would not pay for the angular derivative.

Since $D\le3r_*$, the bound in (A10) is at most $\|F\|_\infty(C_4 r_*^2/\delta^2)^j$. For $r_*\le c_4\delta$ with sufficiently small $c_4$, the series
$$
 Y=\sum_{j\ge0}\mathcal K^j(f(z)-f(w))                         \tag{A11}
$$
defines a solution on the narrowed sector product, by local uniform convergence also of derivatives on smaller sets. Cauchy bounds on $t$ with radius proportional to $|t|$ and (A7) justify taking the operator through the sum even at the integrable endpoint. The limit $Y(0,w)$ exists. For each term its integrals admit that limit by the same bounds, and the zeroth term has it since $f(0)=0$. This gives the crucial estimate
$$
 |Y(0,w)+f(w)|\le C_5(r_*/\delta)^2\|f\|_\infty .              \tag{A12}
$$
The same proof with the radius restricted to a fixed multiple of $|w|$ shows the error is $O(|w|^2)$ on smaller sets for a fixed loss. In particular $Y(0,w)$ tends to zero at the vertex. For a bounded solution of (A9) on a product with the second variable restricted to a subband, the same estimate (A10) applies to the remainder after iteration on a narrower subband. Indeed the $t$ variable stays in that band and the $s$ variable stays in the full first sector. Hence (A11) agrees with the original solution wherever (A9) was obtained, initially on a narrower overlap band.

### Gluing and iteration

Choose the next sector $S'$ centered at $\gamma-\pi/2$, with slightly smaller radius and half-width. Define
$$
 f_{\rm new}(\zeta,\theta)
       =Y(0,g^{-1}(\zeta,\theta),\theta),\qquad \zeta\in S'.    \tag{A13}
$$
Here the inverse uses the argument sheet shifted by $+\pi/2$. The inclusion of $g^{-1}(S')$ in the narrowed old sector is assured by (A7) with an extra narrowing by $\delta$ if $r_*/\delta$ is small. The agreement on the overlap just proved gives $f_{\rm new}=f$ near the middle of $S\cap S'$, hence on the full common sector by the identity theorem. The next (A6) solution $\mathcal W_{\rm new}$ again satisfies (A8) near the upper overlap ray of $S'$.

We spell out that last step to avoid assuming a boundary identity on a new sheet. For $z,\zeta$ both in the common sector, the two (A6) solutions agree by identical characteristic values and the radial integral equation. On a smaller open portion there, $Y(z,g^{-1}(\zeta))$ also agrees with them by (A9)–(A11). For $z$ in the common sector the identity
$$
             \mathcal W_{\rm new}(z,\zeta)=Y(z,g^{-1}(\zeta))
$$
therefore continues in $\zeta$ over $S'$. In this assertion one uses $z$ in the narrowed old sector as well, so it lies in the domain of (A11). In particular for $z$ near the ray $\gamma-\pi/4$ and $\zeta=g(z)$, it gives zero by the diagonal condition in (A9). Equality on a uniform band about this ray follows by holomorphy since both arguments are interior by the fixed half-width margin over $\pi/4$. The argument holds first at each real $\theta$ and then on the smaller strip by the identity theorem. This proves the required input for the next turn. Counterclockwise turns follow by the same proof with $g^{-1}$ using the symmetry of the original $\mathcal W$.

For clarity on the domain losses, keep $L-\pi/4$ and $d$ bounded below by positive constants. One may use a fixed overlap band of half-width less than one fourth of the lower bound on $L-\pi/4$ and take $\delta$ less than one tenth of that band width. Reconstruction (A6) uses one strip loss $\delta$. Formula (A11) and comparison in the overlap use another narrowing by $\delta$ on that strip and sector or subband. The inverse substitution in (A13) and the next (A6) solution can use two further losses. Taking the next bounds $L-8\delta,d-8\delta,(1-8\delta)r_*$ leaves room for all these restrictions, provided $r_*/\delta$ is sufficiently small. In the comparison for $z$ one uses the interior part of the old sector containing the ray $\gamma-\pi/4$. It need not contain all points in the new sector. The next band is recovered anew as above. Only (A12) enters the bound propagated from one sector to the next. Thus it grows by at most the factor
$$
                       1+C_5(r_*/\delta)^2 .                 \tag{A14}
$$

For any positive integer $P$ use $\delta=\delta_1/P$ with $\delta_1$ sufficiently small and initial radius $r_*=r_1 P^{-2}$ with fixed small $r_1$. The losses through $P$ turns preserve a fixed positive strip, a half-width strictly larger than $\pi/4$ and a radius at least $r_*/2$. The product of the factors in (A14) is bounded independently of $P$. The two directions of continuation with increasing $P$ agree by uniqueness on shared sectors on the argument covering, since they start with the same $f$ and each successive overlap has interior. Consequently the lift
$$
      F(\lambda,\theta)=f(e^{-\lambda},\theta),
                 \quad \arg z=-\Im\lambda
$$
continues boundedly, on a fixed strip in $\theta$, to a domain including
$$
           \Re\lambda>D(1+\sqrt{|\Im\lambda|})                  \tag{A15}
$$
for some $D$. Indeed one can take $P$ of size $2+2|\Im\lambda|/\pi$, for which the required lower bound on $\Re\lambda$ from $r_*/2$ is only a constant plus $2\log P$. No single-valuedness in $z$ is used in this construction.

## 4. What absence of logarithms gives

Assume now that all the physical obstructions vanish. Write the resulting formal series from Theorem E as $\mathscr W(z_1,z_2,\theta)$, in homogeneous polynomials after the complex linear change of variables. Its formal characteristic series is $\mathscr f(z,\theta)=\mathscr W(z,0,\theta)$. We have the formal identities
$$
 \partial_{z_1}\partial_{z_2}\mathscr W=-\mathcal L\mathscr W,
 \qquad \mathscr W(z,g(z,\theta),\theta)=0 .                  \tag{A16}
$$
The second follows by analytic inversion of the wall parameter in its vanishing trace series. The corresponding equation with $g^{-1}$ follows from symmetry.

Each finite list of coefficients is holomorphic on some angular strip, possibly depending on the list. Indeed replace the graph and the flattened solution by their angular translates by a real parameter. The graph translates are analytic in every finite mixed norm. The Cartesian bound (A2) makes the translates of the pulled back solution analytic in $H^1$ on a smaller tube, by the Taylor remainder estimate for translations. Theorem E applied to this family shows that all coefficients through any prescribed finite order have analytic translates with values in $C^0(S^1)$. Evaluating at fixed real angles gives the claimed angular analyticity.

On any closed subsector strictly inside $|\arg z|<\pi/4$, $f$ has the pure-power asymptotic expansion $\mathscr f$ to arbitrary finite order, uniformly on a sufficiently small angular strip for that order. Here are details of the passage from the real slice. For an integer $n\ge2$ solve (A6) in a full disk with data the polynomial $\mathscr f_{\le n}$. The coefficient analyticity and the last assertion of §2 give an actual holomorphic solution there. By (A16) its Taylor polynomial through order $n$ agrees with $\mathscr W_{\le n}$, since the mixed coefficients are fixed recursively by integration and the two axis values. Subtract its real slice from $W$. For the difference of each Fourier mode, the value and radius times its first derivative are bounded both by $C_n r^{n+1/2}$ on the closed interior subsector by (E2), and by $C_n e^{-c_n|\ell|}$ there by (A1) and analyticity of the subtracted solution. Thus they are bounded by
$$
                 C_n r^{n/2+1/4} e^{-c_n|\ell|/2}.
$$
Apply (A5) to this difference with $\beta=0$ using just the ray to $\alpha=z$. The differentiated field costs one inverse radius inside an integrable radial power. The exponential kernel bound is absorbed by the Fourier exponential at sufficiently small radius, also allowing a small angular strip. We obtain
$$
         f(z,\theta)-\mathscr f_{\le n}(z,\theta)
                        =O_n(|z|^{n/2+1/4}).
$$
Taking $n$ large compared with a requested order and truncating gives that order, with the usual next-power remainder.

The same formal series propagates from a central subsector to a central subsector of each successive sector. For this assertion only a fixed finite number of turns is needed. To justify it, fix an order $m$ and apply (A11) with a fixed narrower sector about its central ray and a fixed smaller angular strip, chosen within the sets of the preceding asymptotic estimate. Each application of $\mathcal K$ raises total order by at least two. Indeed on input $O((|z|+|w|)^a)$, Cauchy circles as in (A10) with fixed margins give that same order after $\mathcal P$, because every $w$ derivative comes with at least one compensating factor of $w$. Both integrations then supply the two powers. For the infinite tail of (A11) use (A10) with the sector radius restricted to a fixed multiple of $\max(|z|,|w|)$. Starting at index $j_0$ this tail is $O((|z|+|w|)^{2j_0})$ for fixed $j_0$ as the radius tends to zero. In the finitely many earlier terms one may therefore substitute the expansion of $f$, Taylor expand the analytic coefficients of $\mathcal P$ and integrate the polynomials. The finitely many sector and strip losses for a fixed order can be chosen inside any positive available margin. This proves the asserted expansion for $Y$ up to any prescribed order, also at $z=0$ by the uniform estimates and limits.

Formally (A9) is uniquely solvable degree by degree since $\mathcal K$ raises the order. But $\mathscr W(z,g(w,\theta),\theta)$ satisfies that very equation by (A16). Therefore the series at $Y(0,w)$ is $\mathscr f(g(w,\theta),\theta)$. On applying (A13) we recover $\mathscr f$ on the new central subsector. All compositions are valid there by (A7) after shrinking the radius. This argument uses no convergence assumption on $\mathscr W$.

In particular after four clockwise turns the expansion is the same to every finite order. Both extensions are taken from the initial data by uniqueness, so on the positive ray, for real $\theta$,
$$
    F(x+2\pi i,\theta)-F(x,\theta)=O_m(e^{-m x})
           \qquad(x\longrightarrow+\infty)                   \tag{A17}
$$
for every integer $m$. It is enough that the constants and the radius threshold may depend on $m$. A merely formal choice of $f$ would not imply (A17) for the function constructed in §2.

## 5. Single-valuedness

Fix a real $\theta$. The left side of (A17), with $x$ replaced by $\lambda$, is bounded and holomorphic on (A15) with a larger $D$. Compose it with
$$
           \lambda=\mu+A\sqrt{1+\mu}+B,\qquad \Re\mu>0,
$$
using the principal square root and sufficiently large positive constants $A,B$. This maps the right half-plane inside that domain. In fact with $\sqrt{1+\mu}=s+it$ one has $|t|\le s$, $|\Im\mu|=2s|t|\le2s^2$, so $\sqrt{|\Im\lambda|}\le \sqrt2\,s+\sqrt{A s}$. Take $A$ large, then $B$ large, to obtain the inclusion. After division by a constant the composed function $H$ is bounded by one. On the positive real axis $H(x)=O_m(e^{-mx})$ for every $m$.

We include the elementary uniqueness argument, in the form of the half-plane slit estimate used in MT, normal-continuation. For $R>0$ put
$$
 b_R(\mu)=\int_1^2\log\left|\frac{\mu+Rt}{\mu-Rt}\right|dt .
$$
It is positive harmonic off the slit $[R,2R]$ in the half-plane, continuous up to the slit with a uniformly bounded value there, zero on the imaginary axis and tending to zero at infinity. These assertions follow by scaling and integrability of the one-dimensional logarithm at the slit. For any fixed $m$ and all sufficiently large $R$, the function $-\log|H|$ is at least $mR$ on $[R,2R]$ by the estimate with $m+1$. It is nonnegative superharmonic elsewhere, with value $+\infty$ permitted at zeros. Comparison on the slit half-plane gives
$$
              -\log|H(\mu)|\ge c\,m R\, b_R(\mu)
$$
with an absolute $c>0$. For example apply the minimum principle on bounded truncations and use the vanishing of the comparison function at infinity and the imaginary axis. At any fixed point of the half-plane $R b_R(\mu)\to2(\log 2)\Re\mu$. Let $R$ and then $m$ tend to infinity. This forces $H=0$ identically.

The identity theorem therefore gives zero one-turn difference on (A15) with the increased constant, first for every real $\theta$ and then on the fixed smaller complex strip. In particular the sectors over one complete turn and their overlap glue to a bounded single-valued holomorphic function of $z,\theta$ on a punctured disk times a strip. The singularity at $z=0$ is removable, also jointly by the contour formula, and its value is zero. The full-disk version of (A6) now gives a holomorphic solution in both characteristic variables and an angular strip. It agrees with the original one by the uniqueness of the characteristic construction. Restricting to the real slice and multiplying by $\sqrt{b/\rho}$ proves the analytic continuation of $Z$. The converse follows at once from the Taylor series of a real analytic continuation and uniqueness of finite expansions in powers and powers times logarithms.

## 6. The side forced on a matched material

In a physical mirror match $U_A-U_B$ is outgoing with zero far field. Rellich and interior continuation give equality on the connected $E$. The common total has zero trace on $M\Sigma$ from $A$, and on $\Sigma$ from $B$, hence on the whole Lipschitz boundary in the trace sense since the edge has surface measure zero. The common total therefore agrees with $Z$ by outgoing exterior Dirichlet uniqueness. It is smooth up to its own full wall. Its one-sided Taylor estimates on the interior sectors exclude a first nonzero logarithm of any finite degree, for example on the central ray where the cosine in (E5) equals one. Thus Theorem A applies. The extended field agrees with $U_A$ in the fluid side of a smaller tube by interior uniqueness, since that local side is connected to the common wedge. One may use a small rectangular graph collar in $u,a$ with a uniform top above both graphs. Hence the extended field has zero trace on the actual graph, including the buried side.

For clarity let $H(u,\theta)$ denote the actual smooth full wall and $h$ the analytic continuation of the positive graph on a connected strip $|u|<\epsilon$ about the edge. The analytic extension of $W$ has zero trace on $a=h$ by the real analytic identity theorem. It factors locally, and on a uniform smaller graph neighborhood, as
$$
          W(u,a,\theta)=(a-h(u,\theta))G(u,a,\theta)
$$
with $G$ real analytic, by integrating $\partial_a W$ along the segment from the graph. On the open set $D$ where $H\ne h$ we have $G(u,H,\theta)=0$. If $D$ is nonempty, the interior of the agreement set is a nonempty proper open subset of the connected strip since the positive arm is known. Take a relative boundary point of this interior. It is approached both by open agreement and by $D$. Thus all derivatives of $H-h$ are zero there, and all derivatives of $G(u,H,\theta)$ are zero there. The chain rule gives vanishing of every jet of the analytic function $G(u,h,\theta)$ at that point. By analyticity it is identically zero in a neighborhood. This gives zero Cauchy data for the field on an analytic open patch, forcing it to vanish identically, impossible for the physical unit incidence and an outgoing scattered field. Therefore $D$ is empty. No division by a leading pressure coefficient was used, including at angles where one or both phases vanish.

The proof relies on analytic coefficients of the actual exposed graph, not on having fixed finitely many graph coefficients or on the formal PC12 recursion alone. The normal-disk necessity for a smooth matched graph in MT does not by itself give the analytic input of Theorem A.


## L1. A real-analytic graph lemma including singular zero points

Let a \(C^\infty\) embedded surface \(S\) in an open subset of \(\mathbb R^3\) be contained locally in the zero set of a real analytic function \(F\) which is nontrivial as a germ at every point in question. Then \(S\) is real analytic there. We give the argument to avoid a regular-point assumption on the field.

First consider the scalar graph of a \(C^\infty\) real function \(h(t)\) near \(0\) with \(F(t,h(t))=0\) for a real analytic function of two variables, where \(F(0,z)\) is not identically zero near \(h(0)\). Call a smooth function flat at zero if every derivative there vanishes, including its value. Let \(m\ge1\) be the first integer such that \((\partial_z^m F)(t,h(t))\) is not flat. Such an integer exists since at some finite vertical order the value at zero is nonzero. Put \(G=\partial_z^{m-1}F\). Then \(G(t,h(t))\) is flat and \(G_z(t,h(t))=c t^k+O(t^{k+1})\) for a finite integer \(k\ge0\) and \(c\ne0\).

Choose \(N>k\), let \(P\) be the Taylor polynomial of \(h\) of degree \(N\), and write \(h=P+t^{N+1}v\) with smooth \(v\) by Taylor's integral formula. Analyticity gives
\[
 G_z(t,P(t))=t^k B(t),\quad B(0)=c,\qquad
 G(t,P(t))=t^{N+1+k} A(t)
\]
with analytic \(A,B\). Indeed the first assertion follows by comparison with \(G_z(t,h(t))\), and the second by first-order expansion in the last variable and flatness of \(G(t,h(t))\). Thus
\[
 t^{-N-1-k}G(t,P+t^{N+1}w)
          = A(t)+B(t)w+t^{N+1-k}w^2 C(t,w)
\]
extends analytically near \((0,v(0))\). Its value at \(w=v(t)\) is flat. Its \(w\)-derivative at that point of the graph over zero is \(c\ne0\). By the analytic implicit function theorem it has a real analytic zero branch \(v_0(t)\) with \(v_0(0)=v(0)\). The mean-value formula with derivative bounded away from zero shows \(v-v_0\) is flat. Put \(h_0=P+t^{N+1}v_0\).

For every \(j<m\), \(\partial_z^j F(t,h_0(t))\) is analytic and has zero Taylor series, hence vanishes identically close to zero. The order \(m\) derivative at \(h_0\) still starts with \(ct^k\). If \(\delta=h-h_0\) were nonzero at points tending to zero, Taylor expansion in the last variable and division of \(F(t,h(t))=0\) by \(\delta(t)^m\) at those points would give \(0=(ct^k+O(t^{k+1}))/m!+O(|\delta(t)|)\). This contradicts flatness. Therefore \(h=h_0\) locally, proving one-variable analyticity.

For a surface at a point taken to be zero, choose a transverse vertical direction in which some finite vertical derivative of \(F\) at the point is nonzero. This is possible since the first nonzero homogeneous Taylor polynomial cannot vanish on all directions off a tangent plane. In smooth graph coordinates over the horizontal plane write \(z=h(x)\), \(x\in\mathbb R^2\). Use an ordinary linear coordinate choice in space, so that \(F\) stays analytic. On a small disk the chosen finite vertical derivative remains nonzero along the graph. The one-variable result implies real analyticity along every real line segment in that disk, also at each interior point of the segment.

For completeness we check joint convergence of the Taylor series at the center. The homogeneous polynomials \(P_j(v)=D^j h(0)[v,\ldots,v]/j!\) satisfy \(|P_j(v)|\le K(v)^j\) for \(j\ge1\) on each unit direction \(v\). By Baire's theorem applied to the closed sets where all these inequalities hold with a common positive integer \(K\), there is an arc with a uniform bound. Rotating horizontal coordinates and restricting the arc, write \(v=(1,t)/\sqrt{1+t^2}\), \(a\le t\le b\), \(a<b\). Then \(P_j(1,t)\) has sup norm at most \(K_1^j\) on this interval. Interpolate at \(t_i=a+i(b-a)/j\), \(0\le i\le j\). The sum of absolute coefficients of each numerator polynomial \(\prod_{l\ne i}(t-t_l)\) is at most \((1+\max(|a|,|b|))^j\), and the absolute denominator is \(((b-a)/j)^j i!(j-i)!\). Using \(\sum_i1/(i!(j-i)!)=2^j/j!\) and \(j^j/j!\le e^j\) bounds all coefficients by \(K_2^j\), with a fixed \(K_2\). By homogeneity these are also the coefficients of \(P_j\) in the two variables. Thus the series defines an analytic function on a common smaller disk. It agrees with \(h\) near zero on each ray by the line Taylor series, and throughout the smaller disk by one-dimensional analytic continuation along each ray. This proves the surface lemma.

## L2. Exposed-face rigidity from one patch

Consider legal materials \(A,B\) at the prescribed unit incident wave, with equal complex far fields. On the unbounded common fluid the two physical totals agree by Rellich and continuation. Every smooth open part of \(\partial A\) contained in \(G_B\) and incident from its fluid side to the unbounded common component is then real analytic. Indeed \(U_B\) is an interior solution of the actual constant coefficient Helmholtz equation on an open neighborhood of this part. It is analytic there and vanishes on the surface by the physical zero wall of \(A\) and equality from the common side. For example \(\Re U_B\) cannot be identically zero as a germ anywhere in the connected \(G_B\), since it would vanish there by continuation while its asymptotic is \(\cos z+O(1/|X|)\) in model coordinates. Apply L1. The same reasoning applies to the other exposed face. No agreement inside a hidden common fluid is used.

Now specialize to the one-room mirror geometry, with unchanged seam \(\Gamma\). Assume that an initial exposed face \(S_0=M\Sigma_0\) is connected, real analytic as an **open** face, has compact closure with relative boundary \(\Gamma\), and that a terminal matched face \(S_f=M\Sigma_f\) with the same properties of connectedness and closure shares any nonempty open patch with \(S_0\). The terminal face is analytic by the preceding paragraph. They coincide everywhere:
\[
                              S_f=S_0 .                               \tag{L1}
\]
To see this, on \(S_0\) the set of points of local surface equality is nonempty and relatively open. It is relatively closed. Indeed a limiting point in \(S_0\) belongs to \(\overline{S_f}\) and cannot lie on the common seam, so belongs to \(S_f\). The two tangent planes agree by continuity from nearby points of equality. Use local analytic graphs over that plane, which agree on an open subset and hence coincide on a small common disk by the analytic identity theorem. Connectedness proves inclusion. Reversing the roles proves equality. If the patch is only specified on an auxiliary analytic reference face spanning the same seam, the identical proof forces the terminal exposed face to equal that reference.

In particular the entire envelope is locked by that one patch whenever the exposed reference is analytic. The other face is obtained by reflection, and the connected unbounded exterior with that boundary and the given sides is fixed. Equivalently in a common ambient graph chart the two coincident faces bound the same envelope on the prescribed side. Thus the true \(Z\) and \(g\) at the putative successful endpoint must be exactly those for the original envelope. An exterior obstruction excluding all buried faces for that envelope cannot be removed by any exposed modifications leaving this patch intact at the end. The argument applies to endpoints of arbitrarily long trajectories, without requiring a family of analytic intermediate walls, a bound on their curvature or a uniform high-order budget.

If instead the fixed patch itself has a point where it is not real analytic as a surface, no terminal match having that patch is possible by L1. These alternatives do not presume that every arbitrary smooth patch has a global analytic continuation spanning the seam.



# A real-analytic buried germ forces the entire exposed continuation at a circular crossing

This calculation uses the analytic-sector proof A of the current stage for the positive arm, with a different domain, turn length and integral estimate. It concerns the physical one-room mirror geometry. The input analyticity is imposed only on the **buried** arm, in a neighborhood of the seam. No analytic regularity of the proposed exposed completion is assumed. An explicit family of nonrotational buried germs with the proposed five-jet then excludes every bounded completion, independently of size, chamber spectrum or distant shape.

## DA1. The statement

Use \(k=1,\ p=e^{iz_{\rm phys}},\ M(x,y,z_{\rm phys})=(-x,y,z_{\rm phys})\), with the one-room geometry and true smooth materials \(A,B=MA\) as in G1. In a full tube of the circle \(x=0,\rho=b>0,\ z_{\rm phys}+iy=\rho e^{i\theta}\) put
\[
           t=\rho-b,\quad u=(t+x)/\sqrt2,\qquad a=(t-x)/\sqrt2 .
\]
Assume the fluid side of the actual wall of \(A\) is \(a>H(u,\theta)\), with \(H(0,\theta)=H_u(0,\theta)=0\). Its arm \(u<0\) is buried and \(u>0\) exposed. Suppose only that \(H\) for \(u<0\) agrees near zero with a jointly real analytic germ \(h(u,\theta)\) on an open neighborhood of the entire zero circle.

Under an equality of the complete complex far fields the following hold.

1. The true total \(Y\) on the exterior of \(D=A\cap B\) extends as a real analytic Helmholtz solution across the whole seam.
2. The actual graph \(H\) equals \(h\) on both arms in a full collar. The exposed face is real analytic throughout its open part, hence fixed by this germ when the continuation exists as a connected, embedded completion with boundary only on the seam.

Thus a choice of analytic buried germ can already preclude every exposed completion. The cost and shape of moves away from this germ are irrelevant to that exclusion. For example DA6 below gives arbitrarily large smooth nonrotational physical starting geometries whose buried germ has no bounded matching continuation at all.

## DA2. The real sector and the characteristic function

Recall the one-room partition. The exterior of \(D\) is the connected union \(G_A\cup G_B\), with overlap \(E\), and has angle \(3\pi/2\) at the seam. Under equality, the two physical totals agree in \(E\) by Rellich. They glue on this union to the actual Dirichlet total \(Y\) of \(D\). Indeed they solve the equation on an open cover, have finite local energy up to the edges by their own smooth-wall regularity, zero trace on the two open buried faces and the given incident wave and radiation law at infinity. The glued field is even under \(M\). In particular its real one-sided Taylor polynomials at the seam are the same on the two covering domains, by agreement of the fields and all derivatives on the open overlap. On the entire closed reentrant sector it has the common Taylor estimates through every finite order with all fixed derivatives, by the two smooth physical up-to-boundary estimates. The zeroth and first orders vanish since the gradient is normal to each of two transverse zero walls. This reasoning requires the actual physical match.

Use the characteristic coordinates and weighted field
\[
       z_1=t+ix,\quad z_2=t-ix,\qquad W=\sqrt{\rho/b}\,Y .
\]
The real slice has conjugate coordinates. The differential equation is
\[
        \partial_{z_1}\partial_{z_2}W=-\mathcal L W,\qquad
  \mathcal L(z_1,z_2)=\frac14
        \left(1+\frac{\partial_\theta^2+1/4}{(b+(z_1+z_2)/2)^2}\right),
\]
as follows by removing the cylindrical first derivative. We use the analytic strip and characteristic construction of A, Sections 1–2. We give the changes needed for the reentrant sector and indicate the estimates explicitly. Only the local analytic graph and the physical regularity just proved enter.

In the analytic straightening
\[
             u=U+h(A',\theta),\qquad a=A'+h(U,\theta)
\]
the open fluid sector is the complement of the closed quadrant \(U,A'\le0\) locally, because the two boundary arcs of the intersection are the negative arms of these coordinate axes. The false interpretation of either analytic extension as a prescribed physical positive wall is unnecessary. In these variables the form has analytic uniformly elliptic coefficients up to the whole sector, and zero Dirichlet value at its two endpoints. The proof of (A1) applies on this larger angular interval. Indeed its first cutoff bounds for \(\partial_\theta^j W\) in the straightened energy norm on \(n\) nested tubes of radii decreasing by equal steps use only the weak equation, zero traces, angular periodicity and analytic coefficient bounds. Each bound has the form
\[
        B_j\le C n B_{j-1}+C\sum_{l=1}^j
                    \binom jl K^{l+1} l!\,B_{j-l}
\]
by the differentiated gradient and potential terms as in (A2). Here derivatives in the straightened coordinates are understood and \(j\le n\). All fixed differentiations are allowed by the smooth matched solution, or tangential difference quotients. Thus \(B_j\le B_0(C_1 n)^j\). On strips of bounded width in log radius about radius \(r_*\), the comparable gradient norm is in the three directions \(\partial_{\log r},\partial_\varphi,r_*\partial_\theta\) with uniform analytic coefficient bounds. Angular Poincaré on an interval of length \(3\pi/2\) still controls the value norm. The identical nested-strip estimate for radial log derivatives and the recovery of the remaining angular derivatives by solving for the second angular derivative, as in A Section 1, have unchanged constants up to fixed factors. These arguments need no convexity or \(H^2\) estimate for a general forced reentrant problem. Uniform Taylor neighborhoods on the scaled strips and the analytic inverse straightening, differing from the identity by \(O(r)\) in scaled coordinates, give
\[
              |W|+r|\nabla_{t,x}W|\le C
\]
on the enlarged real sector \(|\arg z_1|<3\pi/4+\epsilon\) for small radii, holomorphically for \(\theta\) on a fixed strip. A positive \(\epsilon<\pi/4\) can be fixed. Its Fourier coefficients in \(\theta\) and scaled first derivatives thus have exponential bounds \(C e^{-c|\ell|}\).

Use an argument sector \(S_0=\{0<|z|<r_0,\ |\arg z|<L\}\) with \(3\pi/4<L<3\pi/4+\epsilon<\pi\). It is not convex. For (A4)–(A5), convexity is not needed. The scalar Riemann kernel of each Fourier order is constructed on a small full bidisk by integrating along segments there. Its \(j\)-th iterated term is bounded by \((C(1+|\ell|)^2s^2)^j/(j!)^2\) for all four arguments of modulus at most \(s\). It therefore costs at most \(e^{C(1+|\ell|)s}\) and its first derivatives cost at most an additional \(C s(1+|\ell|)^2\). In (A5) for the real-slice field choose paths by spherical arcs at the endpoint radii to the positive ray and the segment there. They are inside the enlarged sector. Independence of path follows from the closed form and simple connectivity. For clarity the formula for each Fourier component, with \(P=(\bar\beta,\beta),Q=(\alpha,\bar\alpha)\), is
\[
 \frac{W_\ell(P)+W_\ell(Q)}2+
 \frac12\int_P^Q
       (R W_{\ell,z_1}-W_\ell R_{z_1})\,dz_1
              -(R W_{\ell,z_2}-W_\ell R_{z_2})\,dz_2 ,
\]
where \(R\) solves the equation of that order with values one along \(z_1=\alpha\) and \(z_2=\beta\). The endpoint cancellations in (A5) give holomorphy in \((\alpha,\beta)\). The arcs have length bounded by a fixed multiple of the corresponding radius. On the positive ray the scaled estimates have both the Fourier exponential bound and the physical \(O(r^2)\) bound, so they are bounded by \(C r e^{-c|\ell|/2}\), sufficient for the radial integral. The angular arcs at small radii tend to zero at each fixed order on closed smaller sectors by rescaling and analytic compactness from the strip bounds, since the limit vanishes on the original open sector by the real Taylor estimates. These facts give the same holomorphic two-variable solution \(\mathcal W\) and common axis values \(f(z,\theta)\) as (A3)–(A6), now on the product of \(S_0\) with itself and a fixed angular strip. It is bounded after decreasing \(r_0\) and the strip width, and \(f\) tends to zero at the vertex on smaller sets. In particular
\[
   \mathcal W(z_1,z_2)=f(z_1)+f(z_2)
      -\int_0^{z_1}\int_0^{z_2}\mathcal L(s,v)\mathcal W(s,v)\,dv\,ds .  \tag{DA1}
\]
The angular argument is suppressed. The construction from \(f\) by radial segments and Fourier summation is unique with the usual small strip loss of (A6), also for the larger sectors.

## DA3. The three-quarter turn and the two factorials

Put \(\Delta=3\pi/2\). On the buried wall of \(A\),
\[
      z_1=e^{i\pi/4}(u-ih(u,\theta)),\qquad
      z_2=e^{-i\pi/4}(u+ih(u,\theta)),\qquad u<0.
\]
The arguments have marks \(-3\pi/4,+3\pi/4\) to leading order. On the reflected buried wall take \(z_2=g(z_1,\theta)\) by interchanging this pair and analytic inversion. Then \(g(z,\theta)=i z+O(z^2)\) with marked shift **\(-\Delta\)**, and \(g^{-1}\) has shift \(+\Delta\). As in (A7), \(g_z\) stays nonzero and \(g_\theta/g_z=O(z^2)\) uniformly in the angular strip. The physical Dirichlet condition gives \(\mathcal W(z,g(z,\theta),\theta)=0\) near the ray \(\arg z=\Delta/2\) by analytic continuation along the real curve first and in the angular variable next.

For a sector \(S\) centered at a marked argument \(\kappa\) with half-width \(L\in(\Delta/2,\pi)\), apply the construction of A Section 3 with this \(g\). For the function \(P(z,w)=\mathcal W(z,g(w,\theta),\theta)\) the operator is
\[
     \mathcal P(z,w)=\frac{g_w(w,\theta)}4
       \left(1+\frac{D_\theta^2+1/4}{(b+(z+g(w,\theta))/2)^2}\right),
   \qquad D_\theta=\partial_\theta-\frac{g_\theta}{g_w}\partial_w ,
\]
where the reciprocal multiplies after the displayed differentiations. On an initial overlap band with \(w\) near \(\kappa+\Delta/2\), the two boundary values \(P(z,0)=f(z)\) and \(P(w,w)=0\) give
\[
     P(z,w)=f(z)-f(w)+\mathcal K P(z,w),\qquad
     \mathcal K P=-\int_0^w\int_w^z\mathcal P(\xi,\eta)P(\xi,\eta)
                                                    \,d\xi\,d\eta .     \tag{DA2}
\]
The lower first-variable endpoint in the inner integral is the outer \(w\). The original positive sector argument used a straight segment between arbitrary sector points here. This is where a change is required.

For two points \(z,w\) let \(d_S(z,w)\) denote the intrinsic length distance in the argument sector. For angular difference less than \(\pi\) it is the straight segment length, and for difference at least \(\pi\) it is \(|z|+|w|\) through the vertex in the metric completion. Indeed in the second case any path crosses the opposite ray to the starting point. Travel to that ray costs at least the initial radius plus the crossing radius, and the remaining travel at least the final radius minus the crossing radius. Shrinking a connecting arc about zero attains the infimum. Use
\[
                           D_S(z,w)=|w|+d_S(z,w).
\]
Integrals along a path through the vertex are limits along radial segments and shrinking arcs. The integrands in (DA2) are holomorphic on a simply connected sector, with the derivative bounds below making the shrinking arcs negligible. Holomorphy in the endpoints also follows by writing the inner integral as the difference of two radial primitives from zero. In particular these path choices do not force holomorphy through the vertex.

The iterated estimate with narrowing parameter \(\delta\) of (A10) becomes
\[
    |\mathcal K^j P(z,w,\theta)|
       \le \|P\|_\infty
       \frac{(Cj^2/\delta^2)^j}{(j!)^2}|w|^j D_S(z,w)^j .           \tag{DA3}
\]
As in A, shrink the argument half-width, angular strip and relative radius by \(\delta\), via \(j\) successive intermediate domains. The distance formula is unchanged on the smaller domains for their points. On Cauchy circles of radius \(c\delta|\eta|/j\) about the second variable \(\eta\) and \(c\delta/j\) in \(\theta\), the weight \(|\eta|^l D_S(\xi,\eta)^l\) for \(l<j\) grows by at most a fixed factor. Indeed the small straight segment to the new \(\eta\) stays in the preceding sector and the triangle inequality adds at most twice its length to \(D_S\). Coefficients of \(\partial_\eta,\partial_\eta\partial_\theta,\partial_\eta^2\) in the transformed angular operator have orders at least \(2,2,4\) in \(\eta\) by the graph bound. Thus the derivative cost is \(Cj^2/\delta^2\). On the minimizing path from \(w\) to \(z\) and the radial segment \(0\) to \(w\), we have
\[
                 D_S(\xi,\eta)
            \le |\eta|+d_S(\xi,w)+|w-\eta|
             =|w|+d_S(\xi,w).
\]
Integration in \(\eta\) of \(|\eta|^l\) gives \(|w|^{l+1}/(l+1)\). Integration in \(\xi\) of \((|w|+d_S(\xi,w))^l\) costs at most \(D_S(z,w)^{l+1}/(l+1)\), since distance along the minimizing path is its arclength. The same bound applies to the two radial parts of a minimizing path through the vertex. This proves (DA3) including both factorial gains.

As \(D_S\le3r_*\) on a sector of radius \(r_*\), the series (A11) converges with the estimate
\[
                |P(0,w)+f(w)|\le C(r_*/\delta)^2\|f\|_\infty
\]
if \(r_*/\delta\) is small. On a smaller overlap with the second variable restricted to the original angular band it is the actual solution, by the same iterative remainder estimate since the radial second-variable segment stays in that band. The new characteristic data on the sector \(S'\) centered at \(\kappa-\Delta\) are \(P(0,g^{-1}(\zeta,\theta))\) with the inverse mark increased by \(\Delta\). Their equality to the old \(f\) on the overlap is first obtained on the narrower band, hence on the full common sector by holomorphy. The input for the next turn follows by the gluing argument of A Section 3. Explicitly, the two reconstructions (DA1) agree when both variables are in the common sector. On the first variable in its interior overlap near \(\kappa-\Delta/2\), the equality of the new reconstruction with \(P(z,g^{-1}(\zeta,\theta))\) continues in \(\zeta\) throughout the new sector. Substitution \(\zeta=g(z,\theta)\) yields the new zero graph by the diagonal condition in (DA2). Both arguments lie strictly inside their required sectors by the margin \(L-\Delta/2>0\) and the small graph error. Counterclockwise continuation uses \(g^{-1}\) and the mirror symmetry.

One may retain half-width bounded strictly between \(\Delta/2\) and \(\pi\) and a fixed positive angular strip through \(N\) turns, choosing \(\delta=\delta_1/N\), starting radius \(r_1/N^2\) and using losses as in (A12)–(A14). The overlap bands now lie about the rays \(\kappa\pm\Delta/2\), with a fixed margin. The inverse substitution requires an angular and relative radius allowance \(O(r_*)\), covered by the same losses. The accumulated size factor is at most \((1+C(r_*/\delta)^2)^N\), uniformly bounded. Holomorphic continuations for different \(N\) agree by uniqueness on the argument cover. Consequently
\[
                    \mathcal A(\lambda,\theta)=f(e^{-\lambda},\theta)
\]
has a bounded continuation to \(\Re\lambda>D(1+\sqrt{|\Im\lambda|})\) on a common angular strip. Indeed \(N\) of order \(2+|\Im\lambda|/\Delta\) suffices and the radius restriction costs only \(O(1)+2\log N\) on the real part.

## DA4. One full marked turn from one sector continuation

Let \(\mathscr W\) denote the common formal Taylor series of the physical field \(W\) at the seam and \(\mathscr f(z,\theta)=\mathscr W(z,0,\theta)\). The formal equation and the formal identity \(\mathscr W(z,g(z,\theta),\theta)=0\) hold by the real smooth equation and the analytic buried parameterization. Each finite set of its coefficients is holomorphic on some angular strip. Here this follows directly from the actual Taylor bounds. On any fixed ray in the interior of the real sector the \(\ell\)-th angular Fourier component at transverse radius \(r\) is bounded by \(C e^{-c|\ell|}\) and has an order \(n\) Taylor approximation with error \(C_n r^{n+1}\), uniformly in \(\ell\). Evaluate at \(n+1\) distinct fixed positive multiples of \(r\) below one. Inverting the scaled Vandermonde matrix bounds each degree \(j\le n\) coefficient on that ray by
\[
                   C_n r^{-j}(e^{-c|\ell|}+r^{n+1}).
\]
Choose \(r=c_0 e^{-c|\ell|/(n+1)}\) with fixed small \(c_0\). This gives exponential decay for all these coefficients. Finitely many rays suffice for the homogeneous Cartesian polynomials by ordinary polynomial interpolation, proving the strip claim.

The proof of A Section 4 now gives the asymptotic expansion \(\mathscr f\) on every closed subsector of the original interior \(|\arg z|<3\pi/4\), on a possibly order-dependent angular strip. In detail solve (DA1) in a small disk with polynomial axis data \(\mathscr f_{\le n}\). The formal equation determines the mixed coefficients, so the real slice agrees with the Taylor series through order \(n\). The difference of the real-slice angular Fourier modes and scaled first derivatives has bounds both \(O_n(r^{n+1})\) and \(O_n(e^{-c_n|\ell|})\). Apply the kernel formula of DA2 to this difference with one endpoint zero along a single ray. The geometric mean of the two bounds gives \(O_n(r^{(n+1)/2})\) after the summation on a smaller strip and for small radius. Taking \(n\) large compared with a desired order and truncating proves the claimed asymptotics.

A distinction from the quarter-turn argument is that four of the new turns would rotate by \(6\pi\). Instead take **one clockwise continuation**. The sector centered at \(-3\pi/2\) contains the marked ray at \(-2\pi\) strictly inside it. Its preimage under the inverse substitution of DA3 is near the ray \(-\pi/2\) in the original sector, where the preceding asymptotics are known. On a fixed sufficiently small subband about \(-\pi/2\), the solution of (DA2) at \(z=0\) uses only the original data on that subband in its integral iteration. Indeed all integration paths may run radially to or from zero there, and throughout the iteration both variables can remain in that subband. One can equivalently restrict (DA3) to a smaller convex subsector about this ray.

For each desired order, the series tail starting at index \(j_0\) is \(O(|w|^{2j_0})\) at \(z=0\) by (DA3) with radius a fixed multiple of \(|w|\) and fixed smaller margins. For the finitely many earlier terms substitute the expansions, using smaller strips and sectors. Each \(\mathcal K\) raises the total order by at least two, since (DA2) uses two integrals and each occurrence of a second-variable derivative has at least a compensating factor of that variable. Cauchy circles with radius proportional to its modulus control the derivatives of remainders. Thus the resulting series is the unique formal solution of (DA2), which is \(\mathscr W(z,g(w,\theta),\theta)\) by the two formal identities above. At \(z=0\) this is \(\mathscr f(g(w,\theta),\theta)\). After the inverse substitution the series is again \(\mathscr f\), now on the marked ray at \(-2\pi\). In particular, for each real angle,
\[
      \mathcal A(x+2\pi i,\theta)-\mathcal A(x,\theta)
                           =O_m(e^{-mx})\qquad(x\to+\infty)
\]
for every positive integer \(m\).

Apply the half-plane argument of A Section 5 to this difference. It is bounded analytic on the parabolic domain of DA3 after a fixed increase in \(D\). The map \(\lambda=\xi+C_1\sqrt{1+\xi}+C_2\) with sufficiently large positive constants takes \(\Re\xi>0\) into the domain, since \(|\Im\sqrt{1+\xi}|\le\Re\sqrt{1+\xi}\) and \(\sqrt{|\Im\xi|}\le\sqrt2\,\Re\sqrt{1+\xi}\). Normalize the composed function by a constant so its modulus is at most one. Its negative log modulus is at least \(mR\) on \([R,2R]\) for all sufficiently large \(R\). The positive comparison function
\[
     \int_1^2\log\left|\frac{\xi+Rt}{\xi-Rt}\right|\,dt
\]
on the slit half-plane is bounded uniformly on that slit by scaling and log integrability, vanishes on the imaginary axis and at infinity, and after multiplication by \(R\) tends to \(2\log(2)\Re\xi\) at each fixed interior point. The superharmonic comparison principle and then \(R\to\infty\), \(m\to\infty\), force the composed function to vanish. Thus the full \(2\pi i\) difference vanishes, first for real angles then on the common smaller strip. The characteristic data are bounded and single-valued on a punctured disk times that strip and extend through zero by the contour formula. The disk solution of (DA1) provides the analytic extension through the seam, after undoing the weight \(\sqrt{\rho/b}\).

## DA5. Forced exposed continuation

The extended analytic field has zero trace on the analytic graph \(a=h(u,\theta)\) by the identity theorem from the buried arm. It has zero trace on the actual graph \(a=H(u,\theta)\) as well, because it agrees with the true glued field on the exterior of \(D\) near the seam and hence with the physical total from the actual fluid side. Factor it in a uniform smaller collar as
\[
                       W=(a-h)G(u,a,\theta)
\]
with analytic \(G\), by normal integration in \(a\). If \(H-h\) is nonzero somewhere in the connected collar, the interior of its zero set is a nonempty proper open set containing the negative arm. At a relative boundary point of that interior all derivatives of \(H-h\) vanish by approach through the interior. The same point is approached by points of the open set \(H\ne h\), so every derivative of \(G(u,H,\theta)\) vanishes there. Thus every derivative of \(G(u,h,\theta)\) vanishes there by the chain rule. The latter analytic function is zero in a neighborhood. This gives zero Cauchy data for the extended field on a surface patch, impossible by continuation to the genuine incident-plus-outgoing solution. Therefore \(H=h\) in the collar, with no nonvanishing pressure assumption.

The actual open exposed face is an interior zero surface of the physical mirror field, so it is analytic by the analytic graph lemma L1 of the exposed-patch proof, also at singular zero points. Connected analytic continuations with no boundary in \(x>0\) which share an open patch must coincide there. For clarity, the subset of one face in \(x>0\) where the two faces agree locally is open. At a limit point there the other wall is still present by compactness of the full wall. The tangent planes agree by convergence from overlapping patches, and the local graph identity follows by analyticity and the presence of an open common subpatch in the local charts. This proves relative closedness. The exposed side is connected because the whole wall is connected, has no further boundary or seam in the positive half-space and has just one connected collar on that side. Any additional component would need to meet the seam in its closure or be an open and closed component of the whole wall. The collar rules out the first possibility and connectedness rules out the second. The same reasoning applies to another analytic continuation on the other face. This proves the uniqueness assertion, and also applies in one direction to an unbounded connected analytic comparison graph by using compactness only of the true physical wall.

## DA6. An explicit obstruction local to the buried germ

For \(v=\omega_x\) on the unit sphere, put \(c_0=1/2\), \(F(\omega)=2+\omega_y>0\) and
\[
   P_5(v)=v+v^2+\frac{11}6v^3+\frac{95}{24}v^4+
                      \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5,
     \qquad L(v)=\frac{P_5(v)}{1+(2v)^6}+\frac{v^7}{2}.
\]
Choose a smooth cutoff \(\xi=1\) for \(v\le1/8\), \(\xi=0\) for \(v\ge1/4\), \(0\le\xi\le1\). Let
\[
       c(v)=\frac{\xi(v)}{c_0-v}+\frac{1-\xi(v)}{c_0},
    \qquad R(\omega)=b\exp\{L(v)+v^6 F(\omega)c(v)\} ,
\]
where the first summand in \(c\) is extended by zero from \(v<1/4\). Take the physical wall to be this radial graph, with material the radial interior including the origin.

For every \(b>0\) this is a smooth bounded positive graph on the whole sphere. The material, entire embedded boundary and exterior are connected. For \(v>0\), \(c(v)\ge1/c_0>c(-v)\) and \(L(v)>L(-v)\) by its positive odd terms over the even positive denominators. Hence \(R(\omega)>R(M\omega)\) strictly on this side. The seam is the single circle \(v=0,\rho=b\), transverse and orthogonal since \(\partial_v R=b\) there. The chamber on the negative side consists of positive radial intervals between the smaller and larger radius over the open negative hemisphere. It has positive volume, is connected and meets the unbounded connected common exterior along the required open face. No bounded common component is present. The transverse orientation in DA1 follows from the slope \(1\) of \(\rho\) versus \(x\) there and the upper radial fluid side. More explicitly \(x=R v,\rho=R\sqrt{1-v^2}\) have derivatives \(b,b\) at zero, so \(\partial_v u=\sqrt2 b\) and \(\partial_v a=0\). The real analytic change of variables gives an analytic buried germ in \(u,\theta\), genuinely azimuth-dependent, with the original logarithmic radial five-jet since the additional term starts at degree six.

Fix just this buried germ, allowing any smooth changes of the buried wall away from it and any admissible exposed continuation in the same model. If there were matching, DA5 would identify the exposed germ with the analytic extension
\[
       R_{\rm ext}(\omega)=
            b\exp\left\{L(v)+\frac{v^6 F(\omega)}{c_0-v}\right\},
                                      \qquad 0<v<c_0 .
\]
This is a connected embedded analytic graph wholly in \(x>0\). Its full graph would agree locally with the true positive wall everywhere, by the open and closed continuation argument on the comparison graph in DA5. But \(R_{\rm ext}\to+\infty\) as \(v\uparrow c_0\), since \(F\ge1\). A compact physical wall cannot contain it. Thus this germ excludes **all** admissible completions on both remote sides, without using an imposed pressure mismatch, low spectral level, rotational band, or a uniform bound on the size of the candidate. The obstruction persists for every positive \(b\) and uses the specified pure incident throughout.


# Exclusion of a smooth rotational buried collar, including a flat error in the confocal parabola

## FB1. Result and the two uses of the physical field

Use the setup and notation of CP1–CP5. Assume only that the **buried** arm of \(A\) is rotational on a whole collar of the circle. There is no corresponding assumption on the exposed arm, on any distant wall, or on the angular variation of the actual field. Then the two full physical far fields cannot agree.

Here are the inputs. Under a match CP2 supplies the glued symmetric physical total, its uniform one-sided Taylor estimates, and the nontriviality in every cosine order, for both phases in the strong form proved there. CP3–CP5 give the flatness of the actual two-sided wall in the coordinates of (CP1). The local proof below makes this flat error vanish identically on a buried collar. The last paragraph of CP5, with DA and L1, then rules out the match. In particular the use of the plane and the two radiation conditions in CP2 is essential in the argument. One cannot substitute an arbitrary nonzero local solution with an isolated angular dependence.

We give the details because three distinctions matter here. The exact exposed arm gives two common zeros of the complexified physical phases. Its angular dependence is retained. The buried arm supplies a *scalar* radial displacement common to all angles. Finally the multiplier that transfers a buried trace to real exposed radii is exponentially small at large Mellin frequencies. We use the two limiting **complex** radii of the exposed identity to avoid any division by this small multiplier.

Use \(Y=\sqrt{\rho/b}\,U\) for the weighted glued total and take its real components, allowing a constant real invertible change of those components. All complexifications of real components are holomorphic continuations. Put
\[
 \xi=s+it,\quad \eta=s-it,\quad L=V_0,\quad T=V_1=4b^2-2L,
 \qquad V(s)=b^2(1+s)^2+\frac{1/4+\partial_\theta^2}{(1+s)^2}.
\]
Here \(V_k=[s^k]V(s)\). Equation (CP5) gives
\[
 Y_{\xi\eta}=-K Y,\qquad
 K(\xi,\eta)=\tfrac14\big[V((\xi+\eta)/2)+V((\xi-\eta)/(2i))\big].
 \tag{FB1}
\]
The same letter \(Y\) denotes the field in characteristic coordinates. The reflection is \((\xi,\eta)\mapsto(i\eta,-i\xi)\). Write \(\pi(s)=Y_t(s,0)\) in real meridian notation for the **formal** pressure on the axis \(t=0\), with coefficients depending on \(\theta\). The formal trace there is zero. This follows at every order from the actual smooth wall and CP5, and includes the corresponding formal complex directions.

Parametrize the negative arm by the modulus \(r=|\xi|\). Its two characteristic coordinates are
\[
                \xi=-r e^{-i\delta(r)},\quad \eta=-r e^{i\delta(r)},
                 \qquad h(r)=r\delta(r).
\]
The change of parameter is smooth and nonsingular at zero. Both \(\delta\) and \(h\) are real, flat and independent of \(\theta\). Locally the open rotational sector of the glued field is
\[
             D=\{0<r<r_*,\ -\pi/2+\delta(r)<\arg\xi<\pi-\delta(r)\}.
\]
In particular \(D=i\overline D\), with the bar here denoting conjugation of a set. We suppose for contradiction that \(h\) is nonzero arbitrarily close to zero.

## FB2. Characteristic data up to the varying rims

The following estimates are all local. We may decrease \(r_*\) finitely many times. We use Fourier order \(n\in\mathbb Z\) in \(\theta\). Bounds called exponential below mean \(C e^{-c|n|}\) for some \(c>0\). A fixed number of derivatives or any specified finite Taylor order is allowed, with changed constants.

First the field and its fixed meridian derivatives have exponential bounds on the closed small sector. For the field in the energy norm this follows by differentiating along \(\theta\), which commutes with the physical operator and preserves the zero trace. More explicitly the local gradient estimate by testing with a squared radial cutoff times the solution bounds the gradient norm on the inner tube by \(C(1+d^{-1})\) times the value norm on the larger tube for cutoff gap \(d\). The metric is uniformly comparable to the product metric since \(\rho\) is bounded away from zero. Apply this estimate to successive angular derivatives, with \(m\) equal gaps across a fixed annulus of radii, using that the next angular derivative is controlled by the gradient. This gives \(C(C_0m)^m\) for the value norm of the derivative of order \(m\). Choosing \(m\) a sufficiently small multiple of \(|n|\) gives the assertion in \(L^2\). All fixed derivatives of the individual modes are bounded without the exponential by the smooth physical bounds in CP2. To pass to a fixed pointwise derivative of order \(k\), use sectors with a uniform interior cone at every point on a smaller tube, including at the vertex. Such cones exist by the two smooth transverse sides, for instance by moving in the outward radial direction of the physical circle. On a cone of size \(d\), Taylor's inequality through degree \(2k+3\) and norm equivalence for these polynomials bound the derivative by \(C_k(d^{-k-1}\|Y_n\|_2+d^{k+4})\). Choosing \(d\) exponentially small gives the result. Taylor remainders to every fixed order have the same bounds times their indicated powers of \(r\), by integration on paths from zero consisting of a ray in the sector and an arc of length \(O(r)\). The jets at zero are the common jets of CP2.

We record the characteristic construction for this domain. For each order construct the scalar kernel \(R(\xi,\eta;\alpha,\beta)\) solving (FB1) in its first pair, equal to one on \(\xi=\alpha\) and \(\eta=\beta\). Double integration and iteration on a full small bidisk give bounds \(e^{C(1+|n|)r_*}\) by the series with terms \((C(1+|n|)r_*)^{2j}/(j!)^2\). Derivatives of fixed orders allow the same type of bound on a smaller disk. For \(\alpha\in D,\ \beta\in\overline D\), put \(P=(\bar\beta,\beta), Q=(\alpha,\bar\alpha)\) and use
\[
 \frac{Y_n(P)+Y_n(Q)}2+
 \frac12\int_P^Q
     (R Y_{n,\xi}-Y_n R_\xi)d\xi-(R Y_{n,\eta}-Y_n R_\eta)d\eta .
 \tag{FB2}
\]
The integral is on the real meridian slice. Its form is closed by (FB1). The sector is simply connected. The two antiholomorphic endpoint derivatives cancel by the prescribed values of \(R\) and its tangential derivatives there. Thus this gives the holomorphic extension, agreeing on the real slice and satisfying (FB1) by the identity theorem. One may use arcs to a fixed interior ray and the segment on that ray, also allowing limiting endpoints zero. In particular the extension with second argument zero, denoted by \(f_n(\xi)\), is smooth to the sides away from zero. Its fixed derivatives are bounded exponentially by the preceding estimates and (FB2), differentiating the endpoint and kernel. These derivatives have common limits at zero from those formulas, since the paths have length \(O(r)\) for this restriction. Integration along the same paths gives the differentiated power expansions. Their coefficients are the restrictions of the complexified jets. Indeed the double integral equation with data \(f_n(\xi),f_n(i\eta)\) recovers the extension by iteration, using symmetry for the second trace and zero constant term. The two-variable series through any finite order follows by substitution along the paths, with the double-iteration bound above. Restriction to the real slice identifies the coefficients uniquely. The same reasoning gives the joint expansions up to both rims. All these arguments keep an exponential bound by reducing the radius. They therefore apply to the full sum, even on some complex angular strip.

## FB3. Straight radii and the endpoint identities

To use the straight sector \(-\pi/2\le\arg\xi\le\pi\), extend \(f_n\) where necessary by its order-three Taylor polynomial in the polar angle from the actual rim at the same radius. We use the extension only in the missing portion. Denote the extended function also by \(f_n\). It is \(C^1\) away from the vertex, retains all the power estimates there through fixed first derivatives, and
\[
          |\partial_{\bar\xi} f_n|\le C_M e^{-c|n|}r^M |h(r)|
                        \qquad(M\ge0).
 \tag{FB3}
\]
Indeed the angular distance is at most \(|\delta(r)|\), the Cauchy–Riemann residual vanishes through at least first order there from the inside, and any fixed powers of \(r^{-1}\) are absorbed by a spare flat factor. Derivatives of \(\delta\) are bounded. These arguments work also when \(\delta\) changes sign.

On straight radii define \(Y^*(\xi,\eta)\) using the two characteristic data and double integration along straight radial segments, whether or not these segments lie in the true sector. Define
\[
                       W_\omega(r)=Y^*(\omega r,\omega r)
                  \quad(\omega=1,i,-i,-1).
\]
For \(\omega=-1\), use \(f(-r)\) with mark \(\pi\) and \(f(-ir)\) with mark \(-\pi/2\). This construction does not assume a holomorphic extension through either negative rim.

Here is a useful error convention. At each desired order \(M\) we may incur terms bounded by
\[
           C_M\left[r^M |h(r)|+\int_0^r x^M |h(x)|\,dx\right].
 \tag{FB4}
\]
Any fixed negative power of \(r\) in front is absorbed by increasing \(M\). For the negative identity the bounds hold with an exponential factor in the Fourier coefficients. To see the accuracy of the radial construction at points in both the true and the straight sectors, use the usual iteration of (FB1) with two characteristic data. The contribution of the first datum is \(f_n(\xi)\) plus a single integral against a holomorphic kernel along the path to \(\xi\). It follows by collecting the innermost first variable in the iterated integrals. Equivalently a point at \(x\) in that variable is followed by \(j-1\) ordered integrations from \(x\) to \(\xi\) and \(j\) in the second variable. The resulting kernel is holomorphic on the full small disk in \(x\) with bound \(C(1+|n|)^2 e^{C(1+|n|)r_*}\), by the two factorials. The second datum has the identical construction. For true endpoints, deform the paths by Green's formula to the straight radii. One can use the arcs to a fixed interior ray and that ray, enclosing only points of radius at most \(r\). The nonholomorphic error is (FB4) by (FB3). A tiny circle at zero has vanishing contribution. This also proves directly that the radial construction has the formal joint expansion through fixed first derivatives on its whole angular range by integration of the data and their expansions. In particular the derivative with respect to the angle of \(Y^*(\zeta,\zeta)\) is flat uniformly, since every formal diagonal trace is zero. We only require the radial construction at arguments in the straight sector.

We obtain, in the sense of expansion through any finite order,
\[
                W_{-1}(r)=-\pi(-r) h(r)+\text{error (FB4)}.
 \tag{FB5}
\]
Indeed at the true negative pair the field is zero. If \(\delta(r)\ge0\), this pair is in the straight sectors. Rotate both coordinates to \((-r,-r)\) at fixed radius and integrate the angular derivatives of the radial construction. The first variation of \((s,t)\) at \((-r,0)\) toward the true pair is \((0,h)\), with higher terms bounded by \(C r\delta^2\). Substitution of the jets and flat remainders gives (FB5), taking enough terms of \(\pi\) for the order claimed. If \(\delta(r)<0\), the straight pair is in the true sectors. In that case integrate the **true** field on the real arc from the negative wall to that pair and apply the radial construction estimate only at the straight pair. Thus a ray to a point beyond the straight rim is never required.

There is also a necessary collinearity test. Choose an open angular subarc where the first nonzero coefficient of one component's formal pressure is nonzero. Work on a smaller compact subarc of its interior. At either endpoint \(\omega=\pm i\), the two components of \(W_\omega\) are proportional to the two entries of a vector with expansion \(\pi(\omega r)\), up to errors (FB4). More precisely, after taking a polynomial truncation \(p_*\) of \(\pi\) sufficiently far,
\[
       |\det(p_*(\omega r),W_\omega(r))|
          \le C_M r^M |W_\omega(r)|+\text{error (FB4)}.           \tag{FB6}
\]
For \(\omega=i\) hold \(\eta\) fixed and solve the first chosen component for the zero \(\xi\) near \(\eta\), starting at the positive ray and continuing toward the upper endpoint \(\eta=i r e^{-i\max(0,\delta(r))}\). Here \(i\eta\) remains in the closed sector. The other coordinate \(\xi\) stays strictly inside its sector with a fixed angular margin. The leading term is a multiple of \(\Im(s+it)^j\) on the real slice for some \(j=2\bmod4\), by harmonicity, symmetry and the two formal zero traces. In the two complex variables this means a multiple of \((\xi^j-\eta^j)/(2i)\). Divide by \(\eta^j\) and use the variable \(\xi/\eta\). The root near one is uniformly simple by the expansions. It differs from one by a flat error, since the formal diagonal trace is zero. The other component vanishes on this graph by the holomorphic identity theorem for each fixed real angle. Indeed the graph starts on the actual exposed zero wall near the positive ray, where \(\eta=s-iH(s,\theta)\) and \(\xi=s+iH(s,\theta)\) for the true flat wall \(H\). Thus the assertion holds on the connected domain from that small arc to the endpoint and by limits at the endpoint. Integrating \(Y_\xi\) in the interior coordinate from the zero to \(\xi=\eta\) gives a proportionality vector whose expansion after multiplication by \(2i\) is \(\pi(\eta)\), since the formal tangential trace derivative vanishes. At the lower end hold \(\xi\) fixed and solve for \(\eta\), now using \(-2iY_\eta\). This proves the proportionality on the limiting radii in both sectors. The straight diagonal values differ by (FB4) by the path estimate and flatness of the diagonal angular derivative of the construction. The small angular change in the polynomial pressure costs (FB4) when multiplied by the flat diagonal value. This proves (FB6). In particular **no** rotationality of the positive zero graph has been used.

## FB4. A finite change of characteristic data

We work first in a single Fourier order. For \(|\omega|=1\), let \(\mathcal A_\omega,\mathcal B_\omega\) send one datum on a radial segment to the diagonal \((\omega r,\omega r)\), the first and second datum respectively. They include the identity. They are defined by double integration in (FB1) for arbitrary continuous data zero at zero. Thus for the diagonal construction
\[
             W_\omega=\mathcal A_\omega f_\omega+
                        \mathcal B_\omega f_{i\omega},\qquad
                        f_\omega(r)=f(\omega r),
\]
with the prescribed marks. The operators themselves use \(\omega\) only through \(\omega r\) and have no marks. Coefficients homogeneous of degree \(l\) in the radius carry the factor \(\omega^l\).

We detail a bound used when summing in angle. These operators, \(\mathcal B_\omega^{-1}\), and any fixed finite products and sums have the form of a constant multiple of the identity plus an integral on \([0,r]\) with bounded kernel of size at most \(C(1+|n|)^C e^{C(1+|n|)r_*}\). For the inverse, prescribe first datum \(f\) and diagonal value \(F\), suppressing rotations of the coefficients in the notation. Reconstruct in \(0\le y\le x\) by
\[
 Y(x,y)=F(y)+f(x)-f(y)-\int_y^x\int_0^y K(u,v)Y(u,v)\,dv\,du .
\]
In \(0\le x\le y\) use
\[
 Y(x,y)=F(y)-f(y)+f(x)
    +\int_x^y\int_0^u K(u,v)Y(u,v)\,dv\,du
    +\int_x^y\int_u^y K(u,v)Y(u,v)\,dv\,du .
\]
These formulas follow by subtraction in the two-axis equation. The first solves the upper-in-\(x\) triangle, the first integral in the second formula then being known. In the remaining iterations the \(x\) limits increase and the \(y\) limits decrease. In the first triangle both upper bounds decrease. The \(j\) integrations in either coordinate are thus ordered. With \(C(1+|n|)^2\) per pair, one obtains the double factorial estimate, and if one input evaluation variable is kept as integration variable the factorials become \((j-1)!,j!\). This proves the kernel bound, including when the already solved triangle is inserted. The value at \(x=0\) gives the second datum. To check invertibility directly the map with first datum zero is identity plus a continuous Volterra kernel, hence invertible for each \(n\) by the ordinary iterated-simplex estimate. The formulas therefore compute its inverse with the stated improved bound. Finite products preserve this type of bound.

After putting \(x=r\sigma\), \(0\le\sigma\le1\), the integral parts have densities analytic in \(\omega r\) near zero with the same bound up to fixed constants. This follows from those same iterations in scaled coordinates and holomorphy of \(K\). For any fixed truncation order the coefficients are polynomials in \(n^2\) with bounded piecewise polynomial densities in \(\sigma\). Indeed only finitely many iterations enter and all integrations are of polynomials over ordered intervals after scaling. Remainders after degree \(m\) have the kernel bound in this scaled representation times \(C_m r^{m+1}\) by using a slightly larger disk. All integral terms start at degree two. On an input power \(r^z\) with \(\Re z\) large, the coefficient of \(r^{z+l}\), \(l\ge2\), is consequently \(O_l(1/|z|)\) times a polynomial bound in \(n\), by one integration in \(\sigma\). The homogeneous coefficients here may in fact be integrated on the entire interval, with rational dependence on \(z\) and Laurent expansions at infinity. One way to see this even for the inverse is to use just the direct two-axis integrations and invert its series through the desired finite order. Integrating monomials from zero gives denominators \(z+\text{positive integer}\) in the active variable. Finite triangular inversion preserves this property.

Set \(\mathcal T_\omega=\mathcal B_\omega^{-1}\mathcal A_\omega\). The special property needed here is
\[
 \mathcal T_{-i\omega}\mathcal T_{-\omega}
                 \mathcal T_{i\omega}\mathcal T_\omega=1.          \tag{FB7}
\]
We prove it from separation. For this Fourier mode put \(D_s=\partial_s^2+V(s)\), and solve \((D_s-\lambda)u_\lambda=0,\ u_\lambda(0)=0,\ u_\lambda'(0)=1\). The symmetric solutions
\[
            u_\lambda(s)u_{-\lambda}(t)+u_{-\lambda}(s)u_\lambda(t)
\]
vanish on both axes. Their coefficients of \(\lambda^{2m}\), \(m\ge0\), have leading degree \(j=4m+2\) and are nonzero. Indeed the coefficient of \(\lambda^l\) in \(u_\lambda\) starts with \(s^{2l+1}/(2l+1)!\) by the ODE, giving a nonzero \(s^{4m+1}t\) term. The leading polynomial is harmonic and its restriction at \(\eta=0\) is a nonzero multiple of \(\xi^j\). For the characteristic data of each such solution the diagonal identity is \(f_{i\omega}=-\mathcal T_\omega f_\omega\) on all four rays by analyticity. Thus the difference of the two sides of (FB7) annihilates these data. Its constant part is zero. Induct in homogeneous degree \(l\) of its scaled kernel. Once all earlier degrees vanish, the coefficient at \(r^{j+l}\) gives zero integral of the degree-\(l\) density against \(\sigma^{4m+2}\) for every \(m\). This implies the density is zero almost everywhere, since polynomials in \(\sigma^4\) are dense in continuous functions on \([0,1]\), and multiplication by \(\sigma^2\) loses no mass except possibly at zero where there is no atom. Convergence of the kernel expansion proves (FB7). This use of separated solutions is an operator calculation. No separated form is required of the physical field.

For \(a=1,i,-1,-i\), let
\[
 \mathcal L_{a,\omega}=\tfrac14\sum_{j=0}^3 a^j
     \mathcal T_{i^{j-1}\omega}\cdots\mathcal T_\omega ,
\]
with the length-zero word equal to one. Then \(\mathcal L_{a,i\omega}\mathcal T_\omega=a^{-1}\mathcal L_{a,\omega}\) by (FB7). Define functions of the marked argument in the sector by
\[
 F_a(\omega r)=(\mathcal L_{a,\omega} f_\omega)(r),\qquad
 d_a(\zeta)=F_a(\zeta)+a F_a(i\zeta),
                   \quad -\pi/2\le\arg\zeta\le\pi/2 .
\]
They obey
\[
 \begin{split}
 d_a(\omega r)&=a\mathcal L_{a,i\omega}\mathcal B_\omega^{-1}W_\omega(r),
 \\
 d_a(-r)&=a^{-1}d_a(ir)+a d_a(-ir)-a^2 d_a(r),\\
 W_\omega&=\mathcal B_\omega\sum_a a^{-1}d_a(\omega\,\cdot).
 \end{split}                                                     \tag{FB8}
\]
The first formula also defines the negative value via \(F_a(-r)+a F_a(-ir)\), with the lower mark for the second term. The middle equation is cancellation of the two intermediate arguments. For the last one use \(\sum_a\mathcal L_{a,i\omega}=1\).

All \(d_a\) in the closed right half-sector are flat, by the first identity and vanishing formal trace. Their \(\bar\partial\) errors satisfy (FB4) with exponential bounds by (FB3), analyticity of the scaled kernels and differentiation at \(\sigma\zeta\). We have used only finitely many operations with the exponential kernel bound and may take the common initial radius small enough. The four choices of \(a\) allow the last identity of (FB8) without an angular estimate on the inverse of an averaged operator.

## FB5. Weighted transfer of the full endpoint test

We give a precise rule for finite expansions, including the estimates used later. Use \(t_0=\log r\) as the Mellin coordinate, keeping \(t\) for the second meridian coordinate. Cut off \(h\) by a real smooth cutoff equal to one close to zero and supported on a small radius interval, still writing \(h\) for the result. Write
\[
 H_N(\lambda)=\widehat{e^{-N t_0} h(e^{t_0})}(\lambda),\qquad
 F_N=\|H_N\|_{L^2_\lambda},\qquad z=N+i\lambda ,
\]
with the unitary Fourier transform using \(e^{-i\lambda t_0}\). Here the real number \(N\) runs through large integers plus \(1/8\), also allowing fixed integer shifts. This is independent of the earlier subscript \(a\) on \(F_a(\zeta)\), which will no longer be needed. The assumption on \(h\) implies that \(F_N\) grows faster than every fixed exponential in \(N\), and
\[
                   F_{N-1}=o(F_N).
 \tag{FB9}
\]
Indeed the weighted mass concentrates in every neighborhood of zero by comparing fixed intervals of nonzero mass with any larger radii.

We use the same cutoffs for the flat functions of (FB8), in estimates and identities up to terms \(O(C_0^N)\) in the weighted value norm. Cutoff changes supported away from zero have precisely this bound. For a Volterra term \(r^l\int_0^1 k(\sigma)u(\sigma r)\,d\sigma\) with bounded density the norm at weight \(N\) is bounded by \(C\|u\|_{N-l}\int_0^1\sigma^{N-l}\,d\sigma\) by scaling, writing \(\|u\|_N\) for the weighted norm. This also applies to bounded kernel remainders after factoring out \(r^l\). For homogeneous terms the Mellin product rule is exact for the uncut integral on the full half-line. Reinstating a cutoff away from zero changes the norm only by \(O(C_0^N)\), since the output there grows at most polynomially at infinity and \(N\) is large. These statements apply to (FB4) with any prescribed weight shift. Exponential bounds in \(n\) will be kept at the level of the individual modes and then summed.

For a fixed \(a\), put \(u(\varphi,t_0)=d_a(e^{t_0+i\varphi})\) with cutoff. The difference \(\partial_\varphi u-i\partial_{t_0}u\) has norm at weight \(N\), uniformly in \(\varphi\), at most
\[
           C_M e^{-c|n|}(F_{N-M}+C_0^N)
\]
for any fixed \(M\), by (FB4). Fourier transformation with this weight gives the equation \((\partial_\varphi-iz)\widehat u_N=\text{error}\). For \(\lambda\ge0\) integrate from \(-\pi/2\), for \(\lambda<0\) from \(\pi/2\), so the propagating exponentials have modulus at most one. Solve the middle relation in (FB8) for the starting value. Its scalar denominator after the corresponding exponential normalization is bounded away from zero. In fact before normalization it is
\[
        a^{-1} e^{i\pi z/2}+a e^{-i\pi z/2}-a^2 .
\]
Writing \(a=i^k\) gives \(2\cos(\pi(z-k)/2)-(-1)^k\), nonzero on the chosen lines and of modulus comparable to \(e^{\pi|\lambda|/2}\). The integrated errors have the same \(L^2\) bound as above by the finite length of the interval. Thus, to these errors, each endpoint transform is obtained from that of \(d_a(-r)\) by the multiplier
\[
              \frac{e^{\epsilon i\pi z/2}}
                   {a^{-1}e^{i\pi z/2}+a e^{-i\pi z/2}-a^2},
                    \qquad\omega=\epsilon i,\quad\epsilon=\pm1 .
 \tag{FB10}
\]
This uses only the controlled \(\bar\partial\) error. No contour for \(h\) has been moved.

In particular, if component \(i\) has first nonzero pressure degree \(\ell_i=j_i-1\), then
\[
         \|(W_\omega)_{i,n}\|_N\le
          C e^{-c|n|}(F_{N-\ell_i}+C_0^N),\qquad\omega=\pm i .
 \tag{FB11}
\]
Apply (FB5), (FB8), (FB10), then the last identity of (FB8), using the kernel bounds. These arguments use \(a\) as an index and \(i\) in \(\ell_i\) as a component label. When it occurs as a factor in a rotation, \(i\) always denotes the imaginary unit.

Hereafter we need only \(a=1\) and the finite expansion of
\[
           S_\omega=\mathcal L_{1,i\omega}\mathcal B_\omega^{-1},
                 \qquad S_\omega=1+O(r^2).
\]
Specifically \(S_\omega W_\omega=d_1(\omega r)\). We may invert the homogeneous expansion of \(S_\omega\) **formally through any fixed degree** for this identity. The error after degree \(m\) in the resulting formula for component \(i\) has weighted norm at most \(C_m(F_{N-\ell_i-m-1}+C_0^N)\). Indeed multiply by the finite triangular inverse. Its composition with \(S_\omega\) differs from the identity by a remainder starting at degree \(m+1\), with the kernel estimate in FB4 and at most a polynomial factor in \(n\) from the finite inverse. Use (FB11), reducing the exponential constant if needed. This reasoning does not take an inverse on a space of functions analytic in angle.

We spell out how to read the coefficient calculations below. Write \(\pi_i(r)=r^{\ell_i}\sum P_{i,l}r^l\), with \(\ell_i=1\bmod4\). For the moment let \(z\) be a formal exponent and apply the following rule to one input \(r^z\).

1. Use \(W_{-1,i}=-\pi_i(-r)r^z\), and act by \(S_{-1}\).
2. Multiply each power \(r^w\) by
\[
          C_\epsilon(w)=e^{\epsilon i\pi w/2} M(w),\qquad
          M(w)=(2\cos(\pi w/2)-1)^{-1}.                          \tag{FB12}
\]
3. Apply the series inverse of \(S_{\epsilon i}\) to obtain \(W_{\epsilon i,i}\).

All subsequent products with the pressure polynomials and their divided versions with nonzero leading coefficient are ordinary products. If a resulting normalized expression for the true test is zero and its expansion on the input power is \(\sum_{l=0}^m b_l(z)r^{z+l}\), the rigorous equation at weight \(N+q\) is
\[
  \left\|\sum_{l=0}^m b_l(z+q-l)\,H_{N+q-l}(\lambda)\right\|_2
                   \le C(F_{N+q-m-1}+C_0^N).                    \tag{FB13}
\]
Here \(q\) is any fixed integer and \(z=N+i\lambda\) on the left. This follows successively by the weighted rules above, since multiplication by a power shifts the input line, and (FB10) acts on the resulting line. The estimates for a fixed number of homogeneous Volterra terms and remainders were proved before (FB10). The factor \(r^M |W_\omega|\) in (FB6) is harmless by (FB11) when \(M\) is chosen sufficiently large. Thus (FB13) holds for the determinant after dividing out leading powers, or for the difference of the two component ratios \(W_{\epsilon i,i}/\pi_i(\epsilon i r)\) when both leading coefficients are nonzero. In the latter notation use the pressure truncations of (FB6), taking enough terms to cover any fixed computation. One may evaluate on the indicated angular subarcs and take fixed finite linear combinations of such evaluations. All errors are summable in Fourier order by the exponential bounds, and divisions on these subarcs are just bounded scalar operations after factoring the leading powers.

Two consequences will simplify the finite algebra.

* A nonzero leading coefficient \(b_q\) bounded away from zero on one endpoint for \(\lambda\ge0\), and on its conjugate for \(\lambda\le0\), up to \(O(1/|z|)\), contradicts (FB13) and (FB9). We use \(\epsilon=-1\) for \(\lambda\ge0\). We may ignore the other endpoint by reality of \(h\).
* On \(\lambda\ge1\), the multiplier \(C_-(z+l)\) equals \(1+O(e^{-\pi\lambda/2})\) for any fixed integer \(l\). Consequently in this range replacing step 2 by the identity costs an exponentially small multiple of each individual coefficient bound. The resulting operation on \(W_{-1}\) in steps 1–3 is exactly the finite series of
\[
                S_{-i}^{-1}S_{-1}=\mathcal A_{-i}\mathcal B_{-1}^{-1}
                              =:\mathcal V,                    \tag{FB14}
\]
by (FB7) and the identity for \(\mathcal L\). More precisely the error for a coefficient with a vanishing constant term in the rational \(1/z\) expansion before the replacement is \(O(e^{-\pi\lambda/2}/|z|)\) if its constant terms cancel identically in the trigonometric multipliers. We use this refinement only for such identical cancellations.

## FB6. Adjacent weights, large Mellin frequencies and a sign test

The cases where the leading coefficient is small will give a pair of successive orders in (FB13). At the first, \(q\), the coefficient has the form \(a_0(\lambda)/z+O(1/|z|^2)\). At the next, \(q+1\), on the line \(z-1\), it is \(a_1(\lambda)+O(1/|z|)\). The two leading factors are bounded above and away from zero, using the indicated endpoint on each half-line. These estimates are uniform on our shifted weight lines. Terms below \(q\) are zero. Then
\[
                \|H_N/z\|_2\asymp F_{N-1},\qquad
                F_{N-1}\le C F_N/N.                             \tag{FB15}
\]
Indeed either leading norm bounds the other up to errors \(O(N^{-1})\) times the two norms and \(O(F_{N-2}+C_0^N)=o(F_{N-1})\). In particular, for all the shifted lines,
\[
 \left\|H_{N-1}-m(\lambda)H_N/z\right\|_2
       \le C\left(\|H_N/z^2\|_2+F_{N-2}\right),\qquad m=-a_0/a_1 ,
 \tag{FB16}
\]
where dependence on \(N\bmod4\) is allowed. We used (FB15) shifted one step to bound the error on \(H_{N-1}\). Dividing (FB16) by \(z\) now shows
\[
                   \|H_N/z^2\|_2\asymp F_{N-2}                   \tag{FB17}
\]
since \(\|H_{N-1}/z\|_2\asymp F_{N-2}\), and the right side after division is bounded by \(C/N\) times the sum of the two norms under comparison.

We need a large-frequency observation. For any \(0<\delta_0<1/2\), there are arbitrarily large \(N\) on the chosen grid with
\[
             \|1_{\{\lambda>N^{\delta_0}\}} H_N\|_2\ge c F_N .    \tag{FB18}
\]
The same statement holds when \(N\) in \(H_N,F_N\) is replaced by \(N-1\) or \(N-2\), by reindexing and, if necessary, increasing \(\delta_0\) slightly first. Suppose otherwise. Since \(h\) is real, a fixed positive fraction of the norm must then be in \(|\lambda|\le N^{\delta_0}\) for all large \(N\). By (FB15), \(F_{N-1}/F_N\asymp1/N\). The function \(\log F_N\) is convex in the weight by Hölder. Summing its nonnegative unit second differences over a dyadic block gives \(O(1)\) from these ratios. Hence along a subsequence
\[
                 F_{N-1}F_{N+1}/F_N^2=1+O(1/N).
\]
Under the probability measure with density \(|e^{-Nt_0}h(e^{t_0})|^2/F_N^2\), the expectation of \(\cosh(2(t_0-t'_0))\) for two independent samples is the square of this ratio. The variance is \(O(1/N)\). By Cauchy–Schwarz with weight \(1+N(t_0-\mathbb E t_0)^2\), the \(L^1\) norm before Fourier transformation is at most \(C F_N N^{-1/4}\). Thus the norm in the indicated low frequencies is \(O(F_N N^{\delta_0/2-1/4})\), a contradiction.

The following sign test rules out a particular large-frequency relation. Suppose (FB15)–(FB16) hold and on \(\lambda\ge1\)
\[
                   m(\lambda)=\gamma+O(e^{-c\lambda}),\qquad
                   \gamma\in(1-i)(\mathbb R\setminus\{0\}).       \tag{FB19}
\]
Then \(h\) cannot be nonzero arbitrarily close to zero.

To prove this, choose the subsequence in (FB18) for \(H_{N-1}\), and put \(D=N^{\delta_0}\). Use the entire function
\[
               P_N(\lambda)=\pi^{-1/2}
                       \int_{-\infty}^{(\lambda-D/2)/\sqrt D} e^{-u^2}\,du .
\]
On the real line it lies in \([0,1]\), is exponentially small on \(\lambda\le D/4\), and is bounded below by \(1/2\) on \(\lambda\ge D\). It is uniformly bounded on \(|\Im\lambda|\le1\) and its derivative is \(O(1/\sqrt D)\) there. Thus
\[
   \int_{\mathbb R} e^{i\alpha}P_N(\lambda)
      (H_{N-1}-\gamma H_N/z)\overline{H_{N-1}}\,d\lambda
                       =o(F_{N-1}^2)                            \tag{FB20}
\]
by (FB15)–(FB17) and (FB19). We can choose \(\alpha\) with \(\cos\alpha>0\) and
\[
             \Re\frac{-e^{i\alpha}\gamma}{x+i\lambda}\ge0
                            \quad(x>0,\ \lambda\ge0).
\]
Indeed for \(\gamma=c_*(1-i)\) take \(-3\pi/8\) if \(c_*>0\) and \(3\pi/8\) if \(c_*<0\). The argument of \(-e^{i\alpha}\gamma\) is then in \((0,\pi/2)\).

In the second term of (FB20) shift \(\lambda\) to \(\lambda+i/2\), extending the conjugate as the conjugate of its value at the conjugate argument. The two transforms now give \(|H_{N-1/2}|^2\). This shift is legitimate by smooth cutoff and flatness, which give arbitrary polynomial decrease on each fixed closed strip for the transforms. A second application of this contour shift gives
\[
 \begin{split}
 \int \frac{|H_{N-1/2}|^2}{|N-1/2+i\lambda|}\,d\lambda
   &=\int \frac{H_N(\lambda)\overline{H_{N-1}(\lambda)}}
    {\big((N-1/2)^2+(\lambda-i/2)^2\big)^{1/2}}\,d\lambda\\
   &\le \sqrt{N/(N-1)}\,\|H_N/z\|_2 F_{N-1}.
 \end{split}                                                     \tag{FB21}
\]
The analytic square root is positive on the real line before shifting. Its modulus in this last integral is \(\sqrt{|N+i\lambda|\,|N-1+i\lambda|}\). 

By this bound the shifted \(P_N(\lambda+i/2)\) may be replaced by \(P_N(\lambda)\) with cost \(o(F_{N-1}^2)\). Its negative-frequency part is likewise negligible. The real part of the shifted second term, with its minus sign, is therefore nonnegative up to \(o(F_{N-1}^2)\). The first term has real part at least \(c' F_{N-1}^2\) by (FB18). This contradicts (FB20), proving the sign test.

## FB7. The finite pressure test and the first alternatives

For component \(i\), suppose the leading pressure is \(r^{j_i-1} C_i(\theta)\), with \(j_i=2\bmod4\). Both orders are finite by CP2. Indeed an identically flat component would give flat projections, and the leading transverse polynomial is harmonic with the two zero axes and symmetry. Its derivative on the first axis is nonzero as a function of angle. The coefficients are analytic in the angle by FB2. Initially take the two orders equal if the leading real angular functions are independent. Otherwise cancel the common leading order in one component and use distinct orders. We work on subarcs where both \(C_i\) are nonzero. The first pressure coefficients are, by CP7 with flat wall,
\[
 P_{i,1}=0,\qquad P_{i,2}=-\frac{L C_i}{2(j_i+1)},\qquad
 P_{i,3}=-\frac{T C_i}{4(j_i+1)}.                                \tag{FB22}
\]
These identities and the higher ones below act on full angular functions by the polynomial operators from each Fourier mode.

Here is the component ratio version of the transfer rule. Factor out \(r^z\) from the action of \(S_1\) on \(r^z\) times a formal amplitude, denoting the resulting triangular operator by \(S_z^\circ\). Let \(\mathcal M_z\) multiply the coefficient at degree \(\ell_i+l\) by \((-1)^l M(z+\ell_i+l)\). On the component ratio \(W_{\epsilon i,i}/\pi_i(\epsilon i r)\) the coefficients on the input power \(r^z\), after taking out \(r^z e^{\epsilon i\pi z/2}\) and using powers of \(\epsilon i r\), are
\[
            \pi_i^{-1}(S_z^\circ)^{-1}\mathcal M_z S_z^\circ\pi_i .
 \tag{FB23}
\]
This follows from the homogeneity factors in FB5 since \(-(-1)^{\ell_i+l}=(-1)^l\). In particular the multiplier \(\mathcal M_z\) is common to both components for each relative degree \(l\), since the \(\ell_i\) differ by multiples of four. The degree-two part of \(S_z^\circ\) on an input \(r^{\ell_i}\) is \(L/(2(z+j_i))\) times the shift by two. In fact the degree-two terms of \(\mathcal A,\mathcal B\) are both from the constant \(K=L/2\), giving \(-L/(2(z+j_i))\). Thus \(\mathcal T\) and the length averages for \(a=1\) have zero correction at degree two.

Write \(w=z+\ell_i\), suppressing shifts of four. For \(q=2\bmod4\), \(p=3\bmod4\), the two differences of multipliers that occur repeatedly are
\[
        M(w+2)-M(w),\qquad -M(w+3)-M(w).                         \tag{FB24}
\]
After multiplying by \(e^{-i\pi z/2}\) each is bounded above and away from zero on \(\lambda\ge0\) on our lines. The same holds for \(-M(w+1)-M(w)\). Indeed the numerators reduce to a multiple of \(\cos(\pi w/2)\) or \(\cos(\pi w/2)\pm\sin(\pi w/2)-1\). Their zeros are at real integral \(w\), as follows also by squaring the last equality, and the large-frequency bounds follow directly from the exponentials.

We will use the following immediate case of FB6. Suppose the difference of ratios (FB23), with the indicated common factors restored, first has at degree \(q=2\bmod4\) the coefficient
\[
   e^{\epsilon i\pi z/2}(\epsilon i)^q
     [M(w+2)-M(w)](A_0+A_1/z+O(|z|^{-2})),
 \tag{FB25}
\]
and at the next degree \(p=q+1\) the coefficient
\[
   e^{\epsilon i\pi z/2}(\epsilon i)^p
     [-M(w+3)-M(w)](B_0+O(|z|^{-1})),
 \tag{FB26}
\]
with real constants \(A_0,A_1,B_0\) after evaluation. If \(A_0\ne0\) there is a contradiction by (FB13). If \(A_0=0,\ B_0\ne0,\ A_1=0\) we will use this conclusion when the entire degree \(q\) vanishes. Then (FB13) at weight \(N+p\) immediately gives the contradiction. If \(A_0=0,\ B_0 A_1\ne0\), apply (FB15)–(FB19). In the limit \(\lambda\to+\infty\) the leading multiplier factors at \(q,p\) including the exponentials and the \((-i)^q,(-i)^p\) approach \(2e^{i\pi\ell_i/2}\) and \(-(1+i)e^{i\pi\ell_i/2}\), respectively. This follows by \(M(w)\sim e^{i\pi w/2}\), also on the input line shifted by one. Thus (FB19) holds with \(\gamma=(1-i)A_1/B_0\), with exponential convergence, and again a contradiction follows.

Suppose first that \(j_1\ne j_2\). At degree two the component coefficient inside the multiplier difference of (FB25) is
\[
                \left(-\frac1{2(j_i+1)}+\frac1{2(z+j_i)}\right)
                                     \frac{L C_i}{C_i} .         \tag{FB27}
\]
At degree three the leading such coefficient in (FB26) is \(-T C_i/(4(j_i+1)C_i)\). There is no cross product since degree one is zero. If the difference of the constant terms in (FB27) vanishes then \((L C_i)/((j_i+1)C_i)\) has a common value at the evaluation point. By \(T=4b^2-2L\) and \(b>0\) the degree-three difference is nonzero. For a nonzero common value the \(1/z\) difference in (FB27) is nonzero, and for zero common value (FB27) vanishes exactly. The preceding alternatives apply. This rules out distinct orders.

For equal \(j=j_1=j_2\), put \(C=(C_1,C_2)\). Formula (FB27) forces \(\det(C,LC)=0\). Consequently \(W=\det(C,C')\) is constant, where prime denotes angular differentiation. The constant is nonzero, since otherwise the two leading real functions would be proportional on an arc and hence identically, contrary to the choice of components. In particular \(C\) is nowhere zero as a vector and
\[
                      LC=v(\theta) C                             \tag{FB28}
\]
with real analytic \(v\).

## FB8. Constant \(v\)

First let \(v\) be constant. Each scalar polynomial in \(L\) now takes \(C\) to a constant multiple of \(C\). In the pressure at relative degrees not divisible by four all coefficients are determined by earlier ones and polynomial operations in \(L\). Indeed use the homogeneous recursion for (FB1) in \(s,t\). The only undetermined harmonic polynomials with the two zero axes and symmetry have degree \(2\bmod4\), and their derivative on the first axis fixes them uniquely. Thus, after the leading term, the free pressure degrees are \(4,8,\ldots\). The linear response of a free vector \(D\) at relative degree \(m\), \(4\mid m\), in the next two nonzero shifts is given by (FB22) with \(j\) replaced by \(k=j+m\). This follows also by subtracting the formal solutions with and without that free datum.

There must be a first \(m\ge4\) at which the coefficient \(D\) is not a **constant** multiple of \(C\). Otherwise all angular coefficients of all pressure jets are supported on a single eigenvalue of \(\partial_\theta^2\) by (FB28). A cosine order outside this support would have flat pressure, and hence flat solution by the zero trace and recurrence in \(t\), contrary to CP2.

Consider the difference of the component ratios (FB23). Through degree \(m-1\) it is zero because every coefficient is parallel with constant multiplier. The new \(D\) at \(m\) cancels by the periodicity of \(\mathcal M_z\). Degree \(m+1\) has no new contribution. At degree \(q=m+2\) the difference inside (FB25) is the difference over the two components of
\[
 \left(-\frac1{2(k+1)}+\frac1{2(z+k)}\right)\frac{L D_i}{C_i}
  -\left(-\frac1{2(j+1)}+\frac1{2(z+j)}\right)v\,\frac{D_i}{C_i}.
 \tag{FB29}
\]
At \(p=m+3\) the constant terms inside (FB26) are obtained from
\[
                  -\frac{T D_i}{4(k+1) C_i}
                   +\frac{(4b^2-2v)D_i}{4(j+1) C_i}.            \tag{FB30}
\]
For example the first term in (FB29) is the shift of the new input by two, just as in (FB27). Division by the pressure subtracts \(D_i/C_i\) times (FB27). Earlier coefficients parallel with constant multipliers cancel. This computation uses no truncation of the angular operator.

If the constant difference in (FB29) is nonzero anywhere, we are done. If \(D\) is pointwise parallel to \(C\), write \(D=\alpha C\). That constant difference can then vanish identically only when \(\alpha'=0\), by the term \(2\alpha'C'\) in \(L D\) and \(W\ne0\). This is contrary to the choice of \(m\). Thus we may use a point where the two ratios \(D_i/C_i\) differ. As before \(T=4b^2-2L\) implies the difference in (FB30) is nonzero when the constant difference in (FB29) vanishes. If \(v=0\), (FB29) then has zero difference identically in \(z\). Otherwise the \(1/z\) difference is nonzero by \(k\ne j\). This completes the constant case by (FB25)–(FB26).

## FB9. The remaining angular equation

Suppose \(v\) in (FB28) is nonconstant. This case needs a separate calculation because the two lowest distinct orders in the transfer of the determinant need not have the sign (FB19). Use the real alternating bracket
\[
                   [X,Y]=\det(X,Y)/W,\qquad \langle X\rangle=[C,X] .
\]
Thus \(\langle C'\rangle=1\). In particular
\[
       \langle L^2 C\rangle=2v',\qquad
       X:=\langle L^3 C\rangle=4v'''+6v v'.                     \tag{FB31}
\]
For the second formula, \(L^2 C=(v''+v^2)C+2v'C'\) and \(L C'=v' C+v C'\).

For this calculation write
\[
 \begin{split}
 Q(r)&=r^{1-j}\pi(r)
       =C+A r^2+B r^3+D r^4+E r^5+F r^6+G r^7+\cdots,\\
 a&=-\frac1{2(j+1)},\quad d=-\frac1{2(j+5)},\quad
 e=-\frac1{2(j+1)(j+3)}=\frac a{j+3},\quad
 \rho_*=\frac1{24(j+1)(j+3)(j+5)},\\
 A&=a v C,\qquad B=\beta C,\qquad \beta=2b^2 a-a v,\\
 E&=\tfrac e2 L^2 C+\text{a polynomial of degree at most one in }L
                             \text{ applied to }C,\\
 F&=d L D+\rho_* L^3 C+\text{a polynomial of degree at most two in }L
                             \text{ applied to }C .
 \end{split}                                                     \tag{FB32}
\]
The letters \(A,B\) in this calculation denote coefficients only. Formula (FB22) gives \(A,B\), and CP7 gives \(E\), using \(T=4b^2-2L\). To check \(F\), the new \(D\) contributes \(d L D\) by (FB22). With all other free data at positive shifts set to zero, degree three in \(L\) at shift six can only come from the constant part \(2L\) of the potential. Each potential insertion costs at least two degrees, and the coefficients \(V_m\) are all affine in \(L\). For the constant potential, the solution beginning with its leading harmonic times a radial series has pressure multipliers
\[
          \frac{(-L/2)^m}{m!(j+1)\cdots(j+m)}
                       \quad\hbox{at shift }2m .
\]
These follow by applying the two-dimensional Laplacian to a harmonic of degree \(j\) times \((s^2+t^2)^m\). To set its shift-four pressure to zero, subtract the solution beginning at that shift with the same shift-four input. The resulting cubic coefficient at shift six is
\[
          -\frac1{48(j+1)(j+2)(j+3)}
                    -\frac d{8(j+1)(j+2)}=\rho_* .
\]
This also accounts for the choice of free pressure rather than free harmonic data. We will not need a formula for \(G\).

Use the determinant test (FB6), dividing the pressure by \((\epsilon i r)^{j-1}\) and the field by \(r^{j-1}\), with bracket as above. Its finite expansion uses steps 1–3 of FB5. Put \(\ell=j-1\). At the endpoint \(\epsilon=-1\) for \(\lambda\to+\infty\), (FB14) gives the coefficients by the simpler expression
\[
       \left[Q(-ir),\ r^{-z-\ell}\mathcal V
                              \big(r^{z+\ell} Q(-r)\big)\right].
 \tag{FB33}
\]
There is no sign in front since \(\ell\) is odd. For the exact multipliers at all frequencies the terms below shift four are identically zero. At shift four the constant term in the expansion in \(1/z\) vanishes, and the leading \(1/z\) term and the shift-five constant term are respectively
\[
 \begin{split}
 & e^{\epsilon i\pi(z+\ell)/2}
       \frac{a v'}{z}\,[M(z+\ell)-M(z+\ell+2)],\\
 & e^{\epsilon i\pi(z+\ell)/2}(\epsilon i)^5 e v'
                         [-M(z+\ell+1)-M(z+\ell)] .
 \end{split}                                                     \tag{FB34}
\]
We justify this with the exact algebra as it will be important to project out both shifts completely. At shift four the terms involving \(D\) cancel by period four. The pressure corrections at two and three are parallel to \(C\). The direct degree-four single-side terms from \(S_z^\circ\) cancel by the same period four when acting on the leading input. To first order in \(1/z\) the commutator with \(\mathcal M_z\) comes from the degree-two action \(L/(2z)\) on \(A\), hence its bracket with \(C\) is \(a v'/z\). The sign in the first line is degree four minus degree two in \(\mathcal M_z\), using the period four. The cross product with the first pressure correction vanishes because the leading angular vectors there are parallel. At shift five the order-one part comes only from \(E\), with \(\langle E\rangle=e v'\). The errors to these orders are \(O(|z|^{-2})\) and \(O(|z|^{-1})\) respectively on the half-lines being used. In fact the **entire** coefficients at shifts four and five are scalar multiples of \(v'\). Indeed all remaining terms are brackets of parallel degree-zero and degree-one polynomials in \(L\) applied to \(C\), or involve \(L^2C\) paired with \(C\). At these orders no derivative of \(D\) can enter. These facts can be seen directly in (FB23) before division by the pressure, using that the number of appearances of \(L\) is at most half the total degree shift.

At a point with \(v'\ne0\), the two lines in (FB34) have leading factors bounded above and away from zero after the \(1/z\) in the first line is removed, by the nonvanishing statements after (FB24). Thus (FB15)–(FB18) apply with \(q=4\). On the positive high frequencies the coefficients of \(1/z\) and one in these two terms tend to \(2a v'\) and \((-1+i)e v'\), respectively. Thus the \(\gamma\) in the relation (FB16) has the limit
\[
                        \gamma=(j+3)(1+i).                       \tag{FB35}
\]
We cannot apply the sign test (FB19) to this number. We will instead use the remaining angular dependence. With fixed \(0<\delta_0<1/2\), the high-frequency form of (FB16)–(FB17) here is
\[
 \left\|1_{\{\lambda>N^{\delta_0}\}}\left(H_{N-1}-\gamma H_N/z\right)\right\|_2
      \le C F_{N-2}+ C e^{-c N^{\delta_0}} F_{N-1}.              \tag{FB36}
\]

## FB10. Angular projection at the next three orders

We use \(\equiv\) for equality of angular functions modulo constant multiples of \(v'\). This is only a vector-space quotient. We will not multiply a congruence by a nonconstant function. Each assertion of vanishing in this quotient follows by taking arbitrary fixed finite linear combinations of evaluations that annihilate \(v'\). In fact, taking an evaluation at any point and subtracting the appropriate multiple of one evaluation where \(v'\ne0\) suffices. The identities on subarcs extend by analyticity. We may use complex coefficients in these combinations after applying the real identities.

Denote the coefficient at \(r^l z^{-d_0}\) in (FB33) by \(D_{l,d_0}\), using the Laurent expansion for large \(z\). We claim that
\[
 \begin{split}
           D_{6,0}&\equiv0,\\
           D_{6,1}+\gamma D_{7,0}&\equiv0,\\
           D_{6,2}+\gamma D_{7,1}+\gamma^2 D_{8,0}&\equiv0,
 \end{split}                                                     \tag{FB37}
\]
where in using the last line we will have separately \(D_{6,1}\equiv D_{7,0}\equiv0\).

Here are the norm details of the extraction. Work at weight \(N+6\) in (FB13), now projected off \(v'\). Every shift below six vanishes identically by FB9. Restrict to \(\lambda>N^{\delta_0}\), using the subsequences of FB6 with the required shifted indices. Equation (FB13) through degree six gives the first line by (FB9), since its coefficient is \(D_{6,0}+O(1/|z|)+O(e^{-c\lambda})\). The degree-six constant term of the **exact** transfer after this projection vanishes as well. Indeed the pairs are \(C,F\) and \(A,D\), with \(B,B\) contributing zero. The period four gives the same multiplier difference between shifts six and zero as between shifts two and four, with the opposite sign when the order is reversed. Thus the constant term is proportional to \(\langle F\rangle-[A,D]=D_{6,0}/2\). This also follows by expanding the bracket with \(\mathcal M_z\) directly. On the high range the error of the replacement (FB14) at degree six can therefore be bounded by \(C e^{-c\lambda}/|z|\) after projection.

Through shift seven the terms that remain to within \(o(F_{N-1})\) have the form
\[
                  D_{6,1} H_N/z+D_{7,0}H_{N-1}.
\]
Use (FB16)–(FB17) and the exponential convergence in (FB35). On this range \(H_{N-1}=\gamma H_N/z+o(F_{N-1})\) in norm. On a subsequence the restricted \(H_{N-1}\) has norm at least \(c F_{N-1}\) by (FB18), which gives the second line. After separate vanishing as specified in (FB37), the shift-eight calculation to within \(o(F_{N-2})\) is
\[
            D_{6,2}H_N/z^2 + D_{7,1}H_{N-1}/(z-1)+D_{8,0}H_{N-2}.
\]
In fact the discarded rational remainders have norms bounded by \(C/N\) times the estimates in (FB15), (FB17) at the appropriate shifts, or by \(O(F_{N-3})\). For the exponentially small errors from the two preceding coefficients use
\[
              \sup_{\lambda>N^{\delta_0}}e^{-c\lambda}|N+i\lambda|=o(1).
\]
This permits comparison of \(e^{-c\lambda}H_N/z\) with \(H_N/z^2\), and of \(e^{-c\lambda}H_{N-1}\) with \(H_{N-1}/(z-1)\). On the same high range (FB16) divided by \(z-1\), then (FB16) shifted by one, give
\[
       H_{N-1}/(z-1)=\gamma H_N/z^2+o(F_{N-2}),\qquad
       H_{N-2}=\gamma^2 H_N/z^2+o(F_{N-2})
\]
in norm. The limiting multiplier (FB35) is independent of the integer shift. Apply (FB18) to \(H_{N-2}\). This proves the last line of (FB37).

We provide all the coefficient calculations. In addition to the symbols in (FB32) put
\[
         u=\langle D\rangle,\qquad w_*=\langle L D\rangle,\qquad
                   f_*=\langle F\rangle,\quad g_*=\langle G\rangle .
\]
For the action of \(\mathcal V\) on a term with exponent \(z+\ell+q\), let \(J_l(q)\) be its multiplier at degree shift \(l\). The entries needed are
\[
 \begin{split}
 J_0&=1,\quad J_1=0,\quad J_2(q)=L/(z+j+q),\\
 J_3(q)&=-\frac{(1+i)T}{4z}+O(z^{-2}),\qquad
 J_4(q)=\frac{L^2}{2z^2}+O(z^{-3}).
 \end{split}                                                     \tag{FB38}
\]
At each shift \(l\ge2\) the coefficient of \(1/z\) is affine in \(L\), that of \(1/z^2\) has degree at most two in \(L\). The error at \(J_3\) is affine as well. These assertions refer to each finite polynomial angular calculation on fixed inputs. To verify them, a term with \(m\) kernel insertions in \(\mathcal A\) or \(\mathcal B\) has at least \(m\) large-exponent denominators, because the active coordinate of the initial datum is integrated at every insertion. This holds also under triangular inversion and composition. The constant kernel gives \(J_2\) directly. For \(J_3\) the linear kernel is \(T((1-i)\xi+(1+i)\eta)/8\). Its two integrals with the active variable fixed at one are \(T(3-i)/16\) and \(T(3+i)/16\). With the rotation factors in \(\mathcal A_{-i}\mathcal B_{-1}^{-1}\) their signed combination is \((-i(3-i)-(3+i))T/16\). At shift four the quadratic kernel \(V_2\xi\eta/4\) is symmetric and cancels by the equal fourth powers of the two rotations. The double insertion of \(L/2\) has factor \(L^2/(8(z+j+q)(z+j+q+1))\) in either unrotated map. Those two direct terms cancel as well. The cross terms of inversion and composition give \(L^2/(2z^2)\) to the displayed order.

In (FB33) the contribution of left degree \(p\), right degree \(q\), and shift \(l\) is
\[
                 (-i)^p(-1)^q [Q_p,J_l(q)Q_q],
                  \qquad Q_p=[r^p]Q(r).                         \tag{FB39}
\]
Thus
\[
 \begin{split}
   D_{6,0}&=2(f_*-a v u),\\
   D_{6,1}&\equiv w_*-v u-2a^2 v v',\\
   D_{7,0}&=-(1+i)(g_*-\beta u-a e v v').
 \end{split}                                                     \tag{FB40}
\]
For \(D_{6,1}\), shift two supplies \([C,L D]+[D,L C]-[A,L A]\), shift three paired with \(B\) gives at most a multiple of \(v'\), shift four has no \(1/z\) coefficient, and the shift-six action on \(C\) is parallel to \(C\). Formula (FB39) with \(l=0\) gives the other two entries. Since \(\gamma=(j+3)(1+i)\), the real and imaginary parts of the second line in (FB37) separate. Hence both \(D_{6,1}\) and \(D_{7,0}\) vanish in the quotient, and
\[
           f_*\equiv a v u,\qquad w_*\equiv v u+2a^2 v v'.       \tag{FB41}
\]

For the final line we find
\[
 \begin{split}
       D_{6,2}&\equiv -4 v u-4a^2 v v'+aX/2-a v v',\\
       D_{7,1}&\equiv -eX/2+i e v v'-2(1+i)a^2 v v',\\
       D_{8,0}&=-2i\beta e v'.
 \end{split}                                                     \tag{FB42}
\]
Here is the accounting of all terms. For \(D_{6,2}\) the next term in \(J_2\) contributes
\[
      -(j+4)w_*+j v u+2(j+2)a^2 v v'
                         \equiv -4 v u-4a^2 v v'.
\]
The term \(J_4\) gives \(([C,L^2 A]-[A,L^2 C])/2=aX/2-a v v'\). The remaining shifts three and six give only multiples of \(v'\), by the degree bounds after (FB38) and (FB31). For \(D_{7,1}\) the second shift gives
\[
    -[C,L E]-i[E,L C]+[A,L B]+i[B,L A]
                 \equiv -eX/2+i e v v'-2(1+i)a^2 v v'.
\]
The third shift gives
\[
   -\tfrac{1+i}{4}\big([C,T D]+[D,T C]-[A,T A]\big)
       =-\tfrac{1+i}{4}\big(-2(w_*-v u)+4a^2 v v'\big)\equiv0.
\]
The fourth shift is absent to this order. The fifth shift paired with \(A\) and the seventh with \(C\) give at most a multiple of \(v'\). For \(D_{8,0}\) the pairs of even degrees cancel, leaving only the two orders of \(B,E\). This proves (FB42).

Using \((j+3)e=a\), the imaginary and real parts of the last line of (FB37) give, respectively,
\[
 \begin{split}
       -a X/2+a v v'-4(j+3)a^2 v v'&\equiv0,\\
       -4 v u-\big(4(j+4)a^2+2a\big)v v'&\equiv0 .
 \end{split}
\]
Equivalently
\[
       X\equiv (6+8/(j+1))v v',\qquad v u\equiv-3a^2 v v'.       \tag{FB43}
\]
But the formula for \(F\) in (FB32) and (FB41) require
\[
                 (d-a)v u+2d a^2 v v'+\rho_* X\equiv0 .
\]
Substitution of (FB43) gives zero in the quotient for the product of \(v v'\) with
\[
 a^2(3a-d)+\rho_*(6+8/(j+1))
      =\frac{-20j-56}{12(j+1)^3(j+3)(j+5)}\ne0 .
\]
Thus \(v v'\) is a constant multiple of \(v'\), impossible for a nonconstant real analytic function. This excludes the remaining case.

## FB11. Consequence

The contradiction proves that the real displacement \(h\) is identically zero on a buried collar. A compact smooth wall with this exact buried paraboloid and a physical match was excluded in CP5 using DA and L1. The proof did not require the actual collar away from the seam to coincide with any formal approximation, any nonvanishing pressure along the full circle, or a single-valued analytic extension of a phase around the corner. It excludes every completion satisfying the one-room assumptions with just the indicated rotational buried collar. It gives no exclusion here of a general buried collar with angular variation.


Use AGENTS.md to verify the above proof for the statement.