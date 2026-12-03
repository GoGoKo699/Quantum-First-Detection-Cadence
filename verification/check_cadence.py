"""Reproduce the finite Fourier and first-detection checks for the square torus."""

import math

import numpy as np


def torus(length):
    sites = np.indices((length, length)).reshape(2, -1).T
    fourier = np.exp(2j * np.pi * (sites @ sites.T) / length) / length
    axis_energy = 2 * np.cos(2 * np.pi * sites / length)
    corners = np.flatnonzero(np.all(sites < 2, axis=1))
    first_row = sites[:, 1] == 0
    second_row = (sites[:, 1] == 1) & (sites[:, 0] < length - 2)
    two_rows = np.flatnonzero(first_row | second_row)
    return fourier, axis_energy, corners, two_rows


def eigenspaces(values):
    """Group columns with equal energies for the finite instances used here."""
    groups = {}
    for column, value in enumerate(np.round(values, 11)):
        groups.setdefault(tuple(np.atleast_1d(value)), []).append(column)
    return list(groups.values())


def check_footprints():
    print("Footprint checks")
    print(" L   isotropic maximum   joint maximum   two-row sites")
    for length in (4, 6, 8, 10, 12):
        fourier, axis_energy, corners, two_rows = torus(length)
        nominal = axis_energy.sum(axis=1)
        isotropic = eigenspaces(nominal)
        joint = eigenspaces(axis_energy)
        zero = np.flatnonzero(np.abs(nominal) < 1e-11)

        assert len(zero) == max(map(len, isotropic)) == 2 * length - 2
        assert len(two_rows) == len(zero)
        for columns in isotropic:
            restriction = fourier[np.ix_(two_rows, columns)]
            assert np.linalg.matrix_rank(restriction, tol=1e-10) == len(columns)

        assert max(map(len, joint)) == len(corners) == 4
        for columns in joint:
            restriction = fourier[np.ix_(corners, columns)]
            assert np.linalg.matrix_rank(restriction, tol=1e-10) == len(columns)

        print(f"{length:2d} {len(zero):17d} {len(corners):15d} {len(two_rows):15d}")


def evolve(fourier, energies, wait):
    return (fourier * np.exp(-1j * energies * wait)) @ fourier.conj().T


def survive(fourier, energies, sites, waits):
    """Compose unnormalized no-click maps in chronological order."""
    residual = np.eye(len(energies), dtype=complex)
    for test_sites, wait in zip(sites, waits, strict=True):
        residual = evolve(fourier, energies, wait) @ residual
        residual[test_sites, :] = 0
    return residual


def half_survival_count(operator):
    def survival(repetitions):
        residual = np.linalg.matrix_power(operator, repetitions)
        return np.linalg.norm(residual, 2) ** 2

    low, high = 0, 1
    while survival(high) > 0.5:
        high *= 2
        if high > 2**34:
            raise RuntimeError("Half-survival search exceeded its numerical range")

    while high - low > 1:
        middle = (low + high) // 2
        if survival(middle) > 0.5:
            low = middle
        else:
            high = middle
    return high


def separated_wait(energies, detuning):
    distinct = np.unique(np.round(energies, 11))
    first, second = np.triu_indices(len(distinct), 1)
    differences = distinct[second] - distinct[first]
    waits = np.linspace(0.4, 0.55, 2501) / abs(detuning)
    phase_gaps = np.abs(2 * np.sin(differences[:, None] * waits[None, :] / 2))
    return waits[np.argmax(phase_gaps.min(axis=0))]


def uniform_phase(differences, start, stop):
    midpoint = (start + stop) / 2
    radius = (stop - start) / 2
    return np.exp(1j * differences * midpoint) * np.sinc(differences * radius / np.pi)


def random_wait_floor(fourier, energies, burst, window, jitter=0.0):
    """Smallest averaged click probability over the unknown input state."""
    detector = np.eye(len(energies)) - burst.conj().T @ burst
    detector = fourier.conj().T @ detector @ fourier
    differences = energies[:, None] - energies[None, :]
    if jitter:
        first = uniform_phase(differences, jitter, window / 2 + jitter)
        second = uniform_phase(differences, window / 2 - jitter, window - jitter)
        phases = (first + second) / 2
    else:
        phases = uniform_phase(differences, 0, window)
    return np.linalg.eigvalsh(detector * phases)[0]


def check_deadlines():
    print("\nFirst-detection checks")
    print(" L      delta      gap/delta^2    short T50*delta^2   long T50*|delta|   p_min   p_jitter")
    short_gap = 0.12
    short_period = 4 * short_gap
    intra_burst_gap = 0.001
    jitter = 0.01

    for length in (4, 6):
        fourier, axis_energy, corners, _ = torus(length)
        nominal = axis_energy.sum(axis=1)
        sites = [[corner] for corner in corners]
        assert short_period * np.ptp(nominal) < 2 * np.pi
        scaled_short = []
        for magnitude in (1e-2, 1e-3, 1e-4):
            for sign in (1, -1):
                detuning = sign * magnitude
                energies = nominal + detuning * axis_energy[:, 1]

                short = survive(fourier, energies, sites, [short_gap] * 4)
                radius = np.abs(np.linalg.eigvals(short)).max()
                gap = (1 - radius**2) / magnitude**2
                short_deadline = half_survival_count(short) * short_period
                short_scaled = short_deadline * magnitude**2
                assert 0.1 < gap < 0.6
                scaled_short.append(short_scaled)

                fixed_burst = survive(fourier, energies, [corners], [short_period])
                fixed_burst_deadline = half_survival_count(fixed_burst) * short_period
                assert math.isclose(short_deadline, fixed_burst_deadline, rel_tol=0.02)

                wait = separated_wait(energies, detuning)
                long = survive(fourier, energies, sites, [wait] + [intra_burst_gap] * 3)
                long_count = half_survival_count(long)
                long_scaled = long_count * (wait + 3 * intra_burst_gap) * magnitude
                assert long_count <= 40
                assert long_scaled < 20

                burst = survive(fourier, energies, sites, [0] + [intra_burst_gap] * 3)
                window = 12 / magnitude
                random_floor = random_wait_floor(fourier, energies, burst, window)
                jitter_floor = random_wait_floor(fourier, energies, burst, window, jitter)
                assert random_floor > 0.02 and jitter_floor > 0.02
                assert abs(random_floor - jitter_floor) <= 2 * np.max(np.abs(energies)) * jitter

                print(f"{length:2d} {detuning:+10.1e} {gap:14.6f} {short_scaled:19.6f} "
                      f"{long_scaled:18.6f} {random_floor:7.5f} {jitter_floor:9.5f}")
        assert max(scaled_short) / min(scaled_short) < 1.03


def main():
    check_footprints()
    check_deadlines()
    print("\nAll finite checks passed.")


if __name__ == "__main__":
    main()
