# Finite verification

Run from the repository root with Python 3.12.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_cadence.py
```

The script uses deterministic Fourier matrices and computes the following quantities in double precision.

| Check | Instances | Calculation |
| --- | --- | --- |
| Detector footprint | Even $`L=4,6,8,10,12`$ | Group the isotropic Fourier modes by energy and verify that the proposed two-row array has full column rank on each eigenspace. Group the modes by their pair of axial energies and verify that the four plaquette corners have full column rank on each joint eigenspace. |
| Fixed and tuned deadlines | $`L=4,6`$ and $`\delta=\pm10^{-2},\pm10^{-3},\pm10^{-4}`$ | Form the no-click map $`F`$ by composing free evolutions with single-site tests. Find the first period count $`n`$ with $`\lVert F^n\rVert^2\leq 1/2`$, using the largest singular value. |
| Random waits and timing error | Same timing instances | Integrate the click operator over a uniform wait in $`[0,12/\lvert\delta\rvert]`$, then take its least eigenvalue. In a second calculation, shift waits from the first half of the window by $`+0.01`$ and waits from the second half by $`-0.01`$. |

The fixed schedule visits each corner once per period with four waits of $`0.12`$. A control calculation measures the four corners together after each $`0.48`$ period. The tuned schedule selects a wait in $`[0.4,0.55]/\lvert\delta\rvert`$ by maximizing the minimum sampled eigenphase separation on a grid. The tuned and random schedules both use three additional inter-site waits of $`0.001`$ within each burst. These waits enter the elapsed-time calculation.

Representative values at $`\delta=10^{-4}`$ are shown below. The random-wait column reports the worst-state probability of a click in a single burst.

| $`L`$ | Fixed $`T_{50}\delta^2`$ | Tuned $`T_{50}\lvert\delta\rvert`$ | Random-wait minimum click probability |
| ---: | ---: | ---: | ---: |
| 4 | 0.722029 | 1.677041 | 0.23880 |
| 6 | 2.508750 | 11.996167 | 0.02764 |

The rank checks group energies rounded to eleven decimal places and use a singular-value cutoff of $`10^{-10}`$. The timing checks apply to the listed lattices and detunings. The general statements follow from the proofs of the [footprint thresholds](../science/footprint.md), [fixed-cadence deadline](../science/fixed-cadence.md), and [optimized timing](../science/optimized-timing.md).

## Two-gap Markov clock

The [clock proof](../science/markov-clock.md) gives the uniform deadline and the exact origin ranks. Run the numerical and interval checks from the repository root.

```sh
OPENBLAS_NUM_THREADS=1 python3 verification/verify_clock_gaps.py
python3 -m pip install mpmath
python3 verification/verify_clock_ranks.py
```

The first script uses NumPy to reproduce the dark dimensions, the two axis slopes, an IID gap at zero detuning, and several points in the joint crossover. The second uses outward interval arithmetic. It certifies positive smallest singular values for the four-power and detuning stacks over $`0\leq 1/q\leq1/2`$ at fixed $`K`$. The separate interval dependency is only needed for the rank certificate.
