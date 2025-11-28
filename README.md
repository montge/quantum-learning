# Quantum Computing Learning Path

A structured learning project for quantum programming, focusing on practical applications
in optimization, orbital dynamics, RF communications, and autonomous systems.

## Prerequisites (You Have These)

- **Linear Algebra**: Vectors, matrices, eigenvalues, tensor products
- **Probability/Statistics**: Distributions, expectation values
- **Complex Numbers**: Euler's formula, unitary transformations
- **Python**: NumPy, scientific computing

## Core Mathematical Concepts

### 1. Quantum State Representation
- Qubits as vectors in 2D complex Hilbert space: |ψ⟩ = α|0⟩ + β|1⟩
- Normalization: |α|² + |β|² = 1
- Multi-qubit states via tensor products

### 2. Quantum Gates as Unitary Matrices
- Pauli gates (X, Y, Z), Hadamard (H), Phase gates
- CNOT, Toffoli for entanglement
- Parameterized gates for variational algorithms

### 3. Measurement and Probability
- Born rule: P(outcome) = |⟨outcome|ψ⟩|²
- Collapse of superposition

## Project Structure

```
quantum-learning/
├── 01_foundations/          # Math and basic quantum concepts
│   ├── linear_algebra.py    # Hilbert spaces, tensor products
│   ├── quantum_states.py    # Qubit representation
│   └── quantum_gates.py     # Gate operations
├── 02_algorithms/           # Core quantum algorithms
│   ├── grover_search.py     # Quadratic speedup for search
│   ├── vqe_basics.py        # Variational Quantum Eigensolver
│   └── qaoa_optimization.py # Quantum Approximate Optimization
├── 03_applications/         # Your areas of interest
│   ├── orbital_mechanics.py # Trajectory optimization
│   ├── rf_optimization.py   # Antenna/signal optimization
│   └── path_planning.py     # Vehicle routing
└── requirements.txt
```

## Frameworks

- **CUDA Quantum**: GPU-accelerated (ideal for your NVIDIA hardware)
- **Qiskit**: IBM's framework, great learning resources
- **PennyLane**: Quantum ML, differentiable programming

## Quick Start

```bash
# Activate your environment
source ~/.venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run first example
python 01_foundations/quantum_states.py
```

## Relevant Quantum Applications for Your Interests

### Orbital Dynamics
- **Trajectory optimization** via QAOA
- **N-body problem** approximations
- **Satellite constellation** scheduling

### RF Communications
- **Beamforming optimization**
- **Spectrum allocation** (combinatorial optimization)
- **Channel estimation**

### Autonomous Vehicles
- **Path planning** (quantum routing algorithms)
- **Sensor fusion** optimization
- **Traffic flow** optimization

### Post-Quantum Cryptography
- **Shor's algorithm** - why it breaks RSA/ECC
- **Lattice-based crypto** - ML-KEM (Kyber), ML-DSA (Dilithium)
- **Hash-based signatures** - SPHINCS+/SLH-DSA
- **Migration planning** - "Harvest Now, Decrypt Later" threat

## Learning Resources

1. [Qiskit Textbook](https://learning.quantum.ibm.com/)
2. [CUDA Quantum Documentation](https://nvidia.github.io/cuda-quantum/)
3. [PennyLane Demos](https://pennylane.ai/qml/demos/)
