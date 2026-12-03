"""Certify the two uniform sampling ranks for the 4 x 4 clock problem.

Run with Python 3 and mpmath. Interval arithmetic encloses the matrix
entries, the Gaussian elimination steps, and the inverse norm estimates.
"""

from mpmath import iv


SITES = (0, 1, 4, 5)
CYCLE_LABELS = (-1, 0, 1)
GRID_DENOMINATOR = 40


def cycle_projector_numerator(label, first, second):
    """Return four times a cycle eigenprojector entry for eigenvalue 2*label."""
    parity = 1 if (first - second) % 2 == 0 else -1
    if label == 1:
        return 1
    if label == -1:
        return parity
    return 4 * int(first == second) - 1 - parity


def sampling_rows(delta, shift):
    """Return the rows of F K**shift and F K**shift H."""
    samples = []
    energy_samples = []
    for offset_index, site in enumerate(SITES):
        phase_factors = []
        for horizontal in CYCLE_LABELS:
            for vertical in CYCLE_LABELS:
                energy = 2 * (horizontal + (1 + delta) * vertical)
                angle = (
                    8 * iv.pi * shift * (2 * horizontal + 3 * vertical) / 11
                    + iv.mpf(offset_index) * energy / 16
                )
                phase = (iv.cos(angle) - 1j * iv.sin(angle)) / 16
                phase_factors.append((horizontal, vertical, phase, energy * phase))

        sample_row = []
        energy_row = []
        for column in range(16):
            value = 0
            energy_value = 0
            for horizontal, vertical, phase, weighted_phase in phase_factors:
                entry = cycle_projector_numerator(horizontal, site // 4, column // 4)
                entry *= cycle_projector_numerator(vertical, site % 4, column % 4)
                value += entry * phase
                energy_value += entry * weighted_phase
            sample_row.append(value)
            energy_row.append(energy_value)
        samples.append(sample_row)
        energy_samples.append(energy_row)
    return samples, energy_samples


def inverse_frobenius_bound(matrix):
    size = len(matrix)
    work = [row + [int(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    for i in range(size):
        # Midpoints choose the pivot. The interval itself must certify nonzero.
        pivot = max(range(i, size), key=lambda j: float(abs(work[j][i]).mid))
        work[i], work[pivot] = work[pivot], work[i]
        divisor = work[i][i]
        if abs(divisor).a <= 0:
            raise ArithmeticError("Could not certify a nonzero pivot.")
        work[i] = [entry / divisor for entry in work[i]]
        for j in range(size):
            if j != i:
                scale = work[j][i]
                work[j] = [entry - scale * pivot_entry for entry, pivot_entry in zip(work[j], work[i])]
    squared_norm = sum(abs(entry) ** 2 for row in work for entry in row[size:])
    return iv.sqrt(squared_norm).b


def main():
    iv.dps = 30
    largest_repeat_inverse = iv.mpf(0)
    largest_detuned_inverse = iv.mpf(0)
    for index in range(GRID_DENOMINATOR // 2 + 1):
        delta = iv.mpf(index) / GRID_DENOMINATOR
        rows = {shift: sampling_rows(delta, shift) for shift in (-1, 0, 1, 2)}
        repeat = rows[-1][0] + rows[0][0] + rows[1][0] + rows[2][0]
        detuned = rows[0][0] + rows[1][0] + rows[0][1] + rows[1][1]
        largest_repeat_inverse = max(largest_repeat_inverse, inverse_frobenius_bound(repeat))
        largest_detuned_inverse = max(largest_detuned_inverse, inverse_frobenius_bound(detuned))

    if largest_repeat_inverse >= 55 or largest_detuned_inverse >= 14:
        raise ArithmeticError("The inverse norm estimate exceeded its certified budget.")

    # The site expectation of V^2 is 2 and that of V^2 H^2 is
    # 4 + 8(1 + delta)^2 <= 22, with V = dH/d(delta).
    # A sample row at offset s has derivative squared norm 2 s^2.
    # An energy-weighted row has derivative squared norm at most 2 + 22 s^2.
    # The mixed term vanishes because V and H commute and are Hermitian.
    # The sum of squared offsets across one burst is 14/256.
    offset_norm_squared = iv.mpf(14) / 256
    repeat_lipschitz = iv.sqrt(4 * 2 * offset_norm_squared)
    detuned_lipschitz = iv.sqrt(2 * (8 + 24 * offset_norm_squared))
    grid_radius = iv.mpf(1) / (2 * GRID_DENOMINATOR)
    repeat_lower = iv.mpf(1) / 55 - grid_radius * repeat_lipschitz
    detuned_lower = iv.mpf(1) / 14 - grid_radius * detuned_lipschitz
    if repeat_lower.a <= 0 or detuned_lower.a <= 0:
        raise ArithmeticError("Could not extend the rank certificates between grid points.")

    print("Certified upper bound on ||R^-1||_F at grid points:", largest_repeat_inverse)
    print("Certified upper bound on ||T^-1||_F at grid points:", largest_detuned_inverse)
    print("Uniform lower bound on sigma_min(R):", repeat_lower.a)
    print("Uniform lower bound on sigma_min(T):", detuned_lower.a)


if __name__ == "__main__":
    main()
