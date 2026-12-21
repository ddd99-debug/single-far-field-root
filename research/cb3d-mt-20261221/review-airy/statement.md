Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$


**Finite order along a full closing seam.** There are fixed $b,D>0$ and a fixed analytic local comparison (AR3a), with the following property. For each $N\ge1$ and finite prefix length $J_{\rm pre}$ there is a single legal physical material $A$ with all the following properties.

* $A,MA$ have positive symmetric difference volume and connected common exterior. Their entire boundaries meet just along the circle $\Gamma$ given by $x=0$, $\rho=\sqrt{y^2+z^2}=b$, orthogonally and transversely. The full connected room $MA\setminus\overline A$ has the exact isolated eigenvalue one of multiplicity two in the full real Dirichlet space. Both open sides of the physical wall, $x>0$ and $x<0$, are real analytic. The wall agrees to all orders along $\Gamma$ with the reference sheet of (AR3a) tangent to $\rho-b=x$.
* At **every point** of $\Gamma$ the full physical total has exactly the same jet through order $N+1$ as the analytic comparison $\mathcal T=e^{i\theta}V(x,\rho-b)/\sqrt\rho$ of (AR3a), where $\theta$ goes around the circle from $e_z$ towards $e_y$. In particular the complex pressure vanishes on the entire closed seam and its transverse derivative in physical arclength towards the positive side equals $e^{i\theta}$. The complex mirror derivative rows through order $N$ all vanish there. The chosen comparison is even under $M$ and a true local Helmholtz germ. It is never imposed as a global solution.
* The real and imaginary parts of $\partial_x U(X_j^v)$ vanish simultaneously for both endpoints of every $1\le j\le J_{\rm pre}$ in the visible cone. The complete complex far fields are **different**. In fact an independent exposed point of the reflected wall has $|U|>1/2$.
* One may use the freely prescribed additional term of (AR24) in this construction, with the respective small parameter chosen afterwards.

Prove the loss $d_N=\lfloor N/2\rfloor+1$ in the two-family comparison calculation, including (AR11) and the lower test (AP2). This is a bound for arbitrary normalized rows, not a lower bound on a particular correlated defect.

In addition prove the sharp cost on the **actual final material**, in the norms and variables (AQ1)–(AQ3) of cost14-physical. Use real $C^{m,\beta}$ wall velocities with zero surface jet through $N+1$ along the seam, $m\ge4N+20$ an integer chosen in the construction and $\beta=1/2,1/4$. Write the transported pressure derivative rows in the local chart using the positive conjugating and metric factors and fixed multiplication by $e^{-i\theta}$ in (AQ1). Set $\mathcal F_s=\prod_{j=0}^N(C^{s-j,\beta}(\mathbb S^1))^2$. There is a bounded linear right inverse from $\mathcal F_{m+d_N}$ to those velocities preserving all the finite sample and complete spectral entries to first order. There is no such bound on arbitrary row targets in $\mathcal F_{m+l}$ for integers $0\le l<d_N$, even if the sample and spectral conditions on velocities are dropped. Verify (AQ2) and the stated one-frequency test giving sharpness, and distinguish this arbitrary-target inverse cost from the special error of the matching problem.

There is no assertion of uniform geometry, inverse norm or positive margin in $N$ or the prefix length. This gives no equal-field example and no general uniqueness result. The true plane remains the sole incident wave throughout the realizations. The model scales to every fixed positive frequency and incident direction.
