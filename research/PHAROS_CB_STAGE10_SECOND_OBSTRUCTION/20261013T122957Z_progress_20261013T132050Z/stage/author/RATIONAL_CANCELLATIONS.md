# All-n cancellation supplement to FIRST_FORMULA

AUTHOR_UNVERIFIED, internal part of the proposed whole theorem. Not a separate fact.

## Complete W5 derivative cancellation

Write G_{5,q}=(g^c_q,g^s_q) for (4) and U_{i,5} for (3). At the two actual rays, the normalized first derivatives of the complete fifth section are

    D1:=partial_(w1) W_(n+5)(v1)/h_n
      =-(n+5)U_(2,5)-g^s_(-3)/[2(n+1)]+g^s_(-1)/6
                         -g^s_1/[2(n+3)]+g^s_3/2,
    D2:=partial_(w2) W_(n+5)(v2)/(sigma_n h_n)
      =(n+5)U_(1,5)+g^c_(-3)/[2(n+1)]+g^c_(-1)/6
                         +g^c_1/[2(n+3)]+g^c_3/2.       (12)

Proof: put d=n+5,m=n+q. Before inverse-Laplacian division, the sine multipliers in D1 are m-d sin(q pi/2), and the cosine multipliers in D2 are d-m sin(q pi/2). Divide each by (d-m)(d+m). For q=-3,-1,1,3, sin(q pi/2)=1,-1,1,-1. The two lists reduce exactly to the four displayed coefficients. This checks both original wall directions; there is no n+4 factor left.

Consequently in (9) one can replace U_(1,6)+U_(2,6) by their sums restricted to j<=4, plus a D1+e D2. The source G5 and U_(i,5) have denominators dividing (n+1)(n+2)(n+3) at the relevant frequencies. Thus

    D_*(n)=(n+1)(n+2)(n+3)(n+5)

clears E_n pointwise. The existing O(n^6) bound and E_0=0 show that D_* E_n/n is a polynomial of degree at most 9. This degree is a bound, not a claim of exact degree.

## The n=-2 residue is a periodic transport derivative

The finite formulas give rational functions of the real parameter n, although their physical interpretation is required only at positive even n. To analyze the only even pole, expand the rational families at n=-2, while retaining signed angular modes. Multiplication by h_n is analytic in n and periodic in s because psi(L)=0. Every possible pole at n=-2 is simple by the denominator table.

The sections of relative degrees 0 and 1 have no pole. The only pole of V2 at n=-2 is its free sine coefficient Z_n, and its actual frequency is n+2=0; its physical residue is therefore zero. The particular q=0 coefficient has denominator n+1 and is regular. Thus the residue of the entire degree-zero section W_(n+2) is zero.

For V3 the possible singular particular mode q=1 has degree n+3=1 and frequency n+1=-1. Its harmonic corrections at q=3 have frequency 1. Formula (6) subtracts its cosine residue; formula (7), using sin(3pi/2)=-1 and sin(pi/2)=1, adds the same sine coefficient. Hence the cosine residues cancel through cos(-theta)=cos(theta), and the sine residues cancel through sin(-theta)=-sin(theta). The response of the Z_n pole also has the factor n+2 and is regular. The full degree-one residue is zero. These checks are necessary: individual tagged coefficients can have poles even when the physical section does not.

At V4, the q=-2 particular has denominator n+1 and is regular. The potentially singular q=0 mode now has degree 2 and frequency -2, and q=4 is harmonic frequency 2. The only remaining q=2 singular sine mode has frequency zero and is zero physically. Thus its entire residue is a genuine homogeneous polynomial of degree 2. The differentiated finite PDE and wall identities imply that this residue is harmonic and vanishes on both axes: all lower full residues were zero. Therefore it is chi(s)H_2 for a smooth periodic chi. This conclusion is independent of the tagged representation.

At V5, the residue is consequently the unique degree-3 response

    -2 chi(s)[a C_3+e H_3].

There are no other poles from inverse factors at n=-2 after the full sections are combined; their Laplacian source has zero residue, and the two degree-3 wall values are forced by chi H2. Equivalently this follows directly from (12).

The residue of the complete degree n+6=4 raw residual is therefore exactly L_2 chi, by the same directly computed leading transport response used in the accepted fact. Its normalized periodic integral is

    integral_0^L L_2 chi/[c_(2,1) h_2]
      =integral_0^L (chi/h_2)'=0.

The conversion from raw residual to Theta is analytic and nonzero at n=-2: c_(n+4,1)h_(n+4) specializes to c_(2,1)h_2. Likewise n(n+5)/(n+4) specializes to -3. Thus the residue at n=-2 of Theta_n/[n(n+5)/(n+4)] is zero.

Let S(n) be the rational function defined by the explicit integral E_n/n, with the weight w²/tau as in (10). Its pointwise denominator divides D_*, its n=0 pole is already removed, and the preceding argument removes its integrated n=-2 pole. Hence

    D_odd(n) S(n) is a real polynomial of degree at most 8,
    D_odd(n)=(n+1)(n+3)(n+5)>0 for all n>=2.          (13)

This includes J7, so D_odd(n)[J7+B_n^(2)] is this same polynomial. Its coefficients are fixed finite integrals of the fully explicit formulas. No finite-degree interpolation is used to assert polynomiality: (13) follows from the frequency-resolved denominator, growth, and residue proofs. Nine values at the even nodes 2,4,...,18 can subsequently recover its coefficients exactly if desired.

## Computation, only as local evidence

The framed script computation/stage10_max2_angular_probe.py was run through pharos compute default tier. It uses an independent rational-function-in-n implementation of the real pair/jet maps, with nonconstant rational longitudinal jets and a fully forced z. Its first forced even compatibility vanished exactly (constant and first s coefficient). The normalized local second row had denominator 3072(n+1)(n+2)(n+3)(n+5), numerator degree 7. This supports the even-pole and pointwise W5 cancellation audit, and suggests further leading-degree cancellations. It does NOT prove periodic integral cancellations, any statement for all geometry, or the exact maximal degree of the integrated polynomial. The written proof (12)--(13) does not rely on those test numbers.
