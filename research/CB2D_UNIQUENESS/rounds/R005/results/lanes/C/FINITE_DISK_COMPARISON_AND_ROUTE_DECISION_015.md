# R005 C015: independent finite-disk comparison and final current-route screen

Status: AUTHOR_RESEARCH. This is C's final requested nonleading assessment of the currently obtained M inputs. It reconstructs main M010, tests two remaining elementary improvements of that bound, and records the actual unproved interfaces. It is not a nonauthor acceptance and makes no impossibility claim about future methods.

## 1. The descending majorant in main M010 is valid

Write X=|F|, F=eta w, L=log Q and Q=1+R-2log rho. On |z|<B, the full original source estimate gives

    |Re F|<=A_B sqrt(1+X)+D_B+Re L,
    A_B<=C sqrt(1+B), D_B<=C(1+B).

Squaring with three terms and using X^2=2(Re F)^2-Re(F^2) yields

    X^2<=6A_B^2(1+X)+6D_B^2+6(Re L)^2-Re(F^2).

Young's inequality gives 6A_B^2 X<=X^2/2+18A_B^4. Bring X^2/2 to the left and use

    (Re L)^2=Re(L^2)+(Im L)^2,
    |Im L|<pi/2.

After enlarging a fixed source-dependent constant,

    |F|^2<=C_1(1+B)^2+12 Re(L^2)-2Re(F^2)=h_B.    (1)

Thus the specific coefficient form claimed by main M010 is correct. F and the principal L are global holomorphic functions on the SAME S, so h_B descends there. It is harmonic globally and nonnegative on the coordinate-bounded region; positivity is not asserted outside that region. The value h_B at the original basepoint has the stated quadratic B upper bound. Take B sufficiently large to include that basepoint as well as the source.

## 2. The finite-radius Poisson comparison keeps the original measure

Let g(z)>0 be the original exterior Green function and m_B=min_(|z|=B)g(z)>0. Its bounded-Dirichlet representation gives m_B>=log(B-|a0|)-C. Fix a finite parameter radius r and let Omega be the component containing zero of {|z|<B, |zeta|<r}. Use generic levels first so its compact boundary is piecewise regular; critical values and tangencies may then be approached from regular levels.

Let u_r be the harmonic Poisson extension in |zeta|<r of the indicator of |w|>T on that circle. On an artificial part |z|=B,

    u_r<=1<=g(z)/m_B,

and h_B is nonnegative by continuity from (1). On the portion of the original radius-r circle belonging to Omega, h_B/(|eta|^2 T^2) dominates that indicator. Thus the sum of these two harmonic functions dominates u_r on the whole boundary of Omega. The maximum principle gives

    mean_r 1_(|w|>T)
        <=h_B(0)/(|eta|^2 T^2)+g(z(0))/m_B.          (2)

There is no deletion of the other components or of the original circle outside Omega: their influence is already present in u_r on the artificial boundary. This is the key correct feature of the main argument.

Indicator discontinuities cause no gap. Replace the indicator from below by continuous functions that vanish for |w|<=T and lie between zero and one otherwise. On their positive set the same quadratic majorant is at least one. Apply comparison and then bounded convergence on the finite circle. At the angular limit use any T'<T, Fatou, and finally T' increasing to T. Equation (2) therefore gives the original-mu bound

    mu{|w_b|>T}<=C(1+B)^2/T^2+C'/log B.             (3)

The reflected calculation is identical. No local-cover probability has been substituted, and no stopping-time theorem is needed. Constants are uniform in B>=B0, while depending on the fixed actual source, geometry and basepoint. The estimate does not assert finiteness of the global half-coordinate moment.

## 3. Executed final improvement test A: optimize the cutoff

The free cutoff in (3) can be optimized, but that does not change the tail order. For the schematic upper bound

    f_T(B)=a B^2/T^2+b/log B, a,b>0,

write s=log B. Its stationary equation is

    exp(2s)=b T^2/(2a s^2).

It selects B of order T/log T. At that choice the first term is of order (log T)^(-2), while the exit term remains of order (log T)^(-1). This is slightly better than the illustrative B=sqrt T choice, but still gives no positive coordinate moment.

The limitation of this particular upper-bound family is elementary and exact: if B<=T, its second term is at least b/log T; if B>T, its first term is at least a. Thus its infimum cannot be o(1/log T). Positive averages of these bounds cannot improve their infimum either. This says nothing about the true tail; the true tail may be much smaller. It only shows that further algebraic optimization of the paid bound cannot supply the missing moment.

## 4. Executed final improvement test B: move the disk basepoint toward a mixed collar

One might try to make the exit coefficient g(z(a)) small by selecting a parameter point a close to a source arrival, then transfer that improved estimate back to the original angular probability.

For the SAME global disk, the angular measure based at a has Poisson density P_a relative to the original one. Put K_a=(1+|a|)/(1-|a|). Since P_a>=1/K_a,

    mu_0(E)<=K_a mu_a(E).

The positive harmonic function g(z(zeta)) obeys the corresponding Harnack lower bound

    g(z(a))>=g(z(0))/K_a.

Hence

    K_a g(z(a))>=g(z(0)).                            (4)

The exit coefficient in the uniform transferred estimate cannot be reduced below the original one by this maneuver. Equation (4) requires no regularity of a particular boundary collar. It shows that approaching the source and using only the uniform Poisson comparison exactly loses the apparent improvement. A set-dependent joint estimate could be stronger, but is additional input, not a consequence of moving the basepoint.

## 5. Full-source compatibility checks beyond the tail estimate

The complete A008 primitive calculation was read and checked. Its first integrated endpoint brackets cancel only AFTER the source integrals, and the retained second primitive is

    X_full+Y_full=(2/eta)[p^-1 U_w+p U#_w]
           +(2/eta)integral_chi (p^-1 L''+p M'')dw.

Neither the normal jets nor the final integral vanish. The leading source pole K_a''=1/[4pi(w-bar(a))^2]+lower terms gives an absolute source/path integral bounded below by a multiple of integral d epsilon/epsilon near an actual point q(b)!=0. Its signed source integral is regular only after the full-circle integration by parts. Thus iterating absolute derivative estimates is not another available way around (3).

C010's full jump insertion leaves the exact original-plane period -iF(d). C011 shows that a constant-coefficient plane annihilator removes that very period by an explicit primitive. C012/C013 retain the complete non-affine reflection forcing and its crosscuts; its physical Green term is i k^2 integral p^-1(J_phi-1)V. The latter has no paid sign or vanishing property. In a compact degree-one cycle, all of these integrals were already legitimate, so a stronger tail bound would not remove the separate source-correlation debt.

B's complete M007 range and M010 complex-annihilator inverse were also read and independently checked. The inverse is governed by the full signed-mode zero sum F_v(d)=0, and the two wall conditions retain constants s/p=c_-,c_+. The original amplitude requires c_-=c_+=-1. Its real transfer t has the exact energy representation

    t=-integral_A (|grad(p h)|^2-k^2|p h|^2).

At t=0 the full allowed annular Dirichlet eigenspace makes this form zero. Declaring it positive would drop precisely the permitted resonant directions. These author formulas are consistent and leave a scalar range-disjointness claim, not an exclusion already proved.

## 6. Nonleading research judgment for this stage

No further immediately executable, materially different M-closing calculation follows from the currently paid inputs. The requested concrete combinations have been executed: full source jumps and periods, complete reflection kernels/Volterra terms, the annihilator inverse and retained wall constants, local Hardy absorption, descending majorants, finite-disk comparison, cutoff optimization, and basepoint transfer. Their residual terms are explicit.

The present mechanisms would need new actual information of one of the following kinds: a joint-excursion estimate stronger than the separate Green barrier; control of a genuine global reflection/crosscut continuation and its full source correlation; or a restriction on the actual single-atom range beyond the indefinite resonant energy identity. None is currently a consequence of the displayed paid formulas. Repeating their algebra without such an input would repeat a calculation whose residual has already been identified.

This is a route decision for the obtained evidence, not a theorem that no stronger source estimate, no global geometric idea, or no future proof can exist. In particular the abstract strip diagnostic C014 cannot rule out an argument using the full global source growth or fixed-oval structure, which that diagnostic explicitly lacks.

First open arrow remains: the complete original coefficient-one two-phase source system forces mu(Mixed)=0 on the SAME S and original angular measure. This stage leaves M unresolved; it does not change the separately frozen C review, complete N2 entrance, X2 or the full target.

## Reproduction and provenance

The complete main M_LOCAL_HARDY_GLOBAL_TRANSFER_010 and A/FULL_ACTION_PRIMITIVE_REMAINDERS_008 bodies were read and logged with path, hash and full-file range. Equations (1)-(4) above contain the independent comparison and the two final improvement tests in full. No external theorem is imported, no physical source is optimized, and no current C-review report is read. This stage is AUTHOR_RESEARCH only.
