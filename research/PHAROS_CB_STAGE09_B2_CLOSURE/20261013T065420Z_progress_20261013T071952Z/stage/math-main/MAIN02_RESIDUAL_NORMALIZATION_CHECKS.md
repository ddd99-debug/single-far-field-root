# Main02: conjugation, residual normalization and selected full-n blocks

Stage09 personal handwritten check, AUTHOR/UNVERIFIED. This is exposed
to fixed B2 proof; it is NOT the independent reconstruction and does not
replace the complete arbitrary-n algebra. No mathematical computation used.

## Exact tube conjugation

Write rho=xX+yY, h=1-rho, J=-Ypartial_X+Xpartial_Y,
D=partial_s-tau J, beta=D rho=xi1X+xi2Y. From the actual metric,
Delta=Delta_perp-h^-1(xpartial_X+ypartial_Y)+h^-1D h^-1D.
Here Dh=-beta andDh^-1=beta h^-2; the longitudinal part is
h^-2D²+beta h^-3D, with derivatives acting on every coefficient to the right.

For U=h^-1/2 W, the transverse scalar contribution is
(3/4-1/2)Kc h^-2=Kc/(4h²). Also
D h^-1/2=beta/(2h^3/2),
D²h^-1/2=(D beta)/(2h^3/2)+3beta²/(4h^5/2).
The scalar longitudinal contribution after conjugation is
(D beta)/(2h³)+(3/4+1/2)beta²/h⁴.
The W-derivative coefficient is2beta h^-3, precisely D(h^-2).
Thus the FULL conjugated operator is

 Delta_perp+D(h^-2D)+k²+Kc/(4h²)
                   +(D beta)/(2h³)+5beta²/(4h⁴).

Expanding through transverse degree2 yields the printed L0,L1,L2, with
no degree-lowering-one piece. Therefore W_(n+3) cannot enter the degree
n+2 PDE source but MUST enter degree n+4 wall composition through the
quadratic wall shift. This asymmetry is structural, not a removable term.

## Potential-block all-n cancellation checked explicitly

Set M=n+1,N=(n+1)(n+3). To isolate contributions of the V0 term in the
printed intermediate formulas, regard V0 as a formal scalar tag in those
positions while keeping the separately printed curvature/frame terms.
The dependence through ell is absent. The potential part of p is
p[V0]=-V0/(4M); B_n=n[v+M ae] contains no V0.

In Sigma/n, its n p(b-f) term contributes v V0/(2M).
The V0 terms of the COMPLETE W_(n+3) derivatives are

 Z1[V0]=n eV0/2-(n+3)n eV0/(4M),
 Z2[V0]=(n+3)n aV0/(4M)-n aV0/2.

The first terms n eV0/2 and -n aV0/2 come from the FULL L0 W_(n+1)
source. Hence (aZ1-eZ2)/n contributes
ae V0[1-(n+3)/(2M)]=ae V0(n-1)/(2M).
The -VB/[2n(n+3)] piece contributes -V0[v+M ae]/[2(n+3)].
Other printed pieces have no occurrence of this tagged V0. Sum:

 F_n[V0]=V0{v[1/(2M)-1/(2(n+3))]
      +ae[(n-1)/(2M)-M/(2(n+3))]}
          =(v-2ae)V0/N.                            (M8)

This equals the target residue block2R[V0]/N because
R[V0]=(v/2-ae)V0. There is NO V0 constant left in B. Omitting the two
L0 W_(n+1) terms would subtract aeV0 from F_n; that is exactly the old
incorrect constant described in the preserved author correction. This is
an all-positive-even-n identity, including2, not numerical evidence.

## Highest wall coefficients

At the first unsolved row, d1-d2 appears only in W_n's degree n+4 wall
shift, contributing d1-d2 to F_n. The fourth jets c,g contribute
-(n+1)(ec+ag) from Sigma's direct shifts and+(n+3)(ag+ec) through
aZ1-eZ2. Their total is2(ag+ec), independent of n. These agree with
J5 and B; there is no fourth-jet residue in R. All lower coefficients
remain part of the required complete algebra, not inferred from these checks.

## Period and unit invariance

M1 main note derived the full row L_(n+2)z=-n(n+4)h_nF_n and all its
homogeneous constants. The two weighted derivative identities follow
directly fromw'=2delta w/tau, using the explicitly displayed Vaux.
They require full cubic periodpsi(L)=0, not pointwisedelta=0.

Multiplication of actual U by the nonzero real unit h^1/2 is triangular
in finite transverse degrees and periodic in s. At the first unsolved
degree it changes a selected particular homogeneous polynomial byQ of
degree n+4, whose PDE source changes byDelta_perp Q and whose ray values
change byQ. Exact angular Green identity(M4) cancels these two changes.
Earlier zero PDE/wall residuals do not acquire a new contribution. The
corresponding degree n+2 resonant coordinate changes by a known periodic
function; its full period derivative integrates to0. No later homogeneous
constant is silently discarded, and no analytic extension is used.

These checks support the complete candidate and fix interfaces. They do
NOT prove all remaining lower-jet/frame rational coefficients. That exact
whole proof is the integrated author's and fresh independent task. Target
and remaining geometric scope unchanged.
