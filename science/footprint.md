# Detector footprint and physical-time lower bounds

A state is dark to an installed set $`S`$ if it produces no click under any schedule on that set. An energy eigenvector that vanishes on $`S`$ is dark. Its free evolution changes only its phase, so each local no-click test preserves it. This criterion gives lower bounds against all site orders and timings.

## Four sites at nonzero anisotropy

For $`0\lt |\delta|\leq\delta_L`$ the [energy eigenspaces](model.md#fourier-sectors) coincide with the joint sectors. At least one sector has dimension four. Evaluation at fewer than four sites leaves a nonzero kernel in that sector, and any unit vector in the kernel is dark. Conversely, a plaquette observes every joint sector by [plaquette visibility](model.md#plaquette-visibility). It admits eventual certainty, for example by the schedules in [optimized timing](optimized-timing.md).

## The exact isotropic threshold

At $`\delta=0`$, the zero-energy equation is $`\cos k_y=-\cos k_x`$. For the two horizontal momenta $`k_x=0,\pi`$, it has one vertical solution each. For every other horizontal momentum it has two. The zero-energy eigenspace therefore has dimension $`2L-2`$. Every set of fewer than $`2L-2`$ sites leaves a dark eigenvector in this space.

An attaining layout uses $`2L-2`$ sites.

```math
S_0=\{(x,0):0\leq x\lt L\}
\;\cup\;\{(x,1):0\leq x\lt L-2\}.
```

To verify the claim, take an eigenvector of energy $`2c`$ that vanishes on the first row. Fourier transform that row in $`x`$. For each horizontal momentum $`k_x`$, the vertical coefficients at the momenta satisfying $`\cos k_y=c-\cos k_x`$ sum to zero. There are zero, one, or two such momenta. A singleton coefficient vanishes, and a pair $`\{k_y,-k_y\}`$ has coefficients $`b`$ and $`-b`$.

At most $`L-2`$ horizontal momenta admit a vertical pair. For $`c=0`$, the endpoint horizontal momenta are singletons. For $`c\gt 0`$, the horizontal momentum with cosine $`-1`$ is absent. If the other endpoint, with cosine $`1`$, admits a pair, then $`c-1`$ is itself a cycle cosine strictly between $`-1`$ and $`1`$. A horizontal momentum with that cosine admits only the vertical endpoint with cosine $`1`$. This accounts for a second horizontal momentum without a pair. For $`c\lt 0`$, the horizontal momentum with cosine $`1`$ is absent. A pair at the other endpoint implies that $`c+1`$ is a cycle cosine in $`(-1,1)`$, and a horizontal momentum with that cosine admits only the vertical endpoint with cosine $`-1`$.

Write $`J`$ for the set of horizontal momenta that admit pairs. The second row of the eigenvector is a linear combination of $`e^{ik_x x}`$ for $`k_x\in J`$. The coefficient at each such $`k_x`$ includes the nonzero factor $`e^{ik_y}-e^{-ik_y}`$ times its paired coefficient $`b`$. The $`L-2`$ sampled values on the second row vanish. The first $`|J|`$ of them form a square Vandermonde system in the distinct $`e^{ik_x}`$, which forces every Fourier coefficient to vanish. Hence the restriction to $`S_0`$ is injective on each isotropic energy eigenspace.

For completeness, an installed set whose restriction is injective on the energy eigenspaces admits a finite-confidence periodic schedule under either Hamiltonian. Choose a period $`T`$ so that distinct energies have distinct phases and test every installed site once at prescribed offsets. The forbidden periods form a locally finite set. A period above any prescribed lower bound can therefore avoid all aliases and accommodate any fixed finite minimum gap between consecutive tests. Write $`F`$ for the operator of the no-click branch over the period, with free evolution through the end of that period. If $`F`$ has an eigenvector with an eigenvalue of unit modulus, all local tests must preserve its norm. Its evolution during that period is then free and it is an eigenvector of $`U_\delta(T)`$. Nonaliasing puts it in one energy eigenspace. The norm condition at every test forces it to vanish at every installed site, contradicting injectivity. Hence $`\rho(F)\lt 1`$ and $`F^n\to0`$. On $`S_0`$ at isotropy, a fixed number of cycles can therefore make the worst-state click probability strictly greater than any prescribed $`p\lt 1`$. By continuity, that same finite number of cycles suffices at all sufficiently small anisotropies. Repeating the schedule indefinitely gives eventual certainty at isotropy.

## Short deadlines on an isotropically dark state

The lower bound for finite physical time uses the entire first-click record. For a fixed classical random seed, the schedule along the no-click history is prescribed. Stop this list at a common deadline $`T`$. To represent a test at $`v`$, send $`Q_vx`$ on to the surviving branch and $`P_vx`$ to a new stopped branch labeled by that test. These output branches are orthogonal, so the map is an isometry. Subsequent free evolution acts on the surviving branch and leaves already stopped records unchanged. Thus the probability of a click by $`T`$ equals the squared norm of the projection of the final vector onto the stopped branches.

For any evolution time $`t\geq0`$, Duhamel's identity gives

```math
\|U_\delta(t)-U_0(t)\|\leq |\delta|\,t\,\|V\|.
```

Compare the stopped-history isometries for $`H_\delta`$ and $`H_0`$ with the same schedule. Telescoping through the tests and waits bounds their operator-norm difference by $`|\delta|\|V\|T`$, since every intermediate isometry has norm one and the sum of the waits is at most $`T`$. This comparison allows arbitrary feedback along the no-click history and arbitrary numbers of probes. For countably many probes before $`T`$, the same probability bound follows by monotone convergence from the finite lists.

If $`m\lt 2L-2`$, choose a unit zero-energy eigenstate of $`H_0`$ that vanishes on the installed set. Its stopped component is zero for every schedule at isotropy. The squared norm of the stopped component under $`H_\delta`$, and hence the click probability for this particular state, is bounded by

```math
\Pr_\delta(\text{click by }T)\leq \min\{1, |\delta|^2\|V\|^2T^2\}.
```

The initial state depends only on the installed set, so the bound survives averaging over timing randomness. For $`4\leq m\lt 2L-2`$, it gives $`T_p^\star(m,\delta)\geq\sqrt p/(2|\delta|)`$ because $`\|V\|=2`$. The four-site protocol attains the same order of elapsed time.

At a budget of four sites, the converse also gives a size-dependent bound. Restrict the isotropic zero-energy subspace to the horizontal momentum $`0`$ with vertical momentum $`\pi`$, and the four sign choices of horizontal momentum $`2\pi/L`$ and vertical momentum $`\pi-2\pi/L`$. This five-dimensional subspace contains a vector vanishing on any four sites. The eigenvalues of $`V+2I`$ on the chosen subspace are $`0`$ and $`\alpha_L=4\sin^2(\pi/L)`$. Compare with $`H_0-2\delta I`$, which leaves the reference dark vector unchanged up to phase. Along that reference trajectory, Duhamel's identity now costs at most $`|\delta|t\alpha_L`$ per free interval. Telescoping on this input yields

```math
T_p^\star(4,\delta)\geq\frac{\sqrt p}{|\delta|\alpha_L} .
```

The lower bound grows at least as $`L^2/|\delta|`$ at fixed confidence for every four-site layout. The size-dependent elapsed upper bound in [optimized timing](optimized-timing.md) uses the adjacent plaquette.

A related comparison gives the constant lower bound whenever $`m\lt L^2`$. Choose a site outside the installed set and use its site vector as input. That vector is dark under the zero Hamiltonian. Comparing $`H_\delta`$ with the zero Hamiltonian gives $`\Pr_\delta(\text{click by }T)\leq \|H_\delta\|^2 T^2`$. The norm of $`H_\delta`$ stays bounded near isotropy, so every fixed-confidence deadline is bounded below by a positive constant. When all sites are installed, testing them consecutively at time zero detects with certainty in the instantaneous model.
