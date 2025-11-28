"""
Quantum States: The Mathematical Foundation

This module bridges your linear algebra background to quantum computing.
A qubit is simply a unit vector in a 2-dimensional complex Hilbert space.

Key Insight for Finance Background:
- In Black-Scholes, you work with probability distributions over future states
- In quantum computing, amplitudes (complex numbers) encode probabilities
- The Born rule: P(state) = |amplitude|² is analogous to squaring volatility

Mathematical Representation:
|ψ⟩ = α|0⟩ + β|1⟩  where |α|² + |β|² = 1

In matrix form:
|0⟩ = [1, 0]ᵀ  (like "heads" or "false")
|1⟩ = [0, 1]ᵀ  (like "tails" or "true")
|ψ⟩ = [α, β]ᵀ  (superposition - both at once!)
"""

import numpy as np
from typing import Tuple

# Define computational basis states
ZERO = np.array([1, 0], dtype=complex)  # |0⟩
ONE = np.array([0, 1], dtype=complex)   # |1⟩


def create_qubit(alpha: complex, beta: complex) -> np.ndarray:
    """
    Create a qubit state |ψ⟩ = α|0⟩ + β|1⟩

    Args:
        alpha: Amplitude for |0⟩ state
        beta: Amplitude for |1⟩ state

    Returns:
        Normalized state vector

    Example:
        # Equal superposition (like a fair coin, but quantum)
        >>> psi = create_qubit(1, 1)  # Will be normalized
        >>> print(psi)  # [0.707..., 0.707...]
    """
    state = alpha * ZERO + beta * ONE
    norm = np.linalg.norm(state)
    if norm == 0:
        raise ValueError("Cannot create zero-norm state")
    return state / norm


def measure_probability(state: np.ndarray) -> Tuple[float, float]:
    """
    Calculate measurement probabilities using Born rule.

    The Born rule states: P(outcome) = |⟨outcome|ψ⟩|²

    This is analogous to how in finance, variance = σ² (squared volatility).
    In quantum mechanics, probability = |amplitude|²

    Args:
        state: Quantum state vector

    Returns:
        Tuple of (P(0), P(1)) - probabilities of measuring |0⟩ and |1⟩
    """
    p0 = np.abs(state[0])**2
    p1 = np.abs(state[1])**2
    return p0, p1


def tensor_product(state1: np.ndarray, state2: np.ndarray) -> np.ndarray:
    """
    Combine two qubits into a 2-qubit system using tensor product.

    This is how we build multi-qubit systems:
    |ψ₁⟩ ⊗ |ψ₂⟩ = 4-dimensional vector

    For n qubits, state space dimension = 2ⁿ
    This exponential scaling is why quantum computers can explore
    many possibilities simultaneously.

    Connection to your interests:
    - Orbital dynamics: encode position AND velocity in superposition
    - RF: encode multiple frequency configurations
    - Optimization: explore many solutions at once
    """
    return np.kron(state1, state2)


def bloch_coordinates(state: np.ndarray) -> Tuple[float, float, float]:
    """
    Convert a qubit state to Bloch sphere coordinates.

    The Bloch sphere is a geometric representation where:
    - |0⟩ is at the north pole (0, 0, 1)
    - |1⟩ is at the south pole (0, 0, -1)
    - Superpositions are points on the sphere surface

    Any pure qubit state: |ψ⟩ = cos(θ/2)|0⟩ + e^(iφ)sin(θ/2)|1⟩

    Returns:
        (x, y, z) coordinates on the Bloch sphere
    """
    alpha, beta = state[0], state[1]

    # Calculate Bloch vector components
    x = 2 * np.real(np.conj(alpha) * beta)
    y = 2 * np.imag(np.conj(alpha) * beta)
    z = np.abs(alpha)**2 - np.abs(beta)**2

    return float(x), float(y), float(z)


def simulate_measurement(state: np.ndarray, shots: int = 1000) -> dict:
    """
    Simulate measuring a quantum state multiple times.

    In real quantum computers, you can only measure once per preparation.
    To get statistics, you prepare and measure repeatedly.

    This is similar to Monte Carlo simulation in finance -
    you run many trials to estimate probability distributions.
    """
    p0, p1 = measure_probability(state)
    results = np.random.choice(['0', '1'], size=shots, p=[p0, p1])
    counts = {'0': int(np.sum(results == '0')), '1': int(np.sum(results == '1'))}
    return counts


# ============================================================================
# DEMONSTRATIONS
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("QUANTUM STATES: Mathematical Foundations")
    print("=" * 60)

    # 1. Basic states
    print("\n1. COMPUTATIONAL BASIS STATES")
    print("-" * 40)
    print(f"|0⟩ = {ZERO}")
    print(f"|1⟩ = {ONE}")

    # 2. Superposition
    print("\n2. SUPERPOSITION (Equal probability)")
    print("-" * 40)
    plus_state = create_qubit(1, 1)  # |+⟩ = (|0⟩ + |1⟩)/√2
    print(f"|+⟩ = {plus_state}")
    p0, p1 = measure_probability(plus_state)
    print(f"P(measure 0) = {p0:.4f}")
    print(f"P(measure 1) = {p1:.4f}")
    print("→ Like a perfectly fair quantum coin!")

    # 3. Biased superposition
    print("\n3. BIASED SUPERPOSITION")
    print("-" * 40)
    biased = create_qubit(1, 2)  # More likely to measure |1⟩
    p0, p1 = measure_probability(biased)
    print(f"State with bias toward |1⟩: {biased}")
    print(f"P(0) = {p0:.4f}, P(1) = {p1:.4f}")

    # 4. Phase (complex amplitudes)
    print("\n4. PHASE: The Hidden Quantum Resource")
    print("-" * 40)
    # Two states with same probabilities but different phases
    state_a = create_qubit(1, 1)           # |+⟩
    state_b = create_qubit(1, 1j)          # |i⟩ (has phase)

    print(f"|+⟩ = {state_a}")
    print(f"|i⟩ = {state_b}")
    print(f"Same measurement probabilities: {measure_probability(state_a)}")
    print("But DIFFERENT Bloch sphere positions!")
    print(f"|+⟩ Bloch coords: {bloch_coordinates(state_a)}")
    print(f"|i⟩ Bloch coords: {bloch_coordinates(state_b)}")
    print("→ Phase enables quantum interference (key for algorithms)")

    # 5. Multi-qubit states
    print("\n5. MULTI-QUBIT SYSTEMS (Tensor Products)")
    print("-" * 40)
    two_qubit = tensor_product(plus_state, ZERO)
    print(f"|+⟩ ⊗ |0⟩ = {two_qubit}")
    print(f"State dimension: {len(two_qubit)} (2² = 4 for 2 qubits)")
    print("→ n qubits = 2ⁿ dimensional space (exponential!)")

    # 6. Simulated measurements
    print("\n6. SIMULATED MEASUREMENTS (Monte Carlo style)")
    print("-" * 40)
    shots = 1000
    counts = simulate_measurement(plus_state, shots)
    print(f"Measured |+⟩ state {shots} times:")
    print(f"  |0⟩: {counts['0']} times ({100*counts['0']/shots:.1f}%)")
    print(f"  |1⟩: {counts['1']} times ({100*counts['1']/shots:.1f}%)")

    print("\n" + "=" * 60)
    print("KEY TAKEAWAYS:")
    print("=" * 60)
    print("""
    1. Qubits are unit vectors in 2D complex space
    2. Probabilities come from |amplitude|² (Born rule)
    3. Phase (complex part) enables interference
    4. Multi-qubit systems grow exponentially (2ⁿ)
    5. Measurement collapses superposition (like observation in finance models)

    Next: quantum_gates.py - How to manipulate these states
    """)
