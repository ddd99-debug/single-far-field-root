from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('ATTACK.md',r"""# Executed downstream tests after the azimuthal inverse obstruction

Status: author research following req1; not included in that request, unless a formula is explicitly identified below as part of N.md. Original goal UNRESOLVED. These tests use the actual canonical field, not the phase010 scalar pair.

## 1. Try a special-source passage through the characteristic circle

Failure of a bounded inverse on all loads does NOT prove failure on the ACTUAL normal source. For a holomorphic actual field, N.md Lemma 5 derives the necessary equations at J=rho^2+grad rho dot grad rho=0:
 gamma=-J b=0,
 -2 grad rho dot grad b+(2rho-Delta rho)b=0,
 b=partial_r U on the whole wall.
These identities use the actual outward-shell density and retain its sign. No division by J, by b, or by a nonzero normal derivative is licensed. The unresolved test is the analytic behavior of the actual three-component source at those points. The spectral construction does not currently give that source on this domain.

I tested the tempting substitution U=u0+tW at the characteristic scale. It fails even on its inner-wall trace, before testing gamma. This is a computation of the exact first-field approximation, NOT a claimed residual of the full nonlinear eigenfield.

Let K(r)=sum_{l>=2} G_l h_l(r) P_l''(0)/h_l(a). It is the m=2 coefficient of the FULL W at mu=0. The full F tail makes this series and its radial derivatives normally convergent on every compact r!=0. K(a)=G''(0)=-kappa_a A. On the exact inner radius rho=a+Aw+bar(A)t^2/w, the fixed-w limit of t[u0+tW](rho,theta), with Psi=w/t, is
 T(w)=w j1(a+Aw)+w^2 K(a+Aw).
All other azimuthal parts of W vanish in this scaled limit; the full W, including its plane, is used before taking it. Expanding at w=0 gives T(w)=C3 w^3+O(w^4), where
 C3=-kappa_a A^2/a+A K'(a).
The quadratic term cancels because K(a)=-kappa_a A; j1''(a)=-2kappa_a/a.

h.py evaluates the complete K'(a) with the original interval core and its full missing tail. For l>=66, |G_l|_1<=2X 16^l/l!, |h_l'(a)/h_l(a)|_1<l+1, and |P_l''(0)|<=(l+3)^6. Hence the omitted sum is bounded by 10X(16^66/66!)69^7: the successive majorant ratio is at most (16/67)(70/69)^7<1/3. This error is included in both real and imaginary intervals. The actual run gives
 K'(a) approximately 424.976301454405+81.698197209065 i,
 C3 approximately -263455.460202636-121857.977723971 i,
 |C3|>290272.
Exact intervals, source and replay log are h.json/h.py/h.log. This is a nonzero coefficient certificate, used only to diagnose the proposed approximation.

The actual Taylor coefficient at order two MUST cancel this cubic scaled trace. To see why it cannot be discarded as small t^2, use azimuthal covariance. The radii's coefficient of order n has azimuthal orders |m|<=n: the first velocity has |m|=1 and every quadratic control begins at order two. Conjugating the pulled-back operator by a real azimuth rotation is exactly equivalent to rotating these radius coefficients. Every coefficient of order n of the pulled-back differential operator therefore shifts azimuth by at most n. The base complemented inverse and base projection preserve azimuth, and the initial field has |m|<=1. Induction on the differentiated complemented equation proves that its nth field coefficient has |m|<=n+1. Finite analytic gauge corrections do not increase this bound. Transforming back to Eulerian radius uses radial Taylor products with the same order/azimuth counting.

In particular write the m=3 part of the actual second Eulerian coefficient as Psi^3 H_2(r,mu). The exact inner zero-trace coefficient at order two forces H_2(a,0)=-C3. This follows equivalently by expanding the boundary identity: the order-t^2, m=3 contributions from u0 and tW are exactly the two terms in C3. At fixed w, t*(t^2 Psi^3 H_2)=w^3 H_2. Thus a coefficient explicitly nonzero in the ACTUAL next field is of leading size in this limit; small t does not suppress it. The estimate O(t^2) on each fixed physical compact cannot justify replacing the full field at Psi=w/t by its first jet. No conclusion about the full source at w_chi follows from this test.

This is not another finite-order realization theorem. It uses an already existing actual analytic family to disprove the specific new nonuniform approximation that would falsely decide its characteristic source test. Higher orders are retained as unknown, rather than set to zero. No signed coefficient asymptotic for the actual all-order source has been obtained.

## 2. Try changing the complex azimuthal path

Changing only the argument of lambda cannot work: N.md proves that every point on the obstructing |lambda| circle has a critical point at SOME real azimuth. Thus there is no path of whole-real-sphere Sobolev elliptic problems of this prescribed rotation form reaching the crossings. This is stronger than testing a single straight path.

A deformation of the full angular integration cycle in the two-complex-dimensional sphere is a different possibility. The characteristic locus on the complex wall is a complex curve, and the preceding circle argument does not prohibit such a deformation. I found no justified global contour carrying the actual density, actual outgoing branch and both zero traces to the crossing. Declaring the density entire, treating the characteristic curve as an automatically removable singularity, or applying an arbitrary-load analytic continuation theorem is not a repair.

## 3. Primary proof test for a globalization mechanism

The useful public source retrieved and read is Erik Lundberg, arXiv:1009.5159v1, Theorem 4.3 and its complete proof, local files L.pdf/L.txt. Its Schwarz potential is the harmonic Cauchy solution with value |x|^2/2 and gradient x on a real analytic wall. For a specific axially symmetric quartic wall, the proof reduces to two complex variables and constructs advancing domains with noncharacteristic boundaries. The exact Cauchy data and the reduced characteristic lines supply an initial analytic tube. Our nonradial Helmholtz field has an unknown normal trace; entire incidence alone supplies neither that tube nor those characteristic intersections. Therefore this proof suggests testing a contour but does not furnish one for our actual family. No theorem from this paper is imported as a carrying premise.

Source: https://arxiv.org/abs/1009.5159 . The native theorem-search results were also inspected; none provides the missing actual-source continuation. Millar's plane/axisymmetric results found on publisher pages were not available here as complete applicable proofs and were not used.

## First unresolved physical implication

There is still no nonzero-parameter globally entire incident continuation for the actual canonical affine or exponential-gap family, with the complete prescribed first field, and no justified coupled repair giving that condition. The all-mode moment criterion and downstream exact coefficient-one-plane equalities remain intact. The new work refutes a concrete uniform azimuthal inverse and executes its special-source and path-bypass tests; it does not refute the family or solve original uniqueness. A future contour/right-inverse proposal must establish the actual source's domain, rather than count the geometric characteristic as an actual singularity or use the truncated field at this nonuniform scale.
""")
put('SRC.md',"""# Phase011 retrieval record
Native search_arxiv_theorems was called for the analytic-shell moment question and the complex-characteristic continuation question. Full native outputs are search.json. No retrieved theorem was used as a black box.

Primary source actually downloaded, extracted and read: Erik Lundberg, 'Laplacian Growth, Elliptic Growth, and Singularities of the Schwarz Potential', arXiv:1009.5159v1, https://arxiv.org/pdf/1009.5159 . Definitions: L.txt lines136--170. Carrying proof inspected: Theorem4.3, lines696--823. Its special harmonic Cauchy data, axial reduction and characteristic geometry do not establish continuation of our unknown normal source. It is diagnostic background only. dl.json records exact downloaded bytes and extraction status. No external theorem is a load-bearing premise of S/P.

Public publisher discovery only, not imported: R.F.Millar, DOI10.1137/0507012 (plane boundary), DOI10.1137/0510063 (axisymmetric boundary), DOI10.1093/imamat/37.2.155 (two-dimensional Rayleigh hypothesis). These restrictions and unavailable carrying proofs prevent using the search summaries to globalize our nonradial actual field.
""")
print('saved actual downstream tests')
