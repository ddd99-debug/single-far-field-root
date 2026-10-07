# Actual shell moments of the complete plane residual

## Statement and hypotheses

Let V* be the normalized attained anchor field, zero on both complete walls, and let P* be the normalized actual plane response, zero on A. Let a0,b0 be the material-outward normals of V*, and fP=P*|B. In the real fluid shell B\A every field satisfies (Delta+1)v=0. Then, as COMPLEX equalities with the actual areas,

    integral_B fP b0 dS=0,
    integral_B fP conjugate(b0)dS=0.

Consequently both integral_B fP Re(b0)dS and integral_B fP Im(b0)dS vanish. This is a genuine residual alignment identity at the actual nonspherical anchor. It is not a norm bound or a real correction theorem.

## Proof

Apply the bilinear second Green identity to P*,V* in the shell. The V* trace is zero on both walls and the P* trace is zero on A, leaving -integral_B fP b0=0. Apply it again to P*,conjugate(V*); the real Helmholtz coefficients make the conjugate a shell solution. This second use imposes no outgoing condition on conjugate(V*) and does not replace the outgoing exterior solver. It is solely a bounded real-shell identity. Adding and subtracting gives the two real-normal moment identities. Nothing passes through either material.

More generally a full outgoing transfer v=P_A[g] has v|A=g, v|B=E g, and the same identities give

    integral_B (E g)b0 dS=integral_A g a0 dS,
    integral_B (E g)conjugate(b0)dS
                       =integral_A g conjugate(a0)dS.

The sign on A is negative in the shell's outward normal; the displayed a0 is material-outward, giving the stated positive equality. Every regular-incident inner total response has zero A trace, so each complete physical source trace satisfies the homogeneous B moment identities too.

## Exact necessary constraints on an anchor correction

For the anchor real shape/source equation

    -E(a0 hA)+b0 hB+C_*eta = -fP

the entire actual source load has the two zero moments above. Testing gives

    integral_B b0^2 hB dS=integral_A a0^2 hA dS,
    integral_B |b0|^2 hB dS=integral_A |a0|^2 hA dS.

The first is a complex equality and the second is real, all on actual areas. They hold for any solution but do not produce one. They do not require division by either normal or elimination of hB. At nonzero residual the plane-modified normals and the full residual transport contribute extra terms and must be retained; the displayed anchor constraints are not copied unchanged to ell!=0.

## First unsupported inference and hostile test

Vanishing of finitely many true shell moments does NOT show the residual is in the range of the complete constrained real derivative with affordable input norm. In particular it does not determine any high-input return, kernel/cokernel, or source/geometry remainder. The phase countertest in ACTUAL_SOURCE_COUNTERTEST_001.md supplies a concrete failure of one source-only correction direction despite these exact moments: the finite phase infimum is the original nonzero residual whenever fP!=0. Full wall corrections remain open.

## Reproduction and source scope

Use T019 and C113 packet002 definitions with the C111 attained two-wall zero. Integrate Green's identity on the actual bounded shell with its true outward orientations. This is direct all-mode mathematics, not an imported positivity theorem or a spectral count. No assertion about V_P nonvanishing is used; that old assertion remains withdrawn/unknown. No service submission or new state is claimed.
