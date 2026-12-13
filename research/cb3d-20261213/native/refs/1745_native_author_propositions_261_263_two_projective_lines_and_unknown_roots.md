# Proposition 261. Common characteristic propagation with two prescribed projective boundary conditions

## statement

Take Cartesian complex coordinates \(a=x+iy,\ b=x-iy,\ z\), and translate the origin in all three variables if desired. Let \(Y\) have two scalar components, and put \(T=-(\partial_z^2+k^2)/4\). The two Helmholtz equations read \(Y_{ab}=TY\). Work near \(a=z=0\) and a segment in the complex \(b\)-plane from 0 to \(L\ne0\). Prescribe
\[
 Y(0,b,z)=A(b,z),\quad
 Y(a,0,z)=C(a,z)+P(a,z)u(a,z),\qquad
 Y(a,L,z)=D(a,z)+Q(a,z)v(a,z).
\]
All five two-component data are holomorphic near the indicated closed segment or point. Assume \(\det(P,Q)(0,0)\ne0\) and that the two initial endpoint values belong to the prescribed affine lines at \(a=0\) as germs in \(z\). Then there is a unique analytic solution germ along the segment with scalar unknowns \(u,v\). Formal solutions in \(a\) with holomorphic coefficient germs necessarily agree with it. This is a local auxiliary result for the full three-dimensional equation. It imposes analyticity of the boundary conditions as functions of \(a,z\).

## proof

Write \(I\) for integration in \(a\) from 0 and \(E_b=\exp(bIT)\) on formal series, acting componentwise. The \(a\)-order filtration makes all the series identities below formal identities with finite calculations at each order. The integrated equation gives, with \(f=Y(a,0,z)\),
\[
 Y(a,b,z)=E_b f+\int_0^b E_{b-t} A_b(t,z)\,dt.
\]
The last subscript denotes differentiation in the first argument of \(A\). Use a convex thin tube of the segment. Each \(E_b\) maps analytic germs to analytic germs uniformly for \(b\) bounded, allowing loss of radius. Indeed the \(j\)-th summand on a smaller \(z\)-disk is bounded by \(C^{j+1}|ba|^j(2j)!/(j!)^2\), by Cauchy estimates and the simplex of \(j\) integrations. The formula at \(a=0\) uses \(f(0,z)=A(0,z)\).

Let \(\ell=(-Q_2,Q_1)\) and denote left multiplication by \(M\). Applying \(E_{-L}\) to the scalar equation at the second endpoint gives
\[
 E_{-L} M_\ell E_L M_P u
 = E_{-L} M_\ell\left(D-E_L C-\int_0^L E_{L-t} A_b(t,z)\,dt\right).
\]
The right side is analytic. The point is that the conjugation on the left preserves a single Banach space even though the propagators separately need not do so.

For \(F=\sum F_{mn}a^m z^n\) use the complete series norm
\[
 \|F\|_{r,\rho}=\sum |F_{mn}| r^m\rho^n m!n!/(m+n)!.
\]
It dominates absolute convergence on smaller disks of radii \(r/2,\rho/2\), and multiplication is submultiplicative by the binomial inequality. Direct monomial tests give
\(\|I^p\|\le r^p/p!\), \(\|I\partial_z\|\le r/\rho\).
For any fixed analytic entry \(h\), choose \(\rho>0\) small and then \(r>0\) small. We claim
\[
 \|E_{-L}M_h E_L-M_h\|_{r,\rho\to r,\rho}=O(r).
\]
To place the multipliers first, test \(h=\exp(\alpha a+\beta z)\). The identities
\(IM_h=M_h I/(1+\alpha I)\), \(\partial_z M_h=M_h(\partial_z+\beta)\)
follow by differentiating with the zero initial value for the integration. Thus the conjugated operator is
\[
 M_h\exp\!\left(\frac{L}{4}
 \frac{-\alpha I^2(\partial_z^2+k^2)+2\beta I\partial_z+\beta^2 I}{1+\alpha I}\right).
\]
For general \(h\) replace \(M_h\alpha^j\beta^q\) in the resulting expansion by \(M_{\partial_a^j\partial_z^q h}\). This follows by extracting powers in the exponential test and then coefficientwise linearity, since each output coefficient uses finitely many input and multiplier coefficients.

Choose the radii small enough that \(\|\partial_a^j\partial_z^q h\|\le C^{1+j+q}j!q!\) by Cauchy bounds on larger fixed disks. Take counts \(l,i,m,n\) of the four numerator monomials in displayed order (separating the two \(\alpha\) terms), \(s=l+i+m+n>0\), and degree \(j\) from the denominator expansion of \((1+\alpha I)^{-s}\). The norm of the term is at most
\[
 C_1^{1+s+j}
 r^{2l+2i+m+n+j}
 \frac{(l+i+j)!(m+2n)!}{l!i!m!n!(2i+n+j)!}.
\]
Indeed use \(2l+m\) factors \(I\partial_z\) and the remaining \(2i+n+j\) integrations. The binomial from the denominator and \(\rho^{-2l-m}\) are absorbed in the constant. The factorial ratio is bounded exponentially by splitting off the multinomial \((l+i+j)!/(l!i!j!)\), then the two binomials from \((m+2n)!/(m!n!n!)\), with \(j!n!\le(2i+n+j)!\). Summing proves the claim.

Consequently the left operator differs from multiplication by \(\ell P\) by \(O(r)\). The reciprocal of \(\ell P\) is analytic and has bounded norm for small radii. After ensuring the right side belongs to the space, invert by a Neumann series. At \(a=0\) the equation reduces to the scalar endpoint constraint after adding \(A(L,z)-A(0,z)\). Compatibility and independence force \(C(0,z)+P(0,z)u(0,z)=A(0,z)\). The solution formula now gives the initial data and recovers \(v\) by a nonzero component of \(Q\). The conjugation error raises \(a\)-order by at least one, so formal uniqueness follows by induction with diagonal \((\ell P)(0,z)\).

In particular mere presence of a transverse second derivative does not by itself destroy the linear analytic initial-profile method suggested by the two-root argument in references 1732 and 1735. The fixed projective conditions in this proposition are additional data. No holomorphy of a true unknown wall, its displaced root, or a singular incident profile is inferred.

# Proposition 262. A common algebra for nonlinear constraints at different positions on a complex null line

## statement

Use the same three-dimensional Helmholtz coordinates and initial datum \(A\) as in Proposition 261. Replace the two affine constraints by
\[
 \Phi_i(a,z,Y(a,b_i,z))=0,\qquad b_1=0,\quad b_2=L,
\]
where \(\Phi_i\) are scalar holomorphic germs about the indicated initial values, compatible as germs at \(a=0\). Suppose the two rows of partial derivatives with respect to \(Y\) at the two base points \(a=z=0\) are independent. There is a unique analytic solution germ along the initial segment, also unique formally in \(a\) with analytic coefficients. This allows genuinely nonlinear conditions coupling the two components, at fixed endpoints.

## proof

We construct a single family of complete spaces of analytic germs on which the products
\[
 f *_b g=E_{-b}((E_b f)(E_b g))
\]
are uniformly bounded for \(|b|\le B\) with \(B>|L|\). Ordinary analytic propagation with loss of radius at every multiplication would not give this conclusion.

Use atoms \(e_{j,\xi}=a^j e^{\xi z}/j!\) for \(j\ge0,\ \xi\in\mathbb C\). Set \(x=\epsilon|\xi|\) and
\[
 W(j,x)=e^{j+6x}\frac{j^j}{(j+x)^{2j}},\qquad W(0,x)=e^{6x}.
\]
Use sums of finite complex Borel measures on the frequency planes of these atoms with total weighted variation using weights \(r^j W(j,x)\), and quotient by the kernel of the map to germs. Indeed \(W(j,x)\ge e^{4x}(e/j)^j\) for \(j>0\), so evaluation converges normally on smaller polydisks \(|a|<r,\ |z|<4\epsilon\) by \(j!\ge(j/e)^j\). Thus the kernel is closed and the quotient is complete. Parameters will satisfy \(0<\epsilon\le1,\ 0<r\le c\epsilon^2\). All constants below may depend on \(B,k\).

First omit the constant term in \(T\), using the propagator \(S=\exp(\beta I\partial_z^2)\), \(\beta=-b/4\). For two atoms with indices \(j,\xi\) and \(m,\eta\), the product \(S^{-1}((S e_{j,\xi})(S e_{m,\eta}))\) has at degree \(J+t,\ J=j+m\), an atom of frequency \(\xi+\eta\) with multiplier
\[
 \frac{\beta^t}{t!}\operatorname{CT}_X (1+X)^J X^{-j}
 \left(\xi^2/X-2\xi\eta+\eta^2 X\right)^t.                         \tag{1}
\]
Here \(\operatorname{CT}\) is Laurent constant term. To see this, let \(u,v,w\) denote the three integration counts with sum \(t\), the last from \(S^{-1}\). The product of divided powers contributes \(\binom{J+u+v}{j+u}\). Write this as a constant term and sum using the multinomial formula. The three contributions in the power are \((1+1/X)\xi^2,(1+X)\eta^2,-(\xi+\eta)^2\).

Put \(y=\epsilon|\eta|,\ h=\epsilon|\xi+\eta|\), \(p=j+x,\ q=m+y,\ P=p+q\). If either \(p\) or \(q\) vanishes, one atom is the constant one. Otherwise take \(X=(p/q)e^{i\theta}\), \(-\pi\le\theta\le\pi\). Put
\[
 V=\frac{pq}{P}\left(\frac j p-\frac m q\right)^2,\qquad
 D=x+y-h,\qquad H=Jpq\,\theta^2/P^2.
\]
The prefactor in (1) inside the constant term obeys
\[
 \frac{W(J,h)}{W(j,x)W(m,y)}|(1+X)^J X^{-j}|
       \le \exp(-4D-V/2-c_0 H)
\]
for an absolute \(c_0>0\). Indeed \(\partial_x\log W\ge4\). At \(h=x+y\), \(\theta=0\), the log ratio is \(J\log(J/P)-j\log(j/p)-m\log(m/q)\), bounded above by \(-V/2\) by the lower bound one for the second derivative of \(s\log s\) on \((0,1]\), using continuity at zero. The angular factor follows by squaring \(|q+p e^{i\theta}|/P\).

The modulus of the last base in (1), multiplied by \(\epsilon^2\), is bounded by \(C(P(V+D)+pq\,\theta^2)\). In fact it is the squared modulus of \(\epsilon\xi\sqrt{q/p}-\epsilon\eta\sqrt{p/q}\,e^{i\theta}\). At angle zero this equals
\[
 PV+(x+y)^2-h^2 \le P(V+2D).
\]
The angle correction uses \(y\le q\). For \(t\ge1\) apply
\[
 W(J+t,h)\le e^{-4D}W(J+t,x+y)
   \le e^{-4D} W(J,x+y) e^{2t}
              \left(\frac{J+t}{(P+t)^2}\right)^t .
\]
The second inequality uses \((J+t)^{J+t}/J^J\le (J+t)^t e^t\) with the continuous convention at zero. Use the prefactor estimate at \(h=x+y\) before including \(e^{-4D}\). Finally
\[
 \frac{J+t}{(P+t)^2} (P(V+D)+pq\,\theta^2)
       \le C(V+D+H+t)
\]
by splitting \(J+t\) in the angular term. The weighted cost relative to the two inputs of the \(t\)-th output is bounded by
\[
 \left(\frac{C r|\beta|}{\epsilon^2}\right)^t
 \sup_{\theta}\frac{(V+D+H+t)^t e^{-c_1(V+D+H)}}{t!}
 \le \left(\frac{C' r|\beta|}{\epsilon^2}\right)^t
\]
with an absolute \(c_1>0\), by maximizing a real exponential times a power. At \(t=0\) the relative cost is at most one. Hence the product is bounded uniformly by taking \(c\) small. The calculation integrates against pairs of measures by absolute variation and the frequency addition map. Coefficientwise it gives exactly the asserted product on germs, by exponential integrability at every fixed degree. It therefore descends to the quotient.

The constant part of \(T\) causes no issue. The ratio \(W(j+1,x)/W(j,x)\le e^2\) gives \(\|I\|\le e^2 r\). Conjugate the product just obtained on both inputs and the output by the bounded exponentials of \(-bk^2 I/4\) and its negative, since these commute with \(S\). We now have the products \(*_b\), associative with unit one by the series identities. After multiplying the norm by a single constant all are submultiplicative. In this norm \(\|a\|=O(r)\) and \(\|z\|=O(\epsilon)\), the latter by the Cauchy representation of \(z=\partial_\xi e^{\xi z}|_{\xi=0}\) on \(|\xi|=1/\epsilon\). In particular every fixed analytic germ belongs to the space for sufficiently small parameters and tends in norm to its constant term after subtracting that term, in the sense that the norm of the difference tends to zero. Use the ordinary product \(*_0\) and its power series.

Write \(Y=E_b f+G_b\) as in Proposition 261 with the known integral denoted here by \(G_b\). In each constraint apply \(E_{-b_i}\) to its Taylor series. This replaces multiplication by \(*_{b_i}\) and the variables \(a,z,Y\) by \(E_{-b_i}a,E_{-b_i}z,f+E_{-b_i}G_{b_i}\), respectively. These identities also hold for the convergent compositions near the base points. Indeed the transported arguments are close in norm to their constants for \(f\) in a small ball about \(A(0,0)\). The products give convergence there. Equivalently one can pass through a polynomial truncation using continuity of \(E_{\pm b_i}\) from ordinary analytic disks to smaller disks as proved in Proposition 261.

The transported system has residual tending to zero in norm at the constant center \(A(0,0)\). Its derivative there differs from the two-row constant matrix by a term tending to zero in operator norm, since multiplication by a scalar constant is the same for either product. The second derivatives are uniformly bounded on a small fixed ball by absolute power series estimates. Subtract the system multiplied by the inverse constant matrix from the identity. On a sufficiently small closed ball and for small enough parameters this is a strict contraction into itself. This supplies \(f\). At \(a=0\) independence and initial compatibility give \(f(0,z)=A(0,z)\) by the ordinary implicit function theorem. The coefficient of a first difference at any positive \(a\)-order enters through the matrix of the two partial rows at the initial profile, invertible as a germ in \(z\). This proves formal uniqueness as well as the asserted local result.

For moving roots a substitution \(b=b_i+h(a,z)\) generates terms \(h^l(IT)^l/l!\) involving derivatives of the unknown data. The fixed products alone do not bound that substitution. The result gives neither the missing continuation across a physical cut nor a contradiction for a realizer.

# Proposition 263. Two unknown common roots on a three-dimensional characteristic profile

## statement

Let \(a,b,z\) be as in Proposition 261 and \(Y_{ab}=TY\) for two holomorphic components. Take a compact piecewise smooth path from \(b_1=0\) to \(b_2=L\ne0\) in a simply connected bounded planar region. Prescribe the vector \(Y(0,b,z)=A(b,z)\), holomorphic there for \(z\) near zero. Fix two holomorphic vector germs \(H_i(a,b,z)\) near \((0,b_i,0)\), possibly zero. Suppose
\[
 A(b_i,0)=H_i(0,b_i,0),\qquad
 P_i=A_b(b_i,0)-\partial_b H_i(0,b_i,0),\qquad
 \det(P_1,P_2)\ne0 .
\]
Assume initial compatibility along the transverse direction, meaning there are scalar holomorphic germs \(s_i(z)\), \(s_i(0)=0\), with \(A(b_i+s_i(z),z)=H_i(0,b_i+s_i(z),z)\). Then there is a unique germ along the path of a holomorphic solution with **unknown moving common roots**
\[
  Y(a,b_i+h_i(a,z),z)=H_i(a,b_i+h_i(a,z),z),\qquad h_i(0,0)=0.
\]
The conclusion is uniform for bounded paths of bounded length with fixed holomorphic neighborhoods, bounded \(A,H_i\) there and a fixed positive lower bound for the absolute determinant. In particular a preexisting common germ satisfying these conditions at the center must extend over the corresponding uniform smaller polydisks. This gives a continuation test for two separated transverse common zeros of the actual pair, conditional on joint holomorphy and bounds of the initial profile in the null-line and transverse variables. No such uniform bounds are presumed at an actual contact.

## proof

Use \(E_b=\exp(bIT)\) and the integral formula \(Y=E_b f+G_b\) of Proposition 261, following the path for the integral. Within a neighborhood of the compact path this construction is local along the path and single valued by simple connectivity, shrinking the radii if needed. We can use the same construction on overlapping continuation charts along a marked path, requiring uniqueness only on those charts. Uniform bounds in the stated version follow directly by integrating over the prescribed path and short extensions within the neighborhoods.

Work in the Banach space of Proposition 262 with the bound on \(|b|\) large enough to include disks about the endpoints. For now fix one endpoint \(b_i\). The bounded bilinear maps
\[
 C(t)(u,v)=E_{-b_i-t}((E_{b_i+t}u)(E_{b_i+t}v))
                  =\sum_{n\ge0} t^n C_n(u,v)
\]
have \(\|C_n\|\le K R^{-n}\) for some fixed \(R>0\), uniformly in the small radii. Indeed the absolutely summable bounds on the powers in (1) of Proposition 262 hold on a larger closed disk, and the constant-part exponentials converge there in operator norm. Thus the maps are holomorphic in bilinear norm. They have the ordinary unit.

Given a sufficiently small space element \(Z\), solve for a bounded bilinear map \(M\) by
\[
 M=\sum_{n\ge0} L_Z^n C_n,\qquad L_Z v=M(Z,v).                      \tag{1}
\]
On a fixed ball around \(C_0\) this is a contraction, since \(\|L_Z\|\le\|M\|\|Z\|\), and telescoping the powers gives a Lipschitz constant \(O(\|Z\|)\). The solution depends analytically on \(Z\) with uniform bounds on a fixed smaller ball by iteration. At \(Z=0\) it is \(C_0\).

Here is the meaning of (1). In ordinary holomorphic germs solve
\[
 h(a,z)=(E_{b_i+h(a,z)}Z)(a,z),\qquad
 \mathcal R u=(E_{b_i+h(a,z)}u)(a,z).
\]
The right side of the first equation at \(a=0\) is independent of \(h\). For small \(Z\) the solution is well defined, small in supremum norm, and \(\mathcal R\) is a bounded linear map from our Banach space to bounded holomorphic functions on a smaller polydisk. These assertions follow from the ordinary analytic disk embedding of Proposition 262, the propagator estimate of Proposition 261 and Cauchy bounds in the endpoint parameter, which also make the first equation contractive. In particular \(\mathcal R Z=h\). We claim
\[
             \mathcal R M(u,v)=(\mathcal R u)(\mathcal R v).           \tag{2}
\]
Indeed the right side equals \(\sum h^n\mathcal R C_n(u,v)\) by first using the constant parameter identity for \(C(t)\), then evaluating at \(t=h(a,z)\). Denote the difference in (2) by \(\mathcal D(u,v)\). Subtract the series from (1) after applying \(\mathcal R\), and telescope to obtain
\[
 \mathcal D(u,v)=\sum_{n\ge1}\sum_{l=0}^{n-1}
 h^l\mathcal D(Z,L_Z^{n-1-l} C_n(u,v)).
\]
In the bounded bilinear norm with the smaller supremum norm on the output, the right side costs at most
\[
 \|\mathcal D\|\|Z\|\sum_{n\ge1}n K R^{-n}
                  \max(\|h\|_\infty,\|L_Z\|)^{n-1}.
\]
By taking all displacements small this forces \(\mathcal D=0\). This argument needs no bounded inverse for actual substitution on analytic disks.

Return to the two endpoints. Set
\[
 K_i(t)=E_{-b_i-t}\big(G_{b_i+t}-H_i(a,b_i+t,z)\big)
                 =\sum_{n\ge0} K_{in} t^n .
\]
All these data are ordinary analytic germs on fixed smaller polydisks with a fixed disk in \(t\), by the integral formula and propagator estimate. Therefore \(\|K_{in}\|\le K' (R')^{-n}\) uniformly by the small norms of \(a,z\) in Proposition 262 and ordinary Cauchy estimates. Use separate copies of (1) and denote the resulting left multiplications by \(L_i\) for the two unknowns \(Z_i\). Solve the following two vector equations for the four scalar unknowns \(f,Z_1,Z_2\), counting the components of \(f\):
\[
                 f+\sum_{n\ge0} L_i^n K_{in}=0,\qquad i=1,2.          \tag{3}
\]
At \(f=A(0,0)\), \(Z_i=0\), the residuals tend to zero in norm with the radii since \(K_{i0}(0,0)=-A(0,0)\). The derivative there is
\[
   \delta f+C_{i0}(\delta Z_i,K_{i1}).
\]
Here \(C_{i0}\) is the constant coefficient of \(C(t)\) for the chosen endpoint, acting on each component. Since \(K_{i1}(0,0)=P_i\), this derivative converges in operator norm to \((\delta f+P_i\delta Z_i)_{i=1,2}\). The limiting constant matrix is invertible by independence. The series give uniformly bounded second derivatives on a fixed smaller ball. Thus the same fixed matrix contraction as in Proposition 262 solves (3) in a small ball, uniformly for the data specified in the statement.

By (2), applying \(\mathcal R_i\) to (3) gives precisely the two moving root identities for \(Y=E_b f+G_b\). At \(a=0\) these are
\[
 f(0,z)+A(b_i+h_i(0,z),z)-A(0,z)-H_i(0,b_i+h_i(0,z),z)=0.
\]
At \(z=0\) the designated solution is \(f(0,0)=A(0,0), h_i(0,0)=0\), uniquely in a fixed small ball by the same invertible matrix. The constructed solution lies in that ball. By initial compatibility and the ordinary implicit function theorem in the preceding four equations we have \(f(0,z)=A(0,z), h_i(0,z)=s_i(z)\). Without it the two point values alone would be insufficient. Each higher coefficient in \(a\) has the same invertible diagonal matrix evaluated at the shifted initial roots, as each nonidentity term of \(E_b\) raises \(a\)-order. This proves uniqueness. Uniformity uses the bounded data and determinant also for this finite matrix at the initial center.

The same argument works on the working lift of a single physical pair with a prescribed analytic correction at one endpoint. It does not authorize changing the lift, assuming a singular transverse profile is analytic or inferring that two root graphs persist from two point values.

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
