# C097 Role C round2: all-scale reflected-curvature exclusion

Complete scoped author candidate; independent review and service verification are NOT_SUBMITTED by this author. RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/ultra, fork none, backend UNKNOWN. First packet immutable. General CB/SC remain unresolved.

## Hypotheses and definitions

Fix k>0, d in S2, and the original coefficient-one plane p(x)=exp(i*k*d.x). Choose an orthonormal frame e1,e2,e3 with e3=d and e1 perpendicular to d. Let R negate x1. Write omega_i=omega.e_i and w=omega1. Fix any finite a>0, any real tau in[1/40,1/20], and any real eta in C-infinity(S2) satisfying

    support(eta) subset {|w|>=1/4},  ||eta||_infinity<=1/10.

There is no derivative-size bound on eta. Define

    F±(omega)=1±w+w^2/2-(2/5)w^2(1-w^2)+tau*w^2*omega2*omega3,
    rho+(omega)=a[F+(omega)+eta(omega)],
    rho-(omega)=a[F-(omega)+eta(R omega)],
    D±={r*omega:omega in S2, 0<=r<rho±(omega)}.

The radial notation includes the origin and defines an open material. Put G±=R3 minus closure(D±). Let U±=p+s± be their actual sound-soft fields on their whole own exteriors, solving (Delta+k^2)U±=0 and U±=0 on every actual wall; s± alone is outgoing. Denote their complete complex farfields by f±, with the frozen task normalization.

## Scoped theorem

For every allowed a,tau,eta, the complete farfields f+ and f- are unequal.

Both materials are smooth, bounded, nonempty, path connected and simply connected, with connected full boundaries and connected own exteriors: they are admissible SC and CB. They are reflected and nonnested, with no shared relatively open wall. Their only boundary intersection is x1=0, x2^2+x3^2=a^2, with constant normal angle pi/2. Their entire common fluid is connected; there is no hidden common-fluid component.

For the explicit eta=0 family, neither individual material has a continuous rotation axis, as proved by exact centered moments throughout the tau interval. No such extra symmetry assertion is required for arbitrary eta.

There is no restriction on ka, arithmetic restriction on (ka)^2, rationality condition on tau, spectral simplicity, nonresonance, finite angular cutoff, alternative illumination, matched base, or closeness of actual fields. The controls are finite changes of the actual geometry. Their effect on the physical response is not linearized.

## Carrying local obstruction

The proof uses only the following local wall jets, together with actual response reflection and nonzero finite-order own-side jets. In coordinates X=x1/a, T=sqrt(x2^2+x3^2)/a-1 and psi=arg(x2+i*x3), write b=-2/5+tau*cos(psi)*sin(psi). The plus wall near the entire crossing circle is T=g(X,psi), with

    g=X+(b-1)X^2+(1-3b)X^3
       +(-11/8+15b/2-2b^2)X^4
       +(15/8-35b/2+15b^2)X^5+O(X^6),

and the minus wall is its reflection. Equal actual full data force a nonzero smooth periodic leading coefficient A at some N=2mod4, N>=2. The first resonant curved-wall condition is

    a0*A''-(N+1)*a0'*A'+[lambda*c+V_N]*A=0,
    a0=b(1+2b), c=1-b+2b^2, lambda=(ka)^2, M=(N+1)(N+3),
    V_N=-M/8+b/4+(N+2)^2*b^2/2-5M*b^3-2M*b^4
            +(N^2-1)*(b')^2/2-(N+1)*(1+4b)*b''/2.

This identity is derived with b'' independent. Only afterward is b''=-4(b+2/5) used. For every N>=2, a0<0 and V_N>12/5. A positive periodic integrating factor gives a strict energy contradiction for nonzero A. Thus the obstruction depends on the five-jet of the actual walls along the whole exposed circle, and survives the stated arbitrary smooth controls away from it.

## Dependencies and limits

The complete finite-boundary-order smooth-wall lemma is imported with exact hypotheses from pinned C033, not from a verdict. Its statement, full proof location and hash are in DEPENDENCY_SCOPE.md. C096's exact all-mode Rellich and resonant energy-relation arguments supply the stated physical bookkeeping scope. C033 already contains the constant-rational-angle theorem and candidate E; neither is claimed as the present calculation. The pi/2 family passes that earlier leading-angle restriction.

This is a complete scoped author exclusion, not a resolution of general CB/SC or a matching construction. It makes no worldwide novelty claim. Fresh independent reconstruction remains pending. The single continuing mathematical open arrow is: determine whether a noncoercive constant-rational-angle geometry can satisfy both its complete curved-edge compatibility and its actual original-plane affine exterior matching condition.

Reproduce from PROOF.md, JET_COMPATIBILITY.md, ORIGINAL_PLANE_MATCHING.md and the exact scripts listed in REPORT.md. The superseded unshifted candidate remains in evidence/unshifted_candidate/.

