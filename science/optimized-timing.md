# Timing on the scale of the energy splitting

Install the four plaquette sites $`S=C=\{0,1\}^2`$. Let $`\varepsilon\in(0,1)`$ denote the allowed probability of no click by the deadline. The detector attains a worst-case time of order $`|\delta|^{-1}`$ at fixed $`L`$ and confidence. Both constructions work for every initial walker state through free waiting and bursts of one local test per corner, with fixed positive gaps within each burst. The [model](model.md) specifies the local measurement instrument, and the [detector footprint](footprint.md) gives the matching time lower bound.

## Comparing a burst with freely evolved site amplitudes

Order the installed sites as $`v_1,\ldots,v_m`$, with $`m=4`$. A burst tests site $`v_j`$ at time $`t_j`$ measured from its start, where $`0=t_1\lt t_2\lt \cdots\lt t_m=\beta`$. Write $`U_\delta(t)=e^{-itH_\delta}`$. When a normalized state $`x`$ enters the burst, define the free sampling map by

```math
(Fx)_j=\langle v_j|U_\delta(t_j)x\rangle .
```

Let $`a_j`$ be the amplitude of the click at test $`j`$ on the unnormalized state conditioned on all earlier tests missing. These alternatives are disjoint. Unitarity between tests and the orthogonal decomposition at each test give the total click probability $`\sum_j|a_j|^2`$. The contribution removed by test $`i`$ from the freely evolved state at time $`t_j`$ is $`a_i U_\delta(t_j-t_i)|v_i\rangle`$. Thus

```math
(Fx)_j=a_j+\sum_{i\lt j}\langle v_j|U_\delta(t_j-t_i)|v_i\rangle a_i .
```

This triangular matrix has at most $`m`$ entries of modulus at most one in each row and column, so its Euclidean operator norm is at most $`m`$. It follows that

```math
\Pr_x(\text{click in the burst})\ \ge\ \frac{\|Fx\|^2}{m^2} .
```

The same argument applies to any list of $`M`$ local tests, with denominator $`M^2`$ and all sample times measured from the start of the list.

Let $`E_1\lt \cdots\lt E_r`$ be the distinct energies at the chosen $`\delta`$, with projectors $`\Pi_a`$ and minimum gap $`\Delta_\delta`$. In the small nonzero detuning range of the [Fourier analysis](model.md#fourier-sectors), these are the joint Fourier sectors. Within the $`a`$th sector, free evolution multiplies row $`j`$ of the site restriction by $`e^{-it_jE_a}`$. In particular, the fixed positive gaps leave the singular values on each sector intact. With $`\kappa_L`$ the least singular value of the plaquette restriction over the sectors, this gives

```math
\|F\Pi_a x\|=\|P_S\Pi_a x\|\ge\kappa_L\|\Pi_a x\| .
```

Here $`P_S`$ is the projection onto the installed sites, and $`\kappa_L=\alpha_L/L`$, $`\Delta_\delta=\alpha_L|\delta|`$, with $`\alpha_L=4\sin^2(\pi/L)`$ in that range.

## Random waits with a fixed deadline

Before each burst draw a fresh prewait $`w`$ and let the walker evolve freely for that duration. For a fixed input to the wait, set $`y_a=F\Pi_a x`$ and let $`h(\omega)=\mathbb E[e^{-i\omega w}]`$. The contribution to the expected squared free sample norm from equal energies is $`\sum_a\|y_a\|^2`$. The cross terms have absolute sum bounded by

```math
\sum_{a\ne b}|h(E_b-E_a)|\,\|y_a\|\,\|y_b\|
\ \le\
\max_a\sum_{b\ne a}|h(E_b-E_a)|\sum_a\|y_a\|^2 .
```

The last inequality uses $`2uv\le u^2+v^2`$ and the symmetry of the coefficient moduli. A maximum row sum of at most $`1/2`$ therefore gives a click probability of at least

```math
p_L=\frac{\kappa_L^2}{2m^2}
```

after the wait and tests, uniformly over the input to the wait. This bound applies at every burst conditional on reaching it. The fresh wait is independent of that burst's input state.

For a single uniform wait on $`[W,2W]`$, one has $`|h(\omega)|\le 2/(W|\omega|)`$. The sorted energies obey $`|E_a-E_b|\ge\Delta_\delta|a-b|`$. The maximum row sum is at most $`4 H_{r-1}/(W\Delta_\delta)`$, where $`H_n=\sum_{j=1}^n1/j`$. Taking $`W=8H_{r-1}/\Delta_\delta`$ suffices.

A wait drawn as the sum of two independent uniform variables on $`[W,2W]`$ gives a window that depends only on the minimum gap. The total wait lies in $`[2W,4W]`$ and $`|h(\omega)|\le 4/(W|\omega|)^2`$. The maximum row sum is then at most $`16/(W\Delta_\delta)^2`$, since $`\sum_{j\ge1}j^{-2}\le 2`$. The choice $`W=8/\Delta_\delta`$ bounds the row sum by $`1/4`$.

Use $`K=\lceil p_L^{-1}\log(1/\varepsilon)\rceil`$ bursts. The probability of no click is at most $`(1-p_L)^K\le\varepsilon`$, and every realization fits within the time $`K(4W+\beta)`$ for the sum of uniforms. It uses at most $`mK`$ tests. With bounded $`\beta`$ and fixed $`\varepsilon`$, these explicit estimates give an upper bound $`O(L^8|\delta|^{-1})`$ on time and $`O(L^6)`$ on test count within the small-detuning range. The detuning range itself may depend on $`L`$.

If the splitting is uncalibrated, run $`K`$ bursts at each successive scale $`W_j=2^j W_0`$ for a fixed $`W_0\ge\beta`$. By the end of the first scale with $`W_j\ge8/\Delta_\delta`$, the probability of no click is at most $`\varepsilon`$. The geometric sum of all times up to that scale is $`O_L(K\max(W_0,\Delta_\delta^{-1}))`$. This schedule costs an additional logarithmic number of bursts as $`\delta\to0`$. Its confidence guarantee holds at a time that depends on the actual splitting.

## A deterministic periodic schedule tuned to the splitting

When the energies are known, there is also a deterministic schedule at the same time scale. Set $`W=\max(4\pi/\Delta_\delta,2\beta)`$ and choose a period $`\tau\in[W,2W]`$. In every period, wait $`\tau-\beta`$ before the burst, then run the four tests at the prescribed positive gaps.

There are $`D=r(r-1)/2`$ distinct unordered pairs of energy labels. Take $`\eta=1/(2D)`$. For one gap $`g=|E_a-E_b|`$, a phase distance $`|1-e^{-ig\tau}|\lt \eta`$ requires $`g\tau`$ to lie within $`(\pi/2)\eta`$ of a multiple of $`2\pi`$. Among the scaled interval of length $`gW`$, at most $`gW/(2\pi)+2`$ such arcs can intersect it. The excluded fraction of periods is bounded above by $`(1/2+2\pi/(gW))\eta\le\eta`$. The union over all pairs excludes at most half of the interval. A period among the remaining values has phase separation at least $`\eta`$ between every pair of energy sectors.

To bound its click probability, include the prewait in the free sampling map $`F_\tau=FU_\delta(\tau-\beta)`$. With no intervening tests, the site samples in $`N`$ periods would be $`F_\tau U_\delta(n\tau)x`$ for $`n=0,\ldots,N-1`$. For every unequal energy pair, the modulus of its normalized geometric sum in this list is at most $`2/(N\eta)`$. Taking $`N\ge4(r-1)/\eta`$ makes the resulting row sum at most $`1/2`$. The same comparison with the diagonal blocks as above gives

```math
\sum_{n=0}^{N-1}\|F_\tau U_\delta(n\tau)x\|^2\ge\frac{N\kappa_L^2}{2}\|x\|^2 .
```

Apply the triangular estimate to the complete list of $`mN`$ actual tests. Its probability of a click on a normalized input is at least $`\kappa_L^2/(2m^2N)`$. Repeat this block sufficiently many times for the desired confidence. The number of periods needed at fixed $`L`$ and confidence is bounded independently of $`\delta`$, since $`r`$, $`\eta`$, and $`\kappa_L`$ have this property in the stated regime. Consequently the deadline scales as $`O_L(|\delta|^{-1})`$. The period depends on the detuning through the energy gaps. The [fixed-cadence analysis](fixed-cadence.md) treats periods held fixed as $`\delta\to0`$.
