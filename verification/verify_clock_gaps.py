"""Reproduce dark dimensions, axis coefficients and mixed-clock diagnostics."""

import numpy as np


def adjoint(matrix):
    return matrix.conj().T


def torus_matrices(q):
    coordinates = np.indices((4, 4)).reshape(2, -1).T
    labels = np.array([1, 0, -1, 0])[coordinates]
    energies = 2 * (labels[:, 0] + (1 + 1 / q) * labels[:, 1])
    phase_a = np.exp(-8j * np.pi * (2 * labels[:, 0] + 3 * labels[:, 1]) / 11)
    plaquette = coordinates[[0, 1, 4, 5]]
    fourier = (1j ** (plaquette @ coordinates.T)) / 4
    readout = fourier * np.exp(-1j * np.arange(4)[:, None] * energies / 16)
    burst = np.eye(16, dtype=complex)
    for row in readout:
        burst -= np.outer(row.conj(), row @ burst)
    return energies, phase_a, readout, burst


def axis_coefficients(energies, phase_a, readout, burst):
    branch_a = np.vstack((readout, readout * phase_a))
    branch_b = np.vstack((readout, readout * phase_a.conj()))
    common = np.vstack((branch_a, readout * phase_a.conj()))
    assert np.linalg.matrix_rank(branch_a) == np.linalg.matrix_rank(branch_b) == 8
    assert np.linalg.matrix_rank(common) == 12

    _, _, right = np.linalg.svd(branch_a, full_matrices=True)
    bright, dark = adjoint(right[:8]), adjoint(right[8:])
    repeat = adjoint(dark) @ (phase_a[:, None] * dark)
    repeat_forward = np.kron(repeat.conj(), repeat)
    repeat_coefficient = 1 - np.linalg.eigvalsh(
        (repeat_forward + adjoint(repeat_forward)) / 2
    )[-1]

    step_a = phase_a[:, None] * burst
    step_b = phase_a.conj()[:, None] * burst
    bright_cycle = adjoint(bright) @ step_b @ step_a @ bright
    h_dark = adjoint(dark) @ (energies[:, None] * dark)
    h_values, h_vectors = np.linalg.eigh(h_dark)
    assert np.min(np.diff(h_values)) > 1e-4
    coupling = adjoint(bright) @ (energies[:, None] * (dark @ h_vectors))
    response = np.linalg.solve(np.eye(8) - bright_cycle, coupling)
    losses = np.sum(np.abs(response) ** 2 - np.abs(bright_cycle @ response) ** 2, axis=0)
    return repeat_coefficient, losses.min() / 2


def lifted_gap(energies, phase_a, burst, repeat, detuning):
    step_a = phase_a[:, None] * burst
    step_b = (phase_a.conj() * np.exp(-1j * energies * detuning))[:, None] * burst
    map_a = np.kron(step_a.conj(), step_a)
    map_b = np.kron(step_b.conj(), step_b)
    if repeat == 0.5:
        return 1 - np.max(np.abs(np.linalg.eigvals((map_a + map_b) / 2)))
    transfer = np.block(
        [
            [repeat * map_a, (1 - repeat) * map_a],
            [(1 - repeat) * map_b, repeat * map_b],
        ]
    )
    return 1 - np.max(np.abs(np.linalg.eigvals(transfer)))


def main():
    print("q, repeat slope, detuning-squared slope, IID gap at zero detuning")
    for q in (2, 13, 24, 112, np.inf):
        energies, phase_a, readout, burst = torus_matrices(q)
        repeat_slope, detuning_slope = axis_coefficients(
            energies, phase_a, readout, burst
        )
        iid = lifted_gap(energies, phase_a, burst, 0.5, 0)
        assert min(repeat_slope, detuning_slope, iid) > 0.07
        print(f"{q:>4}, {repeat_slope:.8f}, {detuning_slope:.8f}, {iid:.8f}")

    print("q = 13. Repeat probability, detuning, spectral gap / (p + epsilon^2)")
    energies, phase_a, _, burst = torus_matrices(13)
    for repeat, detuning in ((1e-4, 1e-3), (1e-4, 1e-2), (1e-3, 1e-2)):
        slope = lifted_gap(energies, phase_a, burst, repeat, detuning)
        print(f"{repeat:.0e}, {detuning:.0e}, {slope / (repeat + detuning**2):.8f}")


if __name__ == "__main__":
    main()
