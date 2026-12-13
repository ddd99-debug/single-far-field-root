# Linear separation of moving sound-soft walls even when the single incidence can be retuned

## Statement

Fix any real \(k>0\) and a compact interval \(I\). Let \(A_t,B_t\), \(t\in I\), be two \(C^2\) families of smooth original obstacles in \(\mathbb R^3\), with \(C^2\) dependence of the boundary embeddings in the smooth wall topology (one-sided derivatives suffice at endpoints). Each material is nonempty, bounded and connected, with connected compact smooth embedded one-sided complete wall and connected own exterior. No relation between the two materials at the same time is required. Both physical totals solve the exterior Helmholtz equation, have zero Dirichlet trace on the entire wall and differ from the same coefficient-one plane \(e^{ikd\cdot x}\) by an outgoing scattered field. Use its complete amplitude \(F_C\) in the convention \(e^{ikr}F_C/(4\pi r)\). Define the set of exceptional times
\[
 T=\{t\in I:\ F_{A_t}(\cdot;d)=F_{B_t}(\cdot;d)
                         \text{ for some }d\in S^2\}.
\]
At each realized equality suppose that the two signed pressure integrals differ:
\[
 \int_{\partial A_t} v_A|\partial_\nu U_{A_t,d}|^2\,dS
       \ne \int_{\partial B_t}v_B|\partial_\nu U_{B_t,d}|^2\,dS.            \tag{1}
\]
Here \(v_C\) is the outward normal speed, positive for material growth, and the conormal is that of the true total. An entirely geometric sufficient hypothesis is \(v_A\le0\), \(v_B\ge0\), with at least one of the two speeds nonzero somewhere at each \(t\) (or the reverse inequalities). One family can be stationary. These hypotheses allow crossing bodies, hidden joint fluid, arbitrary topology and shape dependence that is only \(C^2\) in time.

Then \(T\) is finite. Choose almost any four fixed real receivers \(\theta_j\) in any prescribed positive-area aperture. With
\(\delta(t)=\min(1,\operatorname{dist}(t,T))\) (one if \(T\) is empty), constants \(c,C>0\) give
\[
 c\,\delta(t)\ \le\
     \min_{d\in S^2}\max_{j\le4}
      |F_{A_t}(\theta_j;d)-F_{B_t}(\theta_j;d)|
     \ \le C\,\delta(t) \qquad(t\in I).                                    \tag{2}
\]
All four equalities for any specific \(t,d\) are equivalent to equality of the full two columns at that actual experiment. The same order of separation holds with any fixed real receiver \(C^m\) norm on the full sphere in place of the maximum in (2). The illumination at different times is allowed to be chosen independently, with no continuity condition.

## Proof

Let \(S_C=1+i\beta\mathcal F_C\), \(\beta=k/(8\pi^2)\), be the unitary single-obstacle scattering matrix; its nonsingular part has the smooth real-analytic far kernel. Put \(K=S_{A_t}^*S_{B_t}-1\). It is smoothing, and its kernel and all angular derivatives are \(C^2\) in \(t\) and real analytic in both angular variables for fixed \(t\). The time derivative at a fixed \(t\) also has joint angular analyticity. For example pull back an invertible combined-layer formulation to a reference wall in each time chart; differentiability follows from the shape derivatives of the layer kernels, and the plane and receiving exponentials have holomorphic angular dependence uniformly with these two derivatives. Equivalently use the usual two Dirichlet shape derivatives at a fixed frequency. Compact time charts give uniform bounds for any fixed number of angular derivatives.

Let \(w(t,d)=F_{B_t}(\cdot;d)-F_{A_t}(\cdot;d)\) and \(g(t,d)=\Im K(d,d)\). At a match \(S_A\delta_d=S_B\delta_d\) one has both \(K\delta_d=0\) and \(K^*\delta_d=0\). The identities extend to point masses since all nonsingular parts are smoothing. Thus \(g=\nabla_d g=0\), where the derivative on the diagonal differentiates both kernel arguments. More generally there is a uniform constant such that
\[
          |g(t,d)|+|\nabla_d g(t,d)|\le C\|w(t,d)\|_{C^1_\theta}.             \tag{3}
\]
Indeed \(K\delta_d=i\beta S_A^*w\), and \(K^*\delta_d=-i\beta S_B^*w\). The receiver derivative of the first and the conjugate receiver derivative of the second control both derivatives on the diagonal; \(S_A^*,S_B^*\) are uniformly bounded on \(C^1\) as identity plus smooth kernels.

We give the time derivative including its phase. For the outward material normal the Dirichlet shape derivative has outgoing boundary value \(-v_C q_d\), \(q_d=\partial_\nu U_{C,d}\), and far amplitude given by
\[
            \dot F_C(\theta;d)=-\int_{\partial C}v_C q_d q_{-\theta}\,dS .
\]
This follows from Green's formula for the outgoing Dirichlet boundary solution paired with the total at incidence \(-\theta\). Time reversal for a real sound-soft wall says that the incident angular distribution \(\overline{(S_C\delta_d)(-\omega)}\) has total field \(\bar U_{C,d}\). To see the incoming/outgoing normalization, the difference between outgoing and incoming free kernels is \(2i\sin(kr)/(4\pi r)\); equivalently stationary phase for regular Herglotz waves gives the scattered smooth correction \(-i\beta\overline{F_C(-\omega;d)}\) to \(\delta_{-d}\). The two totals agree by the zero trace and outgoing uniqueness. In particular
\[
 q_{-d}-i\beta\int_{S^2}q_{-\theta}\overline{F_C(\theta;d)}\,d\sigma
                      =\bar q_d .
\]
Consequently with the pairing linear in the first argument,
\[
       \langle\dot S_C\delta_d,S_C\delta_d\rangle
                =-i\beta\int_{\partial C}v_C|q_d|^2\,dS.
\]
Every pairing here involves a smooth first factor. Differentiate \(S_A^*S_B\) at an exact match, using \(S_A\delta_d=S_B\delta_d\) and the conjugate pairing for the differentiated first matrix. This yields
\[
        \partial_t g=\beta\left(\int_{\partial A_t}v_A|q_A|^2\,dS
                               -\int_{\partial B_t}v_B|q_B|^2\,dS\right).   \tag{4}
\]
A conormal cannot vanish throughout a relatively open wall disk: its zero Dirichlet and Neumann Cauchy data there would extend the total by zero across the disk as a Helmholtz solution, contradicting continuation and its remote unit plane. This proves that the stated one-sided speed condition implies (1).

Fix a match \((t_0,d_0)\), write \(s=t-t_0\) and \(g_0(d)=g(t_0,d)\). In sufficiently small neighborhoods \(g=g_0+s h(t,d)\), where \(h\) is bounded away from zero and \(\nabla_d h\) is bounded by the mixed derivatives. The analytic function \(g_0\) vanishes at \(d_0\). If its germ is zero, \(|g|\ge c|s|\). Otherwise the real-analytic Łojasiewicz gradient inequality gives \(|\nabla_d g_0|\ge c_0 |g_0|^\lambda\) nearby for some \(0<\lambda<1\). If \(|g|\ge c_1|s|\) take this bound; in its complementary case take \(c_1\) smaller than half the lower bound for \(|h|\), so \(c_2|s|\le|g_0|\le c_3 |s|\). It follows for all sufficiently small nonzero \(s\) that
\[
          |\nabla_d g|\ge c_0(c_2|s|)^\lambda-C|s|\ge c_4|s|.
\]
In both cases (3) yields
\[
                     \|w(t,d)\|_{C^1_\theta}\ge c|t-t_0|                  \tag{5}
\]
on the neighborhood. The key analyticity in this estimate is only that of the angular slice at the single time \(t_0\). Compactness of \(S^2\) now prevents distinct exceptional times from accumulating: their incident directions would have a convergent subsequence, producing a match by continuity and contradicting (5) there. This proves finiteness.

First we ensure that four generic receivers never create a spurious full match. At any parameter where the angular profile \(w(t,d;\theta)\) is nonzero, it is real analytic in \(\theta\); at each of its zeros there is a real or imaginary component with a first nonzero angular partial derivative of some finite order. In a real-angular chart choose a partial of one smaller order that vanishes there and has a nonzero angular gradient. For four observations do this independently in each receiver variable. Their four chosen derivative equations have independent differentials in the four receiver factors. Their simultaneous regular zero loci have dimension at most \(1+2+8-4=7\) and are \(C^1\) in parameter and angular coordinates, including time. These regular manifolds, using all countably many partial-derivative choices and charts, cover all configurations with a nonzero angular profile vanishing at the four evaluations. Their projections have measure zero in the eight-dimensional receiver space. A time endpoint may instead be covered by an endpoint chart of lower dimension. This proves the asserted exact equivalence outside a common null set.

For the sharp lower estimate near each \(t_0\in T\) use its affine-in-time approximation
\[
                    V(s,d;\theta)=w(t_0,d;\theta)+s\,\partial_t w(t_0,d;\theta).
\]
This family is jointly real analytic in its three real parameters \((s,d)\) and its angular receiver. The analytic normalization lemma for four receivers, whose full proof is appended, applies also to this linear combination of measured kernels. The lemma concerns any such analytic function and gives \(\|V\|_{C^1_\theta}\le C\max_{j\le4}|V(s,d;\theta_j)|\) on compact parameter sets for almost every fixed tuple. Take the intersection of the full-measure tuple sets over the finite \(T\), and the above exact-detection set. For \(s\) small, \(\|w(t,d)-V(s,d)\|_{C^1}\le C s^2\) uniformly in \(d\). By (5), for \(d\) near a matching direction at \(t_0\), the linear lower bound survives this quadratic error both before and after the four evaluations. Finitely many charts cover the compact set of exact directions there. For directions outside a neighborhood of these, the four-evaluation maximum has a positive minimum at \(t_0\) by exact detection and compactness. The same remains true for nearby times. Away from neighborhoods of \(T\) compactness gives a strictly positive minimum for all \(d\). This proves the lower bound, also for a positive-area aperture by restriction of the product measure. If \(T=\varnothing\) it gives the uniform positive bound directly.

For the upper bound at \(t_0\), use any one matching direction there and the uniform first time derivative of the full receiver kernel in any fixed \(C^m_\theta\) norm. Away from \(T\) use compact boundedness. The maximum over four receivers is bounded by the full \(C^0\) norm, so its lower bound also applies to each full \(C^m\) norm. This proves (2) and its norm counterpart. ∎

The calibrated discrepancy-domain eigenvalue argument counts directions for a fixed pair. Here the pair itself moves and may cross at the same time; the direction can be chosen anew for every pair. The pressure derivative, the two diagonal derivatives of the relative unitary operator, and analyticity solely in the incidence variables give linear separation even for time paths outside real-analytic and definable classes.


# Appendix. Analytic-kernel receiver normalization

# Four fixed observation directions control the entire column difference of two fixed bodies

### Supporting statement

Fix two original three-dimensional sound-soft CB materials \(A,B\), of arbitrary topology. At each experiment use the prescribed unit plane \(p=e^{ikd\cdot x}\) and write \(H(k,d;\theta)=F_A(k,d;\theta)-F_B(k,d;\theta)\) for the difference of the physical complex FF4. For almost every ordered tuple of **four fixed observation directions** on the sphere, the following holds for every \(k>0,\ d\in S^2\). Equality at these four receivers is equivalent to equality on the entire sphere for that single incidence. On any compact positive frequency band \(I\), for every integer \(s\ge0\) one has
\[
 \|H(k,d;\cdot)\|_{C^s(S^2)}\le C_{I,s}\max_{1\le j\le4}|H(k,d;\theta_j)|.
                                                                       \tag{1}
\]
The same four directions bound every fixed finite derivative norm on any compact set of the complex observation quadric \(\zeta\cdot\zeta=1\). They also bound every fixed \(C^s\) norm of the difference of the actual scattered fields on any fixed compact subset of the **unbounded** common fluid; the latter constants can depend on the subset. In particular no loss of the linear exponent occurs near an exact original collision. The four directions may all be taken in any prescribed measurable aperture of positive solid angle. The tuple can depend on the pair. At one fixed frequency, three generic receivers suffice simultaneously over all incidences; at one fixed incident direction, two suffice simultaneously over all frequencies.

More generally take any second-countable finite-dimensional real-analytic parameter manifold of dimension \(p\) describing a pair of physical forward problems, including whichever frequencies and incidence directions are allowed to vary. Assume (i) both complete far fields are jointly real analytic in these parameters and in observation, with their usual holomorphic extension to complex observation directions jointly locally analytic there, and (ii) on local common fluid patches the fields depend real analytically on parameter and spatial point. For the near-field conclusion assume the obstacle closures depend continuously in Hausdorff distance and the configuration lies in the chosen chart's original CB class. Then almost every \(p+1\) receivers gives the same norm control on compact parameter sets, including when the two outputs or the two bodies coincide on positive-dimensional parameter sets. For near fields one can use a fixed spatial compact that lies in the unbounded common fluid at every parameter in the given compact parameter set. At fixed prescribed \(k,d\), in particular, \(p\) counts only freely varying shape parameters. Arbitrary competitors outside the specified family are not part of a finite-receiver equivalence. Whether any distinct original pair can have identical whole columns at one prescribed experiment remains open.

### Supporting proof

We first give a normalization argument for a complex function \(H(x,\theta)\) jointly real analytic in \(p\) real coordinates \(x\) and \(\theta\) on the whole real analytic sphere. It applies to complex observation points too when that analytic extension is present. At a fixed point \(x_0\) take the ideal \(J\) in the Noetherian real analytic local ring in \(x\) generated by the real and imaginary parts of all observation evaluations \(H(\cdot,\theta)\). Choose a finite sublist of those scalar evaluations generating \(J\), and call its vector \(a(x)\). If the ideal is zero, \(H\) is identically zero on a parameter neighborhood for all observations: its Taylor coefficients in \(x\) vanish at every \(\theta\), and convergence is joint locally on a finite angular cover. The same conclusion for near fields then follows from Rellich at each parameter. We may discard this chart. A unit ideal and intermediate positive-dimensional zero sets cause no difficulty.

Crucially there are jointly analytic coefficients on a neighborhood of each \((x_0,\theta_0)\) such that
\[
                  H(x,\theta)=\sum_j a_j(x)h_j(x,\theta).               \tag{2}
\]
Here and below components may be complex. To prove joint ideal membership, quotient the local ring of \(x\) by \(J+\mathfrak m_x^n\). This is finite dimensional for each \(n\). The image of the finite \(x\)-Taylor jet of \(H\) in this quotient is real analytic as a function of angular coordinates and is zero at every real \(\theta\) by definition of the ideal. It is therefore identically zero as an angular germ, which gives membership in the extended ideal \(J+\mathfrak m_x^n\) in the joint local ring. More explicitly one may expand the finite Taylor polynomial in a basis of the finite jet space and project onto its quotient by the image of \(J\); coefficients of the excluded basis vectors vanish. The remainder is in the \(n\)-th power of the parameter ideal. The Krull intersection theorem on the quotient joint local ring by \(J\), applied to the ideal generated by the parameter displacements and contained in its maximal ideal, gives (2). The identical argument works with real-analytic coordinates on the complex observation quadric, since the finite parameter jets are holomorphic there and vanish in the quotient on the real sphere. The relevant complexified finite-dimensional quotient and the holomorphic identity theorem on a maximal totally real patch give zero everywhere on the connected complex quadric. On any compact angular or complex-observation set, a finite cover and shrinking the parameter neighborhood give (2) with all prescribed finite derivatives of the coefficients bounded. Applied on the real sphere it gives \(\|H(x,\cdot)\|_\infty\le C|a(x)|\); conversely \(|a(x)|\le C'\|H(x,\cdot)\|_\infty\) by the generator definition.

Take a small closed parameter coordinate box inside this neighborhood. The closure in the box times the unit sphere of the graph
\[
                   \big\{(x,a(x)/|a(x)|):|a(x)|>0\big\}
\]
is compact and globally subanalytic, of real dimension at most \(p\). Denote it by \(Y\). Each \((x,e)\in Y\) carries an entire real-angular analytic profile \(P_{x,e}(\theta)=\sum e_jh_j(x,\theta)\) on the sphere. The formulas on overlapping angular charts agree by equality on the graph and continuity on its closure. At each generator observation its specified real or imaginary evaluation equals the corresponding coordinate of \(e\), again by passage from the graph. Hence no profile is identically zero. The incidence subset where \(P_{x,e}(\theta)=0\) is globally subanalytic on finite compact charts. Each individual real zero set on \(S^2\) has dimension at most one, by analyticity and connectedness. For \(N=p+1\) take all \(((x,e),\theta_1,\ldots,\theta_N)\in Y\times(S^2)^N\) where every evaluation is zero. Fiber dimensions in the observation coordinates are at most \(N\), so its projection to the tuple space has dimension at most \(p+N<2N\). The projection is compact and has product solid-angle measure zero by finite analytic stratification. Outside this exceptional projection the continuous maximum \(\max_j |P_{x,e}(\theta_j)|\) has strictly positive minimum on \(Y\) when \(Y\ne\varnothing\). Thus for all parameters in the box
\[
                            |a(x)|\le C\max_j|H(x,\theta_j)|.
\]
This also holds at zeros of \(a\). With (2) the entire real \(C^s\) estimate follows, and with its complex version so do the stronger compact complex-observation bounds. Requiring the entire positive frequency range or a noncompact parameter manifold takes only a countable union of exceptional null sets using a countable locally compact chart cover. A compact parameter set takes finitely many local estimates. To obtain all compact complex-observation sets simultaneously, one may use a countable exhaustion, refining the parameter cover for joint memberships as needed; the angular array limit profiles are unchanged by such shrinking. Any prescribed positive-measure aperture has positive product measure after taking the \(N\)-fold product. The good tuples there still have full relative measure. An arbitrary countable choice of compact bands and derivative orders adds no further substantive condition.

For near fields write \(Z=s_A-s_B\), evaluated where both true waves exist. We show locally that \(Z\), with the spatial variables included, belongs to the same extended ideal \(J\). Start with any point of the unbounded common fluid at \(x_0\). Connect it through that fluid to a free annulus enclosing both compact obstacles; a compact chain of overlapping balls for the connection has positive clearance at the base and persists on a parameter neighborhood. The compact-obstacle and varying-parameter assumptions give a common enclosing sphere locally. Work modulo \(J+\mathfrak m_x^n\) in the finite parameter jet algebra. On an enclosing exterior annulus each spherical harmonic coefficient of the outgoing difference is its angular coefficient of \(H\) multiplied by the usual radial outgoing spherical Hankel multiplier, analytic in \(k\) near the positive base frequency. This follows directly by separation on the enclosing sphere, including the FF4 normalization. Every angular coefficient belongs to the ideal modulo these finite jets by integration of (2), or by integrating the zero quotient profile in a finite basis. All projected harmonic coefficients of \(Z\) therefore vanish modulo the quotient, and completeness and angular smoothness give \(Z=0\) in that quotient on the annulus. Its finite coefficient functions are real analytic on the persistent chain of spatial balls, by the stipulated dependence or by interior analytic regularity for the differentiated constant-coefficient equations. Analytic continuation gives their vanishing up to the chosen fluid point on a neighborhood there. Krull intersection exactly as in (2) now gives \(Z(x,y)=\sum a_j(x)b_j(x,y)\) with jointly real analytic coefficients near that point and parameter. Finite covers yield the same point-sample estimate for prescribed near-field derivative norms on the indicated compacts. If needed shrink the box again and use the existing real-angular bound for \(|a|\) on that box. The argument never moves from infinity to a hidden common-fluid component without a path.

For the first assertions \(x=(k,d)\) on \((0,\infty)\times S^2\), of real dimension three. With fixed smooth obstacles the standard combined-layer Dirichlet formulation is invertible at each positive real \(k\); its outgoing Helmholtz kernel and plane boundary values are analytic in \(k,d\), as is local inversion. The far-field integral has holomorphic dependence on the complex observation direction. The true fields are jointly real analytic on compact interior fluid patches by the same compact-layer representation at positive clearance. Thus all hypotheses hold even for arbitrary individual smooth walls. Fixing \(k\) or \(d\) reduces the parameter dimension as stated. This comparison allows the receiver choices to be made before selecting the one experiment, and the estimates compare distinct or identical forward problems solely through that experiment's own data.
