# M / R002 / a canonical actual zero component for every remaining comparison geometry

RH_MODE=RETHLAS_ONLY. Exact scoped author theorem. This removes strict nesting from the EXISTENCE of the M004 source-compatible component. It does not remove the unresolved exclusion of that component and does not prove COMPLETE N2 or COMPLETE X2.

## Original hypotheses and conclusion

Assume two distinct original smooth Jordan materials have equal complete complex far fields for the same preselected k>0,d and coefficient-one plane wave. Let E be the common unbounded fluid, let Omega_fill be its filled Jordan envelope supplied by the exact R001 reduction, and retain all hidden common-fluid fields separately.

Then at least one original index j has a nontrivial analytic zero-arc germ of its ACTUAL field U_j, lying strictly in G_j and belonging to the OTHER original wall. For that index, put

    Omega_j=G_j x G_j*,  P_j=(z-a_j)(w-conjugate(a_j)),  a_j in D_j.

The same actual-source functions V_j,H and reflected phase as in M004 have a proper determinant. A closed irreducible component C_j carrying the selected germ has connected proper normalization S_j on which

    R_j=4pi V_j/H is globally holomorphic,
    exp R_j=P_j,
    V_j=H R_j/(4pi),  V_j#=H# R_j/(4pi).

Thus this is a canonical ACTUAL two-phase zero lift, not merely a zero of an eliminated determinant. Every loop has characteristic winding sum zero. No escaping full punctured-disk end is possible. At any physical diagonal source corner with q_j H nonzero the component cannot accumulate.

In the strictly nested case one can choose j to be the inner material and the initial arc on the outer wall. In the nonnested case at least one exposed arc of the filled envelope supplies such a germ. No claim is made that the entire other wall lies in G_j, that a physical closed oval exists in the nonnested component, or that either field is identified in hidden fluid.

## Dependencies, with exact scope

- R001 B/BOUNDARY_JET_PROOF_001.md, C/EXPOSED_GEOMETRY_DRAFT.md and C/ACTIVE_FILLED_CELLS.md, with ROOT_ERRATA_001.md: full-class finite exposed-vertex reduction, connected filled envelope, actual weak source q_* on its full piecewise smooth boundary. The historical BO placeholder is supplied by B's self-contained planar proof; no unread C033 acceptance is used.
- Original two-dimensional source identity and Rellich/UCP.
- I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md: actual V_j,H on Omega_j, retaining the original incoming plane and integer-Hankel logarithms.
- M004 sections 2 and 4: determinant properness for ANY one actual original obstacle, and quotient continuation from ANY actual nonzero-H common-zero germ. These proofs do not use strict nesting after the germ has been supplied.
- L/ISOLATED_END_ADDENDUM.md: its explicit reciprocal-coordinate proof of the full punctured-end exclusion; this is a mathematical dependency, not an acceptance label.
- M008: the one-sided actual source corner calculation. Its proof applies to any selected actual zero component, without an outer closed loop.

The first three R001 files and errata were read in full by root before this synthesis. Boundary/source normalizations and weak spaces remain unchanged.

## 1. One actual entire source function for both obstacles and the envelope

Let F be the common far field. For either actual source,

    H(z,w)=-integral_Gamma_j J0(k sqrt((z-y)(w-conjugate(y))))q_j(y)ds.

The entire power series and angular identity show that its physical values equal

    H(x)=(1/(2pi))integral_S1 exp(ik theta dot x)F(theta)dtheta.

Hence the two entire complexifications are identical. The same identity holds with the envelope source q_* because its actual far field is F. This is equality of an entire source function, not equality of hidden total fields.

The actual F is nonzero: otherwise outgoing uniqueness would force s_j=0, contradicting the zero trace of the unit-modulus plane on the nonempty original wall.

The envelope pairing is therefore

    integral_boundary(Omega_fill) q_* conjugate(H) ds
        =-||F||_2^2/(2pi)<0.                              (1)

Here q_* is L2 on the finite-length Lipschitz boundary, equals the corresponding original q_k on each exposed open arc, and has no separate point-source contribution at the finitely many vertices. The integral is legitimate in precisely these actual weak/source spaces.

## 2. Select a genuine arc strictly inside the other exterior

The vertices have arclength measure zero. Thus (1) implies some exposed open arc contains a point where both q_* and H are nonzero. Shrink to an arc on which both remain nonzero.

Suppose this arc belongs to Gamma_k. It contains no exposed intersection vertex and lies locally outside the closure of the other material D_j, j different from k. Indeed, an exposed point not on the other wall cannot be inside the other material, because no common exterior points would then approach it. A smaller neighborhood is contained in G_j.

The field U_j is consequently analytic throughout that neighborhood. On the E side it equals U_k; taking the genuine exterior limit gives U_j=0 on the arc and its normal derivative there equals q_*=q_k. The gradient is nonzero. A nonzero real projection of that gradient and the analytic implicit-function theorem make the whole selected smooth arc real analytic locally. Its complexification is a common zero germ of U_j and U_j# inside Omega_j. The nonzero H condition holds on this germ.

This reasoning uses the OTHER actual exterior at an exposed arc only. It imposes no zero trace on hidden wall arcs.

In the nested case the envelope is the outer material, so the other index is the inner material. In the nonnested case no change of field inside hidden fluid is needed to select this one arc.

## 3. The global actual lift

For this actual j, the source formula is

    U_j=V_j-H L/(4pi),  U_j#=V_j#-H# L/(4pi), exp L=P_j.

M004's properness proof uses only this single actual obstacle: if D_j^hol=V_j H#-V_j# H vanished identically, the physical asymptotics of U_j and the entire J0-source H would give four distinct frequencies c-1,c+1,1-c,-1-c for c=d dot theta outside {-1,0,1}. Averaging each frequency forces F(theta)=0 and then F=0, impossible. Therefore the determinant is proper on the connected product Omega_j.

Choose its global irreducible component containing the selected complex wall germ, with connected proper normalization S_j. H is not identically zero on it. The meromorphic quotient R_j=4pi V_j/H equals the actual logarithm on the initial open germ. The identity theorem gives exp R_j=P_j off the discrete zeros of H. At any candidate pole, R_j'=P_j'/P_j is holomorphic because P_j never vanishes on Omega_j; hence no pole exists. Both zero equations extend, including through H=0 and determinant singularities.

All steps are the complete M004 proof with the newly justified germ replacing the nested outer oval. No global coordinate projection degree or smooth-wall Schwarz function is inferred.

## 4. End restrictions and what changes in the nonnested case

The global logarithm gives wind(z-a_j)+wind(w-conjugate(a_j))=0 on every loop. Proper normalization prevents escape over a compact subset of Omega_j.

For a holomorphic map from a full punctured disk into Omega_j, reciprocal coordinates 1/(z-a_j) and 1/(w-conjugate(a_j)) are bounded because the material contains a disk about a_j. They extend over the puncture; consequently the original coordinates are meromorphic. A finite limiting source-boundary value is excluded by the open mapping theorem. A pole has negative order, and no coordinate can have a positive zero order relative to an interior a_j. The zero winding sum therefore excludes all poles. Both coordinates stay in a compact subset of Omega_j, and properness excludes an escaping punctured end. This proof does not apply to a general annular boundary continuum.

M008 additionally excludes physical diagonal limits (a,conjugate(a)) where q_j(a)H(a) is nonzero. At an exposed transverse vertex, however, the R001 reduction gives q_j=0. Such vertices are exactly among the allowed exceptions. This links the global continuation restriction to X1's actual critical endpoint problem; it does not solve that problem.

Unlike the nested case, the chosen germ in the nonnested case need not continue along a complete physical zero oval in G_j. It may meet a source boundary at a switch. Its existence and global lift remain valid, but one may not assign it the winding of the full other wall.

## First unpaid arrow and reproduction

The full original comparison system must force an incompatibility of this actual component or of the complete remaining source/cell coupling. The construction alone does not force an impossible end, a nonzero radial deck, an interior/exterior branch identification, or equality of hidden fields.

To reproduce, first verify the exact R001 envelope source and the pairing (1), select the other-exterior arc as in section 2, then replay all of M004's actual-source and normalization arguments. Retain the q_j=0 exception at every exposed switch when applying M008. This is a full-class necessary continuation structure; original target UNRESOLVED, complete N2/X2 NOT_COVERED, no whole-problem verifier called.

