Run_id: 20261221T125352Z_6f59cbfd24e5. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
Use the circular coordinate conventions of CP1 with $\rho=b+x+O(x^2)$ on the positive arm of A. Prove Theorem AQ, given below, including all the required arguments in AG, KR and the adopted CP, K, J and FB inputs. The only content needed from DP3 is finite order at a smooth original Dirichlet wall point for every real projection; the local proof is included. Only the two-order conclusion under (J1) is used from J4, not its separate special corollary with (E7). The earlier FB proof of exact rotation supplies its single-channel calculations but not the missing uniform estimates for the new case. Check all uses of the genuine wave, angular and Mellin limits. No general CB assertion is made.
# Quasi-rotational buried collars without a restriction on the common profile

## AQ1. Result

Use the physical one-room mirror hypotheses of CP and the circular coordinates of E. There is no hidden common fluid. Write $a=H_A(u,\theta)$ for the smooth wall. On the buried arm assume
$$
 \sup_{\theta,\theta'}|H_A(-x,\theta)-H_A(-x,\theta')|
         \le C\exp[-c/(x\log(1/x))]\qquad(0<x<x_*).              \tag{AQ1}
$$

**Theorem AQ.** A physical mirror match is impossible. Here (AQ1) is imposed only on the angular oscillation. The reference profile can be arbitrary smooth, with no sign or decay assumption on its departure from the confocal paraboloid. No angular analyticity, prescribed pressure amplitude, wall five-jet or agreement with a formal Taylor series on an open interval is assumed.

. Proof:
# theorem thm:true_quasi_rotational_buried

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
Use the circular coordinate conventions of CP1 with $\rho=b+x+O(x^2)$ on the positive arm of A. Prove Theorem AQ, given below, including all the required arguments in AG, KR and the adopted CP, K, J and FB inputs. The only content needed from DP3 is finite order at a smooth original Dirichlet wall point for every real projection; the local proof is included. Only the two-order conclusion under (J1) is used from J4, not its separate special corollary with (E7). The earlier FB proof of exact rotation supplies its single-channel calculations but not the missing uniform estimates for the new case. Check all uses of the genuine wave, angular and Mellin limits. No general CB assertion is made.
# Quasi-rotational buried collars without a restriction on the common profile

## AQ1. Result

Use the physical one-room mirror hypotheses of CP and the circular coordinates of E. There is no hidden common fluid. Write $a=H_A(u,\theta)$ for the smooth wall. On the buried arm assume
$$
 \sup_{\theta,\theta'}|H_A(-x,\theta)-H_A(-x,\theta')|
         \le C\exp[-c/(x\log(1/x))]\qquad(0<x<x_*).              \tag{AQ1}
$$

**Theorem AQ.** A physical mirror match is impossible. Here (AQ1) is imposed only on the angular oscillation. The reference profile can be arbitrary smooth, with no sign or decay assumption on its departure from the confocal paraboloid. No angular analyticity, prescribed pressure amplitude, wall five-jet or agreement with a formal Taylor series on an open interval is assumed.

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


## DP3. Finite order of the true boundary pressure

Suppose toward a contradiction that for a subsequence and some fixed $\gamma>0$,
$(e+\delta_j)L^\gamma\to0$. Pass to a convergent subsequence of phases, with limiting projection $u_*=Z_*^{\phi_*}$ in the exterior. It cannot vanish identically since the unit incident real projection has modulus one on an unbounded sequence of planes and the scattered correction is $O(1/r)$. The smooth function
$$
             a_*(y)=\partial_t u_*(y,h_*(y))
$$
has a nonzero derivative of some finite order $m\ge0$ at $p$. Here is a proof of the finite-order assertion.

If all jets vanished, the zero boundary value and the equation solved for the second transverse derivative in flattened coordinates would make the whole solution flat. Lift to the harmonic function $e^\tau u_*$ in four dimensions and use smooth boundary normal coordinates on the product cylinder, orthonormal at the point. Odd reflection of the lifted function and even reflection of the density-weighted inverse metric $A$ give a weak divergence form equation across the plane, because the metric has zero mixed normal entries and the fluxes agree. The matrix is Lipschitz and $A(0)=1$ in matrix notation. Below are details of the elementary frequency bound so that no boundary analyticity assumption enters.

Use $v$ for this real reflected function, $n=4$, and set
$$
 \mu=\hat x^t A\hat x,\quad X=Ax/\mu,\quad
 H(r)=\int_{\partial B_r}\mu v^2,\qquad
 D(r)=\int_{B_r}\nabla v\cdot A\nabla v .
$$
Here $\mu=1+O(r)$ has bounded derivatives, $X=x+O(r^2)$ has derivative $\mathrm{Id}+O(r)$, and $X\cdot\hat x=r$. Neither $D$ nor $H$ can vanish at a small radius by the equation, oddness and nontriviality in the connected exterior. The identities
$$
 \begin{split}
 H'&=((n-1)/r+O(1))H+2D,\\
 D'&=((n-2)/r+O(1))D+2\int_{\partial B_r}(A\nabla v\cdot\hat x)^2/\mu
 \end{split}
$$
hold for almost all radii. For the first use $D=\int_{\partial B_r}v A\nabla v\cdot\hat x$ and integrate the tangential term by parts on the sphere; the tangential part of $A\hat x$ is $O(r)$ with bounded surface derivatives. For the second integrate the divergence of $X(\nabla v\cdot A\nabla v)-2(X\cdot\nabla v)A\nabla v$. The bulk term is $(n-2)D+O(rD)$ by the derivative estimates. These integrations hold on the two smooth halves with matching interface fluxes, or by local $H^2$ regularity. Weighted Cauchy gives $(\log(rD/H))'\ge-C$. Thus $rD/H$ is bounded above as $r\downarrow0$, and integration of the first identity gives $H(r)\ge c r^K$ for some finite $K$. This contradicts flatness.

Choose a fixed unit direction $\xi$ with $\partial_\xi^m a_*(p)\ne0$, by polarization (arbitrary for $m=0$). If $L$ remains bounded, (DP.3) yields a genuine limiting Helmholtz field across the ball agreeing with $u_*$ in the exterior by interior compactness. In this case the two graph identities already contradict the nonzero derivative as detailed in DP5.



# A negative arm close to rotation at a quasianalytic rate

## J1. A physical obstruction with no angular analyticity assumption

Use the one-room circular mirror geometry with unit plane $e^{iz_{\rm phys}}$, $M$ reversing $x$, the entire circular seam of radius $b$ in $x=0$ and the usual smooth arms with $H(0,\theta)=H_u(0,\theta)=0$. In particular the entire plane $x=0,\rho>b$ is in the unbounded common exterior. Use no hidden-common-fluid gluing. Assume the angular oscillation on the negative arm satisfies, for some $c,C>0$,
$$
 \sup_{\theta,\theta'}|H(-s,\theta)-H(-s,\theta')|
       \le C\exp\!\left[-\frac{c}{s^{2/3}\log(1/s)}\right]
                         \qquad (0<s<s_0).                     \tag{J1}
$$

**Theorem J.** Under (J1) and the five-jet (E7), a physical mirror match is impossible. There is no complex sector or angular Fourier decay assumption. The common reference profile in (J1) can be arbitrary smooth. No power-series convergence is imposed on either arm.

More generally, without (E7), a match under (J1) gives the same two distinct leading transverse orders in each cosine channel as in CP2 of the single-rotational-arm argument. Consequently the formal conclusion of CP3–CP4 applies. In particular the complete Taylor series of the graph must be that of the confocal paraboloid $\rho^2=b^2+2 b x$. In this last inference one uses the formal all-order calculation of CP. The exclusion under (E7) below is direct and requires only (T3) from the local recurrence.

The proof uses the full $3\pi/2$ opening of the glued fluid at the negative arm. The change of transverse variables to a half-plane has exponent $2/3$. A flat solution with the two nearly zero real boundary values at the stated rate is forced to vanish. No analogue based solely on flatness at the tip is used.

## proof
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

Suppose from now on that
$$
 h(u,\theta)=u^3/(4b^2)-\sqrt2\,u^4/(192b^3)
                 +u^5/(120b^2)+O(u^6).                      \tag{E7}
$$
The calculation in the companion sheet on the tenth order shows $T_2=T_6=0$ for *all* $c_2,c_6$. Thus $T_{10}$ is the first possible obstruction. It uses the physical $c_2,c_6$ in (E6), even if those functions vanish at some angles. If $s$ denotes geodesic distance on $\Sigma$ to the circle in a collar, and the angular variable is propagated on its normal geodesics, then the normal derivative $q$ into $E$ has expansion
$$
 q=2c_2 s+\sum_{j=2}^9 q_j(\theta)s^j+
             \frac{40}{\pi}T_{10}s^9\log s
               +O_{\rm ann}(s^{9+1/2}).                     \tag{E8}
$$
In particular $q$ belongs to $L^2$ on the compact face, smooth away from the seam. If $T_{10}\ne0$ as a function, *no* smooth buried wall forming a legal mirror pair in this geometry can give equal far fields. This test concerns every such completion of the fixed exterior. It provides no sufficiency claim at $T_{10}=0$.

## The physical recurrence

From now on take the actual exterior $W=\sqrt{\rho/b}Z$ and write $c=c_2$, $d_6=c_6$. All lower obstructions can be tested without dividing by $c$. Under (E7), at resonant degree $m=2\bmod4$ suppose the lower resonances have been made compatible. Vary the free center coefficient $c_m$ by a smooth complex $C$ at fixed graph, keeping all preceding data fixed. For $n=m+4$ one has the exact variation
$$
 \Delta T_n=
 \sigma\,\frac{m(m-2)(m+6)}{120 b^2(m+1)(m+3)}\,C,
 \qquad \sigma=\sin(m\pi/4).                                  \tag{T3}
$$
These are changes of the local algebraic recurrence. The physical free coefficients themselves are determined by the radiation problem. Equation (T3) describes how that true choice enters the obstruction.

To verify (T3), abbreviate $Y=\partial_\theta^2+1/4$, $L_0=1+b^{-2}Y$, $L_1=-2b^{-3}Y$, $L_2=3b^{-4}Y$. The changes at degrees $m$ and $m+1$ are $C r^m\cos(m\varphi)$ and zero. At degree $m+2$ the change is
$$
 r^{m+2}\left[
       -\frac{L_0 C}{4(m+1)}\cos(m\varphi)
                 +m h_3 C\cos((m+2)\varphi)\right].
$$
Indeed the trace correction of the first harmonic at this degree is $\sigma m h_3 C$, while $\cos((m+2)\pi/4)=-\sigma$. The degree $m+3$ change will have no effect at $m+4$ because $h_2=0$. At degree $m+4$ invert the Laplacian against $-L_0$ times the displayed degree $m+2$ term and $-L_2 t^2$ times the degree $m$ term. For a source at angular frequency $j$ the inverse denominator is $(m+4)^2-j^2$. Only frequencies $m+2,m-2$ contribute to the trace. In $t^2 r^m\cos(m\varphi)$ they have coefficients $1/4,1/4$. The two denominators are $4(m+3)$ and $12(m+1)$, with cosine trace factors $-\sigma,\sigma$. The trace changes from degrees $m,m+2$ are $\sigma m h_5 C$ and $-\sigma m h_3 L_0 C/(4(m+1))$. The sum is
$$
 \sigma m \left[
 h_5 C-\frac{h_3 L_0 C}{2(m+1)(m+3)}
                 +\frac{L_2 C}{24(m+1)(m+3)}\right],
$$
giving (T3) by cancellation of $Y$. In particular $T_2=T_6=0$ for arbitrary $c$ since at $m=2$ the operator vanishes and the lower equations are linear homogeneous. For $m\ge6$ the operator is an invertible scalar. This agrees with PC2 and PC12 of MT, rooms-04. In that notation $\alpha=0$, $d=h_3=1/(4b^2)$, $E=0$, $\mu=h_5=d/30$ and $\lambda_m=(m+1)(m+3)$. The trace multiplier here equals the PC12 multiplier $2b^2d(\lambda_m/15-1)$ times $\sigma m/(4b^2\lambda_m)$. We have computed it directly in the physical harmonic and center convention of (E3)–(E6). Thus at every subsequent resonance it is the **preceding** physical free coefficient that has to take a specified value. Formal solvability from PC12 gives no such equality for the outgoing field.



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




## Final simultaneous arithmetic for (CP9)

For each fixed $L$ the wall jet entries $a,c,d,h$ are independent of the channel. Once the two distinct orders of each channel are proved below, (CP9) holds at two different strictly positive $D$ for each integer $n\ge0$. If $\widehat h\ne0$, the product of those two roots is
$$
  \frac{L(L-2)a}{8\widehat h}\,2(B^2-A^2-2A).
$$
At $n=1$, $A=-3/4$ so the last factor equals $2B^2+15/8>0$ whereas it is negative for all sufficiently large $n$. No choice of the prefactor can make both products positive. Therefore $\widehat h=0$. An affine polynomial vanishing at both positive roots vanishes identically. The constant coefficient at $n=1$ now forces $a=0$. With $\widehat d=d$, the coefficient of $D$ yields $B(c+d)+A(d-c)=0$ in every channel. Since $A$ varies and $B>0$, $c=d=0$. Also $h=0$. With the already vanishing coefficient of degree $L+1$, this proves the induction through $O(s^{L+4})$ at each $L=4,8,\ldots$. In the coordinates of CP1 the formal graph is thus $t=0$, so $\rho=b(1+s)$ and $x=b(s+s^2/2)$, giving the stated paraboloid. The only CP2 input required here is the two-order fact, proved under the actual near-rotation hypothesis by J2–J4 below.

# A negative arm close to rotation at a quasianalytic rate

## J1. A physical obstruction with no angular analyticity assumption

Use the one-room circular mirror geometry with unit plane $e^{iz_{\rm phys}}$, $M$ reversing $x$, the entire circular seam of radius $b$ in $x=0$ and the usual smooth arms with $H(0,\theta)=H_u(0,\theta)=0$. In particular the entire plane $x=0,\rho>b$ is in the unbounded common exterior. Use no hidden-common-fluid gluing. Assume the angular oscillation on the negative arm satisfies, for some $c,C>0$,
$$
 \sup_{\theta,\theta'}|H(-s,\theta)-H(-s,\theta')|
       \le C\exp\!\left[-\frac{c}{s^{2/3}\log(1/s)}\right]
                         \qquad (0<s<s_0).                     \tag{J1}
$$

**Theorem J.** Under (J1) and the five-jet (E7), a physical mirror match is impossible. There is no complex sector or angular Fourier decay assumption. The common reference profile in (J1) can be arbitrary smooth. No power-series convergence is imposed on either arm.

More generally, without (E7), a match under (J1) gives the same two distinct leading transverse orders in each cosine channel as in CP2 of the single-rotational-arm argument. Consequently the formal conclusion of CP3–CP4 applies. In particular the complete Taylor series of the graph must be that of the confocal paraboloid $\rho^2=b^2+2 b x$. In this last inference one uses the formal all-order calculation of CP. The exclusion under (E7) below is direct and requires only (T3) from the local recurrence.

The proof uses the full $3\pi/2$ opening of the glued fluid at the negative arm. The change of transverse variables to a half-plane has exponent $2/3$. A flat solution with the two nearly zero real boundary values at the stated rate is forced to vanish. No analogue based solely on flatness at the tip is used.

## J2. A scalar corner lemma

Let $z=t+ix=r e^{i\phi}$. Suppose
$$
     D=\{0<r<r_1,\ |\phi|<\gamma(r)\},\qquad
                  \gamma(0)=3\pi/4
$$
with $\gamma$ smooth up to zero. Let $u$ be real, solving
$$
             \Delta u+V(t)u=0
$$
in $D$ with $V$ smooth near zero. Assume smoothness up to the open sides and that $u,\nabla u$ vanish to every order at the tip, uniformly in the closed sector. Suppose the traces on the two sides satisfy
$$
            |u|\le C\exp[-c/(r^{2/3}\log(1/r))].               \tag{J2}
$$
Then $u=0$ in a neighborhood of the tip in $D$.

First take a positive solution $p(t)$ of $p''+Vp=0$ near zero, for instance with data $1,0$ at zero. Write $v=u/p$. Then $\operatorname{div}(p^2\nabla v)=0$, so there is a real conjugate $v^*$ with
$$
               v^*_t=-p^2 v_x,\qquad v^*_x=p^2 v_t .
$$
The sector is simply connected. The conjugate has a common limit at zero by integration along the central ray and small angular arcs. Choose the limit zero, giving the same all-order flatness. The function $f=u+i v^*/p$ satisfies
$$
            \partial_{\bar z} f
                 =(\partial_{\bar z}p/p)\bar f .               \tag{J3}
$$
Indeed the two derivatives of $v^*$ cancel those of $v$ in $\partial_{\bar z}f$. Thus $\partial_{\bar z}f=A f$ with $A$ bounded measurable, using $A=0$ at the zeros of $f$.

### A conformal coordinate at the corner

We justify the only geometric regularity needed for straightening. The map $Z=i z^{2/3}$ on the indicated branch sends the sector near zero to the side above a graph $\Im Z=h(\Re Z)$ with $h(0)=h'(0)=0$ and $h$ of class $C^{2,\alpha}$ for any fixed $0<\alpha<1/2$. Indeed if $a=r^{2/3}$, the two boundary curves have horizontal components $\pm a(1+O(a^3))$ and vertical components $a^{5/2}$ times smooth functions of $a^{3/2}$. This follows from $\gamma(r)=3\pi/4+O(r)$ with smooth coefficients. The horizontal change has nonzero derivative, and the two vertical jets agree through order two. The $C^{2,\alpha}$ assertion follows by differentiating these formulas.

Here are details of a local conformal parametrization to fix the boundary scale. Dilate by a small factor in the argument and its inverse in the value, using $h_\delta(x)=\delta^{-1}h(\delta x)$ near zero and a smooth cutoff on $|x|\le2$. Its $C^{2,\alpha}$ norm tends to zero since the value and first derivative vanish at zero. Use the holomorphic Cauchy integral
$$
       \mathcal C g(\zeta)=\frac{1}{\pi i}\int_\mathbb R
                         \frac{g(t)}{t-\zeta}\,dt
                    \qquad (\Im\zeta>0)
$$
on real compactly supported data, with boundary value $g+i\mathcal H g$. For a fixed compact support the boundary transform is bounded in $C^{j,\alpha}$ for $j=0,1$ and the Cauchy integral and its first derivative for $j=1$ extend continuously to the closed upper half-plane with the corresponding uniform bounds. To recall a proof, the real part is the Poisson integral. For the boundary imaginary part subtract $g(x)$ in the symmetric principal value on $|t-x|\le1$, giving an integrable majorant $C |t-x|^{\alpha-1}$. The far part is bounded by the support and the supremum. For a difference at two centers distance $d<1/4$ apart, split at $|t-x|=2d$. On the inner interval subtract the value at each singularity separately. Each integral is $O(d^\alpha)$, including the constant difference times the bounded principal value over the displaced interval. On the complement use the difference of the kernels times $g(t)-g(x)$, bounded in integral by $C d\int_{2d}^\infty r^{\alpha-2}dr$. The subtraction of the same constant in the full principal-value difference has zero contribution. This gives the Hölder bound. Convergence to the boundary follows by the same local subtraction, and integration by parts commutes with one derivative. The uniform interior bounds also follow by the maximum principle and decay away from the support.

Solve for a real $g\in C^{1,\alpha}$ supported in $[-3,3]$ by
$$
                   g(x)=h_\delta(x-\mathcal H g(x)).
$$
This is a contraction on a fixed small ball. The support stays within the indicated interval since $\|\mathcal H g\|_\infty<1$. For the Lipschitz bound use the integral of $h_\delta'$ along the segment between the two arguments. Its $C^{1,\alpha}$ norm after composition is $O(\|h_\delta\|_{C^{2,\alpha}})$ on this ball by the chain rule and the preceding bounds. The fixed point gives a holomorphic map $\zeta\mapsto\zeta+i\mathcal C g(\zeta)$ whose boundary is precisely the graph. Its first derivative is uniformly close to one in the closed upper half-plane. Thus it is bi-Lipschitz there by integration along line segments and maps an upper neighborhood of the preimage of zero onto the desired side locally. For the latter assertion one can extend the map as a $C^1$ function across the real line by first-order reflection $F(x-iy)=2F(x)-F(x+iy)$, $y>0$, and use the real inverse function theorem. Boundary orientation chooses the upper side.

Undo the dilation and translate the real parameter to put the vertex at zero. Composing with the inverse of the power map gives a conformal parametrization $z=\Phi(\zeta)$ from a small upper half-disk with
$$
          |\Phi(\zeta)|\asymp|\zeta|^{3/2},\qquad
          |\Phi'(\zeta)|\le C|\zeta|^{1/2}.                     \tag{J4}
$$

### A real-boundary integrating factor

Pull (J3) to this half-disk. The coefficient becomes $(A\circ\Phi)\overline{\Phi'}$, bounded by (J4). On a smaller disk extend it to the lower half by conjugate reflection and cut it off by a real radial cutoff equal to one near the center, obtaining $B$ on the plane. Put
$$
              S(\zeta)=\frac1\pi\int_\mathbb C
                        \frac{B(w)}{\zeta-w}\,dA(w) .
$$
Then $S$ is bounded, Hölder continuous of every exponent below one, and real on the real axis. Indeed conjugate symmetry gives reality, and splitting the kernel difference at twice the distance $d$ between the points gives the local bound $C d(1+|\log d|)$. We have $\partial_{\bar\zeta}S=B$ in distributions by the Cauchy kernel identity. Thus
$$
                  F=e^{-S}(f\circ\Phi)
$$
is holomorphic on a small upper half-disk. To check the product with the merely bounded coefficient, mollify $S$ locally and use uniform convergence of the factors and local $L^1$ convergence of their $\bar\partial$ derivatives. This gives zero distributional $\bar\partial$ and hence holomorphy, also by mollifying the continuous product. The function $F$ is Hölder continuous up to the diameter, flat at zero uniformly in the closed half-disk, and its real part there satisfies
$$
             |\Re F(x)|\le C\exp[-c/(|x|\log(1/|x|))]           \tag{J5}
$$
for small real $x\ne0$. This is precisely where the real boundary value of $S$ and the exponent in (J4) enter.

## J3. Holomorphic uniqueness at the threshold

Choose a real smooth cutoff supported inside the diameter interval and equal to one near zero, and let $g(x)$ be the cutoff times $\Re F(x)$. It is compactly supported and Hölder continuous. The function $F-\mathcal C g$ has zero real part on an interval about zero and therefore extends holomorphically across it by Schwarz reflection. Along $\zeta=i y$, $y\downarrow0$, the Cauchy integral has the full asymptotic series with coefficients
$$
             d_n=\frac1{\pi i}\int_\mathbb R g(x)x^{-n-1}\,dx .
$$
Indeed expand the kernel by finite geometric division, using $|x-iy|\ge |x|$ and the integrability at every fixed negative power granted by (J5). Flatness of $F$ implies that these coefficients are the negatives of the Taylor coefficients of the holomorphic difference. Hence $|d_n|\le C R^n$ with fixed finite $R$, enlarged to be positive.

Set $h(t)=g(1/t)$ for real $t\ne0$ and $h(0)=0$. This function is zero near zero, continuous, and
$$
       |h(t)|\le C e^{-c |t|/\log(e+|t|)},\qquad
       \left|\int_\mathbb R h(t)t^n\,dt\right|
                              \le C R^{n+1}\quad(n\ge0),        \tag{J6}
$$
by the substitution $x=1/t$ in $d_{n+1}$. We prove that $h$ must be compactly supported.

Write $\widehat h(\xi)=\int h(t)e^{-it\xi}dt$ on the real line. Its derivatives at zero are bounded by the second estimate of (J6), so the formal Taylor series defines an entire function $P$ with $|P(\xi)|\le C'e^{R|\xi|}$. On the real line the first estimate gives
$$
       |\widehat h^{(n)}(\xi)|
           \le C_1 C_2^n n!\prod_{j=1}^n\log(e+j).
                                                                    \tag{J7}
$$
To see the bound, retain half the exponential for integration and bound the supremum of $t^n\exp[-c t/(2\log(e+t))]$ for $t\ge0$ by $(C n\log(e+n))^n$ for $n\ge1$. Indeed for $t=s n\log(e+n)$ with $s\ge1$, $\log(e+t)\le C\log(e+n)(1+\log s)$, and $s e^{-c' s/(1+\log s)}$ is bounded. For comparison with the displayed product use $\log(e+j)/\log(e+n)\ge j/n$ for $j\le n$, by concavity, and $n^n/n!\le e^n$. This proves (J7). The derivatives of $P$ satisfy the same type of bounds on every finite real interval by its Taylor series and the bounds on its coefficients.

For clarity here is the needed quasianalytic argument. On any finite interval containing zero apply it to $L=\widehat h-P$, with derivative bounds $M_n$ equal to the right side of (J7) with suitably increased constants. Then $\mu_n=M_n/M_{n-1}=C_2 n\log(e+n)$ is increasing and $\sum_{n\ge1}1/\mu_n=\infty$. The continuous function
$$
            b(x)=\sup_{j\ge0}|L^{(j)}(x)|/(e^j M_j)
$$
vanishes at zero. Continuity follows from the uniform tail estimate $e^{-j}$. If $b(x)\ge e^{-q}$ for a positive integer $q$, Taylor's estimate through derivative $q$ gives
$$
                 b(y)\le b(x)\exp(e\mu_q |y-x|).
$$
For $j<q$, bound the Taylor coefficients at $x$ by $b(x)e^{j+i} M_{j+i}$ and the order-$q$ remainder derivative by $M_q\le b(x)e^q M_q$. Divide by $e^j M_j$ and use $M_{j+i}/M_j\le\mu_q^i$. For $j\ge q$ the uniform tail suffices. A path from zero to a positive value of $b$ would therefore cross successive levels $e^{-q}, e^{-(q-1)}$ at distances at least $1/(e\mu_q)$. Taking first crossings gives disjoint intervals of infinite total length, impossible. Hence $\widehat h=P$ on the real line.

One can conclude compact support directly by Gaussian inversion. For $\delta>0$ integrate
$$
       \frac1{2\pi}\int_\mathbb R e^{it\xi-\delta\xi^2}P(\xi)\,d\xi .
$$
This equals convolution of $h$ with the unit-mass Gaussian of variance $2\delta$ by Fubini. For $t>2R$ shift the contour upward by $i S_0/\delta$, $S_0=(t-R)/2$. The entire growth bound justifies the shift by rectangular contours and bounds the result by
$$
    C\delta^{-1/2}
       \exp\!\left(\frac{-t S_0+S_0^2+R S_0+R^2/4}{\delta}\right).
$$
The exponent numerator is strictly negative. Letting $\delta\downarrow0$ proves $h(t)=0$. The downward shift handles $t<-2R$. Thus $g$ vanishes near zero. Now $F$ itself extends by Schwarz reflection near zero and must vanish by flatness. Equation (J3) and the nonzero integrating factor give $u=0$ near the tip. This proves the scalar lemma.

## J4. Applying the scalar lemma to the fixed plane wave

Assume a physical match. Then the real fluid union near the circle is covered by the two own exteriors and the fields agree on their overlap by equality of far fields, exterior uniqueness and the one-room assumption. The glued field is even in $x$ and has common smooth jets at the seam by the original smooth boundary regularity and agreement in the open exterior wedge. Its weighted version is $W=\sqrt{\rho/b}$ times that field, with $z=t+ix$ as above and $t=\rho-b$.

Write the two real angular bounds of this fluid as $\pm\alpha(r,\theta)$ about the central positive ray. Then $\alpha(0,\theta)=3\pi/4$. By (J1),
$$
      |\alpha(r,\theta)-\alpha(r,\theta_0)|
                  \le C'\exp[-c'/(r^{2/3}\log(1/r))]
$$
uniformly for any fixed $\theta_0$. Indeed $r=(s^2+H(-s,\theta)^2)^{1/2}$ with derivative in $s$ bounded away from zero, and $s/r\to1$ uniformly. Use the mean value theorem to compare the two inverse parameters and the angle formulas at that radius. Any fixed power loss from dividing by $r$ can be absorbed by a decrease of the positive exponential constant. Thus one can take
$$
      \gamma(r)=\alpha(r,\theta_0)
                  -2C'\exp[-c'/(r^{2/3}\log(1/r))]
$$
as a smooth rotational inner sector through the edge. All its circles, including the two sides at positive radii, lie in the true fluid. The field on those sides satisfies (J2) uniformly in $\theta$ because its trace at each actual wall is zero, the angular path length to that wall is bounded by $C r$ times the indicated exponential, and the physical gradients are uniformly bounded up to the wall. No estimate is assumed at an artificial completion inside the material.

For $n\ge0$ let
$$
        W_n(t,x)=\frac1{2\pi}\int_0^{2\pi}
                              W(t,x,\theta)\cos(n\theta)\,d\theta .
$$
The equation of any real linear combination of the components is the scalar equation of J2 with
$$
             V(t)=1+(1/4-n^2)/(b+t)^2 .
$$
There is no constant required uniformly in $n$ in the scalar lemma.

The two components in each channel are independent in the sector. Here is the physical argument, including the change necessitated by the approximate side traces. The plane $x=0,\rho>b$ is in the unbounded common fluid. By compactness of each full circle, complete fluid circles with $\rho>0$ connect the sector to the region outside a sufficiently large ball. Analytic interior continuation of the meridian equation therefore propagates a vanishing real component to that outer region. Removing the positive weight, the incident cosine coefficient is $i^n P_n(\rho)$ with $P_n$ real analytic and nonzero as a function. This follows by expanding $e^{i\rho\cos\theta}$ and using orthogonality of cosines. The first nonzero power occurs at order $n$, and only powers of the same parity occur. Taking $|x|\to\infty$ at fixed $\rho$ with $P_n(\rho)\ne0$ shows that the real projection annihilates $i^n$ because the scattered coefficient decays.

Thus the scattered cosine coefficient times $i^{-n}$ is real in the outer region. Multiplication by $\cos(n\theta)$, with the conventional factor two for $n>0$, reconstructs a regular outgoing Helmholtz solution there. Indeed this is just a bounded real projection by rotations and reflection of the scattered field in the exterior of the ball, preserving the equation, regularity also at the axis, and radiation. A real outgoing solution is zero there by the imaginary flux identity and Rellich. The total coefficient consequently equals the incident coefficient on the sector as well by continuation. But on its sides $\rho=b+r\cos\gamma(r)$ has derivative $\cos(3\pi/4)\ne0$ at zero. A nonzero analytic $P_n$ cannot have a flat restriction to this curve at the endpoint. This contradicts (J2) for the complex cosine coefficient, proving independence.

Each nonzero real combination now has finite order at the vertex. Otherwise its smooth common jets would be zero, giving the uniform flatness of the function and its gradient as required in J2, and hence an identically vanishing combination. Its leading homogeneous polynomial is harmonic in $(t,x)$, even in $x$, and has zero traces on the two limiting arms by (J2). The allowed orders are $j=2\bmod 4$, with the one-dimensional leading harmonic $r^j\cos(j\phi)$. By cancelling proportional leading coefficients if necessary, one obtains **two distinct** finite orders in every cosine channel.

Finally the Taylor coefficients of the wall are independent of angle at every order by (J1) and smoothness across the edge. Formal restriction to the two negative faces is zero to every order by the smooth physical traces, and this uses precisely those common coefficients. Equivalently one can substitute the rotational inner arms in the formal restriction since their difference has zero jet. Each projected meridian field obeys the same formal relations, including the zero formal trace on the reflected arm, with $1/4-n^2$ in place of $\partial_\theta^2+1/4$ on that channel. In particular the traces on the corresponding **positive** formal arms vanish too, by smooth Taylor substitution through zero. Only the formal identities are used in this last assertion.

Under (E7), the existence of a first nonzero order $j\ge6$ is already impossible. The earlier amplitudes are zero, the new one is nonzero, and the compatibility multiplier at order $j+4$ is
$$
      \sin(j\pi/4)\,\frac{j(j-2)(j+6)}
                     {120 b^2 (j+1)(j+3)}
$$
by (T3), hence cannot give zero. We have just proved the existence of such an order even in the single channel $n=0$. This contradiction proves the main assertion.

Without (E7), all the formal inputs for CP3–CP4 are now available for every $n$, namely the common rotational jets, the exact meridian equation and two distinct finite orders per channel. Those calculations use no further equality of the real graph with its Taylor series. They give the stated confocal-jet conclusion with precisely their original scope. This argument does not identify a merely smooth angularly varying arm with an exact rotational germ, nor does it settle the general three-dimensional uniqueness problem.




# From a nearly confocal buried arm to an exact exposed paraboloid

## K1. Statement and the real fluid domain

Use the circular one-room mirror setting of CP, wave number one, incident $e^{iz_{\rm phys}}$ with coefficient exactly one. Write $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$. Put $U=(\rho-b+x)/(2b)$, $V_0=(\rho-b-x)/(2b)$ and use the real conformal transverse coordinates
$$
          U+i V_0=P(s+it),\qquad P(w)=w+\tfrac{1-i}{4}w^2 .
                                                                    \tag{K1}
$$
Reflection in $x=0$ interchanges $s,t$. The actual wall is $t=H(s,\theta)$ with fluid above and the buried arm at $s<0$. The exact graph $t=0$ is the paraboloid $\rho^2=b^2+2 b x$, since there $\rho=b(1+s)$ and $x=b(s+s^2/2)$.

**Theorem K.** A physical mirror match is impossible if the entire buried arm near the seam satisfies
$$
          |H(-x_0,\theta)|\le C\exp\!\left[
               -\frac{c}{x_0^2\log(1/x_0)}\right]
               \qquad (0<x_0<x_*,\ \theta\in S^1)               \tag{K2}
$$
for fixed positive $c,C$. In particular the negative wall need not be rotational or analytic. Neither an angular Fourier rate nor a complex meridian sector is assumed. This result concerns the absolute displacement from the confocal graph. Theorem J uses only angular oscillation and a different rate in its exclusion away from the confocal jets.

The proof will use the separated meridian equation of (CP5), a pair of integral operators reducing it to a wave equation, and moment estimates on three complex curves. A single-valuedness conclusion will come from the Cauchy transform of those moments. All powers and displacements in the proof are exact apart from explicitly bounded remainders.

Suppose that a match exists. The physical fields agree on the unbounded common exterior by Rellich and continuation. The no-hidden-fluid assumption makes this their whole overlap. Glue them on the union of the two own exteriors and call the result $Z$. It is even in $x$ by the incident symmetry and uniqueness. Each original field has smooth real jets up to its own wall. At the circle these jets agree by equality in the exterior wedge. They give the same Taylor expansions with uniform remainders in the local union of the two fluids. On either buried face the trace is zero. In particular these properties hold for $W=\sqrt{\rho/b}\,Z$ after (K1).

By (K2), all Taylor coefficients of $H$ at $s=0$ are zero. Smoothness through the seam gives the same jets on the positive side. Thus the formal series of $W$ on $t=0$ and on $s=0$ are identically zero by the actual smooth boundary conditions and reflection.

Choose
$$
       \delta(x_0)=C_1\exp[-c_1/(x_0^2\log(1/x_0))]
$$
with $C_1>C$ and $0<c_1<c$. Decrease the working radius so that $\delta$ is increasing, $\delta(x_0)/x_0$ increasing and $\delta(x_0)\ll x_0$. For $\sigma>\delta(x_0)$ small, the segment
$$
                  s=\sigma,\qquad -x_0\le t\le x_0
                                                                    \tag{K3}
$$
consists of full fluid circles. For $t<0$ use $\sigma>H(t,\theta)$, the reflected fluid side. For $t\ge0$ use $\max(s,t)>0$ and the vanishing first derivatives of the two graphs to choose the fluid with the larger normal variable. This also applies at $\sigma=\delta(x_0)$ by the strict margin to the bound (K2). At the lower endpoint $W(\delta(x_0),-x_0,\theta)=O(\delta(x_0))$ uniformly in angle by integrating the physical derivative from the true reflected wall. At the upper endpoint $W(\delta(x_0),x_0,\theta)=W(0,x_0,\theta)+O(\delta(x_0))$ since the horizontal segment is in the open fluid. These conclusions also hold for all shorter segments with the same $\sigma=\delta(x_0)$ and $|t|\le x_0$, with the same absolute error bound.

Take **any** fixed angular Fourier coefficient of $W$ on full fluid circles and denote it by $Y(s,t)$. The equation is
$$
    (\partial_s^2+V(s)+\partial_t^2+V(t))Y=0,\qquad
    V(s)=b^2(1+s)^2+(1/4-n^2)(1+s)^{-2},                       \tag{K4}
$$
where $n\in\mathbb Z$. To check it, $\rho/b=1+U+V_0=(1+s)(1+t)$ and $2|P'(s+it)|^2=(1+s)^2+(1+t)^2$. Apply the conformal scaling to the equation for the conjugated field in (E1). All angular derivatives are integrated over the full circle inside the fluid. The coefficient $Y$ is symmetric in $s,t$, and
$$
                         F(\sigma)=Y(\sigma,0),\quad \sigma>0
$$
is flat at zero with its real derivatives. No nonzero amplitude assumption is made on this coefficient.

## K2. Continuation in the positive normal coordinate

For the moment $\sigma>0$ is real and fixed. Consider the one-dimensional wave problem in $(\tau,t)$
$$
 \begin{split}
 B_{\tau\tau}-B_{tt}&=(V(\sigma+i\tau)+V(t))B,\\
 B(0,t)&=Y(\sigma,t),\qquad B_\tau(0,t)=iY_s(\sigma,t) .
 \end{split}                                                      \tag{K5}
$$
For $\sigma\ge\delta(x_0)$ it is defined on $|\tau|+|t|\le x_0$ by (K3). The initial functions and every fixed number of derivatives in $\sigma,t$ have uniform bounds there. This follows from the two physical smooth extensions with common jets and the analytic change of coordinates. More precisely the relevant intervals lie in the open union, and at each point the field and all derivatives can be estimated from one of the original smooth fields, uniformly on this compact collar. Differentiating under the angular integral is legitimate around each full circle.

The solution exists, is smooth, and satisfies uniform bounds for each fixed order of derivatives in $\sigma,\tau,t$ on the indicated diamonds. For example for $\tau\ge0$ use the d'Alembert formula, adding to the homogeneous wave its forcing integral
$$
    \frac12\int_0^\tau\int_{t-(\tau-r)}^{t+(\tau-r)}
                   (V(\sigma+i r)+V(h))B(r,h)\,dh\,dr .
$$
The integral is a contraction in uniform norm for small $x_0$. One may use negative times by reversing time. Derivatives in the parameters and $t$ obey the differentiated integral equation with the same leading operator and bounded lower terms, by translation of the integration interval. The first time derivative follows by differentiation of the limits, and further ones from the equation. These arguments also give uniqueness. The function $B_\tau-i\partial_\sigma B$ solves the homogeneous equation with zero initial data, by (K4), the initial data in (K5) and analyticity of the coefficient $V(\sigma+i\tau)$. Thus $B(\tau,0)$ defines a holomorphic continuation
$$
             F(\sigma+i\tau)\qquad
             \big(\sigma>\delta(|\tau|),\ |\sigma+i\tau|<r_0\big).
                                                                    \tag{K6}
$$
The boundary curves at $\sigma=\delta(|\tau|)$ away from zero are also interior to local continuations, because (K3) had strict physical clearance. Derivatives in (K6) of any fixed order are bounded. They satisfy all-order flatness there. Indeed at each real $\sigma$ all real derivatives are flat as $\sigma\downarrow0$. Taylor expansion along the vertical segment with the uniform bound on any desired next derivative proves the assertion. The domain in (K6) is star-shaped towards zero due to the monotonicity of $\delta(x_0)/x_0$.

## K3. A corrected trace and an approximate relation on two curves

For $|\sigma|$ small take the analytic kernel $K_\sigma(q,h)$ with
$$
 \begin{split}
   (K_\sigma)_{qq}-(K_\sigma)_{hh}&=V(\sigma+h)K_\sigma,\\
   K_\sigma(q,q)&=\tfrac12\int_0^q V(\sigma+v)\,dv,\qquad
   K_\sigma(q,-q)=0 .
 \end{split}                                                       \tag{K7}
$$
In variables $(q+h)/2,(q-h)/2$ this is an analytic double Volterra problem. The iterated integral series converges on a fixed small complex product by the two factorials, also holomorphically in $\sigma$. Set
$$
             T_\sigma f(q)=f(q)+\int_{-q}^{q}K_\sigma(q,h)f(h)\,dh .
$$
Then $(T_\sigma f)''=T_\sigma(f''+V(\sigma+\cdot) f)$. Indeed differentiate twice and integrate by parts on the right. The second derivative terms in the kernel agree by (K7), the terms in $f'(\pm q)$ agree, and the residual coefficients of $f(q),f(-q)$ are respectively
$$
   2((K_\sigma)_q+(K_\sigma)_h)(q,q)-V(\sigma+q),\qquad
   2((K_\sigma)_q-(K_\sigma)_h)(q,-q).
$$
Both vanish by the two characteristic values. The identity also holds on the imaginary segment using differentiation with respect to the complex line parameter $q=i\tau$, i.e. $\partial_q=-i\partial_\tau$. No analytic extension off the segment is needed for this integration by parts.

Apply $T_\sigma$ in $q=i\tau$ and $T_0$ in the real coordinate $t$ to (K5). The integrals use points of the same diamond, so the operations commute and the transformed function is a free wave there. For a free wave the sum of its values at $(\tau,t)=(x_0,0),(-x_0,0)$ equals the sum at $(0,x_0),(0,-x_0)$ by d'Alembert. Each operator at its parameter zero preserves the value. Write $K=K_0$ and
$$
  K^o(q,h)=K(q,h)-K(-q,h),\qquad
  D(q)=F(q)+\int_0^q K^o(q,h)F(h)\,dh .                        \tag{K8}
$$
This $D$ is holomorphic and flat on (K6), with bounded derivatives of all fixed orders. One may integrate on radial segments from zero or use path independence with the zero endpoint by boundedness.

Take $\sigma=\delta(x_0)$. The sum on the real $t$ axis after the transformations is
$$
 Y(\sigma,x_0)+Y(\sigma,-x_0)+\int_{-x_0}^{x_0}
                                  K^o(x_0,h)Y(\sigma,h)\,dh .
$$
For $h<0$ all $Y(\sigma,h)=O(\delta(x_0))$ as in K1. For $h\ge0$ replace them by $Y(0,h)=F(h)$ with the same error by symmetry. Thus the sum is $D(x_0)+O(\delta(x_0))$.

On the imaginary axis the corresponding sum is
$$
 \begin{split}
 F(\sigma+ix_0)+F(\sigma-ix_0)
 +\int_{-ix_0}^{ix_0}
        (K_\sigma(ix_0,h)-K_\sigma(-ix_0,h))F(\sigma+h)\,dh .
 \end{split}
$$
Split the integral at zero and reverse the first part. On each part the kernel becomes $K^o(\sigma\pm i x_0,\sigma+h)$ with error $O(\sigma)$, using the corresponding sign and the reversal. Adding the missing short integrals from $0$ to $\sigma$ costs $O(\sigma)$ as well. Thus the exact wave identity implies
$$
    D(\delta(x)+i x)+D(\delta(x)-i x)-D(x)=O(\delta(x)),
                       \qquad x\downarrow0 .                    \tag{K9}
$$
We use $x$ from here through K5 for this scalar parameter, unrelated to the original Cartesian coordinate. In particular (K9) does not assume access to the exact imaginary axis.

## K4. Moment control on three curves

We show that (K9) forces $D=0$. Put $p=2/3$. For $t=x^{-2}$ large and $\pm$ the two signs set
$$
        z_\pm(x)=\delta(x)\pm i x,\qquad
        T_\pm(t)=-1/z_\pm(x)^2,\qquad T_0(t)=t .
$$
In particular
$$
          |T_\pm-t|+|T_\pm'-1|
                         \le C\exp[-c t/\log(e+t)]              \tag{K10}
$$
with possibly adjusted positive constants. This follows by differentiation of $\delta$ and absorption of polynomial powers of $t$ in its exponential. The same type of bound holds for each fixed further derivative of the differences. The three curves are disjoint for finite large $t$, the first above and second below the positive real axis, and have real part increasing with uniformly positive derivative. Orient them by increasing $t\ge t_0$ where $t_0$ is sufficiently large. On them define the complex measure $\nu$ by these densities with respect to **complex** $dT$:
$$
 \begin{array}{c|c}
       T_+(t) & \tfrac12 T^{p/2-1}D(i/\sqrt T)\\
       T_-(t) & \tfrac12 T^{p/2-1}D(-i/\sqrt T)\\
       T_0(t) & -\tfrac12 T^{p/2-1}D(1/\sqrt T).
 \end{array}                                                       \tag{K11}
$$
Use the branches about the positive real $T$ axis. All three densities are rapidly decreasing by flatness. If $b_j(t)\,dt$ are the resulting measures with real parameters for $j=+,-,0$, then by (K9)–(K10)
$$
              |b_+(t)+b_-(t)+b_0(t)|
                         \le C\exp[-c t/\log(e+t)] .             \tag{K12}
$$
Only the sum, including the factors $T'_j$, needs this estimate.

The even moments are bounded geometrically. For $n\ge0$ set $P=p+4n$, $x_*=1/\sqrt{t_0}$. Direct substitution in (K11) gives
$$
 \begin{split}
 \int T^{2n}d\nu(T)
  &= e^{i p\pi/2}\int_{0}^{z_+(x_*)} q^{-P-1}D(q)\,dq
       +e^{-i p\pi/2}\int_{0}^{z_-(x_*)} q^{-P-1}D(q)\,dq\\
  &\qquad-\int_0^{x_*} q^{-P-1}D(q)\,dq .
 \end{split}                                                       \tag{K13}
$$
For instance along the upper curve $q=i/\sqrt T$ and $dq=-q\,dT/(2T)$. In reversing the integration limits one uses $e^{i P\pi/2}=e^{i p\pi/2}$. The integrals from zero are taken on the respective curves. They can all be deformed to the last radial path followed by paths joining the endpoints in the closed domain of (K6) away from zero. For example use circular arcs and short radial paths. The small closing arcs at zero contribute nothing by flatness for each fixed $P$. The common radial contribution cancels since $2\cos(p\pi/2)=1$. The remaining paths have a fixed positive minimum radius and bounded length. This proves
$$
                      \left|\int T^{2n}d\nu(T)\right|
                                  \le C R^{2n}                 \tag{K14}
$$
with finite $R$. This computation uses the curves themselves, not a replacement of the moments by approximate real moments.

### Quasianalyticity and the Cauchy transform

Let $\nu_e$ denote the sum of $\nu$ and its image under $T\mapsto-T$, and define for real $\xi$
$$
                      G(\xi)=\int e^{-i\xi T}\,d\nu_e(T).
$$
This is smooth because the curves lie in a fixed horizontal strip and have every absolute moment finite. All odd moments vanish, and (K14) bounds the even ones geometrically. Thus the formal Taylor series of $G$ is entire with growth at most $C e^{R|\xi|}$. We check it agrees on the real axis, which is essential for contour arguments with these nonreal measures.

On any fixed bounded real interval of $\xi$ the $n$-th derivative integrand is $L(T)=(-iT)^n e^{-i\xi T}$. Use (K12) for the common term $L(t)$ and (K10) for each difference $L(T_\pm(t))-L(t)$. Since the $b_j$ are bounded, the total absolute value of the **combined** integrand at parameter $t$ is at most
$$
             C^{n+1}(1+n)(1+t)^n e^{-c t/\log(e+t)} .
$$
This follows from the derivative in $T$ on the short joining segments, whose imaginary parts are bounded. The reflected measure satisfies the same estimate. Thus the derivative bounds (J7) hold for $G$ on every finite interval. The elementary quasianalytic proof in J3 gives equality with its entire Taylor series. In particular the exponential type bound holds on the real line.

Use the normalized Cauchy transform
$$
       C_\nu(w)=\frac1{2\pi i}\int\frac{d\nu_e(T)}{T-w},\qquad
       L_\nu(w)=-\frac1{2\pi i}
                 \sum_{j\ge0}\frac{\int T^j d\nu_e(T)}{w^{j+1}} .
$$
The series converges for $|w|>R$. For $\Im w$ larger than both $R$ and the height of the supporting strip, insert
$$
           (T-w)^{-1}=i\int_0^\infty e^{i\xi(w-T)}\,d\xi
$$
in the Cauchy integral. Fubini is justified by the strip bound and finite mass. Now substitute the entire Taylor expansion of $G(\xi)$ and integrate it term by term, justified by the absolute exponential majorant. This gives exactly $L_\nu(w)$. For large negative imaginary part the same argument with negative frequencies gives the identical series. Consequently, by analytic continuation, for sufficiently large $\Re w$ the upper region above $T_+$ and the lower region below $T_-$ both satisfy
$$
                           C_\nu(w)=L_\nu(w).                   \tag{K15}
$$
The curves there are ordered graphs over the real axis. The reflected measure is far away and poses no intervening cut. No convergence of a Laurent expansion at points of the unbounded support was presumed.

## K5. Crossing the curves and the exact rotation relation

Write
$$
 A(w)=\tfrac12 w^{p/2-1}D(i/\sqrt w),\quad
 B(w)=\tfrac12 w^{p/2-1}D(-i/\sqrt w),\quad
 C(w)=\tfrac12 w^{p/2-1}D(1/\sqrt w).
$$
The first function is initially defined above the upper curve near it and the second below the lower curve near it. Indeed for $q=i/\sqrt w$ at real positive $w$ the derivative of $\Re q$ in the upward imaginary direction is positive. At large $\Re w$ and near the upper curve the derivative of $\Re q-\delta(\Im q)$ has the same sign, by (K10) or directly from $\delta'=o(1)$. The lower case is its geometric reflection. The center function is analytic in a neighborhood of the real axis there. The initial functions also extend locally across individual points of the curves at every finite parameter by the strict clearance in K2.

The Cauchy jump above minus below an oriented graph of increasing real part is its analytic density with respect to $dT$. This follows by deforming a short arc in a neighborhood where the density is holomorphic and applying the residue formula. One may equivalently subtract the density at the evaluation point locally and compute the jump of the remaining logarithmic primitive. Thus by (K15) the function $A$ continues into the strip between the upper and central curves as $L_\nu-C_\nu$, and $B$ continues into the strip between the central and lower curves as $C_\nu-L_\nu$. At the central curve the jump is $-C$. All continuations have analytic boundary values locally at each finite large real $w$ by the same short-arc deformation. Consequently
$$
                         A(w)+B(w)=C(w)\qquad(w\gg1\ \text{real}).
$$
Equivalently $D$ continues through both imaginary boundary rays, with
$$
                         D(ix)+D(-ix)=D(x)                     \tag{K16}
$$
for every sufficiently small positive real $x$.

We verify growth control in the new regions, including arbitrarily close to the nearly coincident curves. For large positive $\Re w$ the Cauchy transform is uniformly bounded off the three graphs locally about the positive real ray. Indeed treat each separately. Parametrize by its real part $s$ as $\Gamma(s)=s+i\psi(s)$. The graph has bounded first two derivatives and the density with respect to $ds$ has uniformly bounded value and first derivative by (K8), (K10) and flatness. The integral over $|s-\Re w|>1$ is bounded by the total variation. On the remaining interval subtract the numerator at the central parameter. The difference is bounded in integral since $|\Gamma(s)-w|\ge |s-\Re w|$. For the constant numerator replace the denominator by $\Gamma(\Re w)-w+\Gamma'(\Re w)(s-\Re w)$. This changes the integrand by a bounded function since the numerator of the difference is $O((s-\Re w)^2)$ and both denominators have modulus at least $|s-\Re w|$. The integral of the reciprocal affine function is uniformly bounded by its logarithmic primitive. The real separation of the endpoints is two, the two endpoint moduli are comparable uniformly when the center is a bounded distance from the graph, and the signed change of argument is at most $\pi$. For a larger distance boundedness follows immediately as well. This proves the claimed bound separately for each curve with constants independent of their mutual separations. Therefore the newly continued $D$ has at most polynomial growth at the vertex.

For clarity, these continuations fill a full punctured right half-disk, including local neighborhoods of the imaginary axes away from zero. Near the upper side the map $w=-1/q^2$ sends the thin missing band between $\Re q=0$ and $\Re q=\delta(\Im q)$ to the band between the central and upper curves at large real part. This follows also by the sign check above and injectivity of the map on a small cone about the positive imaginary ray. The lower side is analogous. The rest was in (K6).

Continue by (K16) for successive quarter-turns on the argument covering. Here is an explicit gluing argument. On the open sector $-\pi/2<\arg q<0$ both $D(q)$ and $D(iq)$ are known. Define $D(-iq)=D(q)-D(iq)$ in the neighboring sector below. It agrees across their common limiting ray by (K16) near positive real $q$ and the local continuation already proved there. Equivalently start with the two adjacent open quadrants covered by the right half-disk and generate all others by the recurrence
$$
                  D(i^{j+1}q)=D(i^j q)-D(i^{j-1}q).
$$
Local holomorphy on the common rays follows inductively from the initial identity near the positive real ray and the same recurrence. Its characteristic roots are $e^{\pm i\pi/3}$, so the sequence has period six in the index $j$. After twelve quarter-turns the continuation returns to the same planar position and values. There is at most polynomial growth on these finitely many sectors. Thus on setting $q=\zeta^3$ we have a single-valued holomorphic function in a punctured disk with at worst a pole at zero. Flatness on the positive real ray forces every Laurent coefficient to vanish. Therefore $D=0$.

By the ordinary Volterra equation in (K8), $F=0$ on a positive interval. For example restrict to an interval where its length times the bounded kernel supremum is less than one and take the supremum of $|F|$. We have proved that $Y(s,0)=0$ for every projected mode separately.

## K6. Back to the complete physical boundary

The small convergence radii in the scalar calculation were allowed to depend on $n$. This does not restrict the conclusion to a finite collection of modes. The full circles at $t=0$, $0<s<s_1$ are in the open glued fluid for a common $s_1>0$ by the geometry in K1. Each Fourier coefficient is real analytic as a function of $s$ on that same connected interval, by interior analyticity and compactness of each circle. Its zero identity extends throughout the interval. Fourier completeness now gives
$$
                  W(s,0,\theta)=0
               \quad(0<s<s_1,\ \theta\in S^1).                 \tag{K17}
$$

Some real component of the total has a first finite nonzero transverse degree at the seam. Indeed (K2) implies (J1) under the smooth inverse coordinate change preserving the axes to first order, since the angularly independent reference graph is $t=0$ and the error is exponentially smaller than required in J. More explicitly, projecting the graph in (K1) onto the real $U$ axis is a local diffeomorphism with derivative tending to one. The displacement in $U$ and in $V_0$ from the image of the real axis has size bounded by a constant times (K2). Invert in $U$ and use the same bound with a changed positive exponent constant. Thus J4, for example in the mean channel, excludes flatness of the full field at the seam by the physical incidence and radiation argument. This use of J4 is independent of (E7).

Take the first such degree $j$ of one real component as a coefficient function of $\theta$. The equation makes its homogeneous polynomial in $(s,t)$ harmonic, since lower terms vanish and (K1) is conformal. It vanishes on the $s$ axis. Therefore on a nonempty open angular interval it is a nonzero multiple of $\Im(s+i t)^j$, with a simple normal zero at $s>0,t=0$. On a smaller interval the coefficient is bounded away from zero. The scaled function obtained by putting $t=s h$ and dividing the real component by $s^j$ has derivative in $h$ bounded away from zero for $|h|$ small and $s>0$ sufficiently small, uniformly on that interval. This follows by the common smooth Taylor bounds with one derivative. Those points are in the glued fluid, since $s>0$ and $|t|\le c s$ imply $s>H(t,\theta)$. Thus (K17) and the trace condition at the actual exposed face $t=H(s,\theta)$ force $H(s,\theta)=0$ on this positive open patch.

The connected open exposed face containing that patch is real analytic. Indeed it is a smooth zero surface of the other true total in its open fluid. A nontrivial real component suffices, by the analytic graph argument of Y5. Nontriviality follows from the incident plane and decay at infinity. The polynomial $\rho^2-b^2-2 b x$ in physical coordinates vanishes on the patch by (K1), hence on the entire connected component. This gives an open subset of the connected positive part of that paraboloid. It is relatively closed there, since the physical wall is compact, its open positive face has no boundary in $x>0$, and a connected component is relatively closed in the face. It would be the whole unbounded positive part, contradicting boundedness.

This proves the impossibility in Theorem K. In conjunction with the confocal-jet conclusion of J and CP, it distinguishes angular oscillation about an arbitrary radial profile from actual displacement to the confocal surface. The former at the rate of (J1) gives the exceptional Taylor series. The latter at the rate of (K2) excludes the remaining geometry. Neither estimate follows just from equality of the Taylor series.


# Both confocal indicial sequences and the improved displacement threshold

## KR1. Scope

**Theorem KR.** In the physical setting of Theorem K, replace (K2) by the weaker hypothesis
$$
 |H(-x,\theta)|\le C\exp\!\left(-\frac{c}{x\log(1/x)}\right)
           \qquad (0<x<x_*,\ \theta\in S^1),                    \tag{KR1}
$$
where $H$ is the actual transverse graph after the confocal change (K1). Then a physical mirror match is still impossible.

Here $x$ in (KR1) is the scalar distance parameter on the buried arm. The condition measures the whole displacement, including its angular mean. The proof uses no estimate on angular analyticity. It permits arbitrary sign changes of the displacement and zeros of the pressure coefficient. The argument below replaces K4 and modifies the reciprocal variable in K5. It uses both families of exponents satisfying $2\cos(\pi P/2)=1$.

Suppose there is a match. Use K1–K3 with
$$
          \delta(x)=C_1\exp[-c_1/(x\log(1/x))],
          \qquad C_1>C,\quad 0<c_1<c .
$$
Those steps need only that $\delta$ is a strict increasing majorant, that $\delta(x)/x$ increases for small positive $x$, and that $\delta$ is smooth and flat at zero. Thus for **each** fixed angular index (K8) gives a holomorphic $D$ in (K6), including local neighborhoods of each nonzero point of the two curved edges. It is flat to all orders with bounded derivatives, and
$$
     D(z_+(x))+D(z_-(x))-D(x)=O(\delta(x)),
               \qquad z_\pm(x)=\delta(x)\pm ix.                 \tag{KR2}
$$
These estimates follow from the true field on full fluid circles as in (K3)–(K9).

## KR2. Two sequences of moments

Set $t=1/x$, $T_0(t)=t$ and
$$
        T_\pm(t)=\frac{\pm i}{z_\pm(x)} .
$$
For large $t_0$ these are disjoint curves in a horizontal strip, oriented by increasing $t\ge t_0$, with strictly increasing real parts and $T_+$ above the real axis, $T_-$ below. All three lie within $|\arg T|<\pi/8$. For each fixed derivative order, including zero, the differences $T_\pm(t)-t$ and their derivatives are bounded by
$$
             C\exp[-c\,t/\log(e+t)].                             \tag{KR3}
$$
Constants here and below may decrease in the exponent and increase outside. This follows by differentiation, since polynomial losses can be absorbed in (KR3).

Define a complex measure $\mu$ with densities relative to complex $dT$ on the three curves respectively
$$
   A(T)=T^{-1}D(i/T),\qquad B(T)=T^{-1}D(-i/T),
       \qquad -C_0(T)=-T^{-1}D(1/T).                            \tag{KR4}
$$
Use $b_+(t),b_-(t),b_0(t)$ for the densities relative to real $dt$, including the factors $T_j'(t)$. Each is rapidly decreasing with its fixed-order derivatives. From (KR2) and (KR3),
$$
             \left|\sum_j b_j(t)\right|
                          \le C\exp[-c\,t/\log(e+t)].             \tag{KR5}
$$
One does not have this estimate on the individual densities.

Let
$$
       H_\mu(s)=\int T^s\,d\mu(T)
$$
with the principal powers. This is entire by rapid decay. Write $\alpha=2/3,\ \beta=10/3$. For $P=\alpha+4n$ or $\beta+4n$, $n=0,1,\ldots$, substitution of $q=\pm i/T$ or $q=1/T$ gives, with $x_0=1/t_0$,
$$
 \begin{split}
 H_\mu(P)
 &= e^{i\pi P/2}\int_0^{z_+(x_0)}q^{-P-1}D(q)\,dq
       +e^{-i\pi P/2}\int_0^{z_-(x_0)}q^{-P-1}D(q)\,dq
       -\int_0^{x_0}q^{-P-1}D(q)\,dq .
 \end{split}
$$
The first two paths deform onto the last followed by fixed paths to their endpoints away from zero, as justified in (K13). The radial term cancels for both sequences. Hence
$$
                |H_\mu(P)|\le C R^P                              \tag{KR6}
$$
for fixed finite $R\ge1$. We next recover an analogous geometric bound at every nonnegative integer.

## KR3. A half-plane estimate

We give the details for later use in two different half-planes. Suppose $a$ belongs to a half-plane $\Re a>A_0$, $\Im a>A_0$ or $\Im a<-A_0$ with $A_0$ sufficiently large. Let $K_a(T)$ and $\partial_T K_a(T)$ be bounded by $C(1+|a|+t)^M$ on the line segments joining $t$ to $T_\pm(t)$, where $M$ is fixed and nonnegative. For any integer $m\ge1$,
$$
 \begin{split}
 \left|\int(T/a)^m K_a(T)\,d\mu(T)\right|
 &\le C(1+m)(1+|a|)^M (2/|a|)^m
           \int_{t_0}^\infty t^{m+M}e^{-ct/\log(e+t)}\,dt .      \tag{KR7}
 \end{split}
$$
Indeed combine the three densities at common parameter $t$. The value at $t$ of the integrand function multiplies their sum (KR5). Bound each difference to that value by the derivative on its joining segment times the length (KR3), where $t/2<|T|<2t$ and the individual densities are bounded. This proves (KR7).

Take $m$ to be the largest positive multiple of four below $\epsilon |a|/\log(e+|a|)$ for large $|a|$, with fixed sufficiently small $\epsilon>0$. Then the right side in (KR7) is bounded by
$$
                        C e^{-c'|a|/\log(e+|a|)} .                \tag{KR8}
$$
To check this, retain half the exponential in the integral for integration and bound the supremum of the other half times $t^{m+M}$ by $[C(m+M)\log(e+m+M)]^{m+M}$ as in J3. After taking out the fixed $M$ powers the bound is polynomial in $1+|a|$ times $(C'\epsilon)^m$. This gives (KR8).

A holomorphic function in any of these half-planes with the uniform estimate (KR8) at infinity must vanish. To see it, shrink the half-plane by an inward translation so that the function extends near every finite boundary point of the new half-plane and is bounded there and inside. Normalize its supremum to be at most one. If the function is nonzero choose an interior nonzero value and map the unit disk conformally onto this half-plane, sending zero to the chosen point. The circular means of the logarithm of the modulus are bounded below by the logarithm at the center by subharmonicity. Fatou's lemma applied to the nonnegative negative logarithm therefore gives a finite boundary integral of the negative logarithm against harmonic measure. In the real coordinate $y$ along the line that measure has density comparable to $(1+y^2)^{-1}$ by the fractional linear map. Estimate (KR8) contradicts finiteness since $\int^\infty dy/(y\log y)$ diverges. This proves the uniqueness assertion.

## KR4. The two-sequence kernel

On $|\arg v|<\pi$ with principal powers set
$$
                 \mathcal K(v)=\frac{v^\alpha-v^\beta}{1-v^4}.
$$
The singularity at $1$ is removable and the other poles in the sector are $\pm i$. For $\Re a>A_0$ sufficiently large define
$$
 \begin{split}
 I(a)&=\int \mathcal K(T/a)\,d\mu(T),\\
 J(a)&=\sum_{n=0}^{\infty}
    \left[H_\mu(\alpha+4n)a^{-\alpha-4n}
               -H_\mu(\beta+4n)a^{-\beta-4n}\right].
 \end{split}                                                       \tag{KR9}
$$
Both functions are holomorphic there. The series converges by (KR6). On all joining segments of KR3 one has $|\arg(T/a)|<3\pi/4$, $|a\pm iT|\ge1$ and $|a+T|\ge c(|a|+t)$ for large enough $A_0$. The kernel and its derivative in $T$ have the polynomial bound of KR3. In fact the factor $(1-v^{\beta-\alpha})/(1-v)$ and its derivative are bounded near $1$, and polynomially bounded away from $1$ in this smaller sector. The remaining denominator is $(1+v)(1+v^2)$ controlled by these distance estimates. Negative powers of $|v|$ in differentiating at small $v$ cost at most polynomial powers of $|a|$ since $t\ge t_0$. These bounds also justify local differentiation under the integral.

If $J_{<N}$ is the sum through $n=N-1$, finite geometric division yields exactly
$$
 I(a)-J_{<N}(a)=\int(T/a)^{4N}\mathcal K(T/a)\,d\mu(T).
$$
The choice $4N=m$ of KR3 gives (KR8). The series tail satisfies the same estimate by (KR6) with $|a|>2R$. Thus $I-J$ satisfies (KR8) throughout the large right half-plane, including directions approaching its vertical edges. We obtain
$$
                       I(a)=J(a) \qquad(\Re a>A_0).             \tag{KR10}
$$
Using both sequences removes the pole at $v=1$, so this argument works across the entire positive direction.

## KR5. Integers from Mellin integration

For real $a>0$ use the same integral to define $I(a)$ also for small $a$. Since $\alpha+\beta=4$, on $|\arg v|\le\pi/8$ we have
$$
            |\mathcal K(v)|\le C\min\{|v|^\alpha,|v|^{-\alpha}\}.
$$
It follows that $I(a)=O(a^\alpha)$ at zero and $O(a^{-\alpha})$ at infinity. Absolute Fubini and rotation of the $v=T/a$ ray to the positive axis give
$$
 \int_0^\infty a^{s-1}I(a)\,da
    = H_\mu(s)\int_0^\infty v^{-s-1}\mathcal K(v)\,dv
    = H_\mu(s)\frac{\pi\sqrt3}{2(2\cos(\pi s/2)-1)}
                    \qquad(|\Re s|<\alpha).                     \tag{KR11}
$$
For the rotation the end arcs vanish by the preceding estimate. For evaluation put $u=v^4$, $X=(\alpha-s)/4$, $Y=(\beta-s)/4$. The integral is
$$
 \frac14\int_0^\infty\frac{u^{X-1}-u^{Y-1}}{1-u}\,du
           =\frac{\pi}{4}\big[\cot(\pi X)-\cot(\pi Y)\big].
$$
Indeed split at one, invert the second part and expand $(1-u)^{-1}$ on $(0,1)$, obtaining the difference of the converging sums $\sum_{n\ge0}[(n+X)^{-1}-(n+1-X)^{-1}]$ and the analogous expression with $Y$. The sum is $\pi\cot(\pi X)$ by the elementary cotangent partial fractions, also obtained by integrating $\pi\cot(\pi z)X/(z^2-X^2)$ on expanding half-integer squares and summing residues. Since $\sin(\pi(Y-X))=\sqrt3/2$ and $\sin(\pi X)\sin(\pi Y)=(2\cos(\pi s/2)-1)/4$, this proves (KR11).

Split the left integral at a fixed $A_1>\max(A_0,2R,1)$. Its initial part is holomorphic for $\Re s>-\alpha$. The tail, using (KR10), continues meromorphically there as
$$
 \sum_{P=\alpha+4n}\frac{H_\mu(P)A_1^{s-P}}{P-s}
         -\sum_{P=\beta+4n}\frac{H_\mu(P)A_1^{s-P}}{P-s},
                  \qquad n\ge0 .
$$
The sums converge locally normally away from the listed poles by (KR6). Thus (KR11) holds meromorphically in that half-plane. At each integer $j\ge0$, the denominators $|P-j|$ are at least $1/3$, so the continued tail is bounded by $C A_1^j$. The initial part satisfies the same bound using $\int_0^{A_1}|I(a)|\,da/a<\infty$. The reciprocal multiplier on the right in (KR11) is uniformly bounded at all these integers. Consequently
$$
                     |H_\mu(j)|\le C' A_1^j \qquad (j\ge0).      \tag{KR12}
$$

## KR6. Three jumps and return to the physical wall

Set
$$
 C_\mu(w)=\frac1{2\pi i}\int\frac{d\mu(T)}{T-w},
 \qquad
 L_\mu(w)=-\frac1{2\pi i}\sum_{j\ge0}\frac{H_\mu(j)}{w^{j+1}} .
$$
The series converges when $|w|>A_1$. In each of the two half-planes $\pm\Im w>A_2$ with $A_2$ larger than $2A_1$ and the strip height plus one, the kernel $1/(T-w)$ and its $T$ derivative are bounded on all joining segments. Truncating the series at $j=m-1$, the exact integral remainder has integrand $(T/w)^m/(T-w)$ with factor $(2\pi i)^{-1}$. Apply (KR7)–(KR8) and the geometric tail from (KR12) in each of the two half-planes. Hence $C_\mu=L_\mu$ there. By analytic continuation this equality holds at large real part above $T_+$ and below $T_-$, respectively.

As in K5 the upper-minus-lower Cauchy jump across each oriented curve is its analytic density (KR4). In this case use $w=\pm i/q$ near the upper and lower curved edges of (K6). For $q=i/w$ near real large positive $w$, the derivative of $\Re q-\delta(|\Im q|)$ in the upward direction is positive along the upper graph since $\delta'=o(1)$. For $q=-i/w$ it is negative along the lower graph. Thus the thin missing upper band of (K6) maps between $T_+$ and the real axis, and the lower one between $T_-$ and the real axis. Each density extends locally across its curve at every finite large parameter by the strict physical clearance used for (K6). The jumps continue $A$ into the upper band by $L_\mu-C_\mu$ and $B$ into the lower by $C_\mu-L_\mu$. The central jump $-C_0$ then gives
$$
                        A(w)+B(w)=C_0(w)\quad(w\gg1\ \mathrm{real}).
$$
The uniform boundedness argument in K5 applies unchanged to each curve separately by (KR3), (KR4) and the bounded derivatives of $D$. Therefore $D$ continues to a punctured right half-disk with neighborhoods of both limiting rays away from zero and at most polynomial growth, now with $D(q)=O(|q|^{-1})$ in the new bands. We have proved $D(ix)+D(-ix)=D(x)$ there for every small positive $x$.

The twelve-quarter-turn recurrence and the Volterra inversion of K5 force $D=F=0$. The proof in K6 applies to all projected modes. In particular (KR1) implies the hypothesis of J4 since $x^{-1}/\log(1/x)$ dominates $x^{-2/3}/\log(1/x)$ even after the smooth comparison of coordinates in K6. The exact incidence and radiation forbid a flat full field, the exposed wall contains an open paraboloid patch, and its analytic continuation contradicts boundedness. This proves Theorem KR.

The threshold here arises from the harmonic measure divergence in KR3. Faster-than-polynomial decay of a smooth flat graph alone need not imply (KR1). Neither flatness alone nor a bound just on the angular variation at this rate has been converted into (KR1).


# Hyperbolic meridian segments and the true limiting rays

## AG1. Purpose and notation

This chapter supplies the characteristic continuation used in AQ. In particular it addresses a difficulty with applying FB to an arm that is only *approximately* rotational. A fixed exponential rate of decay in the angular modes need not be available. A general bound by $\exp(C |n| r)$ for the characteristic kernel then does not justify the common-root identity at the limiting complex arguments. Here we prove that on the required products the true field continues with only polynomial costs in the angular mode $n$.

Use the confocal coordinates $(s,t)$ of (K1), and
$$
            \xi=s+it,\qquad \eta=s-it .
$$
An independent pair $(\alpha,\beta)$ in these variables has associated real meridian points
$$
              Q:\ \xi=\alpha,\qquad P:\ \xi=\bar\beta .
$$
The metric used below is the pullback of $(d\rho^2+dx^2)/\rho^2$ on the physical meridian with cylinder radius $\rho$ and axial coordinate $x$. It has the expression
$$
       g(s,t)(ds^2+dt^2),\qquad
       g(s,t)=(1+s)^{-2}+(1+t)^{-2}                             \tag{AG1}
$$
by (K1) and (K4).

Let $D$ be a simply connected meridian open sector of complete real fluid circles in this chart. The weighted total $Y=\sqrt{\rho/b}\,Z$ is smooth with common jets at the corner and bounded derivatives of every fixed order, including the angular derivatives. In a physical match this follows from gluing as in K1. Its Fourier coefficients $Y_n$ solve (FB1). For each $n$ separately the formula (FB2) continues $Y_n$ to $D\times\bar D$. The argument uses the scalar equation, the path independence and the two end differentiations in FB2. There is no summation over $n$ yet.

## AG2. An estimate along a real geodesic

**Geodesic estimate.** If the short geodesic segment of (AG1) from $P$ to $Q$ is in $D$, then
$$
   |Y_n(\alpha,\beta)|
     \le C(1+|n|)^C
       \sup_{PQ}\big(|Y_n|+|\nabla_{s,t}Y_n|\big),               \tag{AG2}
$$
where the right side uses the **real** meridian. Uniform constants work near the origin. Each prescribed finite set of derivatives in the two complex coordinates has the same type of bound using sufficiently many real derivatives and a possibly higher polynomial. The estimates hold also by limits on the sides when the segments are obtained by interior approximation.

Here are the details. A local disk coordinate $p+iq$ puts the physical hyperbolic metric into
$$
             4(dp^2+dq^2)/(1-p^2-q^2)^2
$$
and makes the geodesic segment a real interval. For example write the physical half-plane using the holomorphic choice of $\rho\pm ix$ on the $(s,t)$ plane and use $(w-w_P)/(w+\bar w_P)$ followed by a rotation sending the image of $Q$ to the positive real axis. Direct differentiation gives the metric displayed above. The real diameter is a geodesic, as is clear by reflection or the geodesic equation. All maps and their inverses are analytic with uniform bounds on fixed small complex neighborhoods of the relevant compact charts, including all rotations. Endpoints coinciding are treated directly by the real-slice estimates.

In these coordinates the meridian equation is
$$
 Y_{n,pp}+Y_{n,qq}
      +\left(V(p,q)+\frac{4(1/4-n^2)}{(1-p^2-q^2)^2}\right)Y_n=0 ,
$$
where the factor $V$ multiplying the physical wave number squared is analytic and uniformly bounded independently of $n$. This follows by the conformal scaling of the original meridian equation. In the transformed independent characteristic variables the evaluation at $(\alpha,\beta)$ has both arguments real, equal to the two ends of the interval, because the first undergoes the holomorphic change and the second its conjugate-coefficient change. Thus we evaluate at $q=i\tau$ and $p$ real, where $p-\tau,p+\tau$ are the two ends in some order. The same continuation exists throughout the intervening characteristic diamond up to this time. Both characteristic arguments throughout it are on the real interval in the new coordinate. In particular the two original arguments belong to $D,\bar D$ as required by (FB2).

Set $B(\tau,p)=Y_n(p,i\tau)$ in these coordinates. Then
$$
 B_{\tau\tau}-B_{pp}+(1+n^2 a)B=d B,\quad
 a=\frac4{(1-p^2+\tau^2)^2},\quad d=1+V(p,i\tau)+a/4.             \tag{AG3}
$$
The initial values are $Y_n$ and $iY_{n,q}$ on the real interval. The coefficient $a$ is positive real and uniformly bounded above and below, and its derivatives and $d$ are bounded. We may reverse time. Integrate
$$
        |B_\tau|^2+|B_p|^2+(1+n^2 a)|B|^2
$$
over the real initial interval shortened at both ends at speed one. The derivative of the integral is at most a constant times the integral by (AG3). Indeed the boundary terms are nonpositive by $2|B_pB_\tau|\le |B_p|^2+|B_\tau|^2$, and the interior terms are $2\Re(d B\bar B_\tau)+n^2 a_\tau |B|^2$. This controls the energy by the initial one with a uniform constant. Use the one-dimensional d'Alembert formula with forcing $(d-1-n^2 a)B$. Its integral over the diamond is bounded by a polynomial in $1+|n|$ times the initial data supremum by Cauchy–Schwarz and this energy bound. This proves (AG2) even for arbitrarily short intervals. For derivatives differentiate (AG3) first in $p$. Each added forcing consists of lower derivatives with coefficients of at most quadratic growth in $n$. The same energy estimate with the forcing norm squared added to its right side, followed by the same formula, proves the claim by induction. Apply the argument also to time derivatives, using (AG3) for their initial values and differentiating in increasing total order. The complex characteristic derivatives are linear combinations of these derivatives with uniformly controlled changes of coordinate.

Thus on open sets of pairs with such segments the full sum is holomorphic in both characteristic coordinates for every real $\theta$, with locally uniform estimates after any fixed number of angular differentiations. Indeed the smooth real estimates allow arbitrary polynomial decay by integration by parts. The segment condition is used geometrically on real points before continuation.

## AG3. The inward bow of the geodesics

Suppose
$$
 D=\{0<r<r_*,\ -\pi/2+\delta(r)<\arg\xi<\pi-\delta(r)\},
                   \qquad r=|\xi|,                              \tag{AG4}
$$
where $\delta$ is smooth and flat at zero. Take $\beta=r e^{i\phi}$ with
$$
       0\le\phi\le\pi/2-\max(0,\delta(r)),\qquad
                           |\alpha-\beta|<r^4 .                  \tag{AG5}
$$
Then the short geodesic from $P$ to $Q$ is in $D$ for small $r$, with a possible endpoint on the side at the limiting value of $\phi$. The reflected assertion with $\alpha$ fixed near the lower limiting ray and $\beta$ varying follows by conjugation and interchange of the two arguments.

To verify this, the segment remains at distance $O(r)$ from the vertex, and differs from its straight chord by $O(r^2)$ with the same estimate for derivatives in a unit interval parameter. This follows by the coordinate formula in AG2, parametrizing the real diameter by its affine coordinate and using bounded second derivatives of the inverse. Away from $\phi=\pi/2$ the chord has $s\ge c r$, so it lies well inside. Work from now on at $\phi$ sufficiently close to $\pi/2$. Write $u=t(P)<0<v=t(Q)$, with $-u,v$ comparable to $r$. The geodesic is a graph $s=S(t)$ with $S'=O(r)$ by the chord estimate, since its chord slope is $O(r^3)$. For $l=\frac12\log g$ the graph equation is
$$
             S''=(1+(S')^2)(l_s-l_t S').
$$
It follows by differentiation of the length functional $\int e^l\sqrt{1+(S')^2}\,dt$. Since $l_s(0,0)=-1/2$, we obtain $S''\le -1/4$ for small radii. In particular
$$
             S(t)\ge s(P)-C r^3(t-u)+(t-u)(v-t)/8 .              \tag{AG6}
$$
For $u\le t\le0$ the lower side of (AG4) is a smooth flat graph $s=L(t)$ with $s(P)\ge L(u)$ and $|L'|=o(r)$ on this interval. Inequality (AG6) gives $S>L$ except possibly at $P$. On $0\le t\le v/2$, $S\ge c r^2$ by (AG6) and $s(P)\ge0$. On $v/2\le t\le v$ the positive $t$ is comparable to $r$, and the other side of (AG4) is not reached since any negative $s$ here has modulus at most $C r^4$. This proves the assertion. In particular, even at $\phi$ tending to $\pi/2$ the transverse disk $|\alpha-\beta|<r^4$ in the **other** characteristic argument is available. A straight chord alone would not supply this disk.

## AG4. Expansion and the exposed identity

On the pairs (AG5) the full Taylor expansion through every finite degree, including its fixed differentiated estimates, holds for the continued field. We give a useful justification with polynomial costs. For an assigned degree $m$ take the polynomial of the real meridian jets of $Y_n$ through degree $m$. Its coefficients decay faster than any inverse power of $1+|n|$. On the real segment the remainder through $k$ derivatives is $O(r^{m+1-k})$ with the same type of rapid decay by the common smooth estimates. The polynomial residual in the meridian equation vanishes through degree $m-2$ and so is $O(r^{m-1})$ throughout the small complex chart of size $O(r)$, also with rapid decay, by analyticity of the equation coefficients and the polynomial dependence on $n$. After the coordinate change in AG2 this residual times the conformal factor is an additional forcing in (AG3). The same energy and d'Alembert estimates give at worst a polynomial factor in $n$ for the forcing and the initial remainders, without a negative power of the interval length. Fixed derivatives consume at most a fixed number of powers of $r$ by the differentiated version, including the initial values obtained from the forced equation. Taking $m$ sufficiently large therefore gives any stated finite expansion order, with the higher polynomial terms then estimated directly. This proves the assertion after summation.

Suppose both formal axes are zero for the field, and let $\pi(s)$ denote its formal pressure $Y_t(s,0)$ as in FB1. Suppose also the actual positive arm, with zero Taylor series of its transverse displacement, is a common zero of the two real components. On an open angular arc where some component has leading nonzero pressure $s^{j-1}C(\theta)$, uniformly nonzero after shrinking the arc, suppose as in FB3 that its leading field polynomial there is a nonzero multiple of $(\xi^j-\eta^j)/(2i)$. The actual continued values at the upper limiting point of (AG5) then satisfy the collinearity test
$$
   |\det(p_*(\beta),Y(\beta,\beta,\theta))|
                   \le C_M r^M |Y(\beta,\beta,\theta)|           \tag{AG7}
$$
for any fixed $M$ and a sufficiently long truncation $p_*$ of $\pi$. This includes boundary values by limits.

Indeed, for each such $\beta$ the chosen component has a simple root in $\alpha$ differing from $\beta$ by $O_m(r^m)$ for every fixed $m$. At the center the value is flat by the diagonal formal trace. Its derivative in $\alpha$ has size at least $c r^{j-1}$ and the second derivative is $O(r^{j-2})$ on (AG5), by the expansion just proved. Rouché's theorem on circles of radius $r^m$ with $m\ge5$ gives the claim with uniqueness in the disk of radius $r^4$. This root continues holomorphically with $\beta$ in the open sector swept by (AG5) and a small extension about the initial positive ray, using the same geodesic criterion there. The actual positive common arm supplies an arc of roots in that starting region for each real $\theta$. Thus the second component vanishes on the same graph by the identity theorem, and by continuity at the endpoint. Integrating $Y_\xi$ from this root to $\xi=\beta$ gives (AG7) since $2iY_\xi$ on the diagonal has the formal series $\pi(\beta)$ and a component of the integrated average has size at least $c' r^{j-1}$. At the lower end use $-2iY_\eta$ instead. No complex angular strip and no analyticity of the physical negative wall are used.

This geodesic argument proves the true endpoint test before any radial construction, weight or angular cutoff. It does not assert analyticity across an arbitrary wall.


# Quasi-rotational buried collars without a restriction on the common profile

## AQ1. Result

Use the physical one-room mirror hypotheses of CP and the circular coordinates of E. There is no hidden common fluid. Write $a=H_A(u,\theta)$ for the smooth wall. On the buried arm assume
$$
 \sup_{\theta,\theta'}|H_A(-x,\theta)-H_A(-x,\theta')|
         \le C\exp[-c/(x\log(1/x))]\qquad(0<x<x_*).              \tag{AQ1}
$$

**Theorem AQ.** A physical mirror match is impossible. Here (AQ1) is imposed only on the angular oscillation. The reference profile can be arbitrary smooth, with no sign or decay assumption on its departure from the confocal paraboloid. No angular analyticity, prescribed pressure amplitude, wall five-jet or agreement with a formal Taylor series on an open interval is assumed.

We use J4 and the formal CP argument, AG, KR, and the one-mode algebra and finite pressure calculations of FB. We give the details needed to replace the exponential angular estimates of FB, its common-sector endpoint identity, its angular analyticity arguments and its large-weight subsequences. The point of AG is that the limiting collinearity test is available for the actual smooth data before truncation. The angular truncations below depend on radius and their errors are retained.

Assume a match. Since (AQ1) implies (J1), J4 supplies the independence and finite orders in all cosine channels. CP3–CP5 then give the zero Taylor series of the entire wall in coordinates (K1). We use $Y=\sqrt{\rho/b}\,Z$, $\xi=s+it,\eta=s-it$, and the separated equation and formal pressure of FB1. These are precisely the physical glued field and jets of J4 and K1. For brevity write
$
                 \mathfrak d_a(r)=\exp[-a/(r\log(1/r))]
$$
for positive $a$ and small $r$. In this chapter constants in such exponents can decrease finitely many times. Polynomial factors of $r^{-1}$ are absorbed by that change.

At fixed radius $r=|\xi|$, parametrize the actual negative arm by $\xi=-r e^{-i\delta_{\rm act}(r,\theta)}$. Its angular oscillation is bounded by $C \mathfrak d_{a_*}(r)$ for some $a_*>0$. Indeed the original to confocal change is a smooth diffeomorphism, and projection onto this radius along each negative graph is a smooth change of parameter with absolute derivative bounded away from zero. Comparing two graphs at a common original parameter costs (AQ1), then returning to a common radius costs a bounded factor by the mean value theorem. The change to argument loses at most one power of $r^{-1}$. All the $\delta_{\rm act}$ are flat. For small enough radii put
$$
       \delta(r)=\operatorname{avg}_{\theta}\delta_{\rm act}(r,\theta)
                           +\mathfrak d_{a_* /2}(r),\qquad h(r)=r\delta(r).
$$
Then (AG4) is an artificial smooth sector of complete circles strictly in the real fluid, also at both limiting sides for every $r>0$. The side values are bounded by $C \mathfrak d_a(r)$ for some $a>0$, by integrating bounded physical derivatives from the actual walls. Reflection interchanges the two sides. We will use exactly this scalar $h$ in the weighted estimates. If $|h|\le C \mathfrak d_{a'}$ for any $a'>0$, the **actual** negative graph satisfies (KR1) after the smooth changes of parameter just used. This gives a contradiction by KR. In particular suppose from now on that $h$ exceeds every such rate and is nonzero arbitrarily close to zero.

## AQ2. Variable cutoff and true modal bounds

Write $m_n=2+|n|$ and
$$
       q_n=\sqrt{m_n/\log(e+m_n)},\qquad
       R_n=\min\left(R_*,\,\frac{\epsilon}{\sqrt{m_n\log(e+m_n)}}\right),
                          \qquad b_n(c)=e^{-c q_n}.               \tag{AQ2}
$$
Here $R_*$ is fixed small, $\epsilon>0$ will be sufficiently small. Constants are uniform in the Fourier index. We can use the following two estimates, for any fixed number of derivatives.

* For $r\le 2R_n$, the real modal bounds at points of $D$ with modulus $\le 2r$ and the common jets at zero are $C b_n(c)$. The same estimates hold for the Taylor remainders with their proper powers of radius.
* For $r\ge R_n/2$, $r$ small, the real modal bounds on this same set are $C_k m_n^{-k}\mathfrak d_a(r)$ for any fixed $k$, with constants allowed to depend on $\epsilon$.

To see this, for large $|n|$ the meridian equation in $D$ is of the form $(-\Delta+V_n)Y_n=0$, $V_n\ge c_0 n^2$ on the whole sector by (K4). On its part $|\xi|\le R$ use the positive comparison function
$$
             C\big(\mathfrak d_a(R)+\exp[-\kappa |n|(R^2-|\xi|^2)/R]\big).
$$
It dominates both boundary values and the outer circle and is a supersolution for $\kappa$ small if $|n|R$ is sufficiently large. Indeed the Laplacian of the exponential divided by itself is $4\kappa|n|/R+4\kappa^2 n^2|\xi|^2/R^2$. The vertex causes no issue by continuity and vanishing. Apply the maximum principle to every real projection. For the first estimate use $R=1/\sqrt{m_n\log(e+m_n)}$ and small $\epsilon$, enlarging the factor $2$ on the target radius to $3$ if needed. This gives $b_n(c)$ with $c$ independent of sufficiently small $\epsilon$. For the second estimate use $R=6r$ and observe $|n|r\ge c_\epsilon/(r\log(1/r))$ for large $n$ and $r\ge R_n/2$. This follows first at $R_n/2$ by (AQ2) and then by monotonicity. Finitely many indices can be treated by increasing constants on the appropriate radius sets.

All derivatives of any fixed order have uniform real bounds with arbitrary inverse powers of $m_n$ by angular integration by parts. To retain a fraction of the exponential bound for a fixed real meridian derivative of order $k$, use a uniform interior cone at each point of the sector on a slightly larger radius set. Such cones exist also at the vertex since the two transverse sides are smooth. On a cone of size $l$ the bound by Taylor interpolation through degree $2k+1$ is $C_k(l^{-k}\sup|Y_n|+l^{k+2})$. Take $l$ equal to a sufficiently small power of the value bound, for example its power $1/(2k+2)$, using the available radius margin. This gives the derivative bounds, with a fixed reduction of the exponential rate. Combining by geometric mean with the inverse polynomial estimates supplies any required $m_n^{-k}$ in the second assertion. Integrating derivatives along the sector paths of FB2 gives the remainder assertion for the first.

For each mode separately form the continuation of (FB2). On the products of size at most $R_n$ the construction and any specified finite number of derivatives have the first type of bounds above, with a reduced $c>0$. Indeed the costs of the Riemann kernels are at most
$$
               C m_n^C e^{C m_n R_n} .
$$
These are absorbed since $m_n R_n\le\epsilon q_n$ and we choose $\epsilon$ small. The same applies to any specified finite chain of the operator calculations of FB3–FB5. One may take $\epsilon$ after fixing the finite orders being tested, always independently of the growing Mellin weight. Fixed Taylor expansions and their differentiated remainder estimates thus hold as in FB2, now with $b_n(c)$ in place of exponential decay in $|n|$.

For $r\ge R_n/2$ we use the second real estimate **with (AG2)** on (AG5). The geodesics have size at most $2r$ by the chord estimate. Thus the true endpoint values have bounds
$$
                 C_k m_n^{-k}\mathfrak d_a(r)                              \tag{AQ3}
$$
even though the general Riemann kernel estimate need not be summable for these indices. In particular (AG7) is a test of the full field and its discarded tail is controlled. We have not truncated a zero graph and then assumed the truncated graph was exact.

## AQ3. The retained finite transfer equations

We now justify the version of (FB13) used here. Keep the exact $H_N,F_N,z=N+i\lambda$ of FB5 for the smooth cutoff of $h$ near zero, with $N$ large on the grid of integers plus $1/8$. Write
$$
                  K_N(C)=(C N\log(e+N))^N .                      \tag{AQ4}
$$
In estimates the constant $C$ may increase for a fixed finite collection of operations. All shifts of the weight in the proof are by fixed integers. For every fixed order of the endpoint test of FB5, its same coefficients $b_l$ satisfy
$$
 \left\|\sum_{l=0}^m b_l(z+q-l)H_{N+q-l}\right\|_2
         \le C_m F_{N+q-m-1}+K_N(C_m) .                          \tag{AQ5}
$$
This holds for the determinant or the differences of component ratios as in that test. We detail the estimates because uniform fixed-radius exponential bounds in the angular variable have been removed.

### Straight rays

On $r\le R_n$ perform FB3 for each characteristic datum $f_n$, extending in angle to the straight rays by the same cubic Taylor extension. Its Cauchy–Riemann error in (FB3) has $b_n(c)$ in place of $e^{-c|n|}$. Indeed at the true edge of $D$ it vanishes with its first derivative. The extra angular length to the straight ray is at most $|\delta|$, which is flat, so one of the two factors of $|\delta|$ absorbs all fixed powers in the estimate. This concerns the artificial edge of $D$, at which the physical field is in the open fluid. The radial constructions $W_{\omega,n}$ and the identities (FB7)–(FB8) use the exact one-mode operators, unchanged. Their bounds and the deformations of FB3 use the preceding absorption of the finite kernel costs. In particular the error for the negative identity (FB5), when a sufficiently long pressure polynomial $\pi_*$ is used, is
$$
 \left|W_{-1,n}(r)+\pi_{*,n}(-r)h(r)\right|
       \le C_M b_n(c)\big(E_M(r)+\mathfrak d_a(r)\big),\quad
 E_M(r)=r^M |h(r)|+\int_0^r x^M|h(x)|\,dx .                      \tag{AQ6}
$$
Here and below $\omega\in\{1,i,-i,-1\}$ marks the same argument as in FB3. In fact the only additional error in (FB5) is the value on the artificial negative side, bounded both by $C \mathfrak d_a(r)$ and by $C b_n(c)$ by AQ2, giving their product after halving exponents. Rotating to the straight pair costs the same (FB4) error with $b_n(c)$, whichever sign $\delta$ has, exactly by the path and jet estimates in FB3. The Cauchy–Riemann errors for the auxiliary $d_a$ of (FB8) have the $C_M b_n(c) E_M$ bound as well. These auxiliary functions are flat by the formal zero trace.

For the positive endpoint identity use the **actual** (AG7), at $\beta=i r\exp[-i\max(0,\delta(r))]$ and its lower counterpart. In the retained modes $r\le R_n$ move the true value to the straight diagonal construction of FB3. The path deformation error and the flat diagonal angular derivative cost $C_M b_n(c)E_M(r)$ by that argument. More explicitly, the radial characteristic operator consists of point evaluation and holomorphic integration kernels on a full small disk. The difference between actual and straight paths is bounded by integration of the Cauchy–Riemann error over their intermediate region by Stokes' formula. It uses only radii at most $r$. The change of the final diagonal angle is at most $|h|/r$, and every formal coefficient of the diagonal is zero, giving the bound with arbitrary $M$. Replacing the pressure polynomial at the limiting point by its value at $\pm ir$ when multiplied by this flat diagonal also costs that bound.

Take a fixed smooth cutoff $\chi_n(r)=\chi(r/R_n)$ equal to one up to $R_n/2$ and zero beyond $R_n$, using the same scaled cutoff for every mode. Put
$$
                   W_\omega^\chi(r,\theta)=
                            \sum_n\chi_n(r)W_{\omega,n}(r)e^{in\theta}.
$$
For $\omega=\pm i$, all omissions from the true endpoint have sum bounded by $C \mathfrak d_a(r)$ by (AQ3). Consequently on the subarcs used for (AG7),
$$
 |\det(\pi_*(\omega r),W^\chi_\omega)|
   \le C_M\big(r^M|W^\chi_\omega|+E_M(r)+\mathfrak d_a(r)\big) .           \tag{AQ7}
$$
The norm refers to the pair of components at the stated angle. This is the version of (FB6) needed below.

### Cutoff costs at large Mellin weights

We specify why (AQ6)–(AQ7) suffice with (AQ4). Any fixed negative power of radius times $\mathfrak d_a(r)$ on a fixed small interval has weighted $L^2(dr/r)$ norm at weight $N$ bounded by $K_N(C)$, by the substitution $t=1/r$ and the supremum estimate of J3 or KR3. For any fixed $c>0$ and $k$,
$$
                  \sum_n m_n^k b_n(c)(2/R_n)^{N+k}
                                      \le K_N(C) .              \tag{AQ8}
$$
Indeed $2/R_n\le C q_n\log(e+q_n)$, so retain half the decay for summation and bound the supremum of $(C q\log(e+q))^{N+k}e^{-c q/2}$ by $K_N(C')$. This follows by writing $q=N u$ for $u\ge1$ and using boundedness of $u(1+\log u)e^{-c u/4}$. Fixed powers of $N\log(e+N)$ are absorbed in the constant raised to $N$.

In each mode apply the cutoff to the flat inputs and outputs of (FB8). The error of the Cauchy–Riemann equation for the cutoff has the preceding bound on $r\le R_n$, plus terms supported on $R_n/2\le r\le R_n$ of size at most $C m_n^C b_n(c)$, allowing fixed inverse powers of $R_n$ by (AQ2). The latter costs (AQ8) after summation. Multiplication by the common cutoff preserves the middle identity of (FB8). For the first and third identities one may pull the cutoff inside an integral if one includes the error on this same annulus. The input is bounded by $C b_n(c)$ and the kernel cost is absorbed as in AQ2. For the finite homogeneous expansions integrate the cut-off inputs on the entire half-line as in FB5. Outside $r<R_n$ their outputs have at most fixed polynomial growth in $1+r$ with bound $C m_n^C b_n(c)$ at unit scale, so that the same (AQ8) controls the reinstated cutoff. For the common $h$ multiplied by a finite angular coefficient this argument applies as well since every such coefficient has the $C b_n(c)$ estimate. We may therefore replace $\chi_n h$ by the common cutoff of $h$ in the homogeneous formulas.

For precision, Taylor remainder estimates on scaled kernels restricted to $r\le R_n$ can cost $R_n^{-m-1}$ after degree $m$. Take the Cauchy estimate on the disk of twice the radius in the kernel calculation of FB4. This costs only fixed polynomial factors in $m_n$ besides the stated $e^{C m_n R_n}$, and absorbs in a decreased $b_n(c)$. The scaled integral norm estimate of FB5 applies on this interval since all input radii are at most the output radius. The required finite chains of such estimates can be taken with successively decreased positive $c$ by choosing $\epsilon$ small enough at the start.

Now repeat the scalar propagation of (FB10) on the cutoff functions. Its denominator and its two uniformly bounded propagation factors are unchanged. In mode $n$, (FB11) becomes
$$
 \|\chi_n(W_\omega)_{i,n}\|_N
       \le C b_n(c)\big(F_{N-\ell_i}+K_N(C)\big)
                 \qquad (\omega=\pm i),                         \tag{AQ9}
$$
for a component beginning at pressure degree $\ell_i$. Indeed (AQ6) and the differentiated cutoff costs bound the inhomogeneous terms. For (AQ8) one may always leave a further factor $b_n(c')$ outside by using only part of the decay. The integral in $E_M$ is controlled by the scaled integral estimate with $M$ increased as needed. Apply the last identity in (FB8) on the specified radius sets with the same kernel absorption. This gives (AQ9). It also controls the $r^M |W^\chi_\omega|$ error in (AQ7) after summation.

The finite degree inversion of $S_\omega$ in FB5 is now justified exactly by (AQ9) and the scaled remainder estimates. Every fixed polynomial angular multiplier can be summed against $b_n(c)$, also after finitely many angular derivatives. Thus the pointwise determinant or ratio test (AQ7), after division by the fixed leading powers on the designated subarcs, gives precisely (AQ5) by the three transfer steps of FB5. Coefficients involve the **full** angular derivatives of the pressure jets. No size assumption on a fixed finite angular tail has been substituted into that calculation.

## AQ4. Weights on which the additional errors disappear

We show that the extra term in (AQ5) is harmless **unless KR already applies**. If the quantities $F_N^{1/N}/(N\log(e+N))$ are bounded on the indicated weight grid, then $|h(r)|\le C \mathfrak d_a(r)$ near zero. Indeed on $[r/2,2r]$ the weighted estimate gives
$$
 \|h\|_{L^2([r/2,2r],dx/x)}
                 \le (2 C r N\log(e+N))^N .
$$
Choose $N$ near a sufficiently small fixed positive multiple of $1/(r\log(1/r))$. The right side is bounded by $C \mathfrak d_a(r)$. Uniform boundedness of the log-coordinate derivative of the fixed smooth cutoff function $h$ gives a pointwise estimate of the same type. For instance an absolute value $b$ at the center persists at least as $b/2$ on an interval in log-coordinate of length $\ge c b$ for small $b$. Hence the actual wall obeys (KR1), already excluded.

In the remaining case choose record weights $N_j$ for
$$
               F_N^{1/N}/(N\log(e+N))
$$
at which this ratio tends to infinity. Comparison with $N_j-1$ gives
$$
 \frac{F_{N_j}}{F_{N_j-1}}\ge
              F_{N_j}^{1/N_j}\gg N_j\log(e+N_j),                 \tag{AQ10}
$$
where $\gg$ in this display means the ratio tends to infinity. Indeed the record implies $F_{N_j-1}^{1/(N_j-1)}\le F_{N_j}^{1/N_j}$. Hölder log-convexity of the weighted norms gives the same lower bound on successive quotients at every fixed nonnegative forward shift. At such shifts $K_N(C)=o(F_N)$ for every fixed $C$, even allowing any fixed polynomial factors and any fixed shifts on $K_N$. For any finite group of calculations use
$$
                          N=N_j+L
$$
with $L$ sufficiently large that every weight index in the estimates, including their lower remainder indices, stays at or above $N_j$. Then (FB9) and all the (FB13) bounds required at these weights hold by (AQ5). In particular the arguments giving (FB15)–(FB17) from two adjacent coefficients apply verbatim when those coefficients occur.

The high-frequency property used later in FB is even simpler on this subsequence. In the two-adjacent-coefficient case, at any of the finitely many required shifts denoted here by $N$, (FB15) and (AQ10) give for $0<\delta_0<1/2$
$$
 \|1_{\{|\lambda|\le N^{\delta_0}\}}H_N\|_2
       \le 2N\|H_N/z\|_2
       \le C N F_{N-1}=o(F_N).
$$
Reality of $h$ gives (FB18) and its required shifted versions, with the same conclusion if the cutoff in $\lambda$ uses a fixed adjacent weight. For the degree-six leading extraction in FB10 the two-adjacent-coefficient estimates have already been obtained at (FB34). Thus (FB18) is available there as well. No bound at intervening unused weights is needed. The contour argument (FB19)–(FB21), when invoked, uses estimates on these adjacent lines and the exact transforms of the same $h$. Its contour shifts remain valid since $h$ is smooth and flat. This accounts for all changes in that part of the proof.

## AQ5. Smooth angular jets in the finite pressure calculation

We explain why an analytic angular germ is not required in using FB7–FB10. For each physical real projection the first nonzero formal pressure degree exists by J4. It is $j-1$ with $j=2\bmod 4$ by the harmonic leading term, the formal zero axes and the symmetry. Moreover a nonzero real projection cannot have all its formal pressure coefficients identically zero on any nonempty angular arc. If it did, the equation solved for the second $t$ derivative and the zero formal trace would annihilate all the field jets on that arc, including their angular derivatives. Take an interior point of the arc and the actual smooth physical field of $A$ up to its original smooth wall there. This field cannot be flat at the point by the finite-order argument of DP3. That argument uses the smooth **own** boundary and odd reflection of the lifted harmonic projection in normal coordinates, with the elementary frequency bound for the resulting Lipschitz metric. All these hypotheses hold here at the seam for the one obstacle. Nontriviality follows from the unit incident projection on an unbounded sequence of planes and decay of the outgoing field. The auxiliary envelope corner is not used as a smooth boundary.

Let $j$ be the first nonzero common vector order and $C=(C_1,C_2)$ its pressure coefficient. On any interval where $C\ne0$ we can rotate the real basis to ensure both entries are nonzero on a smaller interval about any selected point. Apply (FB27) with equal orders and (AQ5) at the weights of AQ4. A nonzero constant difference at any such point is forbidden by (FB24)–(FB25). Thus
$$
          \det(C,LC)=0,\qquad L=b^2+1/4+\partial_\theta^2 .
$$
At zeros of $C$ the equation also holds. Hence $\det(C,C')$ is constant on the whole circle by differentiation, with no use of analytic continuation in $\theta$.

If this constant were zero, $C$ would have fixed direction on some open arc with $C\ne0$. Cancel that direction in the second projection there. This projection has a first nonzero coefficient on the arc by the previous paragraph, at some higher order $j_2$. Shrink to an interval on which both of the now distinct leading coefficients are nonzero. Use the distinct-order calculation of (FB27) there. To justify a **local** starting order, use the global leading order for the norm (AQ9), and take the truncations in (AQ6)–(AQ7) and the finite inversion deeper by the difference of orders. Terms at lower pressure degrees on the arc vanish there with all their angular derivatives. Each finite homogeneous coefficient acts by a polynomial in $\partial_\theta^2$, so these terms vanish also in the coefficient formulas on that arc. The remainders after division by the local leading powers are controlled by (AQ9) with the extra truncation depth. Thus (AQ5) holds for the differing orders used at these angles.

For clarity the alternative in (FB27) now has exactly the same force. The constant term difference at relative degree two either is nonzero, excluded by (FB25), or $LC_i/((j_i+1)C_i)$ is common at the selected point. In the latter case $T=4b^2-2L$ gives a nonzero constant difference at degree three. The degree-two difference vanishes identically in the Mellin exponent if the common value is zero. Otherwise its $1/z$ coefficient is nonzero and (FB25)–(FB26) give the sign case (FB19), impossible by the argument using (FB20)–(FB21) and AQ4. This excludes the zero constant Wronskian.

We have reached (FB28) globally with a smooth real $v$ and nonzero constant Wronskian. In particular $C$ never vanishes. If $v$ is constant, the first higher pressure datum $D$ not a constant multiple of $C$ in FB8 exists by J4 in place of CP2. Otherwise all jets would be supported on one eigenvalue of $\partial_\theta^2$ and some cosine channel would be flat. The calculations (FB29)–(FB30) use only pointwise values and derivatives. A nonconstant multiplier of $C$ in $D$ is detected at an angle where its derivative is nonzero, and a pointwise independent $D$ at an angle of independence. The same alternatives just used, with $k=j+m$ in place of the second order, exclude this case.

For nonconstant $v$ use the determinant calculation (FB31)–(FB43). At any point one can work on an arc where one of the leading entries does not vanish, by (AG7). The normalized bracket uses the global nonzero constant Wronskian. Hence the calculation is valid at every point, using (AQ5) and the weights of AQ4. More explicitly choose a point with $v'\ne0$ in (FB34) to get (FB15)–(FB17), (FB35) and (FB36) on the weight subsequence. For any other point use the linear combination with this base point annihilating $v'$ in FB10. Both estimates hold on the same sequence, with arbitrarily many prescribed fixed shifts. This supplies each quotient identity in (FB37) pointwise on the whole circle, with subsequent (FB38)–(FB43) unchanged. No continuation of angular identities is needed. The final contradiction $v v'=\mathrm{const}\cdot v'$ is already impossible on an interval where $v'$ is nonzero.

Every alternative on the record sequence has now been excluded. The only other alternative gave (KR1), impossible for the original physical match. This proves AQ.

The argument used smoothness without a factorial hypothesis, the actual plane through J4 and the projected nontriviality, the actual exposed graph through the endpoint test (AG7), and the complete angular response. It does not exclude arbitrary angularly flat perturbations at slower rates, a nonrotational finite jet, or intersections with additional fluid components.


Use AGENTS.md to verify the above proof for the statement.