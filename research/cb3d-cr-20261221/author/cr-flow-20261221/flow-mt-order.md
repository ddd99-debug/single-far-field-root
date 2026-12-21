# The two frozen MT tests, chamber ordering and comparison of exact candidates

This is an author calculation for CR Sections III and VI. The historical inputs are the two distinct constructions of MT at commit 27d5735e82224fea3a5ded11f7f2afac92c53b02. No new existence claim for the historical constructions, exact Robin zero or general CB conclusion is made. The geometric and ordering arguments below also apply independently of those constructions.

## O1. A geometric check that rules out missing interfaces

Assume \(A,B\) are legal materials whose smooth connected walls intersect transversely exactly in one connected smooth closed curve \(\Gamma\). Each wall cut along \(\Gamma\) has two connected open faces, one inside the opposite material and the other outside its closure. Indeed a defining function for the opposite wall restricts to a submersion along \(\Gamma\). Its two signs in a small collar each give a connected strip by compactness and connectedness of the curve. Every component off the curve meets a strip. Otherwise it would be both open and closed on the connected wall, since any relative frontier off the curve is impossible in a locally connected surface. The signs separate the strips globally, since to pass from the inside to the outside of the other solid one must meet its wall.

Consider any one of the four open regions specified by the two strict inside/outside signs in space. Its boundary consists of the appropriate face of each wall and the common curve. The smooth-face and transverse quadrant models give both inclusions in this assertion. This boundary is connected, and near each boundary point the region has a basis of connected one-sided patches by these same charts. Consequently the component incident to each boundary point is unique and locally constant there. Each component of the open region has nonempty boundary, entirely in the boundary of that region. It follows that the open region is connected. In particular there is no hidden common exterior component. These charts also show that the union of the two closed solids is the closure of the interior of their union, with exterior boundary made of exactly the two exposed faces and \(\Gamma\).

Now let \(B=MA\) and assume \(\Gamma\) is the circular seam of CR with the indicated local wall orientation \(G_A=\{a>H_A(u,\theta)\}\) and \(H_A(0,\theta)=\partial_u H_A(0,\theta)=0\). Orthogonality gives the two right-angle dihedra. The open room \(Q=B\setminus\overline A\) cannot meet \(x=0\), and near the seam it contains \(a>0,\ u<0\) in any smaller transverse sector and at sufficiently small radius. Hence connectedness puts all of \(Q\) in \(x<0\). The same boundary description gives its two open faces \(I=\partial A\cap B\) and \(\Sigma=\partial B\cap G_A\) and gives \(\partial E=\Sigma\cup M\Sigma\cup\Gamma\). The remaining points of \(G_A\) off \(Q\) and \(E\) lie precisely on \(\Sigma\). Smooth joining of \(I\) and \(M\Sigma\) in \(\partial A\) is the original wall condition. Thus the two-face formulation includes the entire exterior transmission problem. Neither an extra room nor interface data from behind a second seam enter this case.

## O2. Identification of the frozen inputs

The SHA-256 digests below were checked directly against the frozen manuscript bytes and the binding records. We use the specified mathematical outputs as historical inputs. The geometric implications are proved in O1 and the new inequalities in the accompanying proofs. The recorded audit status alone is not used to infer a missing regularity or geometric hypothesis.

* MT review-circle-03, manuscript digest
  `9d4b7b66d7b72d57e9216538d31ce115ffa10f0e41bf851df48f293a95ad5f7b`.
  See the statement at lines 18–22, the receiver at lines 271–294, the finite attachment and exposed reading at lines 304–314, the preserved neighborhoods at lines 1188–1190, and the final summable choices ending at lines 2120–2122. The central positive side protrudes by the inequality of the two radial functions. The added positive solid tree and thick plates are kept in \(x>0\) off the opposite solid, attached on the positive side, with reflected additions on \(x<0\). They do not create a second crossing. The retained transverse signs near the seam and compact separation elsewhere persist in the final smooth limit. The wall is connected, the sole crossing is the prescribed orthogonal circle, and the field retains a point on the exposed reflected wall with \(|U_A|>1/2\). Thus O1 places this point on \(\Sigma\). The point cannot be on the curve by the true Dirichlet condition. In particular the room test uses the actual envelope of this material. By (G1), if the intrinsic disk at the point of radius \(r_0\) is in \(\Sigma\) and \(J\) bounds the tangential gradient there,
  \[
    \Phi\ \ge\ (16K^4)^{-1}
       |\operatorname{disk}_{\Sigma}(P,\min(r_0,1/(4J)))|>0 .
  \]
  This uses the evident interpretation at \(J=0\). This construction has a complete isolated doublet at one. We make no assumption about the number of lower levels merely from that multiplicity.

* MT review-rooms-04, manuscript digest
  `196c3d8343f022546080a15e013ab552eae8f1136ddba1dead75505d1e481842`.
  Use the last version with the chamber triple. See (CY1)–(CY4) and lines 3154, 3186–3188 for the isolated cylinder spectrum and actual joined disk sections. The positive section dominates the reflected negative one wherever both occur, and the only crossing is again the smooth orthogonal circle. The separated controls and protected central strip at lines 3310–3311 preserve the ordering. The apparatus at lines 3312–3314 attaches beyond the positive cap and its mirror beyond the negative cap, keeping each tree off the opposite material. The final physical return at lines 3572–3582 retains this geometry. O1 therefore applies here too. The count of lower levels for this version follows from the receiver and spectral stability as detailed below.

In this triple version the product cylinder has length \(L\), radius \(R\) given by (CY2), and the coincident levels are the order-zero radial ground with axial index two and the sine and cosine order-one radial grounds with axial index one. The second positive zero of \(J_0\) exceeds the first zero of \(J_1\) by Rolle's theorem and \(J_0'=-J_1\), so no higher order-zero radial levels are below or at the cluster. Higher angular orders have strictly greater ground levels by the centrifugal potential in (CY4), with the common form core away from the axis for positive orders. Hence exactly one eigenvalue lies below the triple, the axial and radial ground of angular order zero. The shifted ambient resolvent convergence in (CY7), lines 3252–3273, preserves this count on the smoothed chamber. It is important to use the same control for the attachment, as specified at line 3314. For the zeroth-order count its argument can be seen directly. In a fixed enclosing ball every bounded-energy sequence of zero-extended Dirichlet functions on the enlarged rooms has weak \(H^1_0\), strong \(L^2\) subsequential limits supported on the closure of the central room, since the shrinking tree and plates add only a volume-zero limit. The central Lipschitz boundary makes the limits Dirichlet functions there by the zero-extension characterization. Compactly supported interior tests remain admissible. Min-max then bounds limiting eigenvalues above by the central ones using finite interior approximations, and below by the central ones using orthonormal subsequential limits of the first finitely many eigenfunctions and lower semicontinuity. Fixed small smooth controls are handled by pullback, with uniformly small changes of the mass and energy forms. Thus the finite-width calibration can retain the separated first and fifth levels while restoring the full triple, as in the last simultaneous construction. The final room \(Q_0\) of that version may consequently be taken with
\[
 \lambda_1(Q_0)<1=\lambda_2(Q_0)=\lambda_3(Q_0)=\lambda_4(Q_0)<\lambda_5(Q_0),
                                                                         \tag{O1}
\]
using the convention that equality with 1 in this display refers to the three middle levels. The direct point test still applies. Independently, for the optional nonzero discarded entry \(\xi\), lines 3592–3607 and the final paragraph at line 3647 give the physical vector and the eigenspace map in (ME1). With \(f=\Re U_A\), its \(au\) leading term means \(p=-1\) in the chamber sign convention. Formula (A2) in the angular proof yields
\[
 \Phi\ \ge\ c_\varepsilon
             \left(\frac{|\xi|}{\sqrt{1+\xi^2}}\right)^{2+\varepsilon}
 \quad(\varepsilon>0)
\]
on controlled families with the indicated fixed priors. No data are combined across the two versions.

## O3. Which ordered modifications are ruled out

Throughout this section conduct the original fixed-plane experiment on each proposed legal mirror geometry. Chamber spectra are those of the entire transformed room, counted with real multiplicity. Equality of all far fields for one such pair implies that 1 is a Dirichlet eigenvalue of its room of multiplicity at least two by the exact zero argument in G3 and independence of the two physical phases. This also follows by continuation of a linear combination from the room to infinity.

Here is a quantitative strict domain comparison. Let bounded connected Lipschitz domains \(D_1\subsetneq D_2\) be given, with \(D_2\setminus\overline{D_1}\) containing a nonempty open set, as is automatic for such a proper inclusion. Write \(\lambda=\lambda_j(D_2)\), \(g>0\) for the gap to the next *strictly* larger level there, and
\[
 \sigma^2=\min_{\substack{-\Delta e=\lambda e,\ e\in H^1_0(D_2)\\
                              \|e\|_{L^2(D_2)}=1}}
                     \|e\|_{H^1(D_2\setminus\overline{D_1})}^2>0 .
\]
Positivity follows by compactness of the eigensphere and interior continuation in \(D_2\). Then
\[
           \lambda_j(D_1)-\lambda_j(D_2)
               \ge \frac{g\,\sigma^2}{2(1+\lambda+g)} .                  \tag{O2}
\]
Indeed choose a real \(L^2\)-unit vector in the span of the first \(j\) modes of \(D_1\), extended by zero, orthogonal to all strictly lower \(D_2\) modes. Write it as \(u=e+r\), the level component and the strictly higher component in \(D_2\). If \(\eta=\lambda_j(D_1)-\lambda\), the eigenbasis expansion gives
\[
 \|r\|_2^2\le\eta/g,\qquad
 \|r\|_{H^1}^2\le (1+\lambda+g)\eta/g .
\]
For \(\eta<g/2\), \(\|e\|_2^2>1/2\), and on the missing open set \(r=-e\). This proves (O2). For \(\eta\ge g/2\) it follows from \(\sigma^2\le1+\lambda\).

Take the triple room \(Q_0\) of (O1). Then all of the following statements hold.

* Every proper subroom \(Q\subsetneq Q_0\) satisfying the CR geometric hypotheses fails the match, since \(\lambda_2(Q)>1\). This permits arbitrary non-small changes on the ordered side.
* Every proper superroom \(Q\supsetneq Q_0\) with \(\lambda_6(Q)>1\) also fails, since \(\lambda_4(Q)<1\). The only possible index at one would be five. This includes all sufficiently small smooth strict enlargements, independently of their supports.
* With the envelope fixed and with \(C\) fixing the same objective, both nonmatching conclusions give lower bounds for \(\Phi(Q)\). For a subroom use \(\delta=\min(1,\tfrac12(\lambda_2(Q)-1))\). For a superroom satisfying the indicated sixth-level test use \(\delta=\min(1,\tfrac12(1-\lambda_4(Q)),\tfrac12(\lambda_6(Q)-1))\). In either case the full band has rank at most one, so (G8) with two independent pressure readings bounds \(\Phi(Q)\) below by a positive constant times \(\delta^2\). Signs and the positive spectral displacements can also be certified by (O2). Constants in the pressure estimate require actual bounds as in G7.

For any reference room with an isolated level 1 of multiplicity \(m\), \(p\) levels below one, (O2) similarly excludes every sufficiently small ordered strict change. For shrinkage the levels from \(p+1\) onward move above 1 and all lower levels stay below 1 for small changes. For enlargement the first \(p+m\) move or remain below 1, and the rest stay above 1. Continuity for small \(C^1\) ambient perturbations is immediate from the pulled-back Rayleigh quotients. This applies in particular to the MT doublet without guessing its lower count. For the original two rooms themselves the strictly positive readings in O2, and not the monotonicity argument, rule out a match.

These tests exclude endpoints. A path may leave resonance and may also cease to be ordered. They do not state a monotonicity law for the Robin objective.

## O4. Comparison if the envelope actually admits matching candidates

There is another ordering restriction that does not assume the buried walls to be comparable or in a common graph chart. Take two legal one-room configurations \((A_i,MA_i)\) for the same envelope, \(\Sigma\) and unit plane wave. Assume each is an exact matching candidate. Let \(Q_i\) denote their rooms and \(U_i=U_{A_i}\). Both \(U_i\) agree with \(Z\) in the envelope exterior \(E\), and thus agree on the connected component \(H\) of \(G_{A_1}\cap G_{A_2}\) containing \(E\). No agreement is assumed on other fluid components.

For each \(i\), consider the open components within the two sets
\[
                   Q_i\cap H,\qquad Q_i\setminus\overline H .
\]
The first set is nonempty because every interior point of \(\Sigma\) has a fluid neighborhood common to both configurations meeting \(E\). On each of the indicated components \(D\), \(U_i\) solves Helmholtz with zero Dirichlet trace, including at arbitrary contacts of the buried walls. To verify this, on \(\partial Q_i\) the field vanishes by the physical wall and exact interface constraints. Any other boundary point lies in \(Q_i\cap\partial H\). It belongs to \(\partial A_{3-i}\), since it is a limit of the common component, is interior to \(G_{A_i}\), and cannot be interior to both fluid domains. Equality inside \(H\) and continuity up to both true walls therefore give \(U_i=0\) there. The asserted boundary alternatives follow because components of open sets in space are open and relatively closed in those sets, and \(\partial\overline H\subset\partial H\). The restriction is \(H^1_0(D)\) even for a non-Lipschitz \(D\). For either real component \(z\) approximate by \(\operatorname{sgn}(z)(|z|-\epsilon)_+\), which has compact support in \(D\) by the continuous zero boundary values and converges in \(H^1(D)\). The latter follows by dominated convergence and the vanishing of the Sobolev gradient almost everywhere on the zero set. Interior mollification finishes the approximation.

On every such nonempty \(D\), \(\Re U_i,\Im U_i\) are linearly independent by continuation in the whole connected \(G_{A_i}\) and the prescribed unit incident wave at infinity. Their zero extensions from \(D\) to the room span a plane of Rayleigh quotient 1. Take any \(N\) distinct components from the two sets. These planes have disjoint open supports and give a \(2N\)-dimensional subspace of \(H^1_0(Q_i)\) on which every nonzero vector has quotient 1. In particular
\[
 \#\{\lambda_j(Q_i)\le1\}\ge2N,\qquad
 \#\{\lambda_j(Q_i)<1\}\ge2N-2 .                                      \tag{O3}
\]
For the second inequality project this subspace orthogonally off all strictly lower modes by taking its intersection with their orthogonal complement. Every member of that intersection is a global eigenfunction at one, by the Rayleigh quotient. Its restriction to the first chosen component belongs to the indicated two-dimensional plane. Restriction there is injective by interior continuation on \(Q_i\), so the intersection has dimension at most two. This proves (O3).

If \(\lambda_2(Q_i)=1\), or more generally \(\lambda_4(Q_i)>1\), there can be only one component. Thus \(Q_i\setminus\overline H\) is empty. Then \(Q_i\subset Q_{3-i}\). Indeed \(Q_i\subset\overline H\) cannot meet the open opposite solid, and cannot contain a point of its wall since a full neighborhood would meet that solid. Hence \(Q_i\subset G_{A_{3-i}}\), and the common exterior partition places it entirely in the other room. If this index condition holds for both candidates, their rooms and physical walls coincide. This statement compares hypothetical **successful** candidates. The two failed MT rooms cannot serve as successes in that argument.

The unsigned volume or presence of additional buried contacts alone is insufficient to turn these restrictions into a universal lower bound. A crossing, nonordered change of a failed room is not excluded by the index comparison.
