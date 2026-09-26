# Exact local positive-volume separator: a hostile test of overstrong claims

This is an auxiliary local Helmholtz model. It is not an actual physical plane-wave scattering pair in R^3. Its purpose is to test the claim that connectedness, actual branch domains, positive material and zero wall traces alone prevent a static separator from retaining opposite labels on parts of an unequal common-fluid component.

## Exact setup

Use cylindrical coordinates (r,theta,z) on the open ambient annular cylinder

    Omega={1<r<2, -1<z<1}.

Angles are modulo 2pi. Put t=9theta/pi modulo 18 and nu=9/2. All closures and walls in this section are relative to Omega. Define three positive-volume open material sectors by

    D_1^loc: 9<t<11,
    D_2^loc: -1<t<1,
    A^loc:   13<t<15.

Each has two complete, disjoint, smooth radial wall faces inside Omega. The radial and axial ends on partial Omega are not included in these relative walls. In particular these are not complete compact smooth obstacle boundaries in R^3.

The connected relative exterior of D_1^loc has a single angle lift theta_1 in (-7pi/9,pi); that of D_2^loc has theta_2 in (pi/9,17pi/9). Define

    U_1=r^nu cos(nu theta_1) exp(ikz),
    U_2=r^nu cos(nu theta_2) exp(ikz).

These are genuine single-valued smooth functions on their stated true local domains. Since

    (partial_r^2+r^(-1)partial_r) r^nu = nu^2 r^(nu-2),
    partial_theta^2 cos(nu theta) = -nu^2 cos(nu theta),
    partial_z^2 exp(ikz) = -k^2 exp(ikz),

both solve (Delta+k^2)U_j=0 exactly. They have zero Dirichlet trace on both relative faces of their respective original material wedges: the lifted t endpoints are (-7,9) and (1,17), all odd integers, and nu theta=pi t/2.

The common fluid has two connected components:

    Q: 1<t<9,
    H: 11<t<17.

On Q the angle lifts agree, so U_1=U_2. On H, theta_1=theta_2-2pi, and cos(nu(theta_2-2pi))=cos(nu theta_2-9pi)=-cos(nu theta_2). Hence U_1=-U_2 on H and they are not identically equal there. Their nodal rays inside H do not make H an agreement component.

## The new positive material and its exact field

The relative candidate exterior G^loc=Omega minus closure_Omega(A^loc) is connected and has lift theta_A in (-pi/3,13pi/9), or t_A in (-3,13). Define

    F=r^nu cos(nu theta_A) exp(ikz).

The two new relative faces t_A=-3 and t_A=13 are exact zero faces. On the part through t modulo 18 in (15,18) union (0,9), F=U_1. On the part 1<t<13, F=U_2. Their overlap is Q, where equality holds on an open set. These two open regions cover G^loc.

The component-cover classification is exact here:

| True-domain intersection | Component | Forced status | Actual field |
|---|---|---|---|
| G^loc intersect G_1^loc | (15,18) union (0,9), connected around t=0 | forced by meeting D_2^loc | U_1 |
| G^loc intersect G_1^loc | 11<t<13 | containment leaf in G_2^loc | U_2 |
| G^loc intersect G_2^loc | 1<t<13 | forced by meeting D_1^loc | U_2 |
| G^loc intersect G_2^loc | 15<t<17 | containment leaf in G_1^loc | U_1 |

The new material deletes 13<=t<=15 from H. Both retained components of H remain fluid and carry opposite branch labels. The whole relative exterior remains connected through Q. Neither retained H-component has a route in the rejected true domain to its rejected branch's exclusive region.

Thus connectedness does not force all hidden pieces to have one global label, nor prevent an exact positive-volume separator with two zero material faces. The theorem in PROOF.md permits exactly this escape.

## All relative wall sources

For each wedge use the normal pointing from material into relative fluid. The low-angle face has normal -e_theta and the high-angle face has +e_theta. On every one of these wedges the two lifted endpoint phases have sine equal to 1. Therefore the actual normal sources are

    q_low=+nu r^(nu-1) exp(ikz),
    q_high=-nu r^(nu-1) exp(ikz).

They are nonzero throughout their faces. In distributions tested compactly inside Omega,

    (Delta+k^2)(1_(G_j^loc) U_j)
      = q_j,low delta_(low face j) + q_j,high delta_(high face j),

and the analogous formula holds for the new material and F. The exact difference source contains both new faces and subtracts both old faces. There is no deleted source and no artificial fluid seam source. All two original faces for each old material and all two new faces are accounted for.

## Precisely why this is not an admissible counterpair

1. The ambient domain is Omega, not all R^3. No exterior outgoing radiation condition is imposed.
2. The relative material faces end on partial Omega. Treating these bounded sectors as R^3 obstacles adds radial and axial caps and nonsmooth junctions. Their field traces are not zero on the added caps. For example at r=1 the trace cos(nu theta)exp(ikz) is not identically zero.
3. A zero extension at partial Omega has additional nonzero boundary terms, including value terms. Those terms cannot be discarded.
4. The common local solution is not the coefficient-one plane wave plus an outgoing scattered field. Its r^nu factor has the wrong behavior for that inference.
5. Q is a local observation/agreement region, not an exterior far-field equality assertion.

The model therefore refutes only a proposed local/topological no-separator implication. It supplies no original physical pair and no admissible complete new obstacle. To convert it into a physical construction one must solve the missing global closure and physical-response problem; imposing artificial caps does not do so.

## Rejected attempts preserved

Attempt A: infer every O_j=G intersect G_j component is forced from connectedness of G. Failure: the explicit bounded containment leaves above are counterexamples. Lemma 2 gives a cover by forced components, not forcedness of every original-domain component.

Attempt B: infer that a connected candidate exterior cannot retain both labels in one original unequal H. Failure: the positive material wedge divides H into two retained components, while Q connects their forced branches globally.

Attempt C: promote zero traces on the two new radial faces to a complete smooth physical obstacle. First false line: omitting the new radial/axial cap traces and their sources. The exact model has nonzero cap traces. No smoothing or outgoing correction has been supplied.
