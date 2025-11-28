"""
Quantum Gates: Manipulating Quantum States

Gates are unitary matrices that transform quantum states.
Unitary means U†U = I (preserves norm, reversible).

Key insight: Unlike classical computing where gates are irreversible (AND, OR),
quantum gates are always reversible. This is fundamental to quantum mechanics.

Connection to your background:
- In finance, transformations like log-returns preserve information
- In cryptography, encryption must be reversible (invertible)
- Quantum gates are the "encryption" operations of quantum computing
"""

import numpy as np
from typing import Optional

# ============================================================================
# SINGLE-QUBIT GATES (2x2 unitary matrices)
# ============================================================================

# Pauli Gates - fundamental quantum operations
PAULI_X = np.array([[0, 1],
                    [1, 0]], dtype=complex)
"""
X gate (NOT gate): Flips |0⟩ ↔ |1⟩
Analogous to classical NOT, but works on superpositions.
On Bloch sphere: 180° rotation around X-axis
"""

PAULI_Y = np.array([[0, -1j],
                    [1j, 0]], dtype=complex)
"""
Y gate: Rotation around Y-axis
Combines bit-flip and phase-flip
"""

PAULI_Z = np.array([[1, 0],
                    [0, -1]], dtype=complex)
"""
Z gate (Phase flip): |0⟩ → |0⟩, |1⟩ → -|1⟩
Doesn't change probabilities, only phase!
Critical for interference-based algorithms
"""

# Hadamard - The superposition generator
HADAMARD = np.array([[1, 1],
                     [1, -1]], dtype=complex) / np.sqrt(2)
"""
Hadamard gate: Creates superposition from basis states
H|0⟩ = |+⟩ = (|0⟩ + |1⟩)/√2
H|1⟩ = |-⟩ = (|0⟩ - |1⟩)/√2

This is THE gate for creating quantum parallelism.
Apply H to n qubits → superposition of all 2ⁿ states!
"""

# Phase gates
S_GATE = np.array([[1, 0],
                   [0, 1j]], dtype=complex)
"""S gate: Quarter turn around Z-axis (90°)"""

T_GATE = np.array([[1, 0],
                   [0, np.exp(1j * np.pi / 4)]], dtype=complex)
"""T gate: Eighth turn around Z-axis (45°). Universal gate set element."""


def rotation_x(theta: float) -> np.ndarray:
    """
    Rotation around X-axis by angle theta.
    Rx(θ) = exp(-iθX/2)

    Used in variational algorithms where θ is learned/optimized.
    """
    return np.array([
        [np.cos(theta/2), -1j * np.sin(theta/2)],
        [-1j * np.sin(theta/2), np.cos(theta/2)]
    ], dtype=complex)


def rotation_y(theta: float) -> np.ndarray:
    """Rotation around Y-axis by angle theta."""
    return np.array([
        [np.cos(theta/2), -np.sin(theta/2)],
        [np.sin(theta/2), np.cos(theta/2)]
    ], dtype=complex)


def rotation_z(theta: float) -> np.ndarray:
    """
    Rotation around Z-axis by angle theta.
    Rz(θ) = exp(-iθZ/2)

    Important: Only changes phase, not measurement probabilities!
    """
    return np.array([
        [np.exp(-1j * theta/2), 0],
        [0, np.exp(1j * theta/2)]
    ], dtype=complex)


# ============================================================================
# TWO-QUBIT GATES (4x4 unitary matrices)
# ============================================================================

CNOT = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0]
], dtype=complex)
"""
Controlled-NOT (CNOT): The entanglement generator
If control qubit is |1⟩, flip target qubit.

CNOT|00⟩ = |00⟩
CNOT|01⟩ = |01⟩
CNOT|10⟩ = |11⟩  ← flipped!
CNOT|11⟩ = |10⟩  ← flipped!

When applied after Hadamard, creates Bell states (entanglement).
"""

CZ = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, -1]
], dtype=complex)
"""
Controlled-Z: Apply phase if both qubits are |1⟩
Symmetric: doesn't matter which qubit is "control"
"""

SWAP = np.array([
    [1, 0, 0, 0],
    [0, 0, 1, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1]
], dtype=complex)
"""SWAP: Exchange two qubits"""


# ============================================================================
# GATE OPERATIONS
# ============================================================================

def apply_gate(gate: np.ndarray, state: np.ndarray) -> np.ndarray:
    """Apply a gate to a quantum state: |ψ'⟩ = U|ψ⟩"""
    return gate @ state


def is_unitary(matrix: np.ndarray, tolerance: float = 1e-10) -> bool:
    """
    Check if a matrix is unitary (U†U = I).

    Unitary matrices preserve:
    1. Norm (probabilities sum to 1)
    2. Inner products (distinguishability)
    3. Reversibility (U† is the inverse)
    """
    n = matrix.shape[0]
    product = matrix.conj().T @ matrix
    identity = np.eye(n)
    return np.allclose(product, identity, atol=tolerance)


def tensor_gates(gate1: np.ndarray, gate2: np.ndarray) -> np.ndarray:
    """
    Tensor product of gates for multi-qubit operations.

    If U1 acts on qubit 1 and U2 acts on qubit 2:
    Total operation = U1 ⊗ U2
    """
    return np.kron(gate1, gate2)


def controlled_gate(gate: np.ndarray) -> np.ndarray:
    """
    Create a controlled version of any single-qubit gate.

    Structure: [I 0]
               [0 U]

    Where I is identity (do nothing if control=|0⟩)
    and U is applied if control=|1⟩
    """
    n = gate.shape[0]
    controlled = np.eye(2 * n, dtype=complex)
    controlled[n:, n:] = gate
    return controlled


# ============================================================================
# ENTANGLEMENT AND BELL STATES
# ============================================================================

def create_bell_state(state_type: str = "phi+") -> np.ndarray:
    """
    Create one of the four Bell states (maximally entangled 2-qubit states).

    Bell states are the "currency" of quantum information:
    - Quantum teleportation
    - Superdense coding
    - Quantum key distribution (QKD)

    |Φ+⟩ = (|00⟩ + |11⟩)/√2  - "phi plus"
    |Φ-⟩ = (|00⟩ - |11⟩)/√2  - "phi minus"
    |Ψ+⟩ = (|01⟩ + |10⟩)/√2  - "psi plus"
    |Ψ-⟩ = (|01⟩ - |10⟩)/√2  - "psi minus" (singlet state)
    """
    # Computational basis states for 2 qubits
    zero_zero = np.array([1, 0, 0, 0], dtype=complex)  # |00⟩
    zero_one = np.array([0, 1, 0, 0], dtype=complex)   # |01⟩
    one_zero = np.array([0, 0, 1, 0], dtype=complex)   # |10⟩
    one_one = np.array([0, 0, 0, 1], dtype=complex)    # |11⟩

    bell_states = {
        "phi+": (zero_zero + one_one) / np.sqrt(2),
        "phi-": (zero_zero - one_one) / np.sqrt(2),
        "psi+": (zero_one + one_zero) / np.sqrt(2),
        "psi-": (zero_one - one_zero) / np.sqrt(2),
    }
    return bell_states.get(state_type, bell_states["phi+"])


def create_bell_circuit() -> np.ndarray:
    """
    The Bell circuit: H on first qubit, then CNOT.

    This is the standard way to create entanglement:
    |00⟩ → H⊗I → |+0⟩ → CNOT → |Φ+⟩

    Starting from |00⟩:
    1. H creates superposition: (|0⟩ + |1⟩)/√2 ⊗ |0⟩ = (|00⟩ + |10⟩)/√2
    2. CNOT entangles: (|00⟩ + |11⟩)/√2 = |Φ+⟩
    """
    # H on qubit 0, I on qubit 1
    h_tensor_i = tensor_gates(HADAMARD, np.eye(2))
    # Combined circuit
    return CNOT @ h_tensor_i


# ============================================================================
# DEMONSTRATIONS
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("QUANTUM GATES: Transforming Quantum States")
    print("=" * 60)

    # Basis states
    zero = np.array([1, 0], dtype=complex)
    one = np.array([0, 1], dtype=complex)

    # 1. Pauli-X (NOT gate)
    print("\n1. PAULI-X (Quantum NOT)")
    print("-" * 40)
    print(f"X|0⟩ = {apply_gate(PAULI_X, zero)} = |1⟩")
    print(f"X|1⟩ = {apply_gate(PAULI_X, one)} = |0⟩")

    # 2. Hadamard (Superposition)
    print("\n2. HADAMARD (Creates Superposition)")
    print("-" * 40)
    plus = apply_gate(HADAMARD, zero)
    minus = apply_gate(HADAMARD, one)
    print(f"H|0⟩ = {plus} = |+⟩")
    print(f"H|1⟩ = {minus} = |-⟩")
    print("Note: H² = I (applying H twice returns to original)")
    print(f"H(H|0⟩) = {apply_gate(HADAMARD, plus)}")

    # 3. Phase gates
    print("\n3. PHASE GATES (Change phase, not probabilities)")
    print("-" * 40)
    print(f"Z|+⟩ = {apply_gate(PAULI_Z, plus)} = |-⟩")
    print("Probabilities unchanged, but phase flipped!")

    # 4. Verify unitarity
    print("\n4. UNITARITY CHECK")
    print("-" * 40)
    gates = [("X", PAULI_X), ("Y", PAULI_Y), ("Z", PAULI_Z),
             ("H", HADAMARD), ("CNOT", CNOT)]
    for name, gate in gates:
        print(f"{name}: Unitary = {is_unitary(gate)}")

    # 5. Bell state creation
    print("\n5. ENTANGLEMENT: Bell State Creation")
    print("-" * 40)
    initial = np.array([1, 0, 0, 0], dtype=complex)  # |00⟩
    bell_circuit = create_bell_circuit()
    phi_plus = apply_gate(bell_circuit, initial)
    print(f"|00⟩ → Bell circuit → {phi_plus}")
    print("This is |Φ+⟩ = (|00⟩ + |11⟩)/√2")
    print("\nRemarkable property: Measuring one qubit instantly")
    print("determines the other, regardless of distance!")
    print("(This is quantum correlation, not faster-than-light communication)")

    # 6. Rotation gates (for variational algorithms)
    print("\n6. PARAMETERIZED ROTATIONS")
    print("-" * 40)
    theta = np.pi / 4  # 45 degrees
    rx = rotation_x(theta)
    print(f"Rx(π/4) applied to |0⟩:")
    rotated = apply_gate(rx, zero)
    print(f"  Result: {rotated}")
    prob_0 = np.abs(rotated[0])**2
    prob_1 = np.abs(rotated[1])**2
    print(f"  P(0) = {prob_0:.4f}, P(1) = {prob_1:.4f}")

    print("\n" + "=" * 60)
    print("KEY TAKEAWAYS:")
    print("=" * 60)
    print("""
    1. Gates are unitary matrices (reversible operations)
    2. Hadamard creates superposition (quantum parallelism)
    3. CNOT creates entanglement (quantum correlation)
    4. Phase gates change interference patterns
    5. Parameterized gates enable variational algorithms (quantum ML)

    Cryptography connection:
    - Hadamard + measurement = quantum random number generation
    - Entanglement = quantum key distribution (BB84, E91)
    - Shor's algorithm uses Hadamard + controlled rotations

    Next: 02_algorithms/grover_search.py - Quadratic speedup!
    """)
