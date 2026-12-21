# Removing the phase average on each finite scale

## JG1. A quantitative step

Fix the grade $m$ as in JF1. The finite orders needed there, in the solver JB3, the old wall and column estimates, and any prescribed finite low protection orders can all be chosen before $\delta$. In this chapter $K\ge2$ bounds these finite data on the previous chart, including a reciprocal initial angular width for local translations, the reciprocal radius of the untouched collar, the finite margins and the needed disk and field estimates. It can be increased by fixed grade-dependent constants. For clarity about polynomial dependence, the coefficients in the singular traces are finite differential expressions on fixed jets. The old inverses are used in energy bounds and fixed translated neighborhoods, as in HE1–2. High derivatives of the starting room are needed only on the old vertex chart and the fixed control patches. On the actual new annulus the equation and graph coefficients are fixed. Thus $K$ need not bound any unrelated passage derivatives. The arbitrary fixed truncations in JD–JF and the number of angular losses are fixed at this grade. All powers in $C_*$ are now fixed.

There are constants $D_m>1,\ \zeta_m\in(0,1/10)$ such that if
$$
             0<\delta<K^{-D_m}                                  \tag{JG.1}
$$
and the lower row assumption of JF1 holds on the required strip, then one step gives, on the **actual** room with $\phi=0$,
$$
       \max_{l\le m}\{\|X_l\|,\ \|Y_l\|\}
                          \le \exp(-\delta^{-\zeta_m/2}).         \tag{JG.2}
$$
Only even $Y_l$ are used. The norms in (JG.2) are at least the suprema on $|\Im\theta|\le c\delta$ with a fixed small $c>0$, which can be taken smaller for each grade. After a fixed finite number of derivative losses the same bound holds on a smaller such strip. The powers and constants in (JG.1) may be enlarged at each grade. We give the construction.

Use a slow initial width $w=\delta^{\zeta_m}$. Reserve part of it for the final estimates and split the remaining width into $L+2$ equal blocks, $L=\lfloor\delta^{-\zeta_m}\rfloor$. Within each block use a fixed finite subdivision for the estimates and their derivatives, so the individual losses are comparable to $\delta^{2\zeta_m}$. Use closed-strip suprema on all variables, controlling radial profiles by the fixed formulas and scaled derivatives. Before shrinking, one can also start at a fixed multiple of $w$, available by (JG.1) since $D_m$ can be taken sufficiently large after choosing $\zeta_m$. Choose $\zeta_m$ small enough and $D_m$ large enough that each of the finitely many polynomial factors occurring in JF, in its derivative estimate, and in the linear solver is at most $\delta^{-1/30}$, including fixed constants and log powers. This is possible: for a factor $K^P(1+|\log\delta|)^P\Delta^{-P}$ with finite $P$, first make $2\zeta_m P$ small, then $P/D_m$ small. Use this also for any fixed products of factors needed below. This explains the choice of powers in JF1.

Let $\mathfrak F$ denote the augmented map of (JF.3), and $\mathcal J$ the linear right inverse of $\mathcal P$ there. At $V=0$ in its variables the tensor is at the positive base. The initial error in the scaled upper rows is small since $u_m=\delta^{-8}$, $u_{m-1}=\delta^{-7}$ and $u_{m-4}=\delta^{-4}$. In the lower rows $\delta^{4m}$ suffices. The extra rows have zero principal starting value. Hence $\|\mathfrak F(0)\|\le\delta^{1/5}$ after an initial width block and decreasing $\delta$. Iterate
$$
                    V\longmapsto V-\mathcal J\mathfrak F(V).
$$
Each change costs at most $\delta^{-1/30}$ times the current error on its allocated block. In the next error the linear part cancels exactly, and the derivative estimate for the remainder in JF3 gives a factor at most $\delta^{1/7}$ multiplying the previous error. The estimates hold on the segment of the change because all iterates stay in the original fixed small input ball by summing the costs. Equivalently one may take a smaller ball first and apply the Cauchy estimate for the nonlinear error on an enclosing ball. This is a finite iteration, with no assertion of a fixed-width inverse at the carrier scale. All maps preserve reality and the assigned parity at the averaged equations, since reflection interchanges $\phi$ and $-\phi$.

After $L$ steps the error is bounded by $\delta^{L/7}$ on a fixed fraction of $w$. Undo the row operation and scaling of JF1. These cost at most fixed powers of $1/\delta$ including the finite derivative losses of the regular index-$-1$ term. Thus for all unscaled rows the angular averages are bounded by
$$
                    \exp(-2\delta^{-\zeta_m/2})
$$
on a remaining slow strip, with room for polynomial factors. The pressure and spectrum on which this computation was based are exact for each physical trial. We next remove the averaging completely.

## JG2. Two distinct angular shifts

Let $F(\theta,\phi)$ denote one unscaled true row on the final trial of the step. We use its double Fourier coefficients $F_{lk}$ in the two periodic variables with the usual positive exponential convention. There are two bounds
$$
  |F_{lk}|\le C\delta^{-P_m}e^{-c_m w|l-k\lambda|},\qquad
  |F_{lk}|\le C\delta^{-P_m}e^{-c_m\delta |l|}.                    \tag{JG.3}
$$
For the first bound translate the angular argument and compensate the phase as in JF3. For real $\zeta$ the row computed in the translated chart equals $F(\theta+\zeta,\phi-\lambda\zeta)$. The extracted coefficients on that chart exist and are bounded on the complex disk of shifts of radius a fixed fraction of $w$. In fact all the slow amplitudes and mean profiles on the chart still obey the bounds used in JF3, with no exponential cost from the carrier since it is unchanged. The old charts at the transition admit these translations by (JG.1). For a fixed phase one does not need slow angular estimates on individual rapid solutions: the global graph has polynomial bounds in $1/\delta$ in each required fixed derivative order even on these compensated shifts, as every rapid derivative costs at most $C\delta^{-12}$. Thus HE2 gives the claimed polynomial bound on coefficient extraction. Fourier integration at real shifts yields $F_{lk}e^{i(l-k\lambda)\zeta}$, hence gives the first inequality by analytic continuation of this scalar identity.

For the second bound keep the phase fixed and translate only on the **untouched inner collar** of radius a sufficiently small multiple of $\delta$. Its chart has analytic angular coefficients of the original baseline, and does not meet the oscillatory supports. The shift times the gradient of the cutoff is small for $|\zeta|\le c_m\delta$. One can apply the local Dirichlet lift proof of FA5 separately in the chamber quadrant and smooth half-space charts: the homogeneous local inverse with zero artificial outer trace is coercive by transverse Poincaré on this small collar, and remains bounded for such shifts by small form perturbation. Use the original solution as the lift before translating, with the cutoff zero near the artificial boundary. Its local energy has the uniform bounds of HE1. Coefficient extraction on the inner chart then costs a fixed power of $1/\delta$, giving the second bound in (JG.3). The estimates extend to the two-component version of HA since the translations use identical equations for both real components.

Taking an appropriate fraction of each exponential in (JG.3) leaves a summable majorant of the form
$$
      C\delta^{-P_m}e^{-c'_m\delta |l|}
                             e^{-c'_m\delta\lambda |k|},
$$
because $w>\delta$ and $|l|+|l-k\lambda|\ge\lambda |k|$. All nonzero $k$ contribute at most a polynomial times $\exp(-c'_m\delta\lambda)$ to any fixed derivative norm on a smaller strip of width comparable to $\delta$. The $k=0$ terms were made small in JG1. This proves (JG.2) at the true phase $\phi=0$. The use of the scalar phase is essential here: a small averaged error alone would not imply even one small simultaneous real trial.

## JG3. Sizes needed in the next step

For each nonnegative integer $r\le\lfloor m/100\rfloor$, the changes of the graphs can be required bounded by $\delta^{m/4}$ through order $r$, and the same is true of the scalar controls. Indeed the carrier costs at most
$$
         C_* \delta^{(m-9)/2-6-12r}
$$
there. The mean and the other profiles cost at most $C_*\delta^{m-9-24-r}$ in those orders with the slow losses included. The real retuning parameters follow from U7 and (AF.6) with the bounded list of directions, or the analytic inverse about the initial shapes. All these upper bounds suffice at $m\ge512$ by decreasing $\delta$ as in (JG.1). For any other fixed finite list of orders required at this or the next grade the graph bounds cost at most powers of $1/\delta$. Complex translation at a width a fixed small multiple of $\delta^{12}$ is available on the new graph even without phase compensation, since the amplitudes are holomorphic on a fixed fraction of $w$ and the former charts have a larger available width. Using the same low form margins preserves this neighborhood for the inverse estimates. The constants needed for the next application of (JG.1), **at either of the grades $m,m+2$**, thus cost at most
$$
                          \delta^{-P_m'}                          \tag{JG.4}
$$
for some fixed grade-dependent exponent. Here one includes all required finite orders for those two applications in the old data estimates before choosing $\delta$, or uses the explicit smooth radial profiles, slow-strip Cauchy bounds, and K4 on the new untouched inner collar. The latter argument for coefficient bounds uses only local energy there and the fixed wall. The preceding graph amplitudes in any additional finite orders of a fixed next grade are bounded by the old factors and explicit powers, since all earlier support changes can simply be kept outside the next angular translation chart. No uniform control of the high derivatives across grades is used.
