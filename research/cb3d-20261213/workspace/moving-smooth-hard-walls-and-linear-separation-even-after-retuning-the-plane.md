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
