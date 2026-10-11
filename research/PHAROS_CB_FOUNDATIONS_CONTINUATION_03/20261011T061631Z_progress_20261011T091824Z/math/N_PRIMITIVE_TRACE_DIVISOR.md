# Actual phase-compatible traces: primitive factor and the remaining divisor

Status: OPERATOR PROOF DRAFT, UNVERIFIED; not a native accepted fact and not a fresh nonauthor reconstruction. Written after reading MAIN_09, the operator all-jet criterion, the accepted N control statement, and the original source below. This is a local algebraic refinement of the actual trace problem, not an original-pair uniqueness theorem. No simple-zero or coprimality assumption is added to the physical problem.

Dependencies:
- complete Green trace and real phase map from native fact ccec61f8b1a236b2;
- historical C055(B) analytic outer-wall input, with precisely the strict-N scope and reading ledger in OPERATOR_N_ALL_JET_SOURCE_CRITERION.md;
- Malgrange, Ideals of Differentiable Functions (1966), Chapter III section3, Corollary3.6 (analytic AND formal division), Corollary3.7, Theorem3.9 and Lemma3.10 (factoriality). The analytic preparation proof Theorem3.1 and proofs of3.6--3.10 were opened and read for this note. This external input is NOT a new Pharos acceptance.
No additional physical source, incident direction/frequency, or independently realizable wall trace is introduced.

## 1. Exact local module

At any point p of the analytic outer wall let O_p be the real analytic germ ring in two chart coordinates. Write

  r=a+i b=partial_nu+ U,  w_h=c_h+i e_h
      =-integral_Gamma- h(y)q(y)P(x,y)dS_y,  h real,
  A h=Im(conjugate(r)w_h)=a e_h-b c_h.

Here all inner sources, the full outgoing Green kernel, and both original walls remain. The separated-wall Green field and the actual r are analytic in this chart. Neither a nor b is required to be nonzero at p. The joint germ r is not zero (indeed the physical Cauchy-uniqueness argument already recorded gives a nonzero real component germ).

Factoriality supplies a greatest common divisor d of a,b, including multiplicity, and write

  a=d a_0,  b=d b_0,  gcd(a_0,b_0)=1.                  (N1)

The gcd is defined only up to an analytic real unit; all following conditions are invariant under that choice. The ideal (a_0,b_0) need NOT be the unit ideal: both primitive components may vanish at p. We do not confuse coprimality with a Bezout identity in a two-variable local ring.

The exact identity is

 {w in O_p+i O_p: Im(conjugate(r)w)=0}
                    =(a_0+i b_0) O_p.                (N2)

Proof. Cancel the nonzero d in the domain O_p to obtain a_0 e=b_0 c. If a_0 is nonzero, coprimality and prime factorization imply a_0 divides c; write c=a_0 t. Cancelling a_0 in the same identity gives e=b_0 t. If a_0=0, primitivity makes b_0 a unit and the identity forces c=0; take t=e/b_0. The case b_0=0 is included or symmetric. Conversely every displayed multiple satisfies the phase equation. Uniqueness of real analytic t follows because at least one primitive component is a nonzero germ. This proves (N2) including all degenerate points.

In particular for EVERY actual h in ker A there is a unique analytic real germ t_h with

                   w_h=(a_0+i b_0)t_h.                (N3)

The assignment is real linear on this actual phase-compatible source subspace. It is not a choice of arbitrary outer data.

## 2. Smooth lifting equals analytic divisibility by precisely d

The real outer speed required by matching is g_h=-w_h/r. We have the equivalence of germs

 exists real smooth g_h with w_h+r g_h=0
   iff t_h belongs to d O_p
   iff exists real ANALYTIC g_h with w_h+r g_h=0.       (N4)

Only the smooth-to-analytic direction needs proof. If matching holds, continuity and the dense set where a_0+i b_0 is nonzero imply t_h=-d g_h as smooth germs. Taking Taylor series gives formal divisibility of the analytic t_h by the analytic nonzero d. Choose real linear coordinates making d regular in the last variable y. By analytic division (Malgrange III3.6),

                    t_h=d Q+R,
       Q analytic, R polynomial in y of degree<ord_y d,
       with analytic coefficients in the other variable.

Taking Taylor series gives a formal quotient -Tg_h as well as TQ and a formal remainder TR. The uniqueness of FORMAL division in the same theorem implies TR=0. Analyticity then gives R=0, so t_h=d Q, and g_h=-Q on the dense set d!=0 and everywhere by continuity. The reverse implications are immediate. Units and chart changes preserve this conclusion.

Thus the unrestricted degeneracy question is sharper than a rank/transversality test. If d is a unit, phase compatibility alone already gives an analytic lift, even when both primitive components vanish and the differential has deficient rank. For example a=x^2,b=y^2 have no common analytic prime factor, yet their joint zero is highly nontransverse. This example illustrates algebra only; it is not an obstacle or physical counterpair.

If d is not a unit, (N4) retains its full multiplicity. A real analytic divisor can have only an isolated real zero (for example x^2+y^2), so this note does NOT equate nonunit d with a smooth real zero curve. It does not assert that physical r is primitive.

## 3. Weierstrass remainder of the ACTUAL source

For a chosen point and coordinates with d regular in y, write d=uD with u an analytic unit and D monic distinguished of degree m. Divide the actual t_h by D:

 t_h=D Q_h+sum_(j=0)^(m-1) R_(h,j)(x)y^j.              (N5)

Then the exact unpaid local condition is R_(h,j)=0 AS ANALYTIC GERMS for every j. These are finitely many one-variable analytic functions, hence generally infinitely many scalar Taylor conditions; no finite-codimension claim is made.

The earlier full-source jet criterion still expresses every necessary scalar test as

 ell(J_p^N w_h)
   =-integral_Gamma- h(y) ell(J_(p,x)^N[q(y)P(x,y)])dS_y,

where ell annihilates real multiplication by J_p^N r. Formula(N4) explains algebraically which common-divisor content these tests detect after Ah=0 has been imposed. This note has NOT shown that every actual phase-compatible source makes the remainders(N5) vanish.

Across overlapping charts any existing quotient agrees on the dense nonzero set of r. Hence local analytic lifts, WHEN(N4) holds at every point, glue to a unique global analytic real speed. No uniform analytic radius/estimate across geometries, and no lifting for all of ker A, follows without these conditions.

## 4. First unpaid physical implications

1. At points where the actual r has a nonunit common real analytic divisor d, prove from the complete inner-source formula plus the original pair constraints that d divides t_h for the needed actual h. Alternatively identify a useful necessary restriction from a nonzero remainder. Showing primitivity of every physical r would also settle this local lifting step, but it is NOT assumed or proved here.
2. Even complete local lifting does not eliminate a radiating element of the full adjoint kernel and does not exclude the original hypothetical pair. The separate global source/radiation identity and prescribed plane-wave consumer remain unpaid.

General N/X/CB/SC stay OPEN. This draft can be considered as a scoped intermediate candidate only after actual author/source audit and native verification. No fact_id is assigned.

## 5. Source and actual reading

Primary original:
https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf

Malgrange Chapter III section3, specifically3.1,3.6--3.10; theorem identifiers, rather than inconsistent PDF/footer pagination, govern the citation. The original local PDF and text are literature/analytic_outer_wall/Malgrange_1966.pdf and .txt. The text's form-feed line counts differ between rg and Python splitlines; theorem identifiers govern the citation. The theorem3.9 proof uses induction, Weierstrass preparation and the prime-polynomial lemma3.10; its division-based primality proof was actually read, not inferred from a search snippet. The complete book and preceding general algebra chapters were not re-read. The mathematical argument above is an original synthesis, not a verbatim source quotation.
