# Quantum First-Detection Cadence

**How long does a local detector array need to find an unknown quantum walker when weak anisotropy lifts a symmetry?** On an even square torus, four detectors on one elementary plaquette suffice. Their worst-case deadline depends on when they test the walker. A fixed, nonaliasing cadence needs time proportional to the inverse square of the hopping anisotropy. Waiting long enough to resolve the split energies reduces that deadline to the inverse first power.

Let $`L\geq4`$ be even. Horizontal and vertical hopping amplitudes are $`1`$ and $`1+\delta`$. The installed site set is fixed before the unknown initial state. Tests are ideal site projections, and the protocol ends at its first click. At any fixed confidence and fixed $`L`$, the optimized deadline for sufficiently small $`\lvert\delta\rvert>0`$ is

| Installed site budget | Worst-case elapsed time |
| --- | --- |
| Fewer than four | An exact dark state persists |
| Four through $`2L-3`$ | $`\Theta_L(1/\lvert\delta\rvert)`$ |
| $`2L-2`$ through $`L^2-1`$ | $`\Theta_L(1)`$ |

At exact isotropy, $`2L-2`$ sites are necessary and sufficient for eventual detection of every state. All sites can be tested at time zero in the instantaneous-test model. The [footprint proof](science/footprint.md) gives the array geometry and the timing converse, which applies to every schedule inside the installed set.

On the plaquette, a [deterministic period tuned to the energy gaps or a randomized wait window](science/optimized-timing.md) attains the inverse-linear law. The [fixed-cadence proof](science/fixed-cadence.md) gives the matching inverse-square law for a period independent of $`\delta`$. Both laws allow positive time between successive site tests. The [size and timing analysis](science/scope-and-prior-work.md) gives explicit upper bounds and conditions for jitter, and identifies separately the number of tests needed on the adjacent plaquette.

The [two-gap Markov clock](science/markov-clock.md) isolates the effect of waiting order on the $`4\times4`$ torus. Exact alternation leaves four common dark dimensions. A repeat probability $`p`$ and a gap detuning $`\epsilon`$ restore detection on the elapsed-time scale $`q/(p+\epsilon^2)`$, uniformly near alternation at fixed confidence. The IID clock with the same gap marginals takes time of order $`q`$. The stationary clock model comes from [Quantum-Recurrence-Clock-Correlations](https://github.com/GoGoKo699/Quantum-Recurrence-Clock-Correlations).

## Read and reproduce the result

- [Scientific account](science/README.md) for definitions, proofs and limitations.
- [Learning route](learning/README.md) for the first-detection formalism and 30 milestones.
- [Verification guide](verification/README.md) for Fourier rank checks and finite deadline calculations.
- [Related work](references/RELATED_WORK.md) for attribution and a bibliography.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check_cadence.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
