# Main18 — complete angular radiation behind the phase-load adjoint

Stage11 personal continuation, AUTHOR_UNVERIFIED. This checks the global angular meaning of MAIN15 and N05's first forced-field formula. It is not a new source sign or accepted theorem. Initially take a smooth volume load f supported in the closed shell; every extension to the actual canonical H^-1 load still needs the full source/trace proof assigned to N05.

Let v_f be the outgoing solution of Lv_f=-f in the complete G_-, with zero trace on the original inner wall. Its FF4 far field is A_f. Write S_-=I+i alpha Fcal_-, alpha=k/(8pi²), for the ordinary unitary scattering operator. If R denotes the original total-field restriction map g↦U_-[g]|Omega, then the expected COMPLETE identity is

    R^dagger f=S_-^* A_f,
    T D f=-S_-^* A_f.                               (18.1)

This is stronger bookkeeping than evaluation at the original d and still does not set A_f to zero.

To derive the first formula with all directions retained, full Green representation and reciprocity for the original Dirichlet obstacle give the bilinear mixed-source identity

    A_f(theta)=int_Omega f(x) U_-[-theta](x) dx.

It can be proved directly by pairing the outgoing forced field with the actual incident-plus-scattered total field, keeping its incoming plane flux and the complete inner-wall Dirichlet condition. The full time reversal of an actual incident g is J S_-g, where Jg(theta)=conjugate(g(-theta)). Thus for a point direction d,

    conjugate(U_-[d])=U_-[-d]-i alpha U_-[J F_d],
    int f conjugate(U_-[d])
       =A_f(d)-i alpha int A_f(theta)conjugate(F_d(theta))dtheta.

The right side is exactly (S_-^* A_f)(d), since F_d is the d-column of the COMPLETE far-field operator. It uses no additional measured equality. Extending by linearity/duality proves the full angular relation. MAIN15's independently derived TD=-R^dagger then gives the second identity in(18.1).

For the same smooth forced field, the complete exterior energy identity has

    Im int_Omega f conjugate(v_f)=-gamma ||A_f||²,
    gamma=k/(16pi²).                                (18.2)

Indeed the inner trace is zero, the outgoing outer flux is +gamma||A_f||², and Lv_f=-f fixes the minus sign. No positivity of f or of its real part is assumed.

Under the original equal-data hypothesis, a phase separator annihilates e=U_-[d], hence only

    (S_-^* A_f)(d)=0,
    A_f(d)=i alpha(A_f,F_d).                        (18.3)

An angular function can satisfy this one linear constraint while its norm is nonzero; neither(18.1) nor(18.2) turns it into A_f=0. The positive FREE pairing int f conjugate(p) is a different transform, with the forced wall correction retained. Any future radiative estimate must bound the actual f–v_f pairing and this wall correction, rather than silently identifying free and distorted transforms.

If the much stronger Df=0 were independently proved, injectivity of T and unitarity would give A_f=0, so v_f vanishes on G_+ by Rellich. Its shell restriction would then have zero outer Cauchy data and zero inner trace, but its inner conormal would remain a possible source. This characterizes a nonradiating forced field, not a homogeneous shell eigenfunction or an immediate contradiction for arbitrary f. The source cannot be dropped when using continuation.
