# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A structured learning project for quantum programming, focusing on practical applications in optimization, orbital dynamics, RF communications, and autonomous systems. Uses pure NumPy implementations alongside Qiskit and PennyLane frameworks.

## Commands

```bash
# Activate environment
source ~/.venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run individual modules (each has demonstration code in __main__)
python 01_foundations/quantum_states.py
python 01_foundations/quantum_gates.py
python 02_algorithms/grover_search.py
python 02_algorithms/shors_algorithm.py
python 03_applications/orbital_optimization.py

# CUDA Quantum (now called cudaq)
pip install cudaq
```

## Architecture

The project follows a progressive learning structure:

### 01_foundations/
Pure NumPy implementations of quantum fundamentals:
- `quantum_states.py`: Qubit representation, Bloch sphere, tensor products, measurement simulation
- `quantum_gates.py`: Pauli gates, Hadamard, rotation gates, CNOT, Bell states, unitarity checks

### 02_algorithms/
Quantum algorithm implementations:
- `grover_search.py`: Unstructured search with oracle/diffusion operators, amplitude amplification visualization
- `shors_algorithm.py`: Period finding, QFT, RSA security analysis, post-quantum cryptography overview (ML-KEM, ML-DSA, SLH-DSA)

### 03_applications/
Domain-specific applications:
- `orbital_optimization.py`: Hohmann transfers, satellite scheduling as QUBO, simplified QAOA simulator, collision avoidance

## Key Patterns

- All modules include extensive docstrings connecting quantum concepts to finance/cryptography background
- Each file has runnable `__main__` demonstrations with educational output
- QUBO (Quadratic Unconstrained Binary Optimization) is used as the standard format for quantum optimization problems
- NumPy arrays represent quantum states (complex dtype) and gates (unitary matrices)

## Framework Notes

- **Qiskit**: Used for circuit visualization and IBM quantum hardware access
- **PennyLane**: Quantum ML with autodifferentiation (pennylane-lightning[gpu] for NVIDIA acceleration)
- **CUDA Quantum**: GPU-accelerated simulation for larger systems (installed separately)
