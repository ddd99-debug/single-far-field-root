# One canonical smooth auxiliary pair with flat actual far-field contrast

Complete scoped candidate, prepared for fresh checking. The general Borel
theorem used here is bound to the observed complete mathematical version
fd13ec7d99ef07e2259cd8350f58e655be9d49ef2f474acfbab1b2017bbd47fe.
Its native generation was still running when observed. Neither its eventual
status nor any previous native verdict is a mathematical premise.

Fix k=1, d=e_z, and let a<b be the first two positive zeros of the
spherical Bessel function j_1. Put

    Psi(theta)=theta_x+i theta_y,
    U0(x)=j_1(|x|)Psi(x/|x|), p(x)=exp(i x_z),
    r_*=a/2, X={x in R^3:|x|>r_*}.

U0 is interpreted by its regular entire extension at zero. Fix the exact
canonical first-order field W_p=p+V_p and real velocities f_R of M33,
the exact M47 quadratic choices v2, Zs, g_R, and the exact direct M48
third-order choices v3, Ts, h_R. No coefficient of those constructions is
reselected. In particular set

    v1=p-U0, s1=V_p, s2=Zs, s3=Ts,
    U1=W_p-U0, U2=v2+Zs, U3=v3+Ts,
    f_(R,1)=f_R, f_(R,2)=g_R, f_(R,3)=h_R, R=a,b.

For n>=4 define one infinite sequence recursively by the explicit
degree-n load, real rank-five graph correction with f_(b,n)=0, and
radial Cramer formulas in PROOF.md. At every such step the regular
degree-one coefficient is set to zero. These formulas depend only on
the already fixed prefix and n, never on a terminal truncation order N.

There exist epsilon0>0 and ONE common incident curve I(t), one outgoing
field curve S(t) on X, and two real graph-displacement curves H_R(t),
defined for real |t|<epsilon0, with all the following properties.

1. I(t,z) is entire and solves (Delta+1)I=0 in z for every t. It is
   C-infinity in t in the compact-open holomorphic spatial topology,
   including all fixed complex spatial derivatives. Its exact jets are

       I(0)=U0, I'(0)=p-U0, I^(n)(0)=n!v_n, n>=2.

   For every real parameter it is distribution-Herglotz with the
   plus-sign, complex-linear pairing E mu(x)=<mu,exp(i x dot omega)>.
   For t!=0 the correction I(t)-[(1-t)U0+t p] has a finite smooth
   spherical-harmonic density. The complete density can include the
   plane-wave Dirac mass t delta_(e_z); it is not asserted smooth.

2. S(t) is an actual smooth outgoing Helmholtz field on the same X for
   every t, with actual smooth full far field S^infinity(t). The curve
   is C-infinity on all real compact subsets of X and in every far-field
   C^m norm. Its jets are S(0)=0 and S^(n)(0)=n!s_n for every n>=1.

3. H_R is a real C-infinity curve with values in C-infinity(S^2),
   H_R(0)=0 and H_R^(n)(0)=n!f_(R,n). The domains

       D_R(t)={0} union {r theta:0<r<R+H_R(t,theta)}

   are bounded open smooth deformed balls with connected individual
   exteriors. For this one parameter interval,
   closure(D_a(t)) is contained in D_b(t); in particular they are
   distinct. Both whole boundaries stay in fixed collars inside X.
   Their first and second graph jets are precisely the fixed M47 f_R
   and g_R, and I''(0)/2 is precisely its fixed v2.

4. Let u_(R,t)^s be the actual outgoing scattered field of D_R(t)
   under the same I(t), with zero total field on the entire boundary
   and a common far-field normalization. For every q,m,L in N_0 there
   are C_(q,m,L)<infinity and 0<epsilon_(q,m,L)<=epsilon0 such that

       ||partial_t^q[(u_(a,t)^s)^infinity
                        -(u_(b,t)^s)^infinity]||_(C^m(S^2))
                    <=C_(q,m,L)|t|^L, |t|<epsilon_(q,m,L).

   This is one actual family flat to all orders, including parameter
   derivatives. It is not a separately chosen family for each L.

No convergence of the formal Taylor series or analyticity in t is claimed.
Neither exact same data at a nonzero t, graph continuation to one, nor the
original fixed coefficient-one plane-wave alternative follows. M50, M53,
and any assertion about this v2 being non-tempered are not premises.

The carrying complete proofs and primary dependency are specified by
SOURCE_BINDING.json and MINIMUM_SUBMISSION.md. The original Goal remains
open; this application has not been submitted by this author to a verifier.
