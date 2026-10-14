# Author-exposed nonauthor audit of the complete cubic fourteen-jet exclusion

Checker: native Pharos sub43, same Stage11, project `cb-uniqueness-20261010t153933z`. This is a bounded reconstruction of one complete candidate. It is advice to the authors/main, not a blind review, native verifier acceptance, or a general-CB dependency-chain review. Main alone owns any later submission decision.

## Result and exact object

**No mathematical gap was found in the frozen candidate at its stated scope.** The conclusion is the original-pair exclusion under the printed exact fourteen-jet hypothesis, for every fixed real eta != 0 and every original k > 0. It is not a conclusion about arbitrary cubic jets, arbitrary Q=3 geometry, general N/X, CB or SC. No statement or proof was repaired or changed during this audit.

The checked proof is the entire 499-line, 23307-byte `authors/B/round04/PROOF.md`, SHA256 `25924ac9902e8abc4ad79091e8bf02d5f59a354c373ce7a556dbbc2f34ab92dc`. The entire 69-line `STATEMENT.md` has SHA256 `5eabc81861a937436106fc5e1de954842d8f17ec164796fe68c983749cf98575`. `PREPARED_PAYLOAD.json` has SHA256 `676696fe7f9fb4773a4c33de993db4d5ace2e29cf0c7c30916cda953c4bb3283`; its decoded statement and proof are byte-for-byte identical to these frozen files, including their terminal bytes. Its source is `fc74ff93bc6aca90`, and its four predecessors are exactly the four carrying facts discussed below. The frozen source readback's decoded evidence is also byte-identical to this proof. This is the cubic candidate, not a repeat of accepted `2978768bbff6e4fe`, and not `WHOLE_Q3_DEVELOPING.md`.

Every necessary carrying proof was read in full, with versions and exact ranges in `READ_LOG.md`. One native `fact_get` attempt failed with `Error executing tool fact_get`; the fallback was the original project's actual `fact_graph/facts/<id>.md`, frozen and hashed, not a summary or another project's artifact. The historical author-status strings inside some accepted proof bodies were not confused with the status of the new candidate. No main opinion or author's computation script was used as a premise.

The remainder of this report explains the entire carrying argument. Line references to the candidate mean the frozen `input/PROOF.md`.

## 1. Actual physical entrance and the two origins

The fixed k and d are chosen before the obstacles, and p=exp(ik d dot x) retains coefficient one. Each complete sound-soft field exists on its own connected exterior, has zero trace on its entire own wall, and has outgoing scattered part with the stated FF4 normalization. Equality of the complete far fields identifies U1 and U2 on the unbounded common component E only. At an exposed transverse wall intersection the two fluid defining functions and a curve coordinate give a connected local positive quadrant. It meets E by exposure and is therefore contained in E. Equality of interior derivatives there and smooth own-wall limits gives a common full one-sided jet at the curve, with both original zero-wall substitutions. There is no physical continuation through material or identification on a hidden common-fluid component.

This is exactly the entrance proved in `e134fee5ad2d6fa8` 183–210 and `2c98210dc59fde04` 587–601. Boundary smoothness is regularity of an existing solution; no invertibility of an interior problem, nonresonance, analyticity of the walls or convergence of their Taylor series is assumed.

The real span V of Re U1 and Im U1 has dimension two. Every nontrivial real combination has an incident sine or cosine of nonzero constant amplitude on the ray R d, plus O(1/R), so it is not zero in the connected own exterior. The finite-boundary-order proof in `2c98210dc59fde04` 293–402 applies to every such real combination. Its harmonic lift is on the actual one-sided smooth graph; it is not a reflection through a wall. Thus at the selected point a nonzero physical real phase cannot have every full boundary derivative zero.

The section-germ argument in `352e15c5acb74e86` 179–228 then supplies a least transverse degree n, even and at least two, for each nonzero real phase. All lower section germs vanish on a common small arc, and the first section is A(t) Im(X+iY)^n. This is a germ statement: A(0) may be zero. The coordinate conversion is essential: e1=nu2, e2=nu1, tau_old=-tau, beta1=6 f_(1,3), beta2=-6 f_(2,3). Consequently the exact undivided first transport is

    T_n A = tau A' + [tau'/2 + (n+1)delta] A = 0,
    delta = f_(1,3) + f_(2,3).

Here tau'(0)=1 and delta(0)=-1/6, hence the accepted indicial classification (`352e15c5acb74e86` 629–699) has h=1 and P/Q=1/3. Its allowed origins are precisely n=2+6j, j>=0, and alpha_n=(n-2)/6. With tau=t kappa,

    mu=delta/tau+1/(6t), M(t)=integral_0^t mu,
    h_n=t^alpha_n |kappa|^(-1/2) exp(-(n+1)M),

the full two-sided smooth homogeneous kernel is one-dimensional, spanned over R by h_n. Smoothness at zero matches the two punctured-side constants; there is no additional one-sided or flat homogeneous freedom.

Take two independent elements of V. If their origins coincide, their leading amplitudes are c1 h_n and c2 h_n with real constants. Subtracting (c2/c1) times the first field from the second gives a nonzero actual real phase whose origin m is finite and strictly greater. This is the accepted argument at `352e15c5acb74e86` 813–843. Both n and m are in 2+6 Z_{≥0}. This uses neither the Q=1 first-successor theorem nor a periodic inverse through a twist zero. The nowhere-zero-twist theorem in `5c672a0e2a039ba2` is used below only for its exact finite tube algebra.

Both original normal sources are retained. For a normalized origin h_n their first coefficients on walls 1 and 2 are respectively n h_n and -(-1)^(n/2)n h_n. Actual unit normals, the real gauge and subsequent wall substitutions are triangular in transverse degree; none replaces a source by freely prescribed data. The two phases are components of the same fixed experiment, not two illuminations.

## 2. Complete operator, all angular modes and actual forced rows

From the actual metric

    h^2 dt^2+(dX-tau Y dt)^2+(dY+tau X dt)^2,
    h=1-rho, rho=xX+yY,

the gauge v=h^(1/2)U has exact operator

    Delta_perp + D_t(h^-2 D_t)+k^2+Kc/(4h^2)
               +zeta/(2h^3)+5 beta^2/(4h^4),
    D_t=partial_t-tau Jrot, beta=D_t rho, zeta=D_t beta.

This follows by product differentiation as in the fully read carrying proof `5c672a0e2a039ba2` 272–340, also reconstructed in `352e15c5acb74e86` 230–283. Expanding the powers of h gives exactly candidate (1.1): the coefficients of rho^a D_t^2, rho^(a-1) beta D_t, Kc rho^a, rho^(a-1) zeta and rho^(a-2) beta^2 are respectively a+1, a(a+1), (a+1)/4, a(a+1)/4 and 5a(a-1)(a+1)/24. Zero prefactors are removed before negative powers are interpreted.

To determine a row at transverse degree n+8, its bulk source has degree n+6. Hence every Q0 through Q6 may contribute, while Q7 and higher cannot. A wall coefficient of normal order a first raises a degree by a-1; thus all wall coefficients through nine may contribute, and orders ten and higher cannot. The actual curved geometry keeps every such term. Only the exact reference geometry has Q_a=0 for a>0 and odd sections zero.

There is no small-origin angular deletion. A homogeneous bulk source at target degree d is a polynomial of degree d-2, so all its signed Fourier frequencies satisfy |q|<=d-2. The inverse denominator d^2-q^2 is strictly positive. If a shifted frequency becomes negative at n=2, its sine sign must be combined using H_{-q}=-H_q and C_{-q}=C_q; it is not dropped. At zero frequency H0=0 but C0=1 remains. Equivalently one performs the inverse on the full homogeneous polynomial space, which automatically enforces these identities. The reference support q_relative=0,2,...,r is proved invariant because Q0 preserves angular frequency and harmonic additions introduce only the current top frequency. It is not a cutoff imposed on actual curved states.

At every degree the particular solution has zero top harmonic part. The first complete wall fixes its harmonic cosine. The second wall fixes the harmonic sine at odd degree and supplies compatibility at even degree. The even free sine is retained as a function. A change at degree j has its entire degree-j+1 odd response, and its next compatibility is

    j/(j+1) [tau z' + (tau'/2+(j+1)delta)z].

The coefficient is the raw angular transport in `352e15c5acb74e86` 567–595 divided by its target degree j+2; this is the endpoint-residual convention used in candidate (2.4). The cancellation of the two quadratic-wall products is part of that calculation, not an assumption that those actual coefficients vanish.

After setting the leading constant to one and writing z=h_n Z_l at j=n+2l, this becomes

    (n+2l)/(n+2l+1) h_n A_l Z_l,
    A_l=tau partial_t+2l delta.

Thus the candidate's factors (n+3)/(n+2) and (n+5)/(n+4) in its two inverse equations are correct. Both lower states must be rebuilt after solving; the candidate does so. The free sine at n+6 is set to zero solely to name the final load E3. The actual unknown still has its full A3 transport.

## 3. The two inverses and the necessary delayed residue

For Z=t^r exp(-2lM)Y, the equation A_l Z=g becomes

    (t partial_t-b)Y=t^-r exp(2lM)g/kappa,
    b=l/3-r.

For l=1,2 and integer r, b is never an integer. The displayed Taylor-subtraction/integral formula (1.4) is a genuine inverse on smooth germs: each Taylor monomial is divided by j-b, and differentiating the integral term returns the smooth remainder. Choosing H>b makes its kernel integrable with every fixed t derivative. The construction is two-sided in signed t. A nonzero homogeneous power with noninteger exponent cannot become smooth after multiplication by any integer power of t. Therefore the inverse is unique on the union of finite Laurent-smooth germs and preserves each F_r=t^r C-infinity.

This also controls a physical phase whose alpha_n is large. Its actual free amplitude divided by h_n is some finite Laurent-smooth germ, even if its initial apparent pole bound depends on n. Uniqueness forces it to equal the constructed inverse, with the stronger uniform pole bounds used later. No homogeneous constant or negative Laurent term can be added at the two nonresonant stages.

At l=3, put w=t^-1 exp(6M). Since w'/w=6delta/tau,

    (w Z)' = (w/tau) A3 Z.

The derivative of any finite Laurent-smooth germ has zero t^-1 coefficient, including with flat smooth remainders. Consequently every actual final row requires

    C_n=(1/n) Res_0[(w/tau)(E3/h_n)]=0.

This is necessity only. It neither asserts that a residue-zero formal state realizes a physical field nor ignores other smoothness conditions. The last unknown homogeneous freedom is killed by the derivative residue, not removed from the original field.

## 4. Exact reference recursion and both complete inverse states

In the reference, h_n=t^alpha, tau=t, delta=-1/6, K=k^2 and nabla=partial_t+alpha/t. A cosine/sine coefficient pair at frequency n+q has first-order D action

    (c,s) -> (nabla c-(n+q)t s, nabla s+(n+q)t c).

Squaring this and adding K gives exactly candidate (2.1), including the term from differentiating t. At relative degree r the particular coefficient is minus this Q0 action on degree r-2 divided by (r-q)(2n+r+q). These denominators are nonzero for every n>=2 and every generated q<r. The odd states vanish in the reference because both walls are odd in their normal parameter and the bulk preserves parity. This argument does not set actual odd states to zero in the transfer.

The entire wall-coefficient rule can be derived without the claimed tables. Write a homogeneous angular monomial of degree n+j and frequency n+q as z^A conjugate(z)^B, with A=n+(j+q)/2 and B=(j-q)/2. On wall 1, z=r(1+i b1 r^2); on wall 2, z=i r(1+i b2 r^2). The coefficient at wall multiplicity h is therefore i^h times

    D_(j,q,h)=sum_(v=0)^h (-1)^(h-v) binom(A,v) binom(B,h-v).

Separating real and imaginary parts gives candidate (2.2)–(2.3), including the factor i^q at the normalized second wall. Solving the first-wall cosine and eliminating it from the second gives the full residual

    R_r=u1-cos(r pi/2)u2
        +sum_q [1-cos(r pi/2)cos(q pi/2)] p_(r,q,c).

This derives (2.4) with its signs. No wall term or derivative is available to discard in these finite coefficient operations.

Starting from the leading sine 1, the degree-n+4 residual with Z1=0 is exactly

    -(n+2)/(n+3) (t partial_t-1/3)(eta A),
    A= -n(n-2)(5n+14)t^-1/[48(n+1)(n+2)]
       -3Kn t/[2(n+1)(n+2)]
       -3n(n^2+4n+2)t^3/[8(n+1)(n+2)].

Thus the entire first inverse is Z1=eta A, not merely its first parameter variation. Rebuilding with this state and Z2=0, the degree-n+6 residual is exactly

    -(n+4)/(n+5) (t partial_t-2/3)(B0+eta^2 B2),

where T=(n+1)(n+2)(n+3)(n+4), T2=(n+1)(n+3)(n+4), and

    B0= -n(n-20)(n-14)(n-8)(n-2)t^-4/(41472T)
        -Kn(n-8)(n-2)t^-2/(576T)
        -n[54K^2-35n^4-464n^3-1558n^2+596n+3912]/(1728T)
        +Kn(2n^2+5n+6)t^2/(16T)
        +n^3(3n^2+20n+24)t^4/(32T),

    B2= n(n-8)(n-2)(5n+14)(5n+32)t^-2/(4608T2)
        +Kn(5n^2+76n+188)/(32T2)
        +n[144K^2-59n^4-724n^3-3030n^2-5312n-3280]t^2/(128T2)
        +9Kn(5n^2+36n+58)t^4/(80T2)
        +9n(n^2+4n+2)(n^2+8n+14)t^6/(128T2).

These are the complete expressions (3.1)–(3.4); the eta-independent B0 is essential in the final source. The finite identities are checked by the preceding binomial and differential formulas with every Laurent monomial retained. In particular the second row has zero linear coefficient and no cubic coefficient. The potential cubic wall terms from V0 occur as b1^3+b2^3; the q=2 cosine of V2 is multiplied by b2^2-b1^2, and the q=0 cosine by b1^2+b2^2. Their parameter degrees, and the zero sine projections at those shifts, give the stated cancellation rather than a sampled parity guess.

The independent exact reconstruction recorded in `COMPUTATION_LEDGER.md` derives these two inverse states before comparing them with the printed formulas. It works over Q(n), retaining all t, eta and K powers, and verifies both rebuilt lower rows identically. This is an arithmetic corroboration of the finite written coefficient identities, not a substitute for the physical or smooth-germ arguments.

After the two inverses, V2, V4 and V6 have eta-degree at most 1, 2 and 3. A wall shift of multiplicity h raises it by at most h, so the last complete load has degree at most four. At eta-degree a every coefficient has Laurent t parity a modulo two: nabla and multiplication by t each flip parity, their combined first-order D does likewise, D squared preserves it, and each eta wall factor is eta t. The two diagonal inverses preserve parity. The residue extracts t^1 and hence retains only a=1,3. Therefore the whole residue is exactly eta f1+eta^3 f3 for arbitrary eta, with no higher tail or smallness assumption.
