started_at_utc: 2026-10-11T10:10:25.562186+00:00
command: /home/ddd/.local/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.155.0
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12a71-3c75-7f43-a4dd-30f483b20bbf
--------
user
Run_id: 20261011T101025Z_958fb82ef56f. Statement: # Actual-source analytic lifting and the radiation of its jet tests

AUTHOR CANDIDATE — UNVERIFIED. Worker max, controlled round8.
No fact_submit is authorized in this round. This is one proposed
intermediate proposition, not a proof of general N, X, CB or SC uniqueness.
The mathematical predecessor is fact ccec61f8b1a236b2. Historical C055
outer-wall analyticity is reconstructed in the accompanying proof.

Fix \(k>0\), \(d\in S^2\), and the coefficient-one incident plane
\(p(x)=e^{ikd\cdot x}\), before choosing obstacles. Let
\(D_-\Subset D_+\) be the original strictly nested CB pair: both are
nonempty bounded open subsets of \(\mathbb R^3\), their complete boundaries
\(\Gamma_\pm\) are smooth, embedded and one-sided, and each material,
complete boundary and own exterior \(G_\pm=\mathbb R^3\setminus\overline
D_\pm\) is connected. Here \(D_-\Subset D_+\) means
\(\overline D_-\) is compactly contained in \(D_+\).
Let \(U_\pm=p+s_\pm\) be their sound-soft total fields, with outgoing
\(s_\pm\), and assume equality of the complete complex far fields in FF4:
\[
 s_\pm(R\theta)=\frac{e^{ikR}}{4\pi R}F(\theta)+O(R^{-2}).
\]
Put \(U=U_-\), \(\Omega=D_+\setminus\overline D_-\), and \(L=\Delta+k^2\).
Then \(U=0\) on both original walls. The normals \(\nu_\pm\) point out of
their respective materials, and
\[
 q=\partial_{\nu_-}U,\qquad r=\partial_{\nu_+}U.
\]
Let \(G(z,x)\) be the outgoing inner-exterior Dirichlet Green function,
with \(L_zG(z,x)=-\delta_x\), and
\(P(x,y)=\partial_{\nu_y}G(x,y)\) for \(y\in\Gamma_-\).
For real \(h\in L^2(\Gamma_-)\) define, away from the inner wall,
\[
 v_h(x)=-\int_{\Gamma_-}h(y)q(y)P(x,y)\,dS_y,\qquad Vh=v_h|_{\Gamma_+}.
 \tag{1}
\]
For smooth \(h\), this is exactly the outgoing physical shape derivative
with complete inner boundary value \(-hq\). Define real-linear operators
\[
 Ah=\operatorname{Im}(\overline r\,Vh),\qquad
 B(h,g)=Vh+rg .
\]
All \(L^2\) pairings below use surface area, and complex target spaces
are regarded as real when a real adjoint or orthogonality is specified.

The proposition has the following conclusions.

**1. Analytic actual traces, without an analytic-boundary assumption.**
The entire original outer wall is real analytic. The functions
\(r\) and \(Vh\) are real analytic in its analytic charts, for every
real \(L^2\) source \(h\). At each outer point the real germ
\(a=\operatorname{Re}r\) is nonzero. There is a finite analytic chart
cover and fixed complex neighborhoods of the chart centers, independent
of \(h\), on which the holomorphic extensions of
\(\operatorname{Re}Vh\) and \(\operatorname{Im}Vh\) have norm at most
\(C\|h\|_{L^2}\). All constants and neighborhoods depend on the fixed
pair. The zero set of \(r\) has surface measure zero; no distribution
supported on that set is discarded.

**2. The complete closed smooth-lifting domain.**
There exists a bounded real-linear operator
\(\mathcal Q:L^2(\Gamma_-;\mathbb R)\to C^\infty(\Gamma_+;\mathbb R)\),
where boundedness means
\(\|\mathcal Qh\|_{C^j}\le C_j\|h\|_{L^2}\) for every integer \(j\ge0\),
such that
\[
 \begin{split}
 \mathcal M
 &:=
 \{h\in L^2(\Gamma_-;\mathbb R):
          Vh=rc\text{ for a real }c\in C^\infty(\Gamma_+)\}\\
 &=\ker(V-r\mathcal Q).
 \end{split}                                                    \tag{2}
\]
Consequently \(\mathcal M\) is closed in real \(L^2\).
For \(h\in\mathcal M\), \(c=\mathcal Qh\) is unique, is in fact real
analytic, and has bounded holomorphic extensions on fixed smaller
neighborhoods in the finite cover. Its matching outer speed is
\(g_h=-\mathcal Qh\). The map \(h\mapsto g_h\) on \(\mathcal M\) is
compact into every fixed \(C^j\) space.

The complete smooth shape-matching domain is precisely
\(\mathcal M\cap C^\infty(\Gamma_-;\mathbb R)\). The projection of the
full \(L^2\) kernel of \(B\) is instead exactly
\[
 \mathcal M_2=
 \left\{h\in\ker A:
 c_h=\frac{\operatorname{Re}(\overline r\,Vh)}{|r|^2}
            \text{ on }\{r\ne0\}\text{ belongs to }L^2(\Gamma_+)\right\}.
 \tag{3}
\]
The outer \(L^2\) speed, when it exists, is uniquely \(-c_h\) almost
everywhere. Only \(\mathcal M\subset\mathcal M_2\subset\ker A\) is
asserted for the actual pair. No equality of these three spaces or
closedness of \(\mathcal M_2\) is asserted. Nor does (2) claim closedness
of \(rC^\infty\) on arbitrary, nonanalytic outer dividends.

**3. Complete finite-jet source tests.**
In any analytic chart at \(x\in\Gamma_+\), let
\(R_N=\mathbb R[X_1,X_2]/(\text{monomials of total degree}>N)\);
\(J_x^N\) is the Taylor polynomial with factorial denominators.
Let
\[
 M_{x,N}:R_N\longrightarrow R_N+iR_N,\qquad
 c\longmapsto (J_x^N r)c\pmod{\deg>N}.
 \tag{4}
\]
An actual \(h\in L^2_\mathbb R\) lies in \(\mathcal M\) if and only if
\[
 \ell(J_x^N Vh)=0                                                \tag{5}
\]
for every \(x,N\) and every real functional \(\ell\) annihilating
\(\operatorname{Ran}M_{x,N}\). For this analytic actual-source family it
suffices to use all \(N\) at the finitely many centers of the adapted
cover in part 2. For \(h\in\ker A\), testing all zero points of \(r\)
instead of all outer points also suffices.

Every equation in (5) is the exact complete-inner-source moment
\[
 \ell(J_x^N Vh)=-\int_{\Gamma_-}h(y)K_{x,N,\ell}(y)\,dS_y,\qquad
 K_{x,N,\ell}(y)=
       \ell\!\left(J_{x,z}^N[q(y)P(z,y)]\right).                  \tag{6}
\]
The kernel is real and smooth. In particular \(q(y)\) remains inside
the real functional. A real basis of each finite cokernel in the
finite-center formulation gives a countable collection \(\mathscr K\)
of these actual kernels, and
\[
 \mathcal M=(\overline{\operatorname{span}_{\mathbb R}\mathscr K}
                    ^{\,L^2})^\perp .                         \tag{7}
\]

**4. The exact primitive-divisor remainder.**
At any outer point, in the real analytic germ ring, write
\[
 r=\rho(a_0+ib_0),\qquad \gcd(a_0,b_0)=1,                       \tag{8}
\]
where \(\rho\) is the greatest common divisor of \(\operatorname{Re}r\)
and \(\operatorname{Im}r\), with every prime multiplicity retained.
It is defined up to a real analytic unit. The ideal \((a_0,b_0)\)
need not be the unit ideal. For every actual \(h\in\ker A\), there is
a unique real analytic germ \(t_h\) such that
\[
 Vh=(a_0+ib_0)t_h.                                              \tag{9}
\]
A real smooth matching speed exists near that point exactly when
\(\rho\) divides \(t_h\) in the analytic germ ring.

More explicitly choose real linear coordinates \((z,t)\) and write
\(\rho=uD\), where \(u\) is an analytic unit and \(D(z,t)\) is monic
distinguished of degree \(m\) in \(t\). For \(m=0\) there is no
remainder. Otherwise analytic division gives
\[
 t_h=DQ_h+\sum_{j=0}^{m-1}R_{h,j}(z)t^j.                         \tag{10}
\]
The complete extra source conditions are \(R_{h,j}\equiv0\) as
analytic germs. Fixed nested contour division constructs real-linear
operators \(\mathscr L_j\) on the local analytic complex traces,
independent of \(h\), with
\[
 R_{h,j}(z)=-\int_{\Gamma_-}h(y)
       \mathscr L_j[q(y)P(\,\cdot\,,y)](z)\,dS_y,\quad h\in\ker A.
 \tag{11}
\]
Their kernels are smooth in \(y\), analytic in \(z\), and all their
Taylor moments are bounded source functionals. Thus finitely many
remainder functions can mean infinitely many scalar source equations.
No real zero curve, simple zero, normal crossing, or generic-position
assumption enters (8)–(11); isolated real zeros and singular strata
are included.

Here is the exact remaining quantifier for physical smooth controls.
Put \(\mathcal H=\ker A\) in real \(L^2\), and
\[
 \mathcal H_0=\overline{\mathcal H\cap C^\infty(\Gamma_-;\mathbb R)}
                    ^{\,L^2}.
 \tag{12}
\]
Then every smooth phase-compatible source lifts if and only if
every \(K\in\mathscr K\) belongs to \(\mathcal H_0^\perp\).
Every \(L^2\) phase-compatible source lifts if and only if
\[
 \mathscr K\subset\mathcal H^\perp
            =\overline{\operatorname{Ran}A^*}^{\,L^2}.          \tag{13}
\]
Neither inclusion is proved by this proposition. In particular no
density of the smooth kernel in the full \(L^2\) kernel is assumed.

**5. Global radiation identity and the support of the singular tests.**
Represent a real finite-jet functional at \(x\) by its unique complex
tangential point distribution \(\lambda\) on \(\Gamma_+\):
\(\ell(J_x^N w)=\operatorname{Re}\langle\overline\lambda,w\rangle\).
Finite sums at finitely many points are allowed. Pairings of complex
distributions here are complex-linear in the test function. Set
\[
 Z_\lambda(z)=\langle\overline{\lambda(x)},G(z,x)\rangle,\qquad
 K_\lambda(y)=\operatorname{Re}
                  (q(y)\partial_{\nu_-}Z_\lambda(y)).          \tag{14}
\]
Off the finite support, \(Z_\lambda\) is the actual outgoing Green
probe in the original inner exterior; no obstacle or incident data
is added. Equation (6) becomes
\(\operatorname{Re}\langle\overline\lambda,Vh\rangle
=-\int hK_\lambda\).

Let \(\Psi(\theta,x)\) be the FF4 far field of \(G(\,\cdot\,,x)\).
The kernel \(H(x,z)=\operatorname{Im}G(x,z)\) is smooth on
\(G_-\times G_-\), including the diagonal, and
\[
 H(x,z)=\frac{k}{16\pi^2}\int_{S^2}
                    \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
 \tag{15}
\]
Writing \(\mathcal F_\lambda\) for the FF4 far field of \(Z_\lambda\),
\[
 \begin{split}
 \mathcal Q_{\rm rad}(\lambda)
 &:=\langle\overline{\lambda(x)}\otimes\lambda(z),H(x,z)\rangle\\
 &=\frac{k}{16\pi^2}\|\mathcal F_\lambda\|_{L^2(S^2)}^2\ge0,\\
 \mathcal F_\lambda(-d)&=0 .
 \end{split}                                                   \tag{16}
\]
For finite sums of tangential point distributions the inequality is
strict whenever \(\lambda\ne0\). More generally, (14)–(16) have a
distributional meaning for every
complex distribution \(\lambda\) on the outer wall, with the field
evaluated off its support. The equality is nonnegative in general,
and it is strictly positive whenever \(\lambda\ne0\) and
\(\operatorname{supp}\lambda\) is a proper closed subset of
\(\Gamma_+\). In particular every nonzero distribution supported on
\(\{r=0\}\) radiates, including curve-supported and singular-stratum
distributions. It need not belong to a finite-energy class.
Multiplication by \(r\) on such distributions is still interpreted
distributionally; support on \(\{r=0\}\) alone does not make
\(r\overline\lambda\) zero. No singular boundary self-product or
\(H^1\) energy of \(Z_\lambda\) is asserted.

**6. What the complete shell space can and cannot remove.**
Let
\[
 E_{\mathbb C}=\{e\in H_0^1(\Omega;\mathbb C):Le=0\}
 \]
be the entire shell eigenspace, and put
\(q_e=\partial_{\nu_-}e,\ r_e=\partial_{\nu_+}e\).
Every actual source, with no phase or division restriction, satisfies
\[
 \int_{\Gamma_+}(Vh)r_e=-\int_{\Gamma_-}hqq_e
                 \quad(e\in E_{\mathbb C}).                   \tag{17}
\]
If it lifts to \(g_h\), this is
\(\int g_hrr_e=\int hqq_e\). In particular the two physical modes
\(U,\overline U\) give the \(q^2,r^2\) and \(|q|^2,|r|^2\) identities.

For every \(e\in E_{\mathbb C}\), the Green potential with density
\(r_e\) is \(e\) in \(\Omega\) and zero in \(G_+\). Hence, for a
nonzero \(\lambda\) supported on a proper closed part of the outer wall,
\[
 \mathcal F_{\lambda+\overline{r_e}}=\mathcal F_\lambda,\qquad
 \mathcal Q_{\rm rad}(\lambda+\overline{r_e})
              =\mathcal Q_{\rm rad}(\lambda)>0.                \tag{18}
\]
Thus addition of any retained full-shell mode cannot remove the
radiation of a nonzero jet test or zero-stratum distribution.

All common translations and axial rotations from fact
ccec61f8b1a236b2 belong to \(\mathcal M\cap C^\infty\):
\[
 (h,g)=(b\cdot\nu_-,b\cdot\nu_+),\qquad
 (h,g)=((Kx)\cdot\nu_-,(Kx)\cdot\nu_+),\quad K^T=-K,\ Kd=0.
 \tag{19}
\]
They satisfy every source remainder moment. The forced physical
adjoint mode \(\lambda=ir\), represented by
\(e=-i\overline U\), is unchanged and remains nonradiating.
In particular every jet-test kernel from (5), or a finite sum of
such tests, obeys the necessary global identities
\[
 \int_{\Gamma_-}(b\cdot\nu_-)K_\lambda=0,\qquad
 \int_{\Gamma_-}((Kx)\cdot\nu_-)K_\lambda=0.                    \tag{20}
\]

Equations (11), (16)–(18) locate the physical remainder without
claiming that it vanishes. The complete Green identities (17) hold
for all sources before matching is imposed. Radiation positivity
does not show that \(K_\lambda\) annihilates the smooth phase kernel
in (12), and the full finite shell space cannot cancel its probe's
radiation. Even an affirmative answer to the missing inclusion in
(12) or (13) would establish lifting of tangent controls, not
exclusion of an isolated original equal-data pair. The separate full
adjoint radiation question of ccec61f8b1a236b2 and the global
fixed-plane uniqueness implication remain open.
. Proof:
# Proof candidate: actual-source lifting and radiating jet tests

UNVERIFIED author proof, max controlled round8. This accompanies
STATEMENT.md in the same directory. Its only mathematical fact-graph
predecessor is ccec61f8b1a236b2. No native verification or independent
review is claimed. All domains, normals, measures and FF4 normalizations
are those in the statement.

## 0. Exact dependencies and what has been replaced

Fact ccec61f8b1a236b2 supplies the outgoing Green representation (1),
smoothness of its separated kernel, the complete real and distributional
adjoints, exterior uniqueness and the actual shape interpretation,
the rigid matching directions, the finite shell space and its regularity.
Its full proof was read. We also use its proof's Green reciprocity and
the source asymptotic
\(\Psi(-d,x)=U(x)\), and recall their precise uses below.
Its bibliographic note corrects the CWGLS2012 trace passage to Appendix
A.3, pp.279–281; no mathematical assertion is changed.

The only newly imported standard algebra is from Bernard Malgrange,
Ideals of Differentiable Functions, TIFR Studies in Mathematics 3,
Oxford University Press, 1966, Chapter III §2 and §3:

* Write \(\mathcal O_n\) for real convergent power-series germs and
  \(\mathcal F_n=\mathbb R[[x_1,\ldots,x_n]]\).
* III Corollary 3.6: if \(a(0,t)\) has finite order \(m\), every analytic
  germ \(f\) has a unique decomposition \(f=aQ+R\), with \(Q\) analytic
  and \(R\) polynomial in \(t\) of degree less than \(m\), with analytic
  coefficients in the other variables. The same assertion holds for
  formal series.
* III Corollary 3.7 prepares \(a=uP\), with \(u\) an analytic unit
  and \(P\) monic distinguished of degree \(m\).
* III Theorem 3.9 states that \(\mathcal O_n\) and \(\mathcal F_n\)
  are unique factorization domains.

These statements apply to real-valued germs in two real analytic wall
coordinates. Regularity in \(t\) is obtained by choosing a real direction
where the first nonzero homogeneous Taylor polynomial does not vanish.
An analytic unit has nonzero value at the chart center. Distinguished
means all lower coefficients of the monic polynomial vanish at that
center. No algebraic closure of the real numbers is assumed.

The primary text was read at its definitions, III3.1's preparation proof,
III3.6–3.10 including the induction and prime-polynomial argument.
The original is
https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf .
The stage-local PDF and its existing text extraction are in
literature/analytic_outer_wall/. The book has no arXiv identifier.
A targeted arXiv theorem search returned formal-ring analogues, not
these exact carrying results; none of those analogues is imported.

For the quantitative harmonic input we additionally read John K.
Hunter, Notes on Partial Differential Equations, revision 18 June
2014, Chapter 2 Theorems 2.7, 2.9–2.10 and their proofs, printed
pp.23–25, at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf .
For a harmonic \(H\) on a neighborhood of a closed ball \(B_R\)
in \(\mathbb R^n\), the used consequence is
\[
 |\partial^\alpha H(0)|
 \le (ne/R)^{|\alpha|}|\alpha|!\sup_{B_R}|H| .
\]
The source gives a slightly stronger constant. Section 2 supplies
the needed iteration and checks its uniformity for the kernel.

Historical C055 S/P at fixed source commit
35219379611d7b9d278a77239e939e99072511fc was read. Section 1 below
reconstructs its needed smooth-root argument and strict-N application;
historical approval is not used as a correctness premise.
The exposed MAIN_09, MAIN_11 and operator all-jet/primitive drafts
are the provenance of the question, not mathematical predecessors.

We do not use Malgrange VI1.1-prime, its all-points smooth-ideal
theorem, or a Fréchet open mapping theorem. We prove closedness only
for the domain of the actual uniformly analytic source map. We do not
claim the stronger arbitrary-smooth-dividend ideal theorem.

## 1. The original outer wall is analytic

We first prove the exact smooth-root assertion needed here. Suppose a
nonzero real analytic germ \(f\) vanishes on a smooth embedded
hypersurface \(M\) through the origin. Choose a direction transverse to
\(M\) on which the first nonzero homogeneous term of \(f\) is nonzero.
Both requirements exclude closed sets with empty interior among
directions, so such a choice exists. In linear coordinates
\((x,y)\in\mathbb R^{n-1}\times\mathbb R\), \(M\) is the graph
\(y=g(x)\), with \(g\) smooth, \(g(0)=0\), and \(f(0,y)\) has finite
order \(m\).

Complexify \(f\) on a small polydisc. Choose a circle \(|y|=b\)
containing no zero of \(f(0,\cdot)\) except its order-\(m\) zero at
the center and no zero on the circle. For small complex \(x\),
the argument principle gives exactly \(m\) zeros inside, with
multiplicity. The contour integrals
\[
 s_j(x)=\frac1{2\pi i}\int_{|\xi|=b}
              \xi^j\frac{\partial_\xi f(x,\xi)}{f(x,\xi)}\,d\xi,
       \qquad 1\le j\le m,
\]
are their holomorphic power sums. Newton's finite polynomial identities
give the monic polynomial \(P(x,y)\) with precisely those roots.
Its coefficients are holomorphic, and real on real \(x\), by conjugation
of the root multiset. Thus \(P\) is real analytic, \(P(0,y)=y^m\),
and \(P(x,g(x))=0\) after shrinking the real graph domain.

Here is the one-variable smooth-root step, including branch switching.
Let \(P(t,y)\) be monic with analytic coefficients, and \(b(t)\) a smooth
real root. Around any chosen \(t_0\), translate \(t_0\) to zero and
work over the field of convergent meromorphic germs in \(t\). Remove
repeated factors by the Euclidean greatest common divisor of \(P\)
and \(P_y\). The resulting square-free monic polynomial has the same
distinct roots and nonzero meromorphic discriminant. On a sufficiently
small punctured complex disc its coefficients have no poles and its
discriminant has no zeros. Its distinct roots therefore continue
holomorphically along paths there. Continuation around the puncture
permutes finitely many branches. A substitution \(t=z^N\), with \(N\)
a multiple of the permutation's order, makes each branch single-valued
on a punctured \(z\)-disc.

Each such branch remains a root of the original monic \(P\), so its
modulus is bounded by \(1+\max_j|P_j(t)|\), where \(P_j\) are the
lower coefficients. It extends holomorphically across \(z=0\):
Cauchy estimates on shrinking circles kill every negative Laurent
coefficient. On \(z>0\), the continuous root \(b(z^N)\) follows one
fixed branch, since the distinct branch index is locally constant.
Its smooth Taylor series has only powers divisible by \(N\).
The holomorphic branch has exactly that Taylor series, hence is a
convergent series in \(z^N\). This proves analytic equality on \(t\ge0\).
Repeating for \(P(-t,y)\) gives the negative side with the same Taylor
coefficients, because \(b\) is smooth at zero. Thus \(b\) is analytic
at the chosen point. This proof works at every point of its interval.

Write the formal Taylor series of the graph as
\(\sum_{j\ge0}g_j(x)\), where \(g_j\) is homogeneous of degree \(j\).
For every real vector \(v\), the function \(t\mapsto g(tv)\) is a
smooth root of \(P(tv,y)\), and the preceding step makes it analytic
at every point of its graph interval. In particular
\(\sum_jg_j(v)t^j\) converges near zero. On the complete cube
\([-1,1]^{n-1}\) the closed sets
\[
 E_N=\{v: |g_j(v)|\le N^{j+1}\ \hbox{for every }j\ge0\}
\]
cover the cube. The Baire nested-ball argument implies one \(E_N\)
contains a real cube \(v_0+[-b,b]^{n-1}\) of positive side.
For completeness, the Baire argument is obtained by assuming all
closed sets have empty interior, choosing successively a closed ball
disjoint from the next set and inside the previous ball, with radii
tending to zero, and using completeness to produce a point omitted
by every set.

A polynomial of degree at most \(j\), bounded by \(M\) on that
subcube, has a product-Chebyshev expansion after the change
\(v=v_0+bu\). Its coefficients have modulus at most
\(2^{n-1}M\), by the cosine Fourier coefficient integrals.
There are at most \((j+1)^{n-1}\) products. The recurrence
\(T_{\ell+1}=2uT_\ell-T_{\ell-1}\) bounds the sum of monomial
coefficient moduli of \(T_\ell\) by \(3^\ell\).
After the affine change of coordinates these bounds imply a bound
\(C^{j+1}M(j+1)^{n-1}\) for the coefficient sum, with fixed \(C\).
Apply this to each \(g_j\), with \(M=N^{j+1}\), and absorb the
polynomial factor into another exponential. The multivariable
Taylor series therefore converges on a fixed complex polydisc.
Call its analytic sum \(g_{\rm an}\).

On a small real ball, the restrictions of \(g\) and \(g_{\rm an}\)
to each line through the center are analytic throughout the line
segment and have the same Taylor series at the center. The
one-variable identity principle makes them equal on the segment.
Every point of the ball lies on such a segment. Thus \(g=g_{\rm an}\)
and the hypersurface is analytic, including critical zeros of \(f\).

Apply this to the actual pair. Fact ccec61f8b1a236b2 gives \(U=0\)
on \(\Gamma_+\). Positive separation puts a full neighborhood of this
wall inside \(G_-\), where \(U\) is analytic. Its real part is a nonzero
germ at every point of that connected exterior: otherwise analytic
continuation would make \(\operatorname{Re}U\) identically zero,
contradicting
\(\operatorname{Re}U(Rd)=\cos(kR)+O(R^{-1})\).
The smooth-root result makes all of \(\Gamma_+\) analytic. This
argument says nothing about analytic continuation through the inner
material or about arbitrary CB walls outside this strict-N hypothesis.

The normal of an analytic embedded hypersurface is analytic in its
oriented charts, so \(r\) is analytic. Moreover
\(a=\operatorname{Re}r\) has a nonzero germ at every outer point.
If it vanished on a wall patch, \(\operatorname{Re}U\) would have
both zero value and zero normal derivative there. Zero extension
through the patch and constant-coefficient elliptic regularity give
zero-Cauchy continuation, as proved in ccec61f8b1a236b2.
It again contradicts the cosine sequence at infinity.

This also proves the claimed measure-zero statement without a
generic-zero assumption. At any point choose a real direction and
an integer \(j\) for which \(\partial_t^j a\ne0\) there.
It stays nonzero on a smaller product box. Each line parallel to
that direction has at most \(j\) zeros of \(a\), by repeated Rolle's
theorem; for \(j=0\) it has none. Fubini gives measure zero in the box.
A finite subcover of the compact wall handles the whole zero set.
Since \(\{r=0\}\subset\{a=0\}\), it also has measure zero.

## 2. Uniform complex source neighborhoods

Individual analyticity of \(v_h\) is not enough for the estimates in
the statement. We give the uniform construction.
Take any outer point \(x_0\) and a real ball \(B(x_0,2R)\) whose
closure is a positive distance from \(\Gamma_-\).
The full kernel \(P(x,y)\) is smooth on
\(\overline{B(x_0,2R)}\times\Gamma_-\) and solves \(L_xP=0\).
All suprema of this kernel on the indicated compact set are finite,
uniformly in \(y\).

For each \(y\), \(e^{kt}P(x,y)\) is harmonic in four real variables
\((x,t)\). Its real and imaginary parts are uniformly bounded
on a fixed four-ball by a constant independent of \(y\).
Here is the quantitative harmonic argument. The mean-value
formula and the divergence theorem give
\[
 |\partial_i H(a)|\le n\,s^{-1}\sup_{B_s(a)}|H|
\]
for a harmonic function in dimension \(n\). Each derivative
is harmonic. For a multi-index of total order \(j\ge1\),
iterate this estimate through \(j\) concentric radii with
successive gaps \(R/j\). This gives
\[
 |\partial^\alpha H(0)|\le (nj/R)^j\sup_{B_R}|H|
       \le (ne/R)^j j!\sup_{B_R}|H| .
\]
The last inequality follows from
\(\log j!\ge\int_1^j\log t\,dt=j\log j-j+1\).
Use slightly smaller radii first if a closed-ball supremum
lies at an endpoint. The same bounds hold uniformly at
nearby real centers with, for example, \(R/2\) in place of \(R\).
They also follow from the exact Hunter theorem stated in Section 0.

At the center, the sum of absolute Taylor terms of degree \(j\)
at a complex displacement \(\zeta\) is at most
\[
 \sup_{B_R}|H|\,(ne|\zeta|_1/R)^j,
\]
by the multinomial identity
\(\sum_{|\alpha|=j}j!|\zeta^\alpha|/\alpha!=|\zeta|_1^j\).
Thus the power series converges and is uniformly bounded on
a fixed smaller complex polydisc. The same derivative estimates
at real centers bound the Taylor remainder by a geometric sequence,
so the series equals the original harmonic function on a smaller
real neighborhood. Take \(n=4\) and restrict the additional
coordinate to zero. This constructs the claimed holomorphic
extension of \(P(x,y)\) in a fixed complex \(x\)-neighborhood,
with a bound independent of \(y\).
Differentiation in smooth \(y\) charts preserves the harmonic
equation and supplies the same argument for every fixed
\(y\)-derivative.

The analytic parametrization of a small outer-wall chart has a
holomorphic extension whose image lies in that complex ball after
shrinking its parameter polydisc. This choice is made before \(h\)
is chosen. Since \(q(y)\) is smooth on the compact inner wall,
the real and imaginary parts of \(q(y)P(x,y)\), restricted to the
real chart, have holomorphic complexifications bounded uniformly
in \(y\). Cauchy–Schwarz in (1) now bounds both complexified
components of \(Vh\) by \(C\|h\|_{L^2}\) on that polydisc.
Integration and differentiation commute by the uniform bounds.
Choose finitely many smaller real charts covering \(\Gamma_+\).
This proves precisely the fixed-neighborhood analytic estimate in
part 1, not an estimate uniform over obstacle pairs.

## 3. A fixed contour quotient and the closed compatible domain

At a chosen center take real linear coordinates \((z,t)\) in which
the nonzero germ \(a=\operatorname{Re}r\) is regular in \(t\).
Preparation gives \(a=uP_0\), where \(u\) is an analytic unit and
\(P_0(z,t)\) is monic distinguished of degree \(m\).
All representatives are chosen on a polydisc contained in the
fixed source neighborhood of Section 2. Choose \(b>0\) inside its
\(t\)-radius and then shrink the \(z\)-disc so all roots of
\(P_0(z,\cdot)\) lie in \(|t|<b_0<b\).
There is \(\mu>0\) with
\[
 |P_0(z,\xi)|\ge\mu
       \quad (|z|\le\epsilon,\ |\xi|=b),
\]
and \(u^{-1}\) is bounded on the chosen closed polydisc.
These are fixed compact-set bounds, independent of \(h\).

Write \(c_h=\operatorname{Re}Vh\) in this paragraph only, and
\(F_h=c_h/u\). For \(|t|<b'<b\) set
\[
 \begin{split}
 Q_h(z,t)&=\frac1{2\pi i}\int_{|\xi|=b}
       \frac{F_h(z,\xi)}{P_0(z,\xi)(\xi-t)}\,d\xi,\\
 R_h(z,t)&=\frac1{2\pi i}\int_{|\xi|=b}
       \frac{F_h(z,\xi)[P_0(z,\xi)-P_0(z,t)]}
                     {P_0(z,\xi)(\xi-t)}\,d\xi .
 \end{split}                                                   \tag{21}
\]
Cauchy's formula gives \(F_h=P_0Q_h+R_h\).
The difference quotient in the second line is polynomial in \(t\)
of degree less than \(m\). Analytic division uniqueness identifies
these as the quotient and remainder. In particular they have real
coefficients on real parameters. For \(m=0\) use \(Q_h=c_h/a\)
and no remainder.

The first line has the explicit bound
\[
 |Q_h|\le\frac{b}{\mu(b-b')}\sup|F_h|
             \le C\|h\|_{L^2}.
 \tag{22}
\]
Shrinking both variables once more, Cauchy estimates give
\(|\partial^\alpha Q_h|\le C\alpha!\delta^{-|\alpha|}\|h\|_{L^2}\)
for a fixed \(\delta>0\). They prove every required \(C^j\) bound
and a fixed holomorphic radius.

Suppose now \(Vh=rc\) on a real neighborhood, with \(c\) real
smooth. Then \(F_h=P_0c\). Passing to Taylor series in (21)
and comparing with this formal quotient, uniqueness of formal
Weierstrass division forces the Taylor series of \(R_h\) to vanish.
Its analytic coefficients therefore vanish as germs and then on the
connected smaller polydisc. Hence \(c_h=aQ_h\).
On the dense real set \(a\ne0\), \(c=Q_h\), and continuity gives
equality everywhere. The imaginary equation follows as well.
This proves that every smooth actual quotient is analytic and
is recovered by the fixed contour, with the fixed estimates (22).

Choose such smaller charts as a finite cover and a fixed real
smooth partition \(\chi_i\) subordinate to them. Define on all
real \(L^2\) sources
\(\mathcal Qh=\sum_i\chi_iQ_{i,h}\).
It is real-linear, smooth, and bounded into every \(C^j\).
For a compatible source all local quotients equal the unique global
quotient, so \(\mathcal Qh=c\).
Conversely \(Vh-r\mathcal Qh=0\) itself gives a smooth real
quotient. This proves (2). The map \(V-r\mathcal Q\) is bounded
from \(L^2_\mathbb R\) to, for example, complex \(L^2\); its kernel
is closed. No open mapping theorem has been used.
On that kernel the local quotients have the holomorphic bounds
already proved. The estimates one order above \(j\) and the finite
chart Arzelà–Ascoli argument give compactness into \(C^j\).

The real speed is \(-c\), so the smooth physical statement follows
from the exact matching interpretation in ccec61f8b1a236b2.
For the \(L^2\) graph, multiplication by \(r\) is injective almost
everywhere because its zero set has measure zero. On \(\{r\ne0\}\)
the necessary phase condition and unique quotient are precisely
(3). If that quotient is \(L^2\), it solves \(B(h,-c_h)=0\)
almost everywhere; if a solution exists it must be that quotient.
This proves the exact formula for \(\mathcal M_2\).
An \(L^2\) quotient has not been subjected to the Taylor-series
argument for smooth quotients, and no extra regularity for it
is inferred.

## 4. Compatible finite jets and the exact source kernels

Necessity of (5) is the Taylor product rule. For sufficiency first fix
one center. Let \(e\) be the order of the nonzero real germ
\(a=\operatorname{Re}r\), with first homogeneous term \(a_e\).
The finite cokernel tests mean that for every \(N\) there is a real
polynomial quotient through order \(N\).
Multiplication by \(a_e\) is injective on each space of homogeneous
real polynomials: the polynomial ring is an integral domain.
The real equation at degree \(e\) uniquely determines the constant
quotient term whenever a truncated solution exists. After terms
through degree \(j-1\) have been determined, the equation at degree
\(e+j\) uniquely determines the degree-\(j\) term. Truncated
solutions at larger orders have those same lower terms.
This constructs one compatible real formal series \(C\), rather
than a collection of unrelated jet solutions.

For any fixed degree in the complex equation, choose a truncation
large enough both to enforce that equation and to fix every quotient
coefficient which enters it by the real-part recursion. Hence
\(T(Vh)=(Tr)C\) as complex formal series.
Use the fixed contour division of Section 3 on
\(\operatorname{Re}Vh/a\). Formal uniqueness makes its analytic
remainder zero. Its analytic quotient \(Q_h\) has Taylor series \(C\).
The analytic function \(\operatorname{Im}Vh-(\operatorname{Im}r)Q_h\)
has zero Taylor series and is therefore zero as a germ.
Analytic identity on the connected contour polydisc makes both
equations hold on that fixed smaller chart.

Doing this at the finite adapted chart centers covers the whole wall.
The local quotients agree on overlaps where \(r\ne0\), and then
everywhere by continuity. They give the smooth global quotient.
This proves the finite-center and all-points forms of (5).
If \(Ah=0\) is already imposed, the real analytic quotient on
\(\{r\ne0\}\) is explicit. The same argument at the remaining zero
points proves the zero-set-only formulation.
The single-center argument is legitimate because the dividend is
analytic; it is not a single-point substitute for a theorem about
arbitrary smooth dividends.

Each finite real jet functional is a finite real linear combination
of derivatives of the real and imaginary components of its argument.
The separated-kernel estimates justify moving those derivatives
under (1), and real \(h\) commutes with the real functional. This
gives exactly (6). No complex scalar \(q(y)\) is moved through
\(\ell\). The resulting kernel is real and smooth on the entire
inner wall, including every zero of \(q\).
Choosing a real basis in each finite-dimensional cokernel gives
countably many kernels for the finite cover. A vector is orthogonal
to their closed real span exactly when all the moments vanish,
which proves (7).

## 5. Primitive division and its actual-source remainders

The real analytic germ ring is a domain and is factorial by the
precisely stated Malgrange theorem. Let
\(a=\rho a_0,\ b=\rho b_0\) be the greatest-common-divisor
factorization in (8). If \(w=c+ie\) obeys the phase identity
\(ae-bc=0\), cancellation of nonzero \(\rho\) gives
\[
 a_0e=b_0c .
 \tag{23}
\]
Since \(\gcd(a_0,b_0)=1\), prime factorization in (23) makes \(a_0\)
divide \(c\). Here \(a_0\) is a nonzero germ since \(a\) is one.
Write \(c=a_0t\); cancellation gives \(e=b_0t\).
The germ \(t\) is real analytic and unique. This proves (9).
It uses divisibility of prime factors, not a Bézout representation
of 1 by \(a_0,b_0\). Their simultaneous zero may be singular.

If \(w=rc\) with \(c\) smooth, cancellation on the dense set
\(a_0+ib_0\ne0\) gives \(t=\rho c\) there and then everywhere.
The formal/analytic division argument of Section 3 makes the
smooth quotient analytic. Conversely analytic divisibility
\(t=\rho c\) gives \(w=rc\) and the real matching speed \(-c\).
Thus the exact local quotient module of phase-compatible analytic
traces by analytically matched traces is
\[
 \frac{(a_0+ib_0)\mathcal O_2}
      {\rho(a_0+ib_0)\mathcal O_2}
          \simeq \mathcal O_2/(\rho).                          \tag{24}
\]
All prime factors and their multiplicities remain in this quotient.
In particular a factor with only an isolated real zero is not a
unit merely because it has no real smooth zero arc.

Prepare \(\rho=uD\) after a real linear coordinate choice. Formula
(21), with divisor \(D\), gives (10), and its analytic uniqueness
proves that divisibility is exactly vanishing of all coefficients
\(R_{h,j}\) as analytic germs. Unit factors do not affect this
condition. Changing coordinates or changing a greatest common
divisor by a unit gives an isomorphic quotient (24), so no
particular choice deletes a stratum.

We next construct the operators in (11) rather than replacing
actual traces by arbitrary outer data. In a possibly different
real linear coordinate system, prepare the nonzero germ \(a_0\).
The fixed contour construction, applied to \(\operatorname{Re}w\),
defines a real-linear analytic quotient operator
\(\mathscr T(w)\) on every local analytic complex trace.
It need not divide that real component exactly for arbitrary \(w\).
For \(w=Vh\) and \(h\in\ker A\), (23) proves analytic divisibility,
so the contour remainder is zero as a germ and then on the
fixed polydisc. Therefore \(\mathscr T(Vh)=t_h\) there.
The Section 2 uniform bounds and (22) give a fixed bound
\(C\|h\|_{L^2}\), and the same bound for the integrand kernel
uniformly in \(y\).

Shrink to a polydisc on which \(\rho=uD\) and on which the
holomorphic extension of \(\mathscr T(w)\) is defined.
This is possible after either real linear change, by choosing
nested domains before the second contour. Apply the remainder
formula in (21) for \(D\) to \(\mathscr T(w)\), and extract its
coefficient of \(t^j\). Call the resulting real-linear operator
\(\mathscr L_j(w)(z)\). There are finitely many contours, all with
nonvanishing denominators and positive fixed distances to their
smaller evaluation domains. Thus these operators have uniform
holomorphic bounds on the chosen source family.

In this construction taking a real component means first taking
that component on the real chart and then its unique holomorphic
complexification; it is not the nonholomorphic operation
\(w(\zeta)\mapsto\operatorname{Re}w(\zeta)\).
The uniform bounds and the finite contour integrals permit Fubini
with the complete inner integral (1). They give (11) exactly,
with \(qP\) inside each real-linear operation.
Differentiating its remaining analytic \(z\) variable gives every
Taylor moment of the remainder. Vanishing of all these Taylor
coefficients is equivalent to vanishing as an analytic germ.
The inner kernels remain smooth since the original separated
kernel and each of its fixed \(y\)-derivatives satisfy the same
contour argument. This proves all the analytic and source claims
in part 4.

For clarity, the finite jets really do detect the quotient (24).
If an analytic phase-compatible germ failed divisibility but passed
every finite cokernel test, Section 4 would give an analytic quotient,
a contradiction. At a point with nonunit \(\rho\), this quotient of
test spaces is nontrivial even if both primitive components vanish:
let \(s\) be the order of \(a_0+ib_0\). Its degree-\(s\) jet is
nonzero whereas every multiple of \(r\) has order greater than \(s\).
A real functional of degree \(s\) can therefore vanish on multiples
of \(r\) and detect \(a_0+ib_0\). This is an algebraic identification
of a genuine divisor test, not a claim that this primitive trace is
an independently realizable physical source.

Finally, (7) gives the two different quantifiers in (12)–(13).
All smooth phase controls lift precisely when every \(K\in\mathscr K\)
annihilates \(\mathcal H\cap C^\infty\), equivalently its \(L^2\)
closure \(\mathcal H_0\). For all \(L^2\) phase controls the criterion
is \(K\perp\ker A\). The real Hilbert orthogonal-range theorem
proved in ccec61f8b1a236b2 identifies this with
\(K\in\overline{\operatorname{Ran}A^*}\).
There is no automatic passage between these quantifiers.
More concretely, if the orthogonal projection of any \(K\) onto
\(\mathcal H_0\) is nonzero, some smooth phase control has a
nonzero \(K\)-moment: otherwise continuity would make the whole
projection zero. This conditional test does not assert that such
a projection is nonzero for an actual matching pair.

## 6. The radiation carried by the point-jet tests

Every real continuous functional on complex finite jets has a unique
representation \(\operatorname{Re}\langle\overline\lambda,w\rangle\)
with a complex tangential point distribution \(\lambda\).
Indeed write the functional as \(T(\operatorname{Re}w)+
S(\operatorname{Im}w)\) with real jet functionals \(T,S\),
and set \(\lambda=T+iS\).
This also checks all conjugations in (14).
Applying (1) under this finite pairing gives
\[
 \operatorname{Re}\langle\overline\lambda,Vh\rangle
       =-\int_{\Gamma_-}h\,\operatorname{Re}
                            (q\,\partial_{\nu_-}Z_\lambda).
 \tag{25}
\]
In particular this is the full first distributional transpose
component of \(B\), with the sign already fixed in the accepted
fact. If the functional is one of (5), its second transpose
component \(\operatorname{Re}(r\overline\lambda)\) is zero.

We prove (15) with its constant. For distinct fluid points \(x,z\),
apply Green's formula to \(G(\,\cdot\,,x)\) and
\(\overline{G(\,\cdot\,,z)}\) on a large truncated inner exterior,
with little balls about both poles removed.
Both fields have zero inner trace. Equivalently retaining their
delta sources in the distributional formula, the volume pairing is
\[
 -G(z,x)+\overline{G(x,z)}=-2i\operatorname{Im}G(x,z),
\]
where Green reciprocity \(G(x,z)=G(z,x)\) is used.
At a large sphere the outgoing/incoming Wronskian tends to
\[
 -\frac{2ik}{16\pi^2}\int_{S^2}
             \Psi(\theta,x)\overline{\Psi(\theta,z)}\,dS_\theta.
\]
Each leading field coefficient is divided by \(4\pi\), which
accounts for \(16\pi^2\). Equating the two expressions gives (15).
The small spheres give exactly the displayed point-source terms;
there is no interior-frequency inverse.

Write \(G(x,z)=\Phi_k(x-z)+H_0(x,z)\).
On a compact fluid product, \(H_0\) is jointly smooth, including
the diagonal: it is the outgoing correction to the smooth
inner-wall datum \(-\Phi_k(y-z)\), whose pole stays a positive
distance from that wall; differentiate that datum and use the
fixed outgoing inverse and separated-set estimates from
ccec61f8b1a236b2. Also
\[
 \operatorname{Im}\Phi_k(x-z)
       =\frac{\sin(k|x-z|)}{4\pi|x-z|}
\]
is analytic at \(x=z\) by its power series in \(|x-z|^2\).
Thus \(H=\operatorname{Im}G\) is jointly smooth there.
The far-field kernel is jointly smooth in its bounded source
variable and angular variable, by the same outgoing representation.
Consequently (15) extends over the diagonal, together with all
derivatives.

Pairing the smooth identity (15) with
\(\overline\lambda\otimes\lambda\) proves the nonnegative equality
in (16). The same equality is meaningful for every distribution
on the compact wall; the tensor pairing is with a smooth kernel.
One can define its outgoing potential distributionally as the
free fundamental solution convolved with the ambient surface
distribution plus its smooth inner-Dirichlet correction.
Off the support its field and far field are the pairings in
(14) and (16). No boundary value of that singular field has
been multiplied by its source.

In fact strictness holds for every nonzero surface distribution
with support a proper closed subset \(S\) of \(\Gamma_+\).
We first pay the needed connectedness, using the original geometry.
The shell \(\Omega\) is connected. Given a point of it, take a path
in the connected open set \(G_-\) to a point outside a large ball.
Until its first exit from \(D_+\), the path is in \(\Omega\).
Immediately before that exit it enters a thin inner tubular collar
of \(\Gamma_+\). This collar lies in \(\Omega\) by the positive
gap and is connected because the complete outer boundary is connected.
Every shell point connects to this same collar, proving the claim.
Both \(\Omega\) and \(G_+\) are therefore path connected.
Since \(S\) is proper and closed, there is a source-free open patch
of \(\Gamma_+\), and a small ball across it joins these two domains
without meeting \(S\). Every remaining point of
\(\Gamma_+\setminus S\) lies in such a ball. Hence
\(G_-\setminus S\) is connected.

If the far field of \(Z_\lambda\) vanished, Rellich would make it
zero in \(G_+\), and elliptic regularity and analytic continuation
would make it zero throughout \(G_-\setminus S\). As a distribution
on \(G_-\) it would be supported on \(S\subset\Gamma_+\).
We show directly that such a distribution cannot have only a
surface single-layer source under \(L\).

In a small smooth Fermi chart \((y,t)\), the wall is \(t=0\) and
the scalar differential operator has the form
\[
 \partial_t^2+b(y,t)\partial_t+\Delta_{\Gamma_t}+k^2.
 \tag{26}
\]
Changing the density convention for distributions only changes
lower-order coefficients; the coefficient of \(\partial_t^2\)
stays 1 and the other second-order terms are tangential.
A distribution \(T\) supported on \(t=0\) is locally a finite sum
\[
 T=\sum_{j=0}^{m}T_j(y)\,\partial_t^j\delta(t) ,                 \tag{27}
\]
with tangential distribution coefficients \(T_j\).
To justify precisely the local form used here, take an order bound
\(m\) for \(T\) on a compact subchart and subtract from a test
function its Taylor polynomial in \(t\) of order \(m\), multiplied
by a fixed normal cutoff. The remainder has every normal derivative
through order \(m\) zero on the wall. Multiplying it by a cutoff
supported in \(|t|<\epsilon\) does not change its value under \(T\).
All derivatives through the total order \(m\) of that product
are \(O(\epsilon)\), by Taylor's remainder and the scaled cutoff.
The distributional order bound makes the value zero.
Thus \(T\) depends only on those normal Taylor coefficients,
which defines (27), with distributions in \(y\).
Its coefficients are unique by prescribing the individual normal
jets of test functions.

If \(T_m\ne0\) in a representation with maximal normal order,
(26) applied to (27) has coefficient \(T_m\) at
\(\partial_t^{m+2}\delta(t)\).
Multiplication by smooth coefficients can only lower a delta
derivative order; the first-order normal term has order at most
\(m+1\), and the tangential terms have order at most \(m\).
Consequently this top normal coefficient cannot cancel.
But the source
\(-\overline\lambda\,\delta_{\Gamma_+}\), expressed in these
coordinates, has normal order zero, even when its tangential
coefficient is an arbitrary distribution. Therefore the equation
\(LT=-\overline\lambda\,\delta_{\Gamma_+}\) forces \(T_m=0\).
Descending through the finite representation gives \(T=0\)
and then \(\lambda=0\). These local conclusions cover the compact
wall. The supposed zero far field of a nonzero \(\lambda\) is
impossible. This proves the strengthened strict positivity.

For a finite point jet there is also a useful principal-symbol
check of this conclusion. A nonzero point-supported potential
with highest polynomial \(Q(\xi)\) produces highest source
polynomial \(|\xi|^2Q(\xi)\). A tangential point source has
highest polynomial independent of the normal covariable.
The former has normal degree at least two and cannot equal the
latter. The normal-order proof above is its distributional
surface version and also covers zero curves and singular strata.
It does not apply to arbitrary ambient sources containing normal
derivatives of order two, which are not surface single layers.

Finally the complete Green reciprocity asymptotic in
ccec61f8b1a236b2 is
\(\Psi(-d,x)=U(x)\). Its proof expands a distant pole
\(\Phi_k(x+Rd)\) and applies the fixed outgoing inverse to
its boundary correction; it holds with every fixed derivative
on compact fluid source sets. Restricting to the analytic
outer wall and pairing any tangential distribution gives
\[
 \mathcal F_\lambda(-d)
       =\langle\overline\lambda,U|_{\Gamma_+}\rangle=0 .
\]
The entire trace is zero, so every tangential jet is zero.
This proves the angular zero and shows explicitly why it
coexists with the strictly positive full angular norm.

## 7. Full-shell comparison and retained physical directions

Every \(e\in E_{\mathbb C}\) is smooth up to both original
walls, including at any resonant multiplicity, by the regularity
already carried in ccec61f8b1a236b2. For smooth \(h\), apply
the bilinear Green formula to \(v_h\) and \(e\) on the whole
shell. Both solve \(L=0\), and \(e\) has zero value on both
walls. The shell normals are \(\nu_+\) and \(-\nu_-\), hence
\[
 0=\int_{\Gamma_+}(Vh)r_e
           -\int_{\Gamma_-}(-hq)q_e .
\]
This is (17), with its sign. Approximation of real \(L^2\)
sources by smooth sources extends the identity to (1):
the outer traces converge smoothly and the inner integral
converges by Cauchy–Schwarz. No \(H^1\) trace for a general
\(L^2\) source is used.

Extend \(e\) by zero from \(\Omega\) to \(G_+\).
It has zero Dirichlet trace on \(\Gamma_-\), belongs locally
to \(H^1\), vanishes near infinity, and
\[
 L(e\,1_\Omega)=-r_e\,\delta_{\Gamma_+}
       \quad\hbox{in }G_- .
\]
The negative sign is the exterior-minus-shell normal jump.
Outgoing uniqueness identifies it with
\(\int_{\Gamma_+}G(\,\cdot\,,x)r_e(x)\,dS_x\).
Thus its full far field is zero. This uses every
\(e\in E_{\mathbb C}\), not only the subspace satisfying
adjoint phase constraints.
Linearity of the distributional far-field map and (16)
give (18), including its strengthened proper-support scope.
All mixed radiation pairings with a shell density vanish,
so no choice of a full-shell correction can remove the
positive quadratic norm of a nonzero jet or zero-stratum probe.

For a lifted source, substitute \(Vh=-g_hr\) in (17).
Taking \(e=U\) and \(e=\overline U\) retains the two physical
identities stated. The latter is the forced mode already
present in the accepted proposition; it is not a new
positivity obstruction.

Fact ccec61f8b1a236b2 gives the exact common translations
and axial rotations (19), with their smooth matching speeds.
Part 2 therefore places them in \(\mathcal M\), and their
outer speeds are analytic by part 1. Every functional (5)
annihilates their outer traces \(-rg\). Equation (25) proves
both identities in (20). They apply to finite sums of
jet tests annihilating real multiplication by \(r\), not to
an arbitrary finite-jet functional.
The physical adjoint mode \(\lambda=ir\) is the density
of \(e=-i\overline U\), so it is retained in the same
nonradiating shell construction.

## 8. The precise physical gap after these calculations

The full inner-source condition has now been computed twice:
by finite real jet cokernels in (6), and by the actual
primitive-divisor contour remainders in (11). Their common
zero set is exactly the smooth lifting domain. This
establishes neither that those equations follow from
\(Ah=0\) for every smooth physical speed, nor that they
fail for any such speed in an actual matching pair.
The exact unproved inclusion is the one in (12), or
the stronger \(L^2\) version (13).

The three tested possible payments do not supply that
inclusion in the present proof.

First, (17) is an operator identity for every complete
source \(h\); it is available before divisibility is
imposed. After inserting local decompositions (10)
and a smooth partition, it gives finitely many
linear pairings of the remainders and the quotient
terms against the complete \(r_e\), with the retained
inner source on the right. It does not give the
vanishing of each remainder function. No independence
of the remainders from the actual source is assumed.

Second, even the whole finite shell space gives only
nonradiating densities. Equation (18) proves that it
cannot cancel the radiation carried by a nonzero
finite-jet test, including a genuine divisor test
from (24). This is a proved limitation of that proposed
correction, not a physical counterexample.

Third, radiation positivity yields the nonzero
quantity (16), not its required vanishing. Indeed
positivity alone does not even distinguish a divisor
test from a jet consequence of the phase equation:
both kinds of nonzero tangential point probes
radiate. One must still connect their complete
inner kernels to the actual phase-compatible source
space as in (12). No singular boundary self-energy
may be substituted for this missing connection.

For comparison, every nonzero common translation
already has positive derivative radiation despite
being in the smooth matching domain. Its far field
is \(ik((d-\theta)\cdot b)F(\theta)\), by the accepted
fact. The common \(F\) is not identically zero:
zero \(F\) would make the scattered field zero
outside, hence \(U=p\), which cannot vanish on a
nonempty boundary. A nonzero continuous \(F\) is
nonzero on an angular open set, on which the
nontrivial affine linear function
\((d-\theta)\cdot b\) cannot vanish identically.
Thus that derivative norm is strictly positive.
There is no valid zero-flux premise on all matching
controls.

These conclusions keep the actual fixed plane,
both complete original walls, full Green response,
all shell modes, all critical strata, and the
separate full distributional transpose. No new
physical illumination, obstacle, equal-data path,
or target counterpair has been constructed.
Even complete local lifting would leave the
full adjoint/global uniqueness implication open.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, validate its cited sources, and write the verdict to the specified JSON file.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/ccec61f8b1a236b2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.3 Hilbert inversion and range closure: proofs of the limited inputs

The following arguments supply the functional-analytic steps instead of
leaving "Fredholm alternative" or "orthogonal closure" as unexpanded
premises. They apply to real or complex Hilbert spaces.

A closed subspace M has an orthogonal projection: the parallelogram law
shows that any sequence in M minimizing distance to a given x is Cauchy;
its limit m lies in M. Varying m by real, and in the complex case
imaginary, multiples of elements of M proves x-m perpendicular to M.
This proves (M^perp)^perp=M. It also proves Riesz representation.
For a nonzero continuous linear functional ell, take u perpendicular to
ker ell with ell(u)!=0. Every x minus ell(x)u/ell(u) lies in ker ell,
so ell(x)=(x,conjugate(ell(u))u/||u||^2) with a linear-first complex
inner product. The anti-linear version follows by conjugation. Thus
the bounded Hilbert adjoints and the isomorphism associated with a
positive form that defines an equivalent Hilbert norm both exist.

Let K be compact on a Hilbert space. Cover the image of its unit ball
by finitely many epsilon-balls and project onto the span of their
centers. This gives a finite-rank F with ||K-F||<1. Consequently

    I+K = (I+K-F)[I+(I+K-F)^{-1}F].

The first factor has a bounded inverse by its norm-convergent Neumann
series. Write J=(I+K-F)^{-1}F and E=range J, a finite-dimensional
subspace invariant under I+J. If I+J is injective, its restriction to
E is invertible. For each y solve (I+J)e=J y in E and put x=y-e;
then (I+J)x=y. This formula gives a bounded inverse. Thus an injective
compact perturbation of an isomorphism between the Hilbert space and
its anti-dual is an isomorphism, after the positive-form identification.
This is exactly the Fredholm implication used below. The printed
standard statement is also visible in CWGLS2012, Appendix introduction,
p.269, but the limited result here has been proved.

For any bounded real Hilbert operator T, y perpendicular to range T
is equivalent to T*y=0 by the defining adjoint equality. The projection
argument then gives closure(range T)=(ker T*)^perp, with closure in the
specified Hilbert norm. In particular this applies to complex L2
regarded as a real Hilbert space, not its complex-linear adjoint.

### 0.4 Smooth range closure: the precise separation argument

Let X be a real locally convex space and M a closed linear subspace.
If x is not in M, choose a continuous seminorm p (the maximum of a
finite number of defining seminorms, with positive weights) for which
delta=inf_{m in M}p(x-m)>0. Such a p exists because an open neighborhood
of x is disjoint from M. On X/M the quotient seminorm
p_bar([z])=inf_{m in M}p(z-m) has p_bar([x])=delta. The functional
ell(t[x])=t delta on the one-dimensional span is dominated by p_bar.

For completeness, the dominated real-linear extension step is as
follows. If ell<=p on a subspace Y and z is not in Y, choose a real c
between

    sup_{y in Y}(ell(y)-p(y-z))
          and inf_{y in Y}(p(y+z)-ell(y)).

The first quantity is no larger than the second: for any y1,y2 use
ell(y1+y2)<=p(y1+y2)<=p(y1-z)+p(y2+z). The bounds obtained at y=0
also show the displayed interval has finite endpoints. Setting
ell(y+t z)=ell(y)+t c gives an extension dominated by p for positive
and negative t, by rescaling these same inequalities. A maximal
extension obtained by the union of a chain (Zorn's lemma) has the whole
space as domain, since this step extends any proper subspace. Applying
it to p_bar and pulling back gives a functional L on X with L(M)=0,
L(x)=delta, and |L(z)|<=p(z). It is continuous. This proves the exact
locally convex separation needed below.

For a compact smooth wall, a distribution is, by definition, a
continuous linear functional on its smooth functions with their usual
seminorms. Every real continuous functional on complex smooth functions
has the form Re<conjugate(lambda),w>: if w=u+iv, set
T(u)=L(u), S(u)=L(iu), and lambda=T+iS. This also proves uniqueness.
Taking X to be the real or complex smooth target regarded as real,
the preceding separation argument proves the distributional transpose
criterion. No closed range, finite energy for a distribution, or
divisibility by a vanishing coefficient follows from it.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. Explicitly the pulled-back total
field solves a_t(u_t,z)=integral_(S_R)(partial_R p-Tp)conjugate(z);
this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The boundary estimates in Section 0.2 apply with bounds uniform for
small t: the pulled-back coefficients are uniformly positive and
bounded in each fixed smooth norm. In the equation for the difference
quotient, coefficient differences divided by t converge in every fixed
smooth norm. Starting with its H^1 convergence, the localized
Dirichlet estimates, successively at each derivative order, give
convergence in every fixed local smooth norm for the pulled-back
difference quotient. Outside the support of V_0 the equation has fixed
coefficients. In particular the bounded far-field map in Section 0.5
sends the differentiated outer trace to the uniform derivative of the
entire complex far field.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. The explicit locally convex separation proof in Section 0.4 gives
the smooth closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

By Section 0.5, W_f is H^1 on bounded truncations, has one common
H^{1/2} trace across Gamma_+, is zero on Gamma_-, and solves
L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Its normal
jump, exterior minus shell with nu_+, is -sigma in H^{-1/2}.
Apply the weak energy identity on G_- truncated by S_R, with W_f
as the test function and the surface source retained. The inner
trace is zero, so its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current

    Im(conjugate(U)partial_t U)
           =-(t^3/3) div_Gamma j_q+O(t^4).

Its divergence cancels the leading tangential phase current
t^2 j_q in the ordinary conservation law div Im(conjugate(U)grad U)=0.
Thus that conservation law retains, rather than deletes, the weighted
divergence in (14). If division by q fails at a critical zero, even
the global rewrite (14) is unavailable; the undivided (12) remains valid.

A minimal exact local test makes the loss in the proposed C054 transfer
explicit. In flat coordinates (y_1,y_2,t), choose a,b>0 with a+b<k and
put kappa_0^2=k^2-a^2, kappa_1^2=k^2-(b-a)^2,
kappa_2^2=k^2-(a+b)^2. The local fields

    U_0=exp(i a y_1) sin(kappa_0 t)/kappa_0,
    Z_0=( exp(i(b-a)y_1) sin(kappa_1 t)/kappa_1
                 +exp(-i(b+a)y_1) sin(kappa_2 t)/kappa_2 )/2

solve Helmholtz and vanish on t=0. Their normal derivatives satisfy
q_0 s_0=cos(b y_1), which is real. Nevertheless

    Im(U_0 Z_0)=-(ab/3)t^4 sin(b y_1)+O(t^6),

which is nonzero on appropriate collar points. This is only a local
logical countertest to boundary-phase-locking implying collar-phase-
locking. These fields are not claimed to be the original outgoing
plane response, a complete closed-wall example, or a physical pair.
No global counterexample-construction direction is opened.

## 8. What transfers and what is still missing

For historical comparison only, the source-control mechanism of C054
concerns the product U(z)G(x,z) with z in an open fluid source set: a real analytic identity there continues to infinity and
the unit-plane outgoing phase contradicts a fixed real line. Boundary
control instead samples q(y)partial_(nu_y)G(x,y) with y constrained to
the wall. Equation (12) shows exactly why the leading normal trace
does not carry that fluid identity. The genuine conclusion proved in
Section 5 uses a different argument: the backwards outgoing expansion
produces q^2, whose phase is controlled by the original incident plane.

The full cross-wall map A imposes yet another question. Its physical
constant annihilator is present even before any rank calculation, and
its full matching domain contains the smooth divisibility and critical
zeros of Section 3. An open dense rank-two subset of the fluid does
not force a specified complete two-dimensional zero wall to meet that
subset; a proper analytic zero set can contain a hypersurface. We have
not proved that the exceptional set does, or does not, contain the
actual Gamma_+ in a hypothetical pair.

For a radiating adjoint candidate, the first unsolved complete physical
pairing is the weighted expression in (9). The available complete-wall
Green identities give (16), with no factor f, and the actual plane
gives the single radiation zero (10). The collar equation gives a
signed transport term, not a nonnegative quantity forcing (9) to zero.
These are precise failed transfers, not a proof that a different
source argument cannot control that pairing.

Even a proof that A has only the expected finite cokernel, or that
real controls break equality at every outer point, would still be
infinitesimal control information. It would not eliminate an isolated
equal-data original pair. No same-data path is supplied by finite
fibers, the shape derivative, or the common translations. General
N, X, CB and SC uniqueness remain open.

## intuition
A single fixed physical incident plane forces a constant adjoint mode and full patch backscatter rank, while the complete real adjoint retains smooth divisibility, all shell resonances, and a still-unresolved weighted radiation pairing. This is an intermediate boundary-control result, not a uniqueness theorem.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "rg -n 'CB|FF4|SC|strict|N|X' /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/glossary.json: IO error for operation on /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "sed -n '290,560p' /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.3 Hilbert inversion and range closure: proofs of the limited inputs

The following arguments supply the functional-analytic steps instead of
leaving "Fredholm alternative" or "orthogonal closure" as unexpanded
premises. They apply to real or complex Hilbert spaces.

A closed subspace M has an orthogonal projection: the parallelogram law
shows that any sequence in M minimizing distance to a given x is Cauchy;
its limit m lies in M. Varying m by real, and in the complex case
imaginary, multiples of elements of M proves x-m perpendicular to M.
This proves (M^perp)^perp=M. It also proves Riesz representation.
For a nonzero continuous linear functional ell, take u perpendicular to
ker ell with ell(u)!=0. Every x minus ell(x)u/ell(u) lies in ker ell,
so ell(x)=(x,conjugate(ell(u))u/||u||^2) with a linear-first complex
inner product. The anti-linear version follows by conjugation. Thus
the bounded Hilbert adjoints and the isomorphism associated with a
positive form that defines an equivalent Hilbert norm both exist.

Let K be compact on a Hilbert space. Cover the image of its unit ball
by finitely many epsilon-balls and project onto the span of their
centers. This gives a finite-rank F with ||K-F||<1. Consequently

    I+K = (I+K-F)[I+(I+K-F)^{-1}F].

The first factor has a bounded inverse by its norm-convergent Neumann
series. Write J=(I+K-F)^{-1}F and E=range J, a finite-dimensional
subspace invariant under I+J. If I+J is injective, its restriction to
E is invertible. For each y solve (I+J)e=J y in E and put x=y-e;
then (I+J)x=y. This formula gives a bounded inverse. Thus an injective
compact perturbation of an isomorphism between the Hilbert space and
its anti-dual is an isomorphism, after the positive-form identification.
This is exactly the Fredholm implication used below. The printed
standard statement is also visible in CWGLS2012, Appendix introduction,
p.269, but the limited result here has been proved.

For any bounded real Hilbert operator T, y perpendicular to range T
is equivalent to T*y=0 by the defining adjoint equality. The projection
argument then gives closure(range T)=(ker T*)^perp, with closure in the
specified Hilbert norm. In particular this applies to complex L2
regarded as a real Hilbert space, not its complex-linear adjoint.

### 0.4 Smooth range closure: the precise separation argument

Let X be a real locally convex space and M a closed linear subspace.
If x is not in M, choose a continuous seminorm p (the maximum of a
finite number of defining seminorms, with positive weights) for which
delta=inf_{m in M}p(x-m)>0. Such a p exists because an open neighborhood
of x is disjoint from M. On X/M the quotient seminorm
p_bar([z])=inf_{m in M}p(z-m) has p_bar([x])=delta. The functional
ell(t[x])=t delta on the one-dimensional span is dominated by p_bar.

For completeness, the dominated real-linear extension step is as
follows. If ell<=p on a subspace Y and z is not in Y, choose a real c
between

    sup_{y in Y}(ell(y)-p(y-z))
          and inf_{y in Y}(p(y+z)-ell(y)).

The first quantity is no larger than the second: for any y1,y2 use
ell(y1+y2)<=p(y1+y2)<=p(y1-z)+p(y2+z). The bounds obtained at y=0
also show the displayed interval has finite endpoints. Setting
ell(y+t z)=ell(y)+t c gives an extension dominated by p for positive
and negative t, by rescaling these same inequalities. A maximal
extension obtained by the union of a chain (Zorn's lemma) has the whole
space as domain, since this step extends any proper subspace. Applying
it to p_bar and pulling back gives a functional L on X with L(M)=0,
L(x)=delta, and |L(z)|<=p(z). It is continuous. This proves the exact
locally convex separation needed below.

For a compact smooth wall, a distribution is, by definition, a
continuous linear functional on its smooth functions with their usual
seminorms. Every real continuous functional on complex smooth functions
has the form Re<conjugate(lambda),w>: if w=u+iv, set
T(u)=L(u), S(u)=L(iu), and lambda=T+iS. This also proves uniqueness.
Taking X to be the real or complex smooth target regarded as real,
the preceding separation argument proves the distributional transpose
criterion. No closed range, finite energy for a distribution, or
divisibility by a vanishing coefficient follows from it.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The predecessor’s statement matches the candidate’s hypotheses and has no unproved narrowing premise. I’m checking the new analyticity and division arguments; arXiv search returned related results, so I’m checking the cited primary texts.
web search: 
web search: Malgrange Ideals Differentiable Functions III Corollary 3.6 analytic formal division f gq remainder degree p ...
web search: 
exec
/bin/bash -lc "sed -n '560,890p' /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. Explicitly the pulled-back total
field solves a_t(u_t,z)=integral_(S_R)(partial_R p-Tp)conjugate(z);
this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The boundary estimates in Section 0.2 apply with bounds uniform for
small t: the pulled-back coefficients are uniformly positive and
bounded in each fixed smooth norm. In the equation for the difference
quotient, coefficient differences divided by t converge in every fixed
smooth norm. Starting with its H^1 convergence, the localized
Dirichlet estimates, successively at each derivative order, give
convergence in every fixed local smooth norm for the pulled-back
difference quotient. Outside the support of V_0 the equation has fixed
coefficients. In particular the bounded far-field map in Section 0.5
sends the differentiated outer trace to the uniform derivative of the
entire complex far field.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. The explicit locally convex separation proof in Section 0.4 gives
the smooth closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth

web search: 'Corollary 3.6'
web search: 
exec
/bin/bash -lc "sed -n '890,1240p' /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

By Section 0.5, W_f is H^1 on bounded truncations, has one common
H^{1/2} trace across Gamma_+, is zero on Gamma_-, and solves
L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Its normal
jump, exterior minus shell with nu_+, is -sigma in H^{-1/2}.
Apply the weak energy identity on G_- truncated by S_R, with W_f
as the test function and the surface source retained. The inner
trace is zero, so its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current


web search: 
codex
The cited Malgrange results and Hunter derivative estimates match their stated uses. The contour division and finite-jet arguments also check out so far. I’m now checking the stronger radiation claim for arbitrary distributions supported on a proper part of the outer wall.
web search: 
web search: 
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

2026-10-11T10:14:56.953922Z ERROR codex_models_manager::manager: failed to refresh available models: unexpected status 401 Unauthorized: Encountered invalidated oauth token for user, failing request, url: https://chatgpt.com/backend-api/codex/models?client_version=0.155.0, cf-ray: a48d19cd6dda4324-NRT, request id: req_375007c4789648318f24286b61d634cc, auth error: 401, auth error code: token_revoked
web search: 
2026-10-11T10:15:12.860334Z ERROR codex_core::tools::router: error=Fatal error: http 401 Unauthorized: Some("{\n  \"error\": {\n    \"message\": \"Encountered invalidated oauth token for user, failing request\",\n    \"type\": null,\n    \"code\": \"token_revoked\",\n    \"param\": null\n  },\n  \"status\": 401\n}")
codex
The radiation argument checks out: removing a proper closed part of the outer wall leaves the fluid connected, and the normal-order argument rules out a nonzero surface-supported potential with zero far field. The shell identities and rigid-direction tests also agree with the stated signs and conjugations. I’m completing the report.
exec
/bin/bash -lc 'ls -ld /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
drwxr-xr-x 2 ddd ddd 4096 Oct 11 18:10 /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f

exec
/bin/bash -lc "curl -L --fail --max-time 30 --silent --show-error https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf | pdftotext -layout - - | rg -n -A 18 -B 6 'A\\.3\\.|A\\.4\\.|right inverse|kernel of.*trace|A\\.27'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'curl -L --fail --max-time 30 --silent --show-error https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf | pdftotext -layout - - | head -n 28' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 35ms:
curl: (22) The requested URL returned error: 403
Syntax Error: Document stream is empty

 succeeded in 7435ms:
curl: (35) OpenSSL SSL_connect: SSL_ERROR_SYSCALL in connection to www.math.ucdavis.edu:443 
Syntax Error: Document stream is empty

exec
/bin/bash -lc "rg --files /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z | rg -i '(acta_numerica|CWGLS|ch2\\.(pdf|txt)|pde_notes\\.(pdf|txt)|hunter|analytic_outer_wall)'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/results/max/round7_verify/sources/CWGLS_p280.png

exec
/bin/bash -lc "rg --files /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z | rg '(literature|/sources/|\\.pdf"'$)'"'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/human_report/pdf/cb-uniqueness-20261010t153933z_2610110234.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/human_report/pdf/cb-uniqueness-20261010t153933z_2610110234.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/delivery/dependencies/inherited_standard_sources/Kaltenbaeck_Skrepek_2020.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/delivery/dependencies/inherited_standard_sources/Etingof_etal_0901.0827.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/delivery/dependencies/inherited_standard_sources/ChandlerWilde_Graham_Langdon_Spence_2012.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/delivery/dependencies/inherited_standard_sources/1109.5215.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/Kaltenbaeck_Skrepek_2020_page4.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/convergence_screen/Mandai_2000_Frobenius.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/1709.07878v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/convergence_screen/Mandai_2000_Frobenius.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/convergence_screen/SCREEN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/convergence_screen/Circular_edge_2010_v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/Kaltenbaeck_Skrepek_2020.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/1109.5215.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/Etingof_etal_0901.0827.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/Kaltenbaeck_Skrepek_2020.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/Etingof_etal_0901.0827.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/1109.5215.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/1709.07878v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/Albicker_Griesmaier_2020_published.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/Albicker_Griesmaier_2020_published.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/final_math_20261010T1801Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012_p104.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/max2/downloads/2211.06836v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/real_shape_audit/IKS_p419.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/max2/downloads/2311.09844v3.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/real_shape_audit/Kirsch1993_p83.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/real_shape_audit/Kirsch1993.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/real_shape_audit/IKS_p422.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/real_shape_audit/IvanyshynKressSerranho2010_springer.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/real_shape_audit/Kirsch1993.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/real_shape_audit/IvanyshynKressSerranho2010_springer.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/real_shape_audit/Kirsch1993_p88.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/goursat_synthesis/1208.5984v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/max/downloads/1902.03836v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/max/downloads/2209.09829v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/max/downloads/Kress_2000_integral_equation_methods.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/goursat_synthesis/1208.5984v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/goursat_synthesis/SOURCE_LEDGER.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/literature/goursat_synthesis/SCREEN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/SURVEY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R009/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R013/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1610.03237v7-SUPERSEDED.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Kaltenbaeck_Skrepek_2020_page4.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1711.05520.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Albicker_Griesmaier_2020_preprint_record.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/liu-2024-cac.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1711.05520v2.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/ramm-2018-gjma.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/stefanov-uhlmann-2004-obst.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/math_0307004v2.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/math_0601406v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/liu-2024-cac.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1902.05798.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/stefanov-uhlmann-2004-obst.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1709.07878v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2408.10132v2.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/kress-sapporo1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1009.1262.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Kaltenbaeck_Skrepek_2020.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Albicker_Griesmaier_2020_published_record.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1604.01601v3.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1109.5215.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2408.10132v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Eckmann_Pillet_chao-dyn_9405001v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Etingof_etal_0901.0827.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1909.10174v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1912.05139v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2610.12206v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1506.08041v3.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2408.10132-publisher.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1009.1262v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1009.1262v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/math_0601406v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Kaltenbaeck_Skrepek_2020.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1506.08041v3.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Albicker_Griesmaier_2020_CRC2020-6.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2408.10132v2.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Eckmann_Pillet_chao-dyn_9405001v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/STANDARD_SOURCE_AUDIT_INPUTS_20261010T1633Z.sha256
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1902.03836v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1711.05520v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2209.09829v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1709.07878_monotonicity_version_check.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/N_downloads.sha256
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Etingof_etal_0901.0827.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Albicker_Griesmaier_2020_CRC2020-6.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Honda_Nakamura_Sini_2013.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1610.03237v8-withdrawal.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/ramm-2016-aml-661j.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1912.05139v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/kress-sapporo1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Albicker_Griesmaier_2020_published_p13.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1912.05139v1-page3.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2610.12206v1.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/math_0601406v1.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2610.12206v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/ramm-2018-gjma.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1109.5215.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1902.03836v2.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/math_0307004v2.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/N_sources.tsv
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1709.07878v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1610.03237v7-SUPERSEDED.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/ramm-2016-aml-661j.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1604.01601v3.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/2209.09829v2.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Honda_Nakamura_Sini_2013.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/math_0307004v2.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Albicker_Griesmaier_2020_published.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1902.05798v4.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1909.10174.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1909.10174v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Albicker_Griesmaier_2020_published.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1506.08041.abs.html
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/1902.05798v4.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Albicker_Griesmaier_2020_published_p7.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012_p104.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/SCOPED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/SCOPED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_C_QUANTITATIVE_CANCELLATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R024/v001/sources/R023_RESULT_original.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/kress-sapporo1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/Kaltenbaeck_Skrepek_2020_page4.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/1709.07878v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/Kaltenbaeck_Skrepek_2020.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/1109.5215.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/Etingof_etal_0901.0827.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/Kaltenbaeck_Skrepek_2020.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/Etingof_etal_0901.0827.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/1109.5215.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/1709.07878v1.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/Albicker_Griesmaier_2020_published.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/Albicker_Griesmaier_2020_published.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/frozen_review/final_math_20261010T1801Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012_p104.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/HOSTILE_SELF_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/DEPENDENCY_GRAPH.mmd
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_D_COUNTERMODELS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/PRIOR_ART_MAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_A_SLICE_EVOLUTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/MASTER_DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_B_CROSSWALL_RADON.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R024/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R015/exported_v001_20260914/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/LANE_D_PRESSURE_MODELS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/HOSTILE_SELF_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/DEPENDENCY_GRAPH.mmd
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/MASTER_DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/LANE_B_BOUNDARY_JETS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/LANE_A_ANNIHILATOR_FARFIELD.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/PRIOR_OVERLAP_AND_ART.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/LANE_C_AFFINE_DUALITY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R015/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/LATEST.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/math_0601406v1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/2610.12206v1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/2408.10132.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1506.08041v3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1009.1262v1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/ramm-2016-aml.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/2610.12206.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/X_literature_report.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/2408.10132v2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/Honda_Nakamura_Sini_2013.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1711.05520v2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/N_literature_report.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/X_scope_frontier_review_20261010T1736Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1912.05139.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1709.07878.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/startup_material_audit.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/math_0307004v2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/N_monotonicity_followup.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1610.03237.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/structural_sources_report.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1909.10174v1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/stefanov-uhlmann-2004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1902.05798v4.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/route_frontier_review_20261010T1711Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/1604.01601.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/notes/X_search_log.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_D_ANALYTIC_FREE_BOUNDARY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/Kaltenbaeck_Skrepek_2020_page4.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_C_EXACT_CONSTRUCTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/HOSTILE_SELF_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/DEPENDENCY_GRAPH.mmd
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_A_ATOMICITY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/PRIOR_ART_MAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/MASTER_DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_B_CURRENT_BACKFLOW.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R022/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PRIOR_ART_DELTA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PREN2_MEMBERSHIP_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/HOSTILE_SELF_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/DEPENDENCY_GRAPH.mmd
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/ROUTE_TRIAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PRIMARY_MECHANISM.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/MASTER_DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/CONSTRUCTION_OR_COUNTERMODEL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_129/CB_POST_7H_01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/Kaltenbaeck_Skrepek_2020.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/1109.5215.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/Etingof_etal_0901.0827.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/Kaltenbaeck_Skrepek_2020.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/STANDARD_SOURCE_AUDIT_INPUTS_20261010T1633Z.sha256
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/Etingof_etal_0901.0827.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/1109.5215.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/review_packets/standard_sources_20261010T1701Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012_p104.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_129/CB_POST_7H_01/topology_T034/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/ROUTES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/scripts/keep-mains.sh
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_129/CB_POST_7H_01/topology_T034/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/contracts/main_agent.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/inputs/task_packet/TASK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R025/v001_jordan_index/sources/R024_PHASE_SCALE_RESULT_original.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R025/v001_jordan_index/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R025/v002_nonelliptic_domain/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_129/CB_POST_7H_01/topology_T034/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_129/CB_POST_7H_01/topology_T034/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/pharos/core/schema.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R012/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/pharos/core/factgraph.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/contracts/worker.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/contracts/verifier.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_086/phase080/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R017/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/pharos/orchestration/scope.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/pharos/orchestration/subagent.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/pharos/orchestration/cli.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/OPS_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_086/phase080/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_086/phase080/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_086/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_083/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/results/max/N_FINITE_FLUX_AND_CROSS_WALL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/pharos/gateway/roles.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/pharos/gateway/server.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_083/phase077/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_083/phase077/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/results/max/fact_readbacks/4438cebb4584682f.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/SOURCE_BRIDGE_GATE_N.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/REVIEW_STATUS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/GO_DECISION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/SOURCE_BRIDGE_GATE_X.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R001/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/results/max2/round9/downloads/1810.06349v1.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/authors/A/ATTEMPTS_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/authors/A/DERIVATION_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/authors/A/ACTUAL_RANGE_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R008/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R008/v002/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/authors/P/ZERO_SET_AND_BUDGET_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/authors/P/ATTEMPTS_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/authors/P/DERIVATION_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/authors/P/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/topology_T012/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_107/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/stage/results/max2/CHANNEL_DEDUCTIONS_PARTIAL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_071/phase065/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R014/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/stage/results/max2/TWO_WALL_CHANNEL_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/stage/results/max2/INTERFACE_CHOICE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/stage/results/max2/SOURCE_REGISTER.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R016/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_071/phase065/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_071/phase065/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_071/phase065/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_071/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/native_project/worker_report/max2/20261010T200430Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R011/v001/sources/R003_C1_section.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R011/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/GO_DECISION.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/CHECKSUMS.sha256
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/REMOTE_READBACK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/METADATA_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/native_project/worker_report/max/20261010T200309Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R010/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R002/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/N_global_reduction_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R018/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M15_multi_window_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/ATTACK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/representation_bridge_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_geometry_transport_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/single-research-goal-audit.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/stopped-project-audit-native-goal.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/native_goal_control.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/DELIVERY_ASSEMBLY.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/native-goal-post-stop.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/post-payload-remote-audit-native-goal.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/ROOT_GATE_ASSESSMENT.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/INSTALLATION_FINAL_READBACK.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/PAYLOAD_PRECOMMIT_CHECK.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/STOP_REQUESTED.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/WORKER_STATUS_TIME_NOTE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/payload-commit-output.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/post-payload-remote-audit.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/protected-refs-after.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/stage.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/STOPPED.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/NATIVE_RECORD_AND_PRIOR_ARTIFACT_AUDIT.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/PROTECTED_REFS_READBACK.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/baseline-facts.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/stage_control.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/native-goal-pause.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/payload-push-output.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/CONTROL_EXCEPTIONS.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/METADATA_PRECOMMIT_CHECK.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/remote-payload-readback.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/FINALIZATION_PLAN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/control-events.jsonl
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/actual-author-settings.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/post-payload-remote-audit-runtime.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/PAYLOAD_PUSH.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/ROOT_PROGRESS.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/stopped-project-audit-runtime.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/main-resume-launch.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/stopped-project-audit.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/native-goal-resume.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/density_jet_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/cumulative_export_20260917_v001/HISTORICAL_INDEX_MAP.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/cumulative_export_20260917_v001/README_CUMULATIVE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/resp1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/C.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/N.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M17_smooth_shape_phase_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_070/phase064/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_033/native_phase_019/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_033/native_phase_019/S3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_033/native_phase_019/S3d.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_033/native_phase_019/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_033/native_phase_019/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_033/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_amplitude_feedback_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_063/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/control/PROJECT_CHARTER.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/control/workflow.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/rankone_resolvent_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/collaboration/CHATBOX_HANDOFF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/modal_forcing_response_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_063/phase053_054/native_phase_053/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/phase_forcing_lift_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_063/phase053_054/native_phase_054/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/amplitude_continuous_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/Kaltenbaeck_Skrepek_2020_page4.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/Kaltenbaeck_Skrepek_2020.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/1109.5215.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/Etingof_etal_0901.0827.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/Kaltenbaeck_Skrepek_2020.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/STANDARD_SOURCE_AUDIT_INPUTS_20261010T1633Z.sha256
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/Etingof_etal_0901.0827.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/1109.5215.pdf
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/delivery/integrity/standard_sources_20261010T1701Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012_p104.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_070/phase064/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_070/phase064/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_070/phase064/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_070/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M20_bounded_dark_moments_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_continuous_nodes_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_014/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/verification/native003/verification.raw.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M22_critical_bright_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/verification/native004/verification.raw.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M16_synchronous_pole_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_radial_transfer_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M18_polygon_alias_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/verification/run004/repair.diff
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/SCOPED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/SCOPED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/DEPENDENCY_MAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/AUDIT_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/joint_epoch_001/VERIFICATION_HISTORY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/VERIFICATION_HISTORY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/REPAIR_NOTES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/N_exposed_geometry_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/source_covariance_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M14_finite_azimuthal_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_096/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_096/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/full_primal_envelope_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M23_uniform_two_parameter_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_phase_continuous_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M19_finite_jet_classification_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_014/verification/M85_native_mechanism_pack_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/zero_trace_moments_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/verification/M21_unbounded_dark_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_014/verification/M84_halfspace_source_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_table_machine_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_014/verification/M86_concrete_ball_rigidity_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_014/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_014/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/root_transport_rankone_v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/research/native/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/UNIQUENESS_HANDOFF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/DECISION.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_051/phase041/native_phase_041/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_051/phase041/native_phase_041/RESULT0.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_051/phase041/native_phase_041/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/research/native/contact_helper/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_051/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R023/v001/sources/R022_RESULT_original.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_051/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/M50_COMBINED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/M55_COMBINED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R023/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_038/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R020/v001/sources/R019_RESULT_original.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R020/v001/sources/R018_RETREAT_RESULT_original.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R020/v001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M54_actual_curvature_and_entire_countertests/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/reviewers/R1/scope_repair001/REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/results/max/round7_verify/sources/CWGLS_p280.png
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/revision/CORRECTED_PROOF_MINIMAL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/revision/ERRATUM_1364.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M56_analytic_annular_realization_of_actual_tangent/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_088/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/audit001/LEAD_ADJUDICATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/reviewers/R2/scope_repair001/REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet001/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/C.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/N.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M55v2_full_flat_family_and_explicit_Cauchy_geometry/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/audit001/packet001/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/audit001/packet001/PROOF_READING_MAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/audit001/packet001/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_UCP_COMPONENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/SOURCE_PROVENANCE.csv
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_RELLICH_COMPONENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_INSTANTIATION_MAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/RESULT.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_HOSTILE_SELF_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_EXACT_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/ROOT_ADJUDICATION_README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M57_full_linear_range_and_flat_correction_countertests/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/INPUT_SCOPE_CORRECTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/OLD_FAMILY_IDENTIFICATION.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/CURRENT_GOAL_OBJECTIVE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M52_strict_nodal_volume_and_three_dimension_count/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M53_analytic_Herglotz_jet_escape/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M55_single_flat_family_spectral_repair_and_global_Cauchy_interface/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/INSTANTIATION_MAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/SOURCE_PROVENANCE.csv
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/HOSTILE_SELF_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/G002_EIGENDOMAIN_CHAIN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/G003_G004_MULTIPLICITY_CHAIN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/RESULT.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/G002_H01_APPROXIMATION_LEMMA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/PROOF_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/RESUME.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M51_distribution_jets_and_local_Herglotz_escape/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v013_spectral_residual_domains/sources/R026_v012_FACTORIAL_original.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v013_spectral_residual_domains/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/audit/R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_062/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_062/phase052/native_phase_052/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_062/phase052/native_phase_052/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_062/phase052/native_phase_052/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_062/phase052/native_phase_052/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_062/phase052/native_phase_052/P2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_104/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_104/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_104/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/EXPERT_READING_GUIDE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/C/NONLINEAR_CLOSURE_TEST_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/verification/M50_actual_ray_and_distribution_Herglotz_obstruction/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_091/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/PROOF_OBLIGATION_LEDGER.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/IMPORT_VALIDATION.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v029_goal20_coupled_high_block/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_101/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_101/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_101/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J14_moving_width_v2/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J14_moving_width_v2/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J14_moving_width_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/C/DERIVATION_004_C104_SUBSTITUTION_AND_MOVING_WALL_LIMIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/C/ATTEMPTS_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/C/DERIVATION_002_CONTROL_COST_AND_KERNEL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/C/DERIVATION_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/C/PRIOR_FRAMEWORK_COMPARISON.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/C/DERIVATION_003_SIGNED_PHYSICAL_COUNTERTEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v024_goal20_same_phase_fredholm/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J14_moving_width_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J14_moving_width_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_ROOT_ADJUDICATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v001_jordan_zero_bridge/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/R1_R4_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/B/DERIVATION_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/B/DERIVATION_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/B/DERIVATION_003_FEEDBACK_LAUNCH_FAILURE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v007_resonant_radiation_gluing/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_084/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/evidence/verification-map.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_REPAIRED_CANDIDATE/EXTRACTION_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v015_goal20_nonlinear_defect_checkpoint/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_REPAIRED_CANDIDATE/PROJECT_CHARTER.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_REPAIRED_CANDIDATE/DEPENDENCY_GRAPH.mmd
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_REPAIRED_CANDIDATE/CLAIM_LEDGER.csv
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_REPAIRED_CANDIDATE/CANONICAL_STATE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_REPAIRED_CANDIDATE/workflow.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_EVIDENCE_REPAIR_QUEUE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/adjudication/account_A_root_result/files/R000_ROOT_STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase036/native_phase_036/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase036/native_phase_036/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase036/native_phase_036/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/authors/C/006_B001_ACTUAL_KINK_AND_REGULARITY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v010_entire_type_radiation/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/A/DERIVATION_002_COMPLETE_RESPONSE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/A/NOTES_AND_CORRECTIONS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/A/DERIVATION_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/A/DERIVATION_005_SOURCE_FEEDBACK_REJECTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/A/DERIVATION_003_ACTUAL_SIGNED_DRIFT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/authors/A/DERIVATION_004_SOURCE_GEOMETRY_CANCELLATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v031_goal20_schur_feedback/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116/topology_T021/ERRATA_AND_SCOPE_QUALIFICATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/authors/B/007_COMPLETE_HIDDEN_ENERGY_PAIRING_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/authors/B/001_LAWFUL_EXPOSURE_HIDDEN_CONFIGURATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/evidence/native_verification/20260908T055911Z_e49a0ffeafbb/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase035/native_phase_035/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase035/native_phase_035/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v004_spectral_block/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/KernelAxioms.lean
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/evidence/native_verification/20260908T053806Z_4788cd2554b4/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/RHKernel.lean
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/lean_status.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_034/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/evidence/native_verification/20260908T065417Z_21911f292f54/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_126/CB_NEXT_04/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/priors/C084_R3_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/priors/C084_R3_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/priors/C088_HIDDEN_DEFECT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/evidence/native_verification/20260908T063416Z_3c42d4a1e574/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/AUDIT.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/integrated_statement_extension.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_042/phase030/native_phase_030/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_042/phase030/native_phase_030/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/VERIFIER_NOT_RUN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_034/native_phase_020/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_126/CB_NEXT_04/topology_T031/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/C/FINAL_BETA_PROTECTION_CHECK_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/C/OFF_ZERO_FULL_PDE_DERIVATION_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/C/ACTUAL_CLOSURE_BUDGET_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/C/NEW_CLAIM_VS_PRIORS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/C/PHYSICAL_COUNTERTEST_AND_WIDTH_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_034/native_phase_020/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_034/native_phase_020/S2d.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_034/native_phase_020/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_042/phase029/native_phase_029/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_042/phase029/native_phase_029/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_042/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_126/CB_NEXT_04/topology_T031/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/evidence/verification-review-evidence.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/evidence/kernel-evidence.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/evidence/mathematical-review.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/evidence/verification-review.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_032/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/003_ANCHORED_TEST_AND_NONLINEAR_GATES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/001_ACTUAL_FLUX_DEFECT_AND_FIRST_ESTIMATE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/011_ANCHOR_DOUBLE_COMMUTATOR_AND_SCALAR_GATE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/006_CURRENT_STATE_COMMUTATOR_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/004_PAID_C2_SCALAR_PERTURBATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/002_HALF_TIME_SCALAR_FLUX_MARGIN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/013_FORWARD_CONSTANT_AND_ORIENTATION_ADDENDUM.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/005_PROVENANCE_AND_SCALAR_LIMITS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/010_FULL_MATCHING_VS_SCALAR_TUBE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/C/016_GEOMETRY_AND_NOTATION_ADDENDUM.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_126/CB_NEXT_04/topology_T031/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/N_bridge_tests_v2/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/N_bridge_tests_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/B/OVERLAP_AND_FULL_CORE_JETS_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_032/native_phase_018/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/B/PREDICTOR_CLOSURE_COUNTERTEST_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_032/native_phase_018/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/B/ACTUAL_CORE_AND_SOURCE_CANCELLATION_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/B/ATTEMPTS_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/B/MONOPOLE_RANGE_FINAL_TEST_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/M33_full_shape_incidence_first_order/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/M54_COMBINED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/evidence/verification-map.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_113/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/N_product_cell_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_126/CB_NEXT_04/topology_T031/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_complex_source_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/003_COMPLETE_SECOND_JET_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/A/CHECKS_AND_LIMITS_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v023_goal20_uniform_geometry_operator/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/ANCHOR_GREEN_ALIGNMENT_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/CYCLIC_INPUT_COST_007.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/SOURCE_CYCLIC_FOLLOWTHROUGH_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/ACTUAL_SOURCE_COUNTERTEST_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/HOSTILE_CHECK_AND_REFINEMENT_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/NONLINEAR_TUBE_AND_BUDGET_006.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/FAILED_PATHS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/C/FLUX_RESERVE_AND_TRANSFER_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/B/DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/B/UNELIMINATED_PRINCIPAL_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/B/SCATTERED_TRANSVERSE_REDUCTION_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/B/ACTUAL_HEAD_AND_HOSTILE_TESTS_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/B/PAIRED_OUTER_COLUMN_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/B/FAILED_PATHS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/research/native/current_helper/RESULT_FINAL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/004_CENTER_SHEAR_AND_SIGNED_BLOCK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/research/native/current_helper/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/research/native/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/N_product_cell_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/M32_closed_zero_surface_catalog/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/M32_closed_zero_surface_catalog/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/M35_exact_radiation_decomposition/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/research/native/second_pass/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/N_circulation_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/M34_complete_second_order_reduction/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_113/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_complex_source_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_complex_source_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_113/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/008_BOUNDED_FINAL_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_angular_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_angular_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_angular_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/PERSISTENCE_NOTES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_bridge_audit_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_bridge_audit_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_bridge_audit_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/006_PHYSICAL_CENTER_COST_ADDENDUM.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/TASK_TO_RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/ATTEMPTS_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/007_WHOLE_SYSTEM_AND_PEER_FORMULA_CHECK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/003_SEED_FLUX_AND_FIXED_ANCHOR_TRANSFER.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/authors/A/002_COMPLETE_REAL_PENCIL_AND_ANCHOR.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/A/005_FULL_STATE_DEFECT_TEST_AND_OLD_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/SUBMITTED_PROOF_REQ4.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/A/006_ADDITIONAL_PROOF_DETAILS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/SUBMITTED_STATEMENT_REQ3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/A/001_ACTUAL_RESPONSE_ATTEMPT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/A/003_SOURCE_ADAPTED_COMMUTATOR_AND_DUAL_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/SUBMITTED_PROOF_REQ3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/A/013_RESULT_ACTUAL_ANCHOR_FINAL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/SUBMITTED_STATEMENT_REQ4.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_087/phase081/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/006_ACTUAL_DUAL_SMOOTHNESS_AND_COMMUTATOR.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/004_SECOND_JET_SCOPE_AND_SIGN_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/002_RECIPROCITY_AND_ACTUAL_LOAD.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/001_ACTUAL_SIGNED_PAIRING.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/007_ACTUAL_ANCHOR_COMMUTATOR_AND_FEEDBACK_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022/authors/B/005_QUADRATIC_SOURCE_ALL_TAIL_BOUND.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/A/REAL_TAIL_ESTIMATE_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/A/BASELINE_AND_ACTUAL_STATE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/A/NEW_CLAIM_VS_PRIORS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/A/FOLLOW_THROUGH_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/A/ATTEMPTS_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_112/topology_T017/authors/A/ACTUAL_LINEARIZATION_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multipole_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multipole_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multipole_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/N_circulation_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/research/native/third_pass/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/review_packet002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_105/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_105/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_105/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/PARAMETER_DEPENDENCY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_phase_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_058/phase048/native_phase_048/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/verification/M87_complete_killing_symmetry_and_finite_rigid_orbit_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v017_goal20_paired_complex_correction/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_phase_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_phase_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_058/phase048/native_phase_048/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_058/phase048/native_phase_048/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_058/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/verification/M88_exact_frequency_boundary_defect_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/research/native/first_pass/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_sources_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_sources_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_sources_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/review_packet002/DEFINITIONS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_089/phase083/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/input/frozen/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/verification/M89_distributional_finiteness_and_physical_ball_column_cayley_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_cylindrical_linear_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_045/phase034/native_phase_034/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_091/phase085/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_050/phase040/native_phase_040/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_050/phase040/native_phase_040/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_050/phase040/native_phase_040/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_050/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v014_goal20_secondary_bifurcation/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/review_packet002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_114/topology_T019/review_packet002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/verification/M90_complete_physical_geometry_and_traction_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/verification/M90_complete_physical_geometry_and_traction_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_015/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_074/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/ERRATA_AND_TOOL_HISTORY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_074/phase068/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v026_goal20_exact_phase_lift/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/AUDIT_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P2/ATTEMPTS_AND_LIMITS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_056/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_085/phase079/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_085/phase079/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_085/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/PROOF_OBLIGATION_LEDGER.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_091/phase085/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_091/phase085/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_031/native_phase_017/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_066/phase060/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_066/phase060/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_066/phase060/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_066/phase060/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_066/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_091/phase085/DEPENDENCY_COVERAGE_TABLE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_091/phase085/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_091/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_089/phase083/DEPENDENCY_COVERAGE_TABLE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_089/phase083/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_089/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_089/phase083/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_089/phase083/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_089/phase083/ERRATA_BEFORE_RETURN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_074/phase068/ERRATA_PREFLIGHT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/revision/CORRECTED_PROOF_MINIMAL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_074/phase068/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/revision/ERRATUM_1364.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/M44_actual_first_radiation_and_reflected_countertest/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P2/REMOTE_NODE_ADDENDUM_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/M49_log_radius_inverse_and_scope/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/M42_infinite_negative_phase_isolated_column/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_103/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_103/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_103/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_031/native_phase_017/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_031/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_049/phase039/native_phase_039/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_049/phase039/native_phase_039/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_049/phase039/native_phase_039/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_049/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_cylindrical_linear_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_cylindrical_linear_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_027/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_fiber_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_fiber_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_fiber_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P2/REMOTE_NODE_FOLLOWTHROUGH_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_027/native_phase_013/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v032_goal20_continuous_adjoint_gate/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_seed_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P2/ACTUAL_STEM_COLLAR_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_seed_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_seed_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_009/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multicenter_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multicenter_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multicenter_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_contact_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_074/phase068/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_074/phase068/ERRATA_FINAL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_074/phase068/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_074/phase068/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_027/native_phase_013/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_027/native_phase_013/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_004/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_004/S3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_004/S4.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_004/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_004/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P2/INDEPENDENT_START_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v009_polynomial_jet_radiation/sources/R026_v008_AUXILIARY_RESULT_original.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_003/S3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_003/S4.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_003/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_003/S1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_019/native_phase_003/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P2/P_MECHANISM_DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P2/TO_P1_MODEL_TEST_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_106/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_106/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_106/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_039/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/authors/A2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P1/ACTUAL_STEM_TEST_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_039/native_phase_025/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/N_kernel_complete_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/M45_actual_Bessel_symbols_and_reflected_bound/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/authors/C1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/authors/A1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_contact_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_contact_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/S2b.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v009_polynomial_jet_radiation/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_shell_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v029_goal20_coupled_field_tail/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P1/GEOMETRY_AND_FINITE_CORRECTION_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v033_goal20_final_continuous_checkpoint/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P1/ROOT_RESPONSE_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/P1/P_MECHANISM_DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v027_goal20_eventual_high_block/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_039/native_phase_025/S3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/ACTUAL_MULTIPLIER_COUNTERTEST_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_039/native_phase_025/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/FLUID_COLLAR_GAIN_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_039/native_phase_025/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/ACTUAL_STATE_AND_OPERATOR_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/SOURCE_CORE_FOLLOWTHROUGH_006.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/ATTEMPTS_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/SCOPE_AND_GAUGE_ADDENDUM_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/SEED_BOUND_REPAIR_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/authors/H/H_OPERATOR_DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/topology_T013/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v019_goal20_current_source_jacobian/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/M43_localized_actual_output_representation/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_047/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/M46_actual_contrast_and_all_first_velocities/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v019_goal20_current_source_jacobian/dependencies/WEB-B01-R026/v018_goal20_flux_bordered_step/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_081/phase075/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_081/phase075/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_081/phase075/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_081/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v011_source_compactification/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/C/004_ACTUAL_ENERGY_AND_RADIATION_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/C/011_BINDING_SCOPE_NOTE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/C/006_FINAL_SCOPE_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/C/003_ACTUAL_CHORD_GEOMETRY_PAYMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/C/005_NONLINEAR_SIGNED_PAYMENT_AND_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/C/007_VISIBLE_TASK_RECORD.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/C/001_EARLY_ACTUAL_PAIRING.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v026_goal20_oblique_head_reduction/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_047/phase037/native_phase_037/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_047/phase037/native_phase_037/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_047/phase037/native_phase_037/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/B/002_TWO_WIDTH_COMMUTATOR_RANGE_AND_FAILURE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/B/003_DIRECT_FULL_LAURENT_ESTIMATE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/B/001_FIRST_CALCULATION_AND_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/B/008_CLOSEOUT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/B/004_ACTUAL_F_COMPARISON_AND_FAILURE_BOUNDARY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v021_goal20_joint_material_step/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_102/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M25_physical_radiation_range_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_102/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_102/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/A/003_ACTUAL_SOURCE_STRESS_MOMENTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/A/002_JOINT_FIELD_DERIVATIVE_AND_RADIAL_PDE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/A/004_FORCED_REAL_GEOMETRY_AND_FAILURE_BOUNDARY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_119/topology_T024/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v008_adjoint_nonlinear_obstruction/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M25_physical_radiation_range_v3/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M25_physical_radiation_range_v3/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_056/phase046/native_phase_046/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_056/phase046/native_phase_046/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M24_two_monopoles_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v022_goal20_verified_joint_descent/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_shell_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_shell_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261010T193451Z/inputs/baseline/frozen_review/final_math_20261010T1801Z/literature/papers/Albicker_Griesmaier_2020_published.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261010T193451Z/inputs/baseline/frozen_review/final_math_20261010T1801Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M31_finite_complex_point_jets_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_041/phase028/native_phase_028/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_041/phase028/native_phase_028/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_041/phase028/native_phase_028/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/review_packet002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_045/phase034/native_phase_034/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/review_packet002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/review_packet002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/topology_T028/FINAL_REVIEW_DISPOSITION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_045/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v006_finite_multiplicity_radiation/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M27_complex_envelopes_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M27_complex_envelopes_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_038/native_phase_024/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M26_three_center_first_jet_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_038/native_phase_024/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_038/native_phase_024/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_038/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_022/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/N_global_structure_v2/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v028_goal20_quantitative_trace_tails/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_041/phase027/native_phase_027/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/003_PRIOR_ALERT_AND_FAILED_SHORTCUTS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/004_INTERNAL_SOURCE_REPAIR_GATE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/008_REAL_WALL_VARIATION_AND_SOURCE_RETURN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/005_B004_HOSTILE_CHECK_AND_NEAREST_PRIOR.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/006_EXACT_ATTAINED_SOURCE_SUPPORT_OBSTRUCTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/007_A003_ACTUAL_VOLUME_SOURCE_AND_FULL_TAIL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/009_CLOSEOUT_SCOPE_AND_ERRORS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/C/002_FULL_MOMENTS_AND_SHELL_TRANSFER.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_052/phase042/native_phase_042/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/M47_entire_curved_incident_actual_agreement/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C13_phase_chart_obstruction_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C13_phase_chart_obstruction_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C13_phase_chart_obstruction_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C13_phase_chart_obstruction_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/native_phase_031/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/native_phase_031/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/native_phase_031/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/N_global_structure_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_041/phase027/native_phase_027/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/ERRATA_AND_FINAL_QUALIFICATIONS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/001_ACTUAL_SOURCE_SUBSTITUTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/006_DIRECT_TEST_OF_A003_COMPLETE_SOURCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/008_A003_RANGE_BOUNDARY_AND_PRIOR_COMPARISON.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/009_READ_EXPOSURE_APPENDIX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/RESUME.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/002_READ_EXPOSURE_AND_RUNTIME.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/004_ALGEBRAIC_PHASE_OBSTRUCTION_DRAFT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/007_HOSTILE_SCOPE_TESTS_AND_UNRESTRICTED_GAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/005_RADIATION_PHASE_RIGIDITY_AND_GENERATOR_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/B/003_PHASE_ROUTE_REJECTION_AND_PRIOR.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_041/phase027/native_phase_027/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_041/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_022/native_phase_008/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_022/native_phase_008/S2b.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_022/native_phase_008/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_022/native_phase_008/S1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_022/native_phase_008/RESULT0.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_022/native_phase_008/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/005_EXACT_NORMAL_RETURN_CANCELLATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/008_POST_STEERING_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/010_ACTUAL_QUERIES_ERRORS_AND_RETURN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase032/native_phase_032/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase032/native_phase_032/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase032/native_phase_032/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/006_FAILURES_AND_B004_CHECK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/003_COMPLETE_SOURCE_GENERATOR.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/001_FIRST_EQUATION_AND_GAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/004_ALL_ORDER_SOURCE_AND_CAUCHY_TAILS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/authors/A/007_JOINT_REAL_WALL_SOURCE_GAIN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_121/topology_T026/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v002_reciprocal_symbol/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/authors/B2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/authors/C2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_084/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C2_multipoles_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M28_three_axial_monopoles_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v005_translation_radiation/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_028/native_phase_014/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_028/native_phase_014/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_028/native_phase_014/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_028/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v016_goal20_full_dirichlet_correction/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_052/phase042/native_phase_042/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_052/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_088/phase082/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_088/phase082/ERRATA_REQ2_ZERO_PARAMETER.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_088/phase082/SUBMITTED_PROOF_REQ3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_088/phase082/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_088/phase082/SUBMITTED_STATEMENT_REQ3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_088/phase082/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_088/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/verification/N_amplitude_complete_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_077/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_080/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v012_stable_tail_reconstruction/sources/R026_v011_MODAL_original.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v012_stable_tail_reconstruction/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/authors/B1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_077/phase071/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_077/phase071/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001/GEOMETRY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001/C033_COMPLETE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001/FORWARD_SETUP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001/PRIOR_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001/PACKAGING_STATUS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/C/LAURENT_DOMAIN_TEST_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/C/PHYSICAL_PHASE_AND_CORE_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/C/NEW_CLAIM_VS_PRIORS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/C/CURRENT_FINAL_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/C/SEED_RANK_STRUCTURE_TEST_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/C/AUTHOR_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/C/SEED_QUADRATIC_PAIRING_TEST_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_080/phase074/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_080/phase074/SUBMITTED_STATEMENT_REQ4.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_080/phase074/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_080/phase074/SUBMITTED_PROOF_REQ4.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v025_goal20_matched_head_assembly/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_025/native_phase_011/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_025/native_phase_011/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_025/native_phase_011/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_025/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_084/phase078/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_084/phase078/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_084/phase078/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_099/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_099/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_099/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/COMPLETE_REAL_CORE_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/SOURCE_SCOPE_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/SEED_DERIVATIVE_INTERFACE_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/SIGNED_SOURCE_PAIRING_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/SOURCE_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/RANK_CHORD_MAJORANT_FAILURE_006.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/CURRENT_FINAL_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/AUTHOR_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/RANK_ONE_SIGNED_TARGET_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/B/ACTUAL_SOURCE_TEST_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/review_packet002/REVIEW_PACKET.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/review_packet002/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_075/phase069/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_075/phase069/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_075/phase069/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_075/phase069/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_092/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_075/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/DEPENDENCIES_D.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/ENDPOINT_DETAIL_A.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/DEPENDENCY_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/EXACT_SEED_B.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/DEPENDENCIES_C.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/PROOF_B.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/PROOF_C.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/DEFINITIONS_AND_INTERFACES_B.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/PROOF_A.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/STATEMENT_D.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/PROOF_D.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/DEPENDENCIES_AND_DELTA_A.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/STATEMENT_A.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/STATEMENT_C.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v018_goal20_flux_bordered_step/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C2_multipoles_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C2_multipoles_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C2_multipoles_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/resume_bridge001/topology_T027/resume_bridge001/R1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/verification/M71_analytic_convex_eigenfunction_extension_countertest/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_092/phase086/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/A/FINAL_POINT_AND_SCOPE_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/A/ACTUAL_STATE_BUDGET_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/A/NONLINEAR_ANNULUS_BUDGET_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/A/AUTHOR_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_110/topology_T015/authors/A/ACTUAL_STATE_BUDGET_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_092/phase086/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_092/phase086/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_092/phase086/DEPENDENCY_COVERAGE_TABLE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_092/phase086/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/resume_bridge001/topology_T027/resume_bridge001/R2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v007_fixed_inner_radiation/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/resume_bridge001/topology_T027/resume_bridge001/SCOPE_QUALIFICATION_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M29_finite_real_monopoles_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008/research/native/recovery_001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/N_finite_envelopes_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/resume_bridge001/topology_T027/resume_bridge001/R3/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/verification/M73_exact_ATD_cone_identity_and_curvature_countertests/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M30_finite_real_point_jets_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_090/phase084/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/verification/M64_uniform_physical_hidden_separation_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v020_goal20_material_geometry_jacobian/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/resume_bridge001/topology_T027/resume_bridge001/CLAIM_DISPOSITION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v033_goal20_continuous_tail_closeout/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/resume_bridge001/topology_T027/resume_bridge001/P/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/resume_bridge001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/resume_bridge001/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C10_flat_family_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C10_flat_family_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C10_flat_family_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C10_flat_family_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v030_goal20_abel_normalized_high_block/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/verification/M63_smooth_two_exterior_countertest_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/verification/M72_exact_physical_force_free_detectable_satellite/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/verification/M26_three_center_first_jet_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v003_shadow_divisor/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_018/native_phase_002/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/16b48132594517fd2cd3d4f18fc67760993db118/research/WEB_B01_RELAY_20260913/HANDOFF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/verification/M70_full_class_distribution_kernel_and_atomic_physical_countertest/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/M9_countable_fiber_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/verification/M68_high_amplitude_two_moment_countertest_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C11_shape_size_v2/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C11_shape_size_v2/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C11_shape_size_v2/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C11_shape_size_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/research/native/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/verification/M65_two_disjoint_balls_backflow_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/research/native/crossing_helper/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_061/phase051/native_phase_051/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_005/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_061/phase051/native_phase_051/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_061/phase051/native_phase_051/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_061/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/verification/M67_spherical_single_image_countertest_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_096/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_096/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_096/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/verification/M69_ellipsoid_global_extension_and_physical_exclusion/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/verification/M69_ellipsoid_global_extension_and_physical_exclusion/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_012/verification/M70_full_class_distribution_kernel_and_atomic_physical_countertest/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/verification/M66_universal_satellite_backflow_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/reviews/R1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_090/phase084/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/PRIOR_ART_DELTA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/research/native/postcomparison/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C12_phase_geometry_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/REVISION_FROM001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C12_phase_geometry_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C12_phase_geometry_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C12_phase_geometry_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_011/research/native/first_pass/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/reviews/R2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/certificate.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/DIFF_AND_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_018/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/N4_physical_atomic_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_090/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/certificate.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C6_plane_range_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C6_plane_range_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C6_plane_range_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C6_plane_range_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_018/native_phase_001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_018/ORIGINAL_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/certificate.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/CO1_MARGIN_CONTINUITY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/certificate.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/M9_countable_fiber_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/research/native/physical_atomic_v1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/M12_rotational_node_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/research/native/selfadjoint_operator_strong_v1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/M13_zero_domain_stability_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/review_packet002/GEOMETRY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/review_packet002/FAILED_RUN001_REPAIR.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/review_packet002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/review_packet002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/review_packet002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/review_packet002/TASK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_021/native_phase_006/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_021/native_phase_006/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/M11_physical_sound_soft_vortex_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_021/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/N3_minimal_operator_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_021/native_phase_007/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_021/native_phase_007/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/reviews/R1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/N1_layer_sign_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/HOSTILE_COUNTERMECHANISM.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/HADAMARD_FESHBACH_SURJECTIVITY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/DEPENDENCY_GRAPH.mmd
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/BASE_TOROIDAL_SEED.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/SYMMETRY_NEUTRALITY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/MASTER_DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/ANALYTIC_IFT_AND_SPECTRAL_GAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/research/native/layer_sign_v1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/reviews/R2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/ROOT_COLD_REVIEW_SYNTHESIS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/N5_complex_self_energy_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/N2_time_reversal_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/S3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/resp1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/resp5.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/S4.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/S5.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/P5.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_098/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_098/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_098/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/baseline_controller/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/research/native/selfadjoint_operator/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_076/phase070/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_076/phase070/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_076/phase070/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_076/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/research/native/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/verification/M10_exposed_cluster_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/M40_completed_channels_and_endpoint_contrast/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/M37_exact_completed_output_transfer/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M76_imaginary_translation_energy_and_multiple_eigenvalue_countertest/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/verification/M8_pair_circulation_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/authors/C/ACTUAL_INVERSE_ORDER_COUNTERTEST_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_035/native_phase_021/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_035/native_phase_021/S3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_035/native_phase_021/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_035/native_phase_021/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_035/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C4_angles_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C4_angles_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C4_angles_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C4_angles_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/research/native/layer_sign_strong_v1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_040/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_003/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_040/native_phase_026/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_040/native_phase_026/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_040/native_phase_026/S1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_040/native_phase_026/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/research/native/rotation_helper/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_055/phase045/native_phase_045/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_055/phase045/native_phase_045/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_055/phase045/native_phase_045/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_055/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/research/native/stress_helper/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/research/native/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_036/native_phase_022/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_036/native_phase_022/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_036/native_phase_022/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/M41_C3_nonsymmetric_circulating_cell/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_036/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/M39_actual_second_order_far_field_equivalence/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/M38_actual_N_enclosures_and_Mellin/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/M36_complete_paired_block_two_jet/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C5_range_index_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C5_range_index_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C5_range_index_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C5_range_index_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/N_scale_identity_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M76_v2_general_v_repaired_complete_energy_countertest/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/DEP_C090_C091.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/CLAIM_DIFFERENCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/PROOF_F_MAIN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/PROOF_F_RAW_NORMAL_SOURCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/PROOF_F_COST_AND_LOCAL_FIELD.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/STATEMENT_SUPPLEMENT_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/DEP_COMPLETE_FLUX_RECIPROCITY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/DEP_FULL_SPHERE_SPACES_AND_FORWARD.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/PROOF_S_SOURCE_CHAIN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/READ_ORDER_AND_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/N_physical_variations_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_007/verification/N_physical_variations_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/PROOF_S_MOMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_078/phase072/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_078/phase072/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_078/phase072/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/C/002_STRONG_RECOVERY_AND_LEGAL_STEP_BUDGET.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_078/phase072/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/C/004_B003_ACTUAL_THRESHOLD_COMPARISON.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_candidate002/PROOF_F_SETUP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/C/001_ACTUAL_TRIAL_AND_FIRST_CALCULATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_078/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/C/003_CURRENT_RECOVERY_SEED_PRECONDITIONER_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/authors/C/SECTION_RESIDUAL_CORRECTION_BOUNDARY_006.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/authors/C/ANGULAR_TRACE_ANALYTICITY_ADDENDUM_008.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_109/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_109/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_109/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_065/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M77_physical_wall_compatibility_and_rotational_spectral_tests/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_A/shape_moment_author_S3/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/ROOT_COLD_REVIEW_SYNTHESIS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_030/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_A/second_author/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M74_positive_order_equatorial_actual_obstacle_kernel/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_065/phase059/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_065/phase059/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_065/phase059/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_065/phase059/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/B/005_GENERATED_SOURCE_CORRELATION_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M79_all_tangent_classification_and_invariant_second_order_range/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/B/002_INTERFACE_TO_A_AND_LEAD.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_A/third_author/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/B/001_INITIAL_SIGN_CALCULATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/B/004_SOURCE_CORRELATION_AND_COST_COMPARISON.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/B/003_CURRENT_COLUMNS_SEED_HIGH_TRIAL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/B/ATTEMPTS_AND_FAILURES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_030/native_phase_016/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_030/native_phase_016/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M81_quadratic_graph_distributions_and_physical_bridge/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/A/002_CURRENT_ENDPOINT_LOAD_SEED_ACTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/A/005_FULL_COST_COMPARISON.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/A/003_STABLE_PHYSICAL_FIELD_AND_CORRELATED_BOUND.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_118/topology_T023/authors/A/004_FAILED_FIELD_ACTIONS_AND_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_068/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M82_exact_saddle_affine_classification_and_whole_wall_exclusion/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_D/profile_author_S4/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M83_quadratic_vertical_waves_have_no_bounded_zero_wall/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_053/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_D/second_author/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M75_exact_physical_nodal_ring_and_recurrent_current/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C3_countable_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_D/fresnel_author_S2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_024/native_phase_010/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_024/native_phase_010/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_024/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M80_oneway_trace_and_finite_jet_cost/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_068/phase062/continuation_003/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_068/phase062/continuation_003/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_068/phase062/continuation_003/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_068/phase062/continuation_003/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_053/phase043/native_phase_043/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/verification/M7_dirichlet_screen_sign_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_053/phase043/native_phase_043/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/verification/M78_complete_second_order_range_and_full_load_bound/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C9_formal_jets_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C9_formal_jets_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C9_formal_jets_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C9_formal_jets_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_100/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_100/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_100/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/MATHEMATICAL_PROGRESS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/verification/M5_screen_monodromy_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C3_countable_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C3_countable_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C3_countable_v1/post_verification_hashes.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/authors/B/PRECISION_ADDENDUM_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/authors/B/FINAL_SCOPE_ADDENDUM_006.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/authors/B/LOCAL_SECTION_TRANSVERSE_LIFT_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_reviews/R1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/verification/M6_optical_green_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/packet001/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/packet001/COLLAR_LEMMA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/packet001/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/packet001/SOURCE_BINDINGS.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/review_packet001/P4_HANKEL_AND_OUTGOING.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/packet001/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/packet001/REPRODUCTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/review_packet001/P3_UNIFORM_ASYMPTOTIC.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/review_packet001/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_reviews/R2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/review_packet001/CLAIM_DIFFERENCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/review_packet001/P2_COMPLETE_WALL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/review_packet001/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/review_packet001/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/verification/M4_trace_count_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/phase061/continuation_002/SUBMITTED_PROOF_2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/phase061/continuation_002/SUBMITTED_STATEMENT_2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/phase061/continuation_002/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/phase061/continuation_002/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/final_reviews/R4/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/verification/M7_green_realization_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/phase061/continuation_003/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/verification001/ACTUAL_CALL_BINDING.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/verification/M8_three_independence_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/phase061/continuation_003/ERRATA.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/verification001/ACTUAL_RETURN.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/phase061/continuation_003/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/phase061/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_124/CB_NEXT_02/topology_T029/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_124/CB_NEXT_02/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_124/CB_NEXT_02/topology_T029/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M98_complete_complex_mixed_foundations_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/M1_finite_multipole_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/M1_finite_multipole_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_B/static_author_S5/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/reviews/R1/REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_124/CB_NEXT_02/topology_T029/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M94_complete_shell/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_B/second_author/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/M2_finite_fiber_v2/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/M2_finite_fiber_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_111/topology_T016/reviews/R2/REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_124/CB_NEXT_02/topology_T029/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M101_complete_first_radiation_reduction_and_endpoint_obstructions_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/DEPENDENCY_GRAPH.mmd
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/research/native/geometry_audit/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/directional_decay_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/ACTUAL_SOURCE_COST_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/FAILED_PATHS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/DRAFT_001_ANCHOR_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/PHASE_TUBE_STRESS_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/directional_decay_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/CHECKLIST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_C/second_author/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/RETHLAS_REUSE_MAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/route_C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/research/native/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/topology_T033/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_128/CB_7H_01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/ERRATA_008.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/RESULT_REPAIRED_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/SECANT_ADDITIONS_006.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/FAILED_PATHS_REPAIR_ADDENDUM.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/SECANT_SOURCE_AND_LEGAL_TUBE_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/MIXED_CORRECTION_AND_BUDGET_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/INTEGRATION_009.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/C/SECANT_REPAIRED_007.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M102_complete_explicit_source_borel_and_strong_mellin_countertests_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/research/native/compactness_route/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/M2_finite_fiber_v1_unsubmitted/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/M2_finite_fiber_v1_unsubmitted/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/evidence/STOP_CONFIRMED.REDACTED.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/CHECKSUMS.sha256
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_037/native_phase_023/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_037/native_phase_023/S3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_037/native_phase_023/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_037/native_phase_023/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M105R_complete_all_m_kernel_and_conditional_affine_branch_endpoint_repair_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_037/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/phase063/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/research/native/physical_branch_attack/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M100_complete_forced_amplitude_spectral_endpoint_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M96R_complete_tail_bytes_v2/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_002/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/M3_hidden_interface_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/verification/M3_hidden_interface_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_082/phase076/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_082/phase076/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_082/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M97R_complete_tail_source_signed_transform_v3/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M91_geometric_boundary/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/DRAFT_002_FINITE_SOURCE_SECANT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/RESULT_REPAIRED_011.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/DRAFT_004_WHOLE_FINITE_RETURN_AND_SCALE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/REPAIR_GATE_008.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/ERRATA_REPAIR_010.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/FAILED_PATHS_QUALIFICATION_014.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/DOMAIN_QUALIFICATION_013.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/DERIVATION_REPAIRED_009.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/DRAFT_003_SECANT_CURVATURE_RETURN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/FAILED_PATHS_REPAIR_011.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/COMMAND_OUTPUT_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/DRAFT_001_SIGNED_CALIBRATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/FAILED_PATHS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/B/RESULT_FINAL_014.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/FINAL_FACT_SEARCH.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/PROBLEM_SNAPSHOT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/03_ADVERSE_TESTS_DRAFT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/04_INTERIOR_AND_FARFIELD_DRAFT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/COMPLETE_PROOFS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/DISCOVERY_INITIAL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/02_COMPARISON_CHAMBER_DRAFT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/PHASE_VERDICT_V1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/01_PHASE_RIGIDITY_DRAFT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/PHASE_SUBMISSION_V1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/PHASE_SUBMISSION_RETRY.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/RUN_RECEIPT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/PHASE_VERDICT_RETRY.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/SOURCES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_017/native_phase_002/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_017/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/phase063/continuation_002/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/phase063/continuation_002/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M92_physical_critical_circle/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M93_physical_phase/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_017/native_phase_001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/ATTACK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/resp1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/C.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/N.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M99_complete_mellin_borel_extensions_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/RESULT_007.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/candidate_002/native_verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M104_complete_actual_quadratic_qtail_exclusion_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_016/verification/M103_finite_single_center_multipole_zero_wall_exclusion_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_079/phase073/SUBMITTED_PROOF_REQ3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_079/phase073/SUBMITTED_STATEMENT_REQ3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_079/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/phase044/native_phase_044/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/phase044/native_phase_044/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/phase044/native_phase_044/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_057/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/ROTATED_PREDICTOR_TUBE_004.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/DERIVATION_001_EARLY.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/SCOPE_CORRECTION_AND_FORWARD_PAYMENT_007.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/FAILED_PATHS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/TUBE_GUARDS_REFINEMENT_005.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/A007_RECEIVED_STEERING.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/DERIVATION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/OLD_SMALLNESS_FINAL_TEST_006.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/PHYSICAL_JETS_003.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/authors/A/WIDTH_TRANSFER_COUNTERTEST_002.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/review_packet002/DIFF_AND_SCOPE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/review_packet002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/review_packet002/DEFINITIONS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/review_packet002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_115/topology_T020/review_packet002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/candidate_002/SCOPED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/candidate_002/SCOPED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/candidate_002/native_receipt.REDACTED.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_060/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/phase063/continuation_003/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/phase063/continuation_003/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/phase063/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/phase063/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_069/phase063/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_026/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/SUBMITTED_STATEMENT_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/SUBMITTED_PROOF_REQ1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/ROOT_COLD_REVIEW_SYNTHESIS.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_057/phase047/native_phase_047/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_057/phase047/native_phase_047/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_072/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/continuation_016/PHASE_CURRENT_ATTACK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_072/phase066/SUBMITTED_PROOF_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_060/phase050/native_phase_050/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_073/phase067/SUBMITTED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/candidate_001/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_072/phase066/SUBMITTED_STATEMENT_REQ2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/candidate_001/SCOPED_STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_073/phase067/SUBMITTED_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_060/phase050/native_phase_050/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/candidate_001/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/PROVENANCE.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_073/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/N_circulation_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/N_circulation_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/N_circulation_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/M11_physical_sound_soft_vortex_v1/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_026/native_phase_012/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_026/native_phase_012/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_026/native_phase_012/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/M11_physical_sound_soft_vortex_v1/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/M11_physical_sound_soft_vortex_v1/proof.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/CLAIM_DIFFERENCE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/reviews/R1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/reviews/R2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/VERIFICATION_INDEX.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/PROBLEM.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ROUTES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/CHECKSUMS.sha256
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/verification/M62_exact_analytic_two_boundaries_zero_global_radius/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/results/max2/planar_v3_submit_response_20261010.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/reviews/final_A_20261010T1801Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/authors/C/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/inputs/materials/task_packet/RESEARCH_REVIEW.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/results/max2/orthogonal_v2_submit_response_20261010.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/verification/M61_visible_contact_rigidity_for_physical_equal_data/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/authors/B/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/verification/M58_analytic_realization_of_all_canonical_annular_jets/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/results/max2/unmatched_third_angle_submit_response_v2.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/project/delivery/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/verification/M59_analytic_Cauchy_range_and_parameter_dichotomy/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/inputs/materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/PROOF_C.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/authors/A/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/inputs/materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/DEFINITIONS_AND_INTERFACES_B.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/inputs/materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120/topology_T025/review_packet005/PROOF_D.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/reviews/RUNTIME_METRIC_READING_NOTE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/ACTUAL_TEST.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/reviews/DETECTOR_READING_NOTE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/reviews/RESOLUTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/reviews/final_B_20261010T1801Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/inputs/materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/priors/C088_R2_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/control_notes/HELPER_CAPACITY_20261010T1637Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/results/max/SYMMETRY_SOURCE_SUBMIT_RESPONSE.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/inputs/final_review_B_20261010T1801Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/results/max/CONDITIONAL_POSITIVITY_SUBMIT_RESPONSE.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/results/max/N_FINITE_CODIMENSION_SUBMIT_RESPONSE_v1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T161410Z_80f3d2e30e4b/log.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/NET.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T161410Z_80f3d2e30e4b/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/standard_sources_20261010T1701Z/results/main/4438cebb4584682f_EXTERNAL_SOURCE_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T170135Z_33a020c37140/log.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/standard_sources_20261010T1701Z/results/main/b94bf5a4f5a56f58_EXTERNAL_SOURCE_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T170135Z_33a020c37140/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/DEPS.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T172623Z_a86f8bd5cf92/log.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/ACCEPT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/req3.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/RESUME3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/oldcheck.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/P3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/INTEGRITY.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/RESUME2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/resp3.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/req2.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/P2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/src.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/S2.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/resp2.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/RESUME.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/FAIL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/NEXT_ACTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/req1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/check.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/RESEARCH_MAP.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/P.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/REPAIR.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/S3.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/resp1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/native_phase_005/S.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/DEPENDENCY_GRAPH.mmd
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T170901Z_0aa686154c6e/log.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/control_notes/FINAL_REVIEW_ACTORS.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/control_notes/final_review_B_header_20261010T1803Z.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/control_notes/final_review_A_header_20261010T1803Z.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/control_notes/NATIVE_HELPER_EXCEPTIONS.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/control_notes/HELPER_MCP_SELECTOR_20261010T1653Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ENVIRONMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/inputs/final_review_A_20261010T1801Z.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/verification/M60_highest_azimuthal_reduction_and_outgoing_countertest/statement.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/reviewers/R1/scope_repair001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/reviewers/R1/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/inputs/task_packet/TASK.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/ISSUE_REPORT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/LEAD_DEPENDENCY_AUDIT_001.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T170901Z_0aa686154c6e/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T162059Z_3da47c62b032/log.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T162059Z_3da47c62b032/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/fact_snapshots/2abf707933a28273.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/CHECKSUMS.sha256
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/fact_snapshots/b94bf5a4f5a56f58.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/OPS_COMPLETION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/fact_snapshots/e134fee5ad2d6fa8.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/STATE_DELTA.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/fact_snapshots/4438cebb4584682f.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/fact_snapshots/9f9202935386ed39.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/fact_snapshots/f240adcc527d81d1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/SCOPE_DIFF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/INPUT_SCOPE_CORRECTION.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/DEPENDENCIES.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/reviewers/R2/scope_repair001/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/reviewers/R2/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/REVIEW_PROTOCOL.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/README.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T175122Z_a42f7ed13658/verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/packet001/OLD_THRESHOLD_BINDING_PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/verifier/runs/20261010T175122Z_a42f7ed13658/log.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/research/native/second_pass/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/fact-mechanical-audit.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/results/main/4438cebb4584682f_EXTERNAL_SOURCE_AUDIT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/research/native/first_pass/RESULT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/literature/papers/Albicker_Griesmaier_2020_published.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/REVIEW_COVERAGE.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/packet001/modules/C001_FIXED_OUTPUT_GREEN_GAIN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/packet001/modules/B002_COMPLETE_QUADRATIC_K.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/packet001/modules/A003_RIGOROUS_LINEAR_ALL_ROOT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/packet001/modules/C002_COMPLETE_CUBIC_QUARTIC_GAIN.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/f240adcc527d81d1/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/f240adcc527d81d1/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/results/max2/unmatched_third_angle_external_refs_v1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/results/max2/unmatched_third_angle_source_register_v1.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/results/max2/PDE_SOURCE_ADDENDUM_20261010.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/runtime-final-readback.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/remote-payload-readback.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/ACTOR_STDOUT_PROVENANCE.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/observed-model-capacity-final.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/after-full-stop-recheck.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/first-independent-review-readback.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/b94bf5a4f5a56f58/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/b94bf5a4f5a56f58/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/2abf707933a28273/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/2abf707933a28273/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/watchdog-boundary-adjustment.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/STOPPED.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/native-goal-after-payload-readback.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/stage_control.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/native-goal-pause.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/runtime-cli-observation.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/native-goal-api-preflight.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/final-review-session-provenance-initial.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/builtin-agent-control-audit.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/native-api-protocol/v2/ThreadGoalStatus.ts
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/staged-payload-verification.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/actual-actor-runtime-settings.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/native-goal-post-stop.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/payload-push.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/native-api-protocol/v2/ThreadGoalSetParams.ts
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/post-payload-runtime-recheck.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/4438cebb4584682f/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/4438cebb4584682f/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/native_goal_control.py
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/9f9202935386ed39/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/9f9202935386ed39/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/goal-sqlite-paused-readback.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/fact-readbacks/4438cebb4584682f.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/e134fee5ad2d6fa8/STATEMENT.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/frozen_review/final_math_20261010T1801Z/mathematics/e134fee5ad2d6fa8/PROOF.md
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/fact-readbacks/2abf707933a28273.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/fact-readbacks/e134fee5ad2d6fa8.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/fact-readbacks/b94bf5a4f5a56f58.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/fact-readbacks/9f9202935386ed39.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/fact-readbacks/f240adcc527d81d1.json
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/ops/installed-reference/keep-mains.sh

exec
/bin/bash -lc "rg -n -A 28 -B 5 'A\\.3\\.|A\\.4\\.|right inverse|A\\.27' /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
9021-derivatives of fi of order m are in C 0,µ (Rd−1 ), then we will say that D is of
9022-class C m,µ (or that ∂D is C m,µ , for short). We will say that ∂D is C ∞ if
9023-∂D is C m for every m ∈ N.
9024-   The following theorem (McLean 2000, Theorem 3.30) connects the Sobolev
9025-spaces that we introduced in the previous subsection.
9026:Theorem A.3. If D ⊂ Rd is a Lipschitz open set, then W2n (D) = H n (D)
9027-for n ∈ N0 .
9028-                   High-frequency acoustic scattering                       275
9029-
9030:A.3. Sobolev spaces on the boundary and trace operators
9031-We will need to work with Sobolev spaces on the boundary of Lipschitz open
9032-sets. Let us consider ﬁrst the case when f : Rd−1 → R is in C 0,1 (Rd−1 ) =
9033-W 1,∞ (Rd−1 ) and D = {(x , xd ) ⊂ Rd : x ∈ Rd−1 , xd > f (x )} (we say that
9034-D is a Lipschitz hypograph in this case), and let Γ = ∂D = {(x , f (x )) :
9035-x ∈ Rd−1 }. In the obvious way, we say that ΓS = {(x , f (x )) : x ∈ S} ⊂ Γ
9036-is measurable if S ⊂ Rd−1 is Lebesgue-measurable, and deﬁne a surface
9037-measure ds and surface integrals of functions φ ∈ L1 (Γ) that are Lebesgue-
9038-integrable with respect to this surface measure, by
9039-                                             !
9040-                φ ds :=       φ((x , f (x ))) 1 + |∇f (x )|2 dx .     (A.9)
9041-               Γ            Rd−1
9042-
9043-In the natural way, Lp (Γ) is deﬁned to be the set of those measurable φ :
9044-Γ → C for which Γ |φ|p ds < ∞, with φLp (Γ) = ( Γ |φ|p ds)1/p , for 1 ≤
9045-p < ∞. L∞ (Γ) is the set of essentially bounded functions, with φL∞ (Γ) :=
9046-ess supx∈Γ |φ(x)|. We note that, with respect to the surface measure, for
9047-almost every x ∈ Γ, there exists a unit normal n(x) to Γ, given by
9048-                                     (−∇f (x ), 1)
9049-                             n(x) = !                 .                  (A.10)
9050-                                      1 + |∇f (x )|2
9051-  For every ψ ∈ L2 (Γ) deﬁne ψf ∈ L2 (Rd−1 ) by
9052-                     ψf (x ) = ψ((x , f (x ))),    x ∈ Rd−1 .
9053-            ∞ (D) deﬁne φ = γu ∈ C ∞ (Γ) ∩ L2 (Γ), the trace of u, by
9054-For u ∈ Ccomp
9055-γu = u|Γ . Note that φf ∈ W21 (Rd−1 ) = H 1 (Rd−1 ) since, for almost all
9056-x ∈ Rd−1 , namely all x for which ∇f (x ) exists, it holds that
9057-                                                  ∂u(x)
9058-                      ∇φf (x ) = ∇x u(x) +            ∇f (x ),        (A.11)
--
9266-(A.16) is again an equivalent norm on H 1 (Γ) and ∇Γ : H 1 (Γ) → (L2 (Γ))d
9267-a bounded operator. The normal derivative operator ∂n is extended to the
9268-general Lipschitz case, as a bounded operator H 2 (D) → L2 (Γ) through
9269-(A.18), and (A.19) holds. The trace operator γ : H s (D) → H s−1/2 (Γ) re-
9270-mains a bounded operator in the general Lipschitz case for 1/2 < s < 3/2
9271:(i.e., (A.17) holds for u ∈ H s (D)), and has a continuous right inverse for
9272-1/2 < s ≤ 1: in particular there exists a bounded linear operator
9273-                             γ † : H 1/2 (Γ) → H 1 (D)
9274-such that γγ † φ = φ, φ ∈ H 1/2 (Γ) (McLean 2000, Theorem 3.37). It follows
9275-from (A.7) that, for 1 ≤ p ≤ 2, Lp (Γ) ⊂ H s (Γ), for s < −θ(d − 1), where θ
9276-280       S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence
9277-
9278-is given by (A.6), and that, for some constant C > 0 depending only on p,
9279-s, and Γ,
9280-                    φH s (Γ) ≤ CφLp (Γ) , φ ∈ Lp (Γ).         (A.25)
9281-For example, this inequality holds for 2(d − 1)/d < p ≤ 2 if s = −1/2.
9282-  An essential tool throughout is the following version of the divergence
9283-theorem (e.g., McLean 2000, Theorem 3.34).
9284:Theorem A.4. (Divergence theorem) If D is a Lipschitz open set and
9285-      ∞ (D))d then
9286-F ∈ (Ccomp
9287-                               
9288-                     ∇ · F dx =   n · γF ds,
9289-                          D              Γ
9290-where n is the unit normal outwards from D.
9291-  An important consequence of the divergence theorem, of the density of
9292-  ∞ (D) in H s (D), and of the continuity of the trace and normal derivative
9293-Ccomp
9294-operators, is Green’s ﬁrst identity:
9295-                                  
9296-    ∇u · ∇v̄ dx = −     v̄ ∆u dx + γv̄ ∂n u ds, u ∈ H 2 (D), v ∈ H 1 (D).
9297-  D                   D              Γ
9298-                                                                     (A.26)
9299-   For every Lipschitz open set D ⊂ Rd , let H 1 (D; ∆) denote the set of
9300-v ∈ H 2 (D) = W21 (D) such that ∆v ∈ L2 (D) exists in a weak sense, that is,
9301-there exists w ∈ L2 (D) such that D wu dx = D v∆u dx, for all u ∈ C0∞ (D),
9302-in which case we deﬁne ∆v := w. H 1 (D; ∆) is a Hilbert space with the inner
9303-product
9304-                                 
9305-                                   
9306-              (u, v)H 1 (D;∆) :=     ∆u ∆v̄ + ∇u · ∇v̄ + u v̄ dx.
9307-                                D
9308-A standard result (Theorem 3.40 in McLean 2000) is that C0∞ (D) is dense
9309-in H01 (D) := {u ∈ H 1 (D) : γu = 0}. This, together with (A.26) and the
9310-weak deﬁnition of ∆v, imply the following version of Green’s ﬁrst identity:
9311-                       
9312:        ∇u · ∇v̄ dx = −   v̄ ∆u dx, u ∈ H 1 (D; ∆), v ∈ H01 (D).    (A.27)
9313-      D                   D
9314-   In the case that D is Lipschitz, the above formula (A.26) provides a means
9315-of extending the deﬁnition of ∂n to a bounded operator ∂n : H 1 (D; ∆) →
9316-H −1/2 (Γ). Recalling that H −1/2 (Γ) is a realization of the dual space of
9317-H 1/2 (Γ) and recalling the isomorphism φ → φ∗ which takes H −1/2 (Γ) to
9318-(H 1/2 (Γ))∗ , one deﬁnes φ = ∂n u ∈ H −1/2 (Γ), for every u ∈ H 1 (D; ∆), and
9319-an associated φ∗ ∈ (H 1/2 (Γ))∗ , by
9320-                          
9321-                  ∗
9322-                             
9323-     φ, ψΓ = φ (ψ) :=       ∇u · ∇v̄ + v̄ ∆u dx, ψ ∈ H 1/2 (Γ),       (A.28)
9324-                          D
9325-
9326-where v := γ † ψ ∈ H 1 (D) satisﬁes γv = ψ. We will use the deﬁnition (A.28)
9327-                 High-frequency acoustic scattering                          281
9328-
9329-of ∂n u ∈ H −1/2 (Γ) particularly with ψ = γw, for some w ∈ H 1 (D), when
9330-v = γ † γw on the right-hand side of this equation. In general γ † γw = w, but
9331:w − γ † γw ∈ H01 (D) so that it follows from the deﬁnition (A.28) and (A.27)
9332-that
9333-                  
9334-                     
9335-   ∂n u, γwΓ =       ∇u · ∇w̄ + w̄ ∆u dx, u ∈ H 1 (D; ∆), w ∈ H 1 (D),
9336-                   D
9337-                                                                       (A.29)
9338-another version of Green’s ﬁrst identity. When u ∈ H 2 (D) ⊂ H 1 (D; ∆),
9339-it follows, comparing (A.26) and (A.29), that the two deﬁnitions we have
9340-made for ∂n u coincide.
9341-   The following regularity theorem (see McLean 2000, Theorem 4.24, or
9342-Nečas 1967) will be very useful in this article. This result is proved using
9343-Rellich-identity-type arguments, of the sort that are central to many of our
9344-results in Section 5.
9345-
9346-Theorem A.5. Suppose D is a Lipschitz open set and u ∈ H 1 (D; ∆).
9347-Then ∂n u ∈ L2 (Γ) if and only if γu ∈ H 1 (Γ). Further, if ∂n u ∈ L2 (Γ) then,
9348-for some C > 0 depending only on Γ,
9349-                                 
9350-                 γuH 1 (Γ) ≤ C ∂n uL2 (Γ) + uH 1 (D;∆)
9351-and
9352-                                 
9353-                 ∂n uL2 (Γ) ≤ C γuH 1 (Γ) + uH 1 (D;∆) .
9354-
9355-   As an important application of this theorem, note that ∂n u ∈ L2 (Γ) if
9356-u ∈ H 1 (D, ∆) and γu = 0.
9357-   Roughly speaking, for u ∈ H 1 (D), γu is the value of u on Γ and, for
9358-u ∈ H 1 (D; ∆), ∂n u is the value of ∂n∂u
9359-                                           on Γ: these statements are true
--
9376-H −1/2 (Γ), deﬁned by γu = γ(uv) and ∂n u = ∂n (uv), where v is an arbitrary
9377-      ∞ (D) with v = 1 in a neighbourhood of Γ.
9378-v ∈ Ccomp
9379-282     S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence
9380-
9381:A.4. Maximal functions
9382-The Sobolev spaces and trace operators introduced in the subsections above
9383-provide powerful and widely used tools to formulate and study elliptic
9384-boundary value problems in Lipschitz domains. Indeed, we use these tools
9385-for precisely this purpose in Section 2. But, to develop some of our key theo-
9386-retical results, we need to supplement these methods with results associated
9387-with the study, in the harmonic analysis community, of Calderón–Zygmund
9388-operators and singular integral operators on the boundaries of Lipschitz
9389-domains.
9390-  These additional results provide other beneﬁts which we brieﬂy exhibit.
9391-In particular they enable us deﬁne a sense in which the trace operator γ,
9392-deﬁned as a mapping from H s (D) to H s−1/2 (Γ), for 1/2 < s < 3/2, can
9393-be extended to the limiting values s = 1/2, 3/2, provided that we restrict
9394-the domain of the operator to a subspace of H s (D). They also enable us
9395-to explain in what sense ∂n u, for u ∈ H 1 (D; ∆), is connected to limiting
9396-values of n(y) · ∇u(x) as x ∈ D approaches y ∈ Γ.
9397-  Key notions that we will need are those of non-tangential convergence
9398-and non-tangential maximal functions. Let D be a Lipschitz open set with
9399-boundary Γ. Given x ∈ Γ, we call the set Θ(x) a non-tangential approach
9400-set (to x from D) if Θ(x) ⊂ D, Θ(x) ∩ Γ = {x}, and, for some constant
9401-C > 1,
9402-                     |x − y| ≤ Cdist(y, Γ),    y ∈ Θ(x).                (A.32)
9403-Now suppose that we are given families specifying the Lipschitz open set
9404-as in Deﬁnition A.2, in particular an open cover {Wi } and an associated
9405-family of rigid motions {ri }. We choose {ri }, as we note we are able to do
9406-immediately below the deﬁnition, to be a family of pure rotations. Further,
9407-suppose that we are given a partition of unity {χi } subordinate to this open
9408-cover, as deﬁned before equation (A.22). We will call a family {Θ(x) : x ∈ Γ}
9409-of non-tangential approach sets suﬃcient (with respect to these families

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c68073fc51f7c17921492381243cf10f65691a81
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated intermediate proposition. Sections 0–8 were checked sequentially using text-only reasoning. The mathematical hypotheses and operative notation are self-contained. Fact ccec61f8b1a236b2 has matching hypotheses and supplies the claimed Green representation, continuation, shape derivatives, rigid directions, and shell regularity; its statement contains no prohibited unproved narrowing premise. No P1, P3, P5, or P6 violation was found.\n\nThe external algebraic inputs were queried through arXiv theorem search and then checked in the primary text: Malgrange's real analytic and formal rings, Corollaries III.3.6–3.7, and Theorem III.3.9 match the division, preparation, and factorization assertions used here. [Malgrange, Chapter III](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf). Hunter's Theorems 2.7, 2.9, and 2.10 support the harmonic derivative estimates and analyticity, including the stated weaker constant. [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf). The CWGLS2012 correction to Appendix A.3, pp.279–281, was also confirmed in the archived primary text.\n\nSections 1–2 justify outer-wall analyticity without assuming it. The one-variable root argument handles branch switching, and the Baire and polynomial-coefficient bounds yield a convergent multivariable Taylor series; linewise continuation identifies it with the smooth graph. The fixed plane and Cauchy continuation ensure that Re(r) has a nonzero germ everywhere. The Rolle–Fubini argument proves the measure-zero assertion. Harmonic lifting supplies uniform complex neighborhoods and bounds for the complete separated source kernel, including its inner-wall derivatives.\n\nSections 3–5 correctly construct the bounded contour quotient operator and identify its compatibility kernel with the complete smooth-lifting domain. Formal division uniqueness justifies analytic regularity of smooth quotients, closedness of that domain, and compactness of the matching-speed map. The separate L2 lifting criterion uses only almost-everywhere division. The finite-jet recursion constructs a single consistent formal quotient, and analytic division proves sufficiency on the fixed finite cover. The real source moments retain q inside each real functional. Factoriality yields the primitive-divisor description without a Bezout assumption; nested contour divisions give the stated remainder operators and bounded Taylor moments. The smooth and L2 phase-kernel quantifiers remain correctly distinct.\n\nSection 6 proves the Green radiation identity with the FF4 constant k/(16 pi^2) and the stated conjugations. Smoothness of Im(G) across the diagonal permits pairing with arbitrary surface distributions. For proper closed support, the geometric argument establishes connectedness of its fluid complement. Zero radiation would then force the potential to be surface-supported, whereas its highest normal delta derivative cannot produce a source of normal order zero. This proves strict positivity, including for distributions on the zero set of r, without assuming finite energy or forming singular self-products. The backward angular zero follows from the complete zero trace of U.\n\nSections 7–8 retain every shell eigenmode and have the correct boundary signs. Their zero extensions produce nonradiating Green densities, so adding these densities cannot cancel the radiation of the specified nonzero singular probes. The translation, rotation, physical adjoint, and source-moment identities follow consistently. The unproved inclusions concerning phase-compatible lifting and the separate global uniqueness problem are explicitly excluded from the conclusions and are not used as premises. No critical error or proof gap remains.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c68073fc51f7c17921492381243cf10f65691a81
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated intermediate proposition. Sections 0–8 were checked sequentially using text-only reasoning. The mathematical hypotheses and operative notation are self-contained. Fact ccec61f8b1a236b2 has matching hypotheses and supplies the claimed Green representation, continuation, shape derivatives, rigid directions, and shell regularity; its statement contains no prohibited unproved narrowing premise. No P1, P3, P5, or P6 violation was found.\n\nThe external algebraic inputs were queried through arXiv theorem search and then checked in the primary text: Malgrange's real analytic and formal rings, Corollaries III.3.6–3.7, and Theorem III.3.9 match the division, preparation, and factorization assertions used here. [Malgrange, Chapter III](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf). Hunter's Theorems 2.7, 2.9, and 2.10 support the harmonic derivative estimates and analyticity, including the stated weaker constant. [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf). The CWGLS2012 correction to Appendix A.3, pp.279–281, was also confirmed in the archived primary text.\n\nSections 1–2 justify outer-wall analyticity without assuming it. The one-variable root argument handles branch switching, and the Baire and polynomial-coefficient bounds yield a convergent multivariable Taylor series; linewise continuation identifies it with the smooth graph. The fixed plane and Cauchy continuation ensure that Re(r) has a nonzero germ everywhere. The Rolle–Fubini argument proves the measure-zero assertion. Harmonic lifting supplies uniform complex neighborhoods and bounds for the complete separated source kernel, including its inner-wall derivatives.\n\nSections 3–5 correctly construct the bounded contour quotient operator and identify its compatibility kernel with the complete smooth-lifting domain. Formal division uniqueness justifies analytic regularity of smooth quotients, closedness of that domain, and compactness of the matching-speed map. The separate L2 lifting criterion uses only almost-everywhere division. The finite-jet recursion constructs a single consistent formal quotient, and analytic division proves sufficiency on the fixed finite cover. The real source moments retain q inside each real functional. Factoriality yields the primitive-divisor description without a Bezout assumption; nested contour divisions give the stated remainder operators and bounded Taylor moments. The smooth and L2 phase-kernel quantifiers remain correctly distinct.\n\nSection 6 proves the Green radiation identity with the FF4 constant k/(16 pi^2) and the stated conjugations. Smoothness of Im(G) across the diagonal permits pairing with arbitrary surface distributions. For proper closed support, the geometric argument establishes connectedness of its fluid complement. Zero radiation would then force the potential to be surface-supported, whereas its highest normal delta derivative cannot produce a source of normal order zero. This proves strict positivity, including for distributions on the zero set of r, without assuming finite energy or forming singular self-products. The backward angular zero follows from the complete zero trace of U.\n\nSections 7–8 retain every shell eigenmode and have the correct boundary signs. Their zero extensions produce nonradiating Green densities, so adding these densities cannot cancel the radiation of the specified nonzero singular probes. The translation, rotation, physical adjoint, and source-moment identities follow consistently. The unproved inclusions concerning phase-compatible lifting and the separate global uniqueness problem are explicitly excluded from the conclusions and are not used as premises. No critical error or proof gap remains.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof establishes the stated intermediate proposition. Sections 0–8 were checked sequentially using text-only reasoning. The mathematical hypotheses and operative notation are self-contained. Fact ccec61f8b1a236b2 has matching hypotheses and supplies the claimed Green representation, continuation, shape derivatives, rigid directions, and shell regularity; its statement contains no prohibited unproved narrowing premise. No P1, P3, P5, or P6 violation was found.\n\nThe external algebraic inputs were queried through arXiv theorem search and then checked in the primary text: Malgrange's real analytic and formal rings, Corollaries III.3.6–3.7, and Theorem III.3.9 match the division, preparation, and factorization assertions used here. [Malgrange, Chapter III](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf). Hunter's Theorems 2.7, 2.9, and 2.10 support the harmonic derivative estimates and analyticity, including the stated weaker constant. [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf). The CWGLS2012 correction to Appendix A.3, pp.279–281, was also confirmed in the archived primary text.\n\nSections 1–2 justify outer-wall analyticity without assuming it. The one-variable root argument handles branch switching, and the Baire and polynomial-coefficient bounds yield a convergent multivariable Taylor series; linewise continuation identifies it with the smooth graph. The fixed plane and Cauchy continuation ensure that Re(r) has a nonzero germ everywhere. The Rolle–Fubini argument proves the measure-zero assertion. Harmonic lifting supplies uniform complex neighborhoods and bounds for the complete separated source kernel, including its inner-wall derivatives.\n\nSections 3–5 correctly construct the bounded contour quotient operator and identify its compatibility kernel with the complete smooth-lifting domain. Formal division uniqueness justifies analytic regularity of smooth quotients, closedness of that domain, and compactness of the matching-speed map. The separate L2 lifting criterion uses only almost-everywhere division. The finite-jet recursion constructs a single consistent formal quotient, and analytic division proves sufficiency on the fixed finite cover. The real source moments retain q inside each real functional. Factoriality yields the primitive-divisor description without a Bezout assumption; nested contour divisions give the stated remainder operators and bounded Taylor moments. The smooth and L2 phase-kernel quantifiers remain correctly distinct.\n\nSection 6 proves the Green radiation identity with the FF4 constant k/(16 pi^2) and the stated conjugations. Smoothness of Im(G) across the diagonal permits pairing with arbitrary surface distributions. For proper closed support, the geometric argument establishes connectedness of its fluid complement. Zero radiation would then force the potential to be surface-supported, whereas its highest normal delta derivative cannot produce a source of normal order zero. This proves strict positivity, including for distributions on the zero set of r, without assuming finite energy or forming singular self-products. The backward angular zero follows from the complete zero trace of U.\n\nSections 7–8 retain every shell eigenmode and have the correct boundary signs. Their zero extensions produce nonradiating Green densities, so adding these densities cannot cancel the radiation of the specified nonzero singular probes. The translation, rotation, physical adjoint, and source-moment identities follow consistently. The unproved inclusions concerning phase-compatible lifting and the separate global uniqueness problem are explicitly excluded from the conclusions and are not used as premises. No critical error or proof gap remains.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c68073fc51f7c17921492381243cf10f65691a81
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated intermediate proposition. Sections 0–8 were checked sequentially using text-only reasoning. The mathematical hypotheses and operative notation are self-contained. Fact ccec61f8b1a236b2 has matching hypotheses and supplies the claimed Green representation, continuation, shape derivatives, rigid directions, and shell regularity; its statement contains no prohibited unproved narrowing premise. No P1, P3, P5, or P6 violation was found.\n\nThe external algebraic inputs were queried through arXiv theorem search and then checked in the primary text: Malgrange's real analytic and formal rings, Corollaries III.3.6–3.7, and Theorem III.3.9 match the division, preparation, and factorization assertions used here. [Malgrange, Chapter III](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf). Hunter's Theorems 2.7, 2.9, and 2.10 support the harmonic derivative estimates and analyticity, including the stated weaker constant. [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf). The CWGLS2012 correction to Appendix A.3, pp.279–281, was also confirmed in the archived primary text.\n\nSections 1–2 justify outer-wall analyticity without assuming it. The one-variable root argument handles branch switching, and the Baire and polynomial-coefficient bounds yield a convergent multivariable Taylor series; linewise continuation identifies it with the smooth graph. The fixed plane and Cauchy continuation ensure that Re(r) has a nonzero germ everywhere. The Rolle–Fubini argument proves the measure-zero assertion. Harmonic lifting supplies uniform complex neighborhoods and bounds for the complete separated source kernel, including its inner-wall derivatives.\n\nSections 3–5 correctly construct the bounded contour quotient operator and identify its compatibility kernel with the complete smooth-lifting domain. Formal division uniqueness justifies analytic regularity of smooth quotients, closedness of that domain, and compactness of the matching-speed map. The separate L2 lifting criterion uses only almost-everywhere division. The finite-jet recursion constructs a single consistent formal quotient, and analytic division proves sufficiency on the fixed finite cover. The real source moments retain q inside each real functional. Factoriality yields the primitive-divisor description without a Bezout assumption; nested contour divisions give the stated remainder operators and bounded Taylor moments. The smooth and L2 phase-kernel quantifiers remain correctly distinct.\n\nSection 6 proves the Green radiation identity with the FF4 constant k/(16 pi^2) and the stated conjugations. Smoothness of Im(G) across the diagonal permits pairing with arbitrary surface distributions. For proper closed support, the geometric argument establishes connectedness of its fluid complement. Zero radiation would then force the potential to be surface-supported, whereas its highest normal delta derivative cannot produce a source of normal order zero. This proves strict positivity, including for distributions on the zero set of r, without assuming finite energy or forming singular self-products. The backward angular zero follows from the complete zero trace of U.\n\nSections 7–8 retain every shell eigenmode and have the correct boundary signs. Their zero extensions produce nonradiating Green densities, so adding these densities cannot cancel the radiation of the specified nonzero singular probes. The translation, rotation, physical adjoint, and source-moment identities follow consistently. The unproved inclusions concerning phase-compatible lifting and the separate global uniqueness problem are explicitly excluded from the conclusions and are not used as premises. No critical error or proof gap remains.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof establishes the stated intermediate proposition. Sections 0–8 were checked sequentially using text-only reasoning. The mathematical hypotheses and operative notation are self-contained. Fact ccec61f8b1a236b2 has matching hypotheses and supplies the claimed Green representation, continuation, shape derivatives, rigid directions, and shell regularity; its statement contains no prohibited unproved narrowing premise. No P1, P3, P5, or P6 violation was found.\n\nThe external algebraic inputs were queried through arXiv theorem search and then checked in the primary text: Malgrange's real analytic and formal rings, Corollaries III.3.6–3.7, and Theorem III.3.9 match the division, preparation, and factorization assertions used here. [Malgrange, Chapter III](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf). Hunter's Theorems 2.7, 2.9, and 2.10 support the harmonic derivative estimates and analyticity, including the stated weaker constant. [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf). The CWGLS2012 correction to Appendix A.3, pp.279–281, was also confirmed in the archived primary text.\n\nSections 1–2 justify outer-wall analyticity without assuming it. The one-variable root argument handles branch switching, and the Baire and polynomial-coefficient bounds yield a convergent multivariable Taylor series; linewise continuation identifies it with the smooth graph. The fixed plane and Cauchy continuation ensure that Re(r) has a nonzero germ everywhere. The Rolle–Fubini argument proves the measure-zero assertion. Harmonic lifting supplies uniform complex neighborhoods and bounds for the complete separated source kernel, including its inner-wall derivatives.\n\nSections 3–5 correctly construct the bounded contour quotient operator and identify its compatibility kernel with the complete smooth-lifting domain. Formal division uniqueness justifies analytic regularity of smooth quotients, closedness of that domain, and compactness of the matching-speed map. The separate L2 lifting criterion uses only almost-everywhere division. The finite-jet recursion constructs a single consistent formal quotient, and analytic division proves sufficiency on the fixed finite cover. The real source moments retain q inside each real functional. Factoriality yields the primitive-divisor description without a Bezout assumption; nested contour divisions give the stated remainder operators and bounded Taylor moments. The smooth and L2 phase-kernel quantifiers remain correctly distinct.\n\nSection 6 proves the Green radiation identity with the FF4 constant k/(16 pi^2) and the stated conjugations. Smoothness of Im(G) across the diagonal permits pairing with arbitrary surface distributions. For proper closed support, the geometric argument establishes connectedness of its fluid complement. Zero radiation would then force the potential to be surface-supported, whereas its highest normal delta derivative cannot produce a source of normal order zero. This proves strict positivity, including for distributions on the zero set of r, without assuming finite energy or forming singular self-products. The backward angular zero follows from the complete zero trace of U.\n\nSections 7–8 retain every shell eigenmode and have the correct boundary signs. Their zero extensions produce nonradiating Green densities, so adding these densities cannot cancel the radiation of the specified nonzero singular probes. The translation, rotation, physical adjoint, and source-moment identities follow consistently. The unproved inclusions concerning phase-compatible lifting and the separate global uniqueness problem are explicitly excluded from the conclusions and are not used as premises. No critical error or proof gap remains.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c68073fc51f7c17921492381243cf10f65691a81
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T101025Z_958fb82ef56f/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated intermediate proposition. Sections 0–8 were checked sequentially using text-only reasoning. The mathematical hypotheses and operative notation are self-contained. Fact ccec61f8b1a236b2 has matching hypotheses and supplies the claimed Green representation, continuation, shape derivatives, rigid directions, and shell regularity; its statement contains no prohibited unproved narrowing premise. No P1, P3, P5, or P6 violation was found.\n\nThe external algebraic inputs were queried through arXiv theorem search and then checked in the primary text: Malgrange's real analytic and formal rings, Corollaries III.3.6–3.7, and Theorem III.3.9 match the division, preparation, and factorization assertions used here. [Malgrange, Chapter III](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf). Hunter's Theorems 2.7, 2.9, and 2.10 support the harmonic derivative estimates and analyticity, including the stated weaker constant. [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf). The CWGLS2012 correction to Appendix A.3, pp.279–281, was also confirmed in the archived primary text.\n\nSections 1–2 justify outer-wall analyticity without assuming it. The one-variable root argument handles branch switching, and the Baire and polynomial-coefficient bounds yield a convergent multivariable Taylor series; linewise continuation identifies it with the smooth graph. The fixed plane and Cauchy continuation ensure that Re(r) has a nonzero germ everywhere. The Rolle–Fubini argument proves the measure-zero assertion. Harmonic lifting supplies uniform complex neighborhoods and bounds for the complete separated source kernel, including its inner-wall derivatives.\n\nSections 3–5 correctly construct the bounded contour quotient operator and identify its compatibility kernel with the complete smooth-lifting domain. Formal division uniqueness justifies analytic regularity of smooth quotients, closedness of that domain, and compactness of the matching-speed map. The separate L2 lifting criterion uses only almost-everywhere division. The finite-jet recursion constructs a single consistent formal quotient, and analytic division proves sufficiency on the fixed finite cover. The real source moments retain q inside each real functional. Factoriality yields the primitive-divisor description without a Bezout assumption; nested contour divisions give the stated remainder operators and bounded Taylor moments. The smooth and L2 phase-kernel quantifiers remain correctly distinct.\n\nSection 6 proves the Green radiation identity with the FF4 constant k/(16 pi^2) and the stated conjugations. Smoothness of Im(G) across the diagonal permits pairing with arbitrary surface distributions. For proper closed support, the geometric argument establishes connectedness of its fluid complement. Zero radiation would then force the potential to be surface-supported, whereas its highest normal delta derivative cannot produce a source of normal order zero. This proves strict positivity, including for distributions on the zero set of r, without assuming finite energy or forming singular self-products. The backward angular zero follows from the complete zero trace of U.\n\nSections 7–8 retain every shell eigenmode and have the correct boundary signs. Their zero extensions produce nonradiating Green densities, so adding these densities cannot cancel the radiation of the specified nonzero singular probes. The translation, rotation, physical adjoint, and source-moment identities follow consistently. The unproved inclusions concerning phase-compatible lifting and the separate global uniqueness problem are explicitly excluded from the conclusions and are not used as premises. No critical error or proof gap remains.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
129,048
{
  "verification_report": {
    "summary": "The proof establishes the stated intermediate proposition. Sections 0–8 were checked sequentially using text-only reasoning. The mathematical hypotheses and operative notation are self-contained. Fact ccec61f8b1a236b2 has matching hypotheses and supplies the claimed Green representation, continuation, shape derivatives, rigid directions, and shell regularity; its statement contains no prohibited unproved narrowing premise. No P1, P3, P5, or P6 violation was found.\n\nThe external algebraic inputs were queried through arXiv theorem search and then checked in the primary text: Malgrange's real analytic and formal rings, Corollaries III.3.6–3.7, and Theorem III.3.9 match the division, preparation, and factorization assertions used here. [Malgrange, Chapter III](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf). Hunter's Theorems 2.7, 2.9, and 2.10 support the harmonic derivative estimates and analyticity, including the stated weaker constant. [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf). The CWGLS2012 correction to Appendix A.3, pp.279–281, was also confirmed in the archived primary text.\n\nSections 1–2 justify outer-wall analyticity without assuming it. The one-variable root argument handles branch switching, and the Baire and polynomial-coefficient bounds yield a convergent multivariable Taylor series; linewise continuation identifies it with the smooth graph. The fixed plane and Cauchy continuation ensure that Re(r) has a nonzero germ everywhere. The Rolle–Fubini argument proves the measure-zero assertion. Harmonic lifting supplies uniform complex neighborhoods and bounds for the complete separated source kernel, including its inner-wall derivatives.\n\nSections 3–5 correctly construct the bounded contour quotient operator and identify its compatibility kernel with the complete smooth-lifting domain. Formal division uniqueness justifies analytic regularity of smooth quotients, closedness of that domain, and compactness of the matching-speed map. The separate L2 lifting criterion uses only almost-everywhere division. The finite-jet recursion constructs a single consistent formal quotient, and analytic division proves sufficiency on the fixed finite cover. The real source moments retain q inside each real functional. Factoriality yields the primitive-divisor description without a Bezout assumption; nested contour divisions give the stated remainder operators and bounded Taylor moments. The smooth and L2 phase-kernel quantifiers remain correctly distinct.\n\nSection 6 proves the Green radiation identity with the FF4 constant k/(16 pi^2) and the stated conjugations. Smoothness of Im(G) across the diagonal permits pairing with arbitrary surface distributions. For proper closed support, the geometric argument establishes connectedness of its fluid complement. Zero radiation would then force the potential to be surface-supported, whereas its highest normal delta derivative cannot produce a source of normal order zero. This proves strict positivity, including for distributions on the zero set of r, without assuming finite energy or forming singular self-products. The backward angular zero follows from the complete zero trace of U.\n\nSections 7–8 retain every shell eigenmode and have the correct boundary signs. Their zero extensions produce nonradiating Green densities, so adding these densities cannot cancel the radiation of the specified nonzero singular probes. The translation, rotation, physical adjoint, and source-moment identities follow consistently. The unproved inclusions concerning phase-compatible lifting and the separate global uniqueness problem are explicitly excluded from the conclusions and are not used as premises. No critical error or proof gap remains.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
