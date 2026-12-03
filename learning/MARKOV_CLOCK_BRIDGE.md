# From an outcome map to a two-gap clock

Read Hamazaki, Mochizuki, Oshima and Fuji, *An introduction to monitored quantum systems and quantum trajectories*, §§2.1, 2.3 and 3.1 in the [accepted version](https://arxiv.org/html/2512.19922v2). Apply the review's measurement formalism to the [four-probe Markov-clock model](../science/markov-clock.md).

| Reading | Apply it to the plaquette |
| --- | --- |
| §2.1, projective measurement | Write the click and miss projections at one site. Derive the click probability as the squared norm removed from the unnormalized state. See [M03](MILESTONES.md#m03-one-binary-site-test) and [M05](MILESTONES.md#m05-the-first-click-distribution). |
| §2.3, CP instrument and CPTP map | Write the miss map as a completely positive map on density matrices. The trace records the probability of the miss. Keep separate density blocks labeled by the previous gap so that each block can use its own next-gap probabilities. See [M04](MILESTONES.md#m04-an-unnormalized-history). |
| §3.1, repeated measurements | Compose the four null projections and the intervening free evolutions in time order. Use the history probability to build a bound for the next four bursts conditional on the current state and gap label. See [M24](MILESTONES.md#m24-turn-one-burst-into-a-uniform-guarantee) and [M26](MILESTONES.md#m26-charge-the-full-burst). |

At exact alternation, compute the free readout kernels for the two starting labels and intersect them before selecting the input state. Once either perturbation is present, compare the decay of a no-click trajectory with the [fixed-confidence elapsed deadline](../science/markov-clock.md#exact-deadline-at-finite-parameters). In the clock comparison, hold both gap marginals fixed and replace the repeat probability by one half to obtain IID gaps.

The sister project uses the same measurement formalism with a detector-prepared return state. Read its account of timing order and compare its capped return observable with the worst-state survival effect here. [Quantum-Recurrence-Clock-Correlations](https://github.com/GoGoKo699/Quantum-Recurrence-Clock-Correlations)
