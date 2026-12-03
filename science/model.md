# Detection model and results

Consider one particle on the square torus $`\mathbb Z_L^2`$ with even $`L\geq4`$. Set $`\hbar=1`$ and use the horizontal hopping amplitude as the unit of energy. With $`A`$ the adjacency matrix of the cycle $`C_L`$, the Hamiltonian is

```math
H_\delta=A\otimes I+(1+\delta)I\otimes A=H_0+\delta V,
\qquad V=I\otimes A.
```

The lattice and hopping amplitudes are specified to the experimenter. The particle starts in an arbitrary unknown state. Before the state is chosen, the experimenter installs detectors at a set $`S`$ of at most $`m`$ sites. At any prescribed time, a detector at $`v\in S`$ performs the occupancy test $`\{P_v,Q_v\}`$ with $`P_v=|v\rangle\langle v|`$ and $`Q_v=I-P_v`$. A click ends the experiment. A no-click outcome projects the state with $`Q_v`$, and the particle continues to evolve. The schedule may use classical randomness and the preceding no-click record. The unitaries between tests are $`U_\delta(t)=e^{-iH_\delta t}`$.

All elapsed time before the deadline is charged, including waits between tests. Tests themselves are instantaneous. Several commuting site tests can take place at one time in the basic model. The sum $`P_S=\sum_{v\in S}P_v`$ describes their combined click event. The input state and installed set are fixed over the timing randomness. Site tests and free evolution are the only operations on the particle.

For a chosen confidence $`p\in(0,1)`$, let $`T_p^\star(m,\delta)`$ be the infimum of deadlines by which some installed set and schedule guarantee click probability at least $`p`$ for every input. The probability includes timing randomness. For a deterministic sequence of waits $`t_j`$ and sites $`v_j`$, its unnormalized no-click state is obtained by applying

```math
Q_{v_n}U_\delta(t_n)\cdots Q_{v_1}U_\delta(t_1)
```

to the starting vector. Its survival probability is the squared norm. For a mixed state with density matrix $`\rho`$ and no-click operator $`F`$, the survival probability is $`\operatorname{Tr}(F^\dagger F\rho)`$.

## Physical-time frontier

For fixed $`L`$ and confidence $`p`$, as $`\delta\to0`$ through sufficiently small nonzero values of either sign, the optimal deadlines are

| Installed budget $`m`$ | Optimized deadline |
| --- | --- |
| $`m\lt 4`$ | Impossible |
| $`4\leq m\lt 2L-2`$ | $`\Theta_{L,p}(\lvert\delta\rvert^{-1})`$ |
| $`2L-2\leq m\lt L^2`$ | $`\Theta_{L,p}(1)`$ |
| $`m=L^2`$ | Zero elapsed time with co-timed tests |

At exact isotropy, the minimum footprint for eventual certainty on every input is $`2L-2`$. At a sufficiently small nonzero anisotropy, the minimum drops to four. The [footprint proof](footprint.md) gives the layouts and a physical-time lower bound which holds for every allowed schedule. The [optimized timing proof](optimized-timing.md) gives explicit schedules on the same four sites.

On the four corners of a plaquette, repeat a $`\delta`$-independent period $`T\gt 0`$ containing each of the four tests. If the distinct isotropic energies have distinct phases at $`T`$, the worst-case deadline is $`\Theta_{L,p,T,\mathrm{schedule}}(\delta^{-2})`$. The [fixed cadence proof](fixed-cadence.md) treats arbitrary fixed offsets within such a period. A sufficient condition for the phase assumption is $`0\lt T\lt 2\pi/8`$, since the spectral width of $`H_0`$ is eight.

## Fourier sectors

Let

```math
k_r=\frac{2\pi r}{L},\qquad
\langle x\mid k_r\rangle=L^{-1/2}e^{ik_rx},\qquad
a_r=2\cos k_r .
```

Use $`a,b`$ for distinct cycle eigenvalues. The joint eigenspace $`E_{a,b}`$ of the two axis hoppings has energy $`a+(1+\delta)b`$ under $`H_\delta`$. Each factor has dimension two, spanned by opposite wave numbers, or dimension one at $`k=0,\pi`$. The largest joint-sector dimension is four for every even $`L\geq4`$.

Write $`g_L`$ for the smallest positive gap between distinct energies of $`H_0`$. Define

```math
\alpha_L=4\sin^2(\pi/L), \qquad
\delta_L=\min(1,g_L/8).
```

The adjacent spacings of the ordered distinct cycle eigenvalues are $`4\sin((2r+1)\pi/L)\sin(\pi/L)`$ for $`0\leq r\lt L/2`$. Their minimum is $`\alpha_L`$. Two distinct joint sectors with the same isotropic energy therefore have anisotropic gap at least $`\alpha_L|\delta|`$. Across different isotropic energies, the gap is at least $`g_L-4|\delta|\geq g_L/2`$ for $`0\lt |\delta|\leq\delta_L`$. Because the cycle spectrum at even $`L`$ is symmetric, the two sectors with vertical energies $`2`$ and $`2\cos(2\pi/L)`$ can both lie at isotropic energy zero. Their split attains the within-cluster lower bound. Thus in this regime the energy eigenspaces are the joint sectors and the minimum distinct energy gap is exactly

```math
\Delta_\delta=\alpha_L|\delta|.
```

## Plaquette visibility

Let $`C=\{0,1\}^2`$. In one dimension, restrict a two-dimensional eigenspace with basis $`|k\rangle,|-k\rangle`$ to sites $`0,1`$. The Gram matrix has diagonal entries $`2/L`$ and an off-diagonal of modulus $`2|\cos k|/L`$. Its least eigenvalue is $`2(1-|\cos k|)/L`$. For either singleton the restriction has squared norm $`2/L`$.

The two-dimensional restriction to $`C`$ is the tensor product of these two restrictions. In particular it is injective on every joint sector. The least restriction singular value over all joint sectors is

```math
\kappa_L=\min_{a,b}\min_{\substack{x\in E_{a,b}\\ \|x\|=1}}
\|P_C x\|
=\frac{2}{L}\bigl(1-\cos(2\pi/L)\bigr)
=\frac{\alpha_L}{L}.
```

The minimum is attained by using a two-dimensional factor at $`k=2\pi/L`$ on each axis. These explicit constants quantify the gap and the visibility within the fixed-size theorem. The detuning range depends separately on the gap $`g_L`$ of the isotropic spectrum.
