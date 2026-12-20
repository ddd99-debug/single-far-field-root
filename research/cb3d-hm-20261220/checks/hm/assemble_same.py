"""Reconstruct the same-device check from the two original self-contained proofs.
This does not invoke the service. The review inputs are never overwritten.
"""
from pathlib import Path
from hashlib import sha256

def manuscript():
    h=Path(__file__).resolve().parent
    archived=h.parent.name=="checks"
    root=h.parent.parent if archived else h
    src=root/"author" if archived else root
    def get(p,digest):
        raw=p.read_bytes()
        assert sha256(raw).hexdigest()==digest
        return raw.decode().replace("\r\n","\n")
    L=get(root/'review-loops'/'manuscript.md','7f98b0d96eb2f1cf67d51b7ec246c89c8e94166a3ed47f7caae08fd574900260').splitlines()
    T=get(root/'review-tree'/'manuscript.md','97c297a3d67b4f5929d29425e734529a9b11bbd0b90ddb3c15422f08d4e47d04').splitlines()
    join=get(src/'helix-tunnel.md','0e0af8338db62696df3462be84c33b78520516c565fa526e9231923447db2466').split('## 4. All edge orders',1)[1]
    checks=get((src if archived else src.parent/'hm-rooms-20261220')/'rooms-global-check.md','050c300463fd50e0fe99db1ca62c47ece57c1302e09c906bee30457423897867')
    join='## 4. All edge orders'+join.split(' For the nonrotational countertest')[0].strip('\n')+'\n'
    join=join.replace('orderson the','orders on the')
    order=checks[checks.index('## 6. Simultaneous'):checks.index('## 7. Scaling')]
    order=order.replace('(LC10)','(TN1)').replace('of §4 on','of the aperture estimate (Y18) on').replace('in the larger domain','in the larger domain')
    assert len(L)==1338 and len(T)==788 and 'mixed experiment' in join
    local='\n'.join(L[18:1332]).replace('mirror-tree-angle.md §5','mirror-tree-angle.md §1 (TA1) and focus-jets.md §5')
    local=local.replace('an arbitrarily small smooth $J$-even normal perturbation','an arbitrarily small smooth normal perturbation')
    physical='\n'.join(T[40:693])
    physical=physical.replace('uses $k=1$ throughout, leaving $k$ in some formulas','uses the same fixed positive $k$ as in Part A').replace(' (here $k=1$)','')
    physical=physical.replace('supported on the negative annular side of the outer rim inside a reserved collar','supported in a reserved collar on the two sides of the outer rim')
    physical=physical.replace(r"\bar v-w\bar v)-i",r"\bar v-k^2w\bar v)-i").replace("Adding twice the volume mass", "Adding $1+k^2$ times the volume mass")
    join=join.replace("In the terminology of rooms-oblique-limit-check.md, the","By (LC1)–(LC3) in A, the")
    statement=r"""Fix a physical wavenumber and a propagation direction in three dimensions. In suitably rotated length units write the single unit incident plane as $p=e^{ikz}$, $X=(x,u)=(x,y,z)$, $\varrho=|u|$, $M(x,u)=(-x,u)$, and $G_D=\mathbb R^3\setminus\overline D$. The actual total for a material is zero on its entire boundary and is this plane plus a Sommerfeld outgoing field on its entire own exterior.

There is a **single** finite smooth material $A$ and its distinct mirror $B=MA$ simultaneously satisfying the following assertions. Both are nonempty bounded open path-connected with compact connected embedded one-sided smooth boundaries of genus one, connected own exteriors, and can have no open rotational patches. There is exactly one bounded component $H$ besides the unbounded component $E$ of $G_A\cap G_B$. There is a transverse right-angle circle at $x=0,\varrho=1$ on the exposed boundary. The other crossings are allowed. Put $O=\mathbb R^3\setminus\overline E$ and $Q=O\cap G_A$. Both $Q_\pm=Q\cap\{\pm x>0\}$ are connected and communicate across the hidden disk $I=Q\cap\{x=0\}$. Each has a nonempty exposed part $\Sigma_\pm$ of the $B$ wall, facing $E$. In particular the positive side is reached through a genuine bore in the material.

* In the mixed problem take the entire negative own fluid of $A$, $I$ and the entire positive room, with Neumann on the exterior plane, zero on every true boundary and also on $\Sigma_+$, and the above plane plus an outgoing correction on the free end after even reflection. Write $U$ for this mixed total. The lower wall of $A$ near the distinguished rim is $x=f(u)$ with all jets of $(\varrho^2-1)/2$. On its reflection for $1<\varrho<1+\delta_0$ write $\ell=\arg(z+iy)$. The real part of $e^{-i\ell}U$ vanishes identically there. The imaginary part is flat at the rim. It has opposite signs arbitrarily close to the rim on every meridian. On the same graph there are infinitely many disjoint real analytic closed curves converging uniformly to the rim on which $U$ vanishes with real rank two. They are not an open zero face.
* On this same material, let $Z$ be the actual Dirichlet total in $E$ with the prescribed plane. Let $n$ point out of either room into $E$ on the exposed pieces, $\beta_\pm=\partial_n Z$ there. On each room take homogeneous Helmholtz solutions zero off $I$ with outward impedance input $(\partial_\nu-i)w=b$ on $I$, put $C_\pm b=(\partial_\nu+i)w|_I$ and $T_\pm b=\partial_n w|_{\Sigma_\pm}$. With $L^2$ norms, the infimum over all $a_I\in L^2(I)$ of
$$
 \|T_-a_I-\beta_-\|+\|T_+(-C_-a_I)-\beta_+\|+
                       \|C_+C_-a_I-a_I\|
$$
is strictly positive. Moreover the middle term alone has a strictly positive lower bound on a norm ball covering the true input $(\partial_x-i)U_A|_I$, where $U_A$ is the actual pure plane total in $G_A$. The two actual complete far fields differ.

Thus both the local mixed test and the separate global pressure obstruction occur on one connected positive room. No equality of fields in hidden fluid is assumed. This is an obstruction on a constructed example only.
"""
    prologue=r"""We include both calculations and the order of choices. All references to files within this proof refer to internal sections, with numbering local to the respective calculation. Work with fixed $k>0$ with $k^2+1/4$ irrational (say $k^2=1/\sqrt2$) and in the geometry of Part A. Symbols local to individual section computations, such as the integer cutoff $K$, the aperture radius $a_0=1/2$, the satellite radius $a_s$ with $ka_s<\pi$, and the degree or length variables, retain their local meanings.

A. First the local construction is developed for the tree before drilling. The argument uses only the original smooth central mixed reference, the ability to reach prescribed accuracy for its plane replacement and the localized weak-load return, and the unchanged boundary charts on the reserved collar. In particular the topological conclusions in A about genus zero and the positive half-chamber refer to the intermediate step. The annular and limiting construction in A will be run **after** the change of topology using C. No unperturbed zero of a function on the drilled body is inferred from a zero on the undrilled one. Use the optional two-image version only, with no $J$ condition. The construction with a four-image sampling proof in A is specialized explicitly at (Y2).

B. The full physical calculation at the same $k$ is included separately. Its initial geometry describes the same housing. Only the two-image geometry is used. The determinant estimates and cloud design of A supply the deterministic cloud bounds required in B. In B we retain derivatives in dimensionless units, impedance parameter one, and the exact exterior maps at $k$. Any reference to the real shape derivative cost just indicates a different use of some estimates and is not needed. In estimates on a fixed $C^2$ family of central controls the family includes the positive outside collar as well as the negative one. We detail this point in C.

C. Lastly we verify the joint use of the arguments, in particular the convergence of the local mixed response, the two-sided control margin and the true pressure after completing the visible graph. All aperture data in a physical match must be traces of the physical solution, with both complex components retained.

### Part A. The finite local basis and all-order construction before the change of topology
"""
    bridge=r"""### Part C. On the same connected room

The labels (TS1)–(TS5) in this part refer to mirror-tree-stability.md in A. The negative aperture input in B is $a_I$ and all true exposed pressures are computed at the final geometry. The gain used to identify rim coefficients in A never rescales these pressures. At a fixed target accuracy the gain, modulated densities, radius and separation cone are fixed before the sample limit. Both the pressure and interaction bounds apply along the chosen realization. In particular the separation and norm bounds of (DC1) are unchanged by restricting the incident list to the actual negative balls.

Here is why the uniform real family in B can be taken on **both** sides of the lower graph near the outer rim. Use $C^2$-small perturbations zero with their first derivatives at the rim, supported inside the reserved chart. In the chart pull both signed walls to the reference walls by replacing $f(r,\ell)$ by the varied defining height and using the inverse radial function of the reference height, keeping $x,\ell$ unchanged. This works since $f_r$ is bounded away from zero and covers both signs of $x$ at once. Localize in $x$ with a cutoff equal to one on all moving parts, keeping the chart disjoint from the aperture, stem, new cut and bore. This gives uniformly bi-Lipschitz ambient changes close to identity in $C^1$, independent of the cloud radius. On the real family one has subsequential $C^1$ compactness with $C^{1,1}$ limits. The outgoing truncated central inverses for the real body and for the filled obstacle therefore vary by a small bounded perturbation of the forms, with no change near their truncating spheres. This leaves all bounds entering (Y15) uniform. The remote ball patches, distances there, and the positive appendage before drilling are unchanged. Neither the detached eigenfunction test in B nor the positive response estimates depend on the modified collar. The compactness passages at each fixed cloud and later at each fixed tree use these same changes on the central chart and identity near the shrinking tubes. The pressure and forward bounds on the remote patches and disk still hold by the separated local estimates. A sufficiently small auxiliary smooth change elsewhere at fixed tree or fixed bore can be made within the strict margins, using the controlled changes specified in B.

For $r>1$ in this chart both A wall heights are positive, and the corresponding part of the negative own fluid has no contribution from this positive material. The positive room in that chart is empty: the exposed positive boundary is A's own outer face there. Thus the exterior completion affects the actual envelope and own scattering **but not the mixed problem**, even after drilling. This is why it is enough to take a genuine uniform bound for the real exterior estimates, rather than expecting the outside pressure to stay fixed under those controls.
"""
    close=r"""### Conclusion on the fixed apparatus

In the last step of the order prescription use Part A's simple-root bands and summable precautions from helix-loops.md, including angular nonconstancy. Their finite coefficients, contour shifts, low rows, annular solves and preservation estimates use only the response on the shared chart and the same small local perturbations, available by Part C. They can be required to stay in any given sufficiently small real control ball by the accuracy choice, with the passive term and collar changes accounted for as in A. The physical input to the new mixed problem remains precisely the unit plane. Dividing by a positive gain affects neither the projected graph nor the sign and rank conclusions. Now use the analytic projected exterior graph, not a freely selected flat alternative. The graph has all its model jets, so (by cutting off its flat difference) it fits into the positive part of the family of B. It leaves the mixed solution fixed as shown above. The nonrotation argument at the end of A applies on that retained open collar and to the transition. The bore perturbations are chosen before the mixed controls as in B. This gives the stated single genus-one pair. The exterior pressure is the one for this final pair. In particular (Y18) and (Y19) apply to this very graph.

If the two complete physical far fields were equal, exterior uniqueness, covariance and continuation give $U_A=U_A\circ M$ on $E$ only. The actual total then restricts to the mixed problem of Part C including its boundary zero on $\Sigma_+$, by the zero trace of $U_B$ there. On the reflected outer graph it must also vanish, contradicting the opposite signs. Independently, restriction and gluing in B give exactly (Y17), precluded by (Y19). The stated joint lower bound also follows directly from (J4) and the far-field discrepancy on this fixed assembly.

To restore arbitrary physical $k_p,d$, take $Pe_z=d$ orthogonal, scale by $s=k/k_p$, and compose fields with $P^\top X/s$. The incident coefficient remains one, the FF4 amplitudes scale by $s$ with inverse rotation, and all open, topological and smooth properties persist. Use impedance $\partial_\nu\pm i/s$ after scaling. Both pressures and inputs then acquire a factor $1/s$ after composition, isometric for surface $L^2$. The auxiliary impedance is a trace convention and no physical interface has been added.
"""
    text="# theorem thm:one-drilled-apparatus\n\n## statement\n"+statement+"\n## proof\n\n"+prologue+"\n"+local+"\n\n### Part B. True exposed pressure and the connected positive chamber\n\n"+physical+"\n\n"+bridge+"\n"+join.strip()+"\n\n"+order.strip()+"\n\n"+close
    return statement,text
