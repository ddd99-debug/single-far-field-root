# Cancellation of the complete reference-weighted observation by common hard balls

## Statement

Fix the coefficient-one plane, frequency, reference C095 pair and \(c=k/(8\pi^2)\) as in [the complete reference-weighted discrepancy](./resume-all-finite-modes-and-complete-defect-21.md). Write \(F_0\) for the common reference far field. For any finite angular measurement list of that theorem (all modes through any fixed degree, arbitrary finite angular jets at arbitrary directions), and any finite list of marked central outer-wall jets, there exist original smooth connected strictly nested bodies \(A_n,B_n\) satisfying every exact finite constraint and, in addition,

\[
  D_n(d)=D_n(-d)=0,\qquad
  \int_{S^2}\overline{F_0(\theta)}D_n(\theta)\,d\sigma=0,
                \quad D_n=F_{A_n}(\cdot;d)-F_{B_n}(\cdot;d).           \tag{1}
\]

The last equality is exact as a complex measurement and uses the full angular pattern of the fixed reference, whose harmonic expansion is infinite. There is one ball of positive radius in \(B_n\setminus\overline A_n\), independent of \(n\), and
\[
          \|U_{A_n}[p]\|_{L^\infty(\partial B_n)}\to0,\qquad
          D_n\to0\quad\text{in }C^\infty(S^2).                         \tag{2}
\]
All bodies for the prescribed finite lists lie in a fixed housing. The total scattering cross sections and the two \(L^2\) distances of the measured columns from \(F_0\) are exactly equal across the pair. The construction uses the same positive small-ball radii on the two disconnected trial configurations. Their eventual positive-width smooth reconnections are strictly nested.

## Proof

Put \(A_0=A_c\cup C\), \(B_0=B_c\cup C\) and write \(U=U_{A_0}[p]=U_{B_0}[p]\) in the unbounded common exterior. For angular tests it is convenient to let the unknown outgoing column enter without conjugating the test coefficients. Define the complex-linear additional measurement
\[
     \mathcal L(D)=D(d)-ic\int\overline{F_0(\theta)}D(\theta)\,d\sigma .
\]
Its reciprocal incident test gives the field \(\bar U\) at either background. The undifferentiated backscatter \(D(-d)\) gives \(U\) as its reciprocal test. These two tests are silent at the reference. All other data will be measured at first order.

**Common-ball second derivative.** For finitely many distinct common-exterior points \(y_i\), introduce the same disjoint balls of small radii \(r_i\) into the two backgrounds. Define
\[
 K(x,y)=G_{A_0}(x,y)-G_{B_0}(x,y)
\]
for the two outgoing Dirichlet Green kernels. Their free point singularities cancel, so \(K\) is smooth also on the diagonal in the common exterior. Let a linear far-field observation have an entire reciprocal incident test whose physical two background totals coincide there, with common value \(v\). Its value on the far-field difference after the balls are added, minus its zero reference value, equals
\[
             (4\pi)^2\sum_{i,j}r_ir_j\,v(y_i)K(y_i,y_j)U(y_j)
                              +O\!\left((\max_i r_i)^3\right).          \tag{3}
\]
The constant in this expansion may depend on the fixed centers and the two backgrounds.

To verify (3) represent the perturbation in each exterior by its single layer using the background Green kernel. After rescaling to unit spheres let \(\tau_i\) be the density multiplied by \(r_i\). The self operator at zero is the static single layer on the unit sphere. It is invertible from \(H^{-1/2}\) to \(H^{1/2}\), maps the constant \(1\) to itself, and preserves the orthogonal spherical harmonic sectors. Write \(u_i=U(y_i)\). The leading \(\tau_i\) equals \(-u_i\). To first order in the radii the equation for the mean of \(\tau_i\) has the self contribution from \(ik/(4\pi)+(G_D-\Phi)(y_i,y_i)\), and the cross contributions \(G_D(y_i,y_j)\) for \(j\ne i\), multiplied by the area \(4\pi\) and the source sphere radius \(r_j\). The linear part \(r_i\nabla U(y_i)\cdot\xi\) of the incident trace has zero mean. More explicitly if \(g_{ij}^D\) denotes the indicated diagonal or cross regular value, then
\[
       (4\pi)^{-1}\int_{S^2}\tau_i
          =-u_i+4\pi\sum_j r_j g_{ij}^D u_j + O((\max r_j)^2).
\]
The diagonal free kernel is \(e^{ikr_i|\xi-\zeta|}/(4\pi|\xi-\zeta|)\) after scaling, which gives exactly the stated constant linear correction. Smooth background and cross kernels have ordinary Taylor expansions on separated centers. The kernel power series and inverse perturbation give the stated operator-norm remainders. The far measurement from sphere \(i\) equals \(r_i\int\tau_i(\xi)v_D(y_i+r_i\xi)\,d\sigma(\xi)\). The derivative of the test in this pairing against the leading constant density also has mean zero. In the difference between backgrounds the matching values \(v_i,u_i\) cancel the complete linear contribution, and \(g_{ij}^{A_0}-g_{ij}^{B_0}=K(y_i,y_j)\) on and off the diagonal. This proves (3). It applies to \(\mathcal L\) and backscatter using \(v=\bar U,U\), respectively.

**The finite data and the reciprocal bilinear form.** Include the forward value in the requested finite observations. Use the map \(L\) on entire trial incidences \(f\) which records the marked \(S=\partial B_c\) tangential jets of \(U_{A_0}[f]\) and all the desired angular measurements of \(F_{A_0}[f]-F_{B_0}[f]\), including every requested positive-order derivative at \(-d\), but omitting its undifferentiated value. Remove duplicate coordinates. The map \(L\) is complex-linear with finite target \(X\).

Let \(\mathcal V\) be the complex algebraic span of the planes \(p_{-v}\) for directions satisfying \(v\ne\pm d\) and \((1+d\cdot v)/(1-d\cdot v)\) irrational. This set of directions is dense in \(S^2\). On \(\mathcal V\) put the symmetric complex bilinear form
\[
     B(p_{-v},p_{-w})=F_{A_0}(v;-w)-F_{B_0}(v;-w).                      \tag{4}
\]
Symmetry is acoustic reciprocity. This form separates every nonzero \(f\in\mathcal V\): if \(B(\cdot,f)=0\) there, continuity in the test direction gives the zero complete reference difference under incidence \(f\). The full silent space in the algebra of finite angular point jets and polynomial densities is \(\mathbb C\delta_d\), by [the reference shell and subcritical-torus proof](./resume-all-finite-modes-and-complete-defect-21.md). Since \(p_d\) has been excluded from \(\mathcal V\), the asserted separation follows.

Also \(L(\mathcal V)=X\). If a nonzero complex covector annihilated all \(L(p_{-v})\), the corresponding outgoing dual field would have zero far field on the dense direction set, hence in every direction. Its local test terms are the marked tangential point multipoles of \(G_{A_0}\), and its angular terms are differences of physical total fields for the reflected angular test. Rellich continuation and the nonremovable leading singularity of each tangential point multipole at \(S\) remove the local terms. The silent-space calculation just cited then rules out the remainder, since the one silent undifferentiated backscatter test was omitted. This is the near and far independence argument of that proof on the smaller dense direction set.

Let \(V_0=\ker L\). The form \(B|_{V_0\times V_0}\) has infinite algebraic rank: if this rank were finite, choosing a finite-dimensional complement to \(V_0\) would bound the rank of \(B\) by that finite number plus \(2\dim X\), contradicting separation on the infinite-dimensional \(\mathcal V\). Over \(\mathbb C\) a symmetric form of rank at least two has vectors \(a_1,a_2\) in a two-dimensional nondegenerate subspace with \(B(a_i,a_j)=\delta_{ij}\), by polarization and ordinary orthogonalization. Take them in \(V_0\). Then \(f_0=a_1+i a_2\) satisfies
\[
                  Lf_0=0,\quad B(f_0,f_0)=0,\quad B(a_1,f_0)=1.
\]
Choose a linear right inverse \(E:X\to\mathcal V\). All incidences below lie in a single fixed finite span. Set
\[
  f_+= f_0+Ex+\alpha a_1,\qquad f_-=\beta a_1,\qquad
  \Psi(x,\alpha,\beta)=\big(-Lf_+,B(f_+,f_+),B(f_-,f_+)\big).          \tag{5}
\]
At zero the derivative is complex invertible, with diagonal blocks \(-I,2,1\). There is a compact small parameter ball \(P\) about zero on which zero has degree one for \(\Psi\) and \(\inf_{\partial P}|\Psi|>0\). This also holds when the first block has dimension zero.

**Independent physical synthesis for \(f_+\) and \(f_-\).** List the finitely many distinct spatial directions \(v\) used in (5). At points \(y_i=R_i v_i\) choose common ball radii \(r_i=tR_i b_i\) where \(b_i>0\) are continuous real functions of the parameters. At each fixed direction the effective coefficients we require for the two incidences are
\[
   \sum_{i:v_i=v} b_i e^{ikR_i(1+d\cdot v)}
        =(f_+)_v,\qquad
   \sum_{i:v_i=v} b_i e^{ikR_i(1-d\cdot v)}
        =(f_-)_v .                                                      \tag{6}
\]
Here \(f_\pm=\sum_v(f_\pm)_v p_{-v}\). For the above irrational ratio the two phases on this positive ray are dense in the two-torus, with arbitrarily large return times. The convex hull of \(\{(e^{i\phi},e^{i\psi}):\phi,\psi\in\mathbb R\}\) contains a neighborhood of zero in \(\mathbb C^2\). For instance the product of two inscribed squares is the convex hull of its sixteen product vertices. Select sufficiently distant distinct \(R_i\)'s to approximate those sixteen pairs to a fixed small accuracy. Their real column matrix has a right inverse of bounded norm and a positive null vector bounded away from zero, uniformly over sufficiently close choices. For the second assertion start with the constant positive null vector at the exact square vertices and remove the small image error using that bounded right inverse. The coefficient pair in (6) stays in a compact set on \(P\), so adding a sufficiently large multiple of this positive null vector to the right-inverse solution gives positive continuous \(b_i\) in fixed compact intervals. Thus (6) holds exactly. All radii \(R_i\) can exceed any \(R_*\), with fixed bounds on the \(b_i\) independent of \(R_*\). All centers can be chosen separated, including choices on the same ray by using later phase returns.

Uniformly on \(P\), the true measurements of the disconnected common-ball configurations, divided respectively by \(t,t^2,t^2\), equal
\[
                    \Psi(x,\alpha,\beta)+O(R_*^{-1})+O_{R_i}(t).        \tag{7}
\]
We verify the two limits in this order. At every center \(U(R_iv_i)=e^{ikR_i d\cdot v_i}+O(R_i^{-1})\). For the local terms \(4\pi R_i e^{-ikR_i}G_{A_0}(\cdot,R_iv_i)=U_{A_0}(\cdot;-v_i)+O(R_i^{-1})\), with the measured derivatives. For the finite angular terms, use the outgoing expansion of the corresponding difference of physical total fields and reciprocity, both differentiated when the test is a jet. The first common-ball derivative of the physical data in \(X\), divided by \(t\), is consequently \(-L f_++O(R_*^{-1})\).

For the quadratic terms the **scattered** Green difference has the two-variable expansion
\[
  (4\pi)^2R_iR_j e^{-ik(R_i+R_j)}K(R_iv_i,R_jv_j)
      = B(p_{-v_i},p_{-v_j})+O(R_i^{-1}+R_j^{-1}).                     \tag{8}
\]
This holds also for \(i=j\), since \(K\) contains no free singularity. To check the uniform error without a separation restriction between the two arguments, normalize the free incident point kernel at \(R_jv_j\) by \(4\pi R_j e^{-ikR_j}\). On neighborhoods of both fixed original obstacle boundaries it is \(p_{-v_j}+O(R_j^{-1})\) in every fixed boundary norm. The bounded exterior Dirichlet solution operator carries this to the scattered traces on a fixed enclosing sphere. Their far evaluation after multiplication by \(4\pi R_i e^{-ikR_i}\) is the corresponding far field plus \(O(R_i^{-1})\), uniformly for bounded traces by the enclosing-sphere Green formula. This proves (8) for each scattered part and then their difference. There are finitely many directions and centers.

Take \(v(y_i)=U(y_i)\) in (3) for backscatter. Substitution of (8) into its quadratic term divided by \(t^2\), and (6) in both slots, gives \(B(f_+,f_+)+O(R_*^{-1})\). For \(\mathcal L\), one slot uses \(\bar U(y_i)=e^{-ikR_i d\cdot v_i}+O(R_i^{-1})\); its combined phase is \(e^{ikR_i(1-d\cdot v_i)}\). This gives \(B(f_-,f_+)+O(R_*^{-1})\). Each quadratic remainder in (3) is \(O_{R_i}(t^3)\) after the finite centers are fixed, uniformly on \(P\). The linear block likewise has remainder \(O_{R_i}(t^2)\) before division by \(t\). This proves (7).

**Positive widths and exact zero.** First choose \(R_*\) large and select the phase centers in (6) so the first error in (7) is less than one quarter of the positive boundary margin of (5). All constants in that first error depend on the finite set of directions, its fixed number of centers, and the bounded weights, so this choice does not assume a uniform small-ball remainder for moving centers. Now fix the finite centers and let \(t\downarrow0\) to make the second error less than another quarter of the margin. Use the common balls of the same radii on both sides. Join the inner central and remote solids by positive-width tubes in a tree avoiding the fixed gap ball and marked points. Enclose the complete connected inner solid inside its narrow outer collar joined to the outer central body, smoothing the crossing. The full geometry is the common-radius version of [the strict nesting proof](./resume-strict-nesting-near-walls-19.md). Its uniform Mosco passage on the compact parameter set makes every physical finite measurement as close as desired to its disconnected value for fixed \(t\), including \(\mathcal L\) by uniform far-field convergence. Choose strictly positive widths for which the normalized error in (7), including both \(t^{-2}\) blocks, is less than a further quarter of the margin. The resulting map on \(P\) has the same nonzero degree. Its zero gives \(D_t(-d)=\mathcal L(D_t)=0\) and every finite constraint, including \(D_t(d)=0\). This proves (1). The complete outer-wall bound in (2) follows from the small collar of the true inner zero wall and the sub-mean argument near the crossing of the central sphere-like wall. All parameters stay in compact sets, so the full convergence and the fixed gap ball follow from the same nested proof. The optical theorem at the matched forward value gives equal \(L^2\) norms of the two far fields, and the last equality in (1) equates their pairings with \(F_0\), hence their squared distances from \(F_0\).

At every fixed finite list the correction above uses an incident \(f_0\) with \(Lf_0=0\) and \(B(\cdot,f_0)\ne0\). Imposing the complete first-order far-field difference would force \(B(\cdot,f_0)=0\) by its definition. Thus the displayed regular degree does not persist after replacing \(X\) by the entire angular function. The visible-flux reconnection result still excludes a full-column equality on this particular sequence for sufficiently small \(t\). The original CB problem remains open.
