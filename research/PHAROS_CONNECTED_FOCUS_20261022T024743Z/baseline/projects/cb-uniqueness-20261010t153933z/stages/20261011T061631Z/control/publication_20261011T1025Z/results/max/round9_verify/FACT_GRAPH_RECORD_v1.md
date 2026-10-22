---
fact_id: 9777c4cd61c4e2fd
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: [{"key": "MAL1966", "authors": ["Bernard Malgrange"], "title": "Ideals of Differentiable Functions", "year": 1966, "cited_for": "Chapter III section 2 definitions and section 3 Corollaries 3.6 (analytic and formal division), 3.7 (Weierstrass preparation), Theorem 3.9 (factoriality); carrying Theorem 3.1 and Lemma 3.10 proofs read. The exact statements and two-real-variable applicability checks are in PROOF section 0. Chapter VI Theorem 1.1-prime is not used.", "arxiv_search_status": "A complete-statement query returned formal-ring analogues, none used. This book has no arXiv identifier.", "local_pdf": "stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf", "publisher": "Oxford University Press for the Tata Institute of Fundamental Research", "series": "TIFR Studies in Mathematics 3", "url": "https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf"}, {"key": "HUNTER2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Chapter 2 Theorems 2.7, 2.9 and 2.10, printed pages 23-25, including the proofs: harmonic gradient and factorial derivative bounds and Taylor analyticity. Applied to the real and imaginary parts of exp(k t)P(x,y) in four real dimensions. The uniform-in-y estimates and fixed complex-neighborhood argument are given in PROOF section 2.", "arxiv_search_status": "No arXiv identifier is assigned to these author notes; the original author PDF was read.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author notes, revision 18 June 2014 as checked in round7"}]
---

## statement
# Actual-source analytic lifting and the radiation of its jet tests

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

## proof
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

## intuition
Actual analytic source traces admit fixed contour division on a closed compatible domain. Primitive-divisor failures are exact inner-source moments. Their singular adjoint probes have a positive imaginary-Green radiation form whenever their support is a proper part of the original connected outer wall, which no full-shell nonradiating correction can remove. Automatic lifting of the actual phase kernel and original-pair uniqueness remain open.
