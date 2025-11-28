"""
Grover's Search Algorithm: Quadratic Speedup for Unstructured Search

Classical search through N items: O(N) queries
Grover's algorithm: O(√N) queries

This is THE algorithm for optimization and search problems relevant to:
- Path planning (autonomous vehicles)
- Orbital trajectory optimization
- RF spectrum allocation
- Constraint satisfaction problems

Key Insight:
Grover's amplifies the probability of "marked" (correct) states using
interference. It's like tuning a radio to amplify the signal you want.
"""

import numpy as np
from typing import Callable, List, Tuple
import matplotlib.pyplot as plt


def create_superposition(n_qubits: int) -> np.ndarray:
    """
    Create equal superposition of all 2^n basis states.
    This is done by applying Hadamard to each qubit starting from |0...0⟩

    |s⟩ = H⊗n|0⟩ = (1/√N) Σ|x⟩  where N = 2^n
    """
    N = 2 ** n_qubits
    return np.ones(N, dtype=complex) / np.sqrt(N)


def oracle(state: np.ndarray, marked_indices: List[int]) -> np.ndarray:
    """
    Oracle: Flips the phase of marked states.

    O|x⟩ = -|x⟩  if x is marked (solution)
    O|x⟩ = |x⟩   otherwise

    In practice, this encodes your search problem:
    - Path planning: marks collision-free paths
    - Optimization: marks states satisfying constraints
    - Crypto: marks solutions to equations

    This is a diagonal matrix with -1 at marked positions.
    """
    result = state.copy()
    for idx in marked_indices:
        result[idx] = -result[idx]
    return result


def diffusion_operator(n_qubits: int) -> np.ndarray:
    """
    Diffusion operator (Grover's "inversion about mean").

    D = 2|s⟩⟨s| - I

    where |s⟩ is the equal superposition state.

    Geometric interpretation:
    1. Compute mean amplitude
    2. Reflect each amplitude about the mean
    3. Marked states (with negative amplitude) get boosted

    This is analogous to signal processing: we're amplifying
    the "signal" (marked states) above the "noise" (unmarked states).
    """
    N = 2 ** n_qubits
    # |s⟩⟨s| is the outer product
    s = np.ones((N, 1), dtype=complex) / np.sqrt(N)
    outer = s @ s.T
    return 2 * outer - np.eye(N, dtype=complex)


def grover_iteration(state: np.ndarray, marked_indices: List[int],
                     diffusion: np.ndarray) -> np.ndarray:
    """
    One Grover iteration = Oracle + Diffusion

    Each iteration rotates the state vector toward the marked states
    by angle θ ≈ 2/√N radians.
    """
    # Apply oracle (phase flip marked states)
    state = oracle(state, marked_indices)
    # Apply diffusion (amplify marked states)
    state = diffusion @ state
    return state


def optimal_iterations(N: int, M: int = 1) -> int:
    """
    Optimal number of Grover iterations.

    For N items with M solutions:
    k ≈ (π/4)√(N/M)

    Too few: not enough amplification
    Too many: amplitude "overshoots" and decreases!

    This is why Grover's is O(√N), not O(log N).
    """
    return int(np.round(np.pi / 4 * np.sqrt(N / M)))


def run_grover(n_qubits: int, marked_indices: List[int],
               num_iterations: int = None) -> Tuple[np.ndarray, List[np.ndarray]]:
    """
    Run Grover's algorithm and track state evolution.

    Args:
        n_qubits: Number of qubits (search space = 2^n)
        marked_indices: List of solution indices to find
        num_iterations: Number of iterations (None = optimal)

    Returns:
        Final state and history of states
    """
    N = 2 ** n_qubits

    if num_iterations is None:
        num_iterations = optimal_iterations(N, len(marked_indices))

    # Initialize
    state = create_superposition(n_qubits)
    diffusion = diffusion_operator(n_qubits)

    # Track evolution
    history = [state.copy()]

    # Grover iterations
    for _ in range(num_iterations):
        state = grover_iteration(state, marked_indices, diffusion)
        history.append(state.copy())

    return state, history


def measure_probabilities(state: np.ndarray) -> np.ndarray:
    """Get measurement probabilities for all basis states."""
    return np.abs(state) ** 2


def plot_grover_evolution(history: List[np.ndarray], marked_indices: List[int],
                          save_path: str = None):
    """Visualize how Grover's algorithm amplifies marked states."""
    fig, axes = plt.subplots(1, min(4, len(history)), figsize=(15, 4))
    if len(history) == 1:
        axes = [axes]

    iterations_to_show = np.linspace(0, len(history) - 1, min(4, len(history)), dtype=int)

    for ax, idx in zip(axes, iterations_to_show):
        probs = measure_probabilities(history[idx])
        colors = ['red' if i in marked_indices else 'blue' for i in range(len(probs))]
        ax.bar(range(len(probs)), probs, color=colors, alpha=0.7)
        ax.set_xlabel('Basis State')
        ax.set_ylabel('Probability')
        ax.set_title(f'After {idx} iterations')
        ax.set_ylim(0, 1)

    plt.suptitle("Grover's Algorithm: Marked states (red) get amplified")
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Saved plot to {save_path}")
    else:
        plt.show()


# ============================================================================
# PRACTICAL APPLICATIONS
# ============================================================================

def search_example():
    """
    Example: Database search

    Imagine searching a database of 256 entries (8 qubits)
    Classical: 256 queries average
    Grover: ~12 queries
    """
    n_qubits = 8  # 256 states
    target = 42   # Find this value

    print(f"Searching for item {target} among {2**n_qubits} items")
    print(f"Classical queries needed: ~{2**n_qubits // 2}")

    optimal = optimal_iterations(2**n_qubits, 1)
    print(f"Grover iterations needed: {optimal}")

    final_state, _ = run_grover(n_qubits, [target])
    probs = measure_probabilities(final_state)

    print(f"Probability of finding target: {probs[target]:.4f}")
    print(f"Speedup: {2**n_qubits // 2 / optimal:.1f}x")


def optimization_example():
    """
    Example: Constraint satisfaction

    Find x such that f(x) = 1 (constraint is satisfied)
    This is relevant to:
    - Orbital mechanics: Find trajectories satisfying fuel constraints
    - RF: Find frequency allocations avoiding interference
    - Path planning: Find collision-free paths
    """
    n_qubits = 4  # 16 possible configurations
    N = 2 ** n_qubits

    # Suppose positions 5 and 11 satisfy our constraints
    satisfying_states = [5, 11]

    print(f"Finding configurations that satisfy constraints")
    print(f"Search space: {N} configurations")
    print(f"Solutions: {satisfying_states}")

    final_state, history = run_grover(n_qubits, satisfying_states)
    probs = measure_probabilities(final_state)

    print(f"\nFinal probabilities:")
    print(f"  Solution states: {probs[satisfying_states]}")
    print(f"  Total solution probability: {sum(probs[satisfying_states]):.4f}")

    # Visualize
    plot_grover_evolution(history, satisfying_states, "grover_evolution.png")


# ============================================================================
# DEMONSTRATIONS
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("GROVER'S SEARCH ALGORITHM")
    print("=" * 60)

    # Simple example with 3 qubits (8 states)
    print("\n1. BASIC GROVER EXAMPLE")
    print("-" * 40)
    n_qubits = 3
    N = 2 ** n_qubits
    target = 6  # We want to find |110⟩

    print(f"Search space: {N} states (0 to {N-1})")
    print(f"Target: state {target} (binary: {bin(target)})")

    # Run Grover
    final_state, history = run_grover(n_qubits, [target])
    probs = measure_probabilities(final_state)

    print(f"\nOptimal iterations: {optimal_iterations(N, 1)}")
    print(f"\nFinal probabilities:")
    for i in range(N):
        marker = " ← TARGET" if i == target else ""
        print(f"  |{i}⟩ = |{bin(i)[2:].zfill(n_qubits)}⟩: {probs[i]:.4f}{marker}")

    # 2. Show amplitude evolution
    print("\n2. AMPLITUDE EVOLUTION")
    print("-" * 40)
    print("Watch how the target state amplitude grows:")
    for i, state in enumerate(history):
        target_prob = measure_probabilities(state)[target]
        bar = "█" * int(target_prob * 40)
        print(f"  Iteration {i}: P(target) = {target_prob:.4f} {bar}")

    # 3. Multiple solutions
    print("\n3. MULTIPLE SOLUTIONS")
    print("-" * 40)
    targets = [2, 5]  # Two solutions
    final_state, _ = run_grover(n_qubits, targets)
    probs = measure_probabilities(final_state)
    print(f"Targets: {targets}")
    print(f"Combined probability: {sum(probs[targets]):.4f}")

    # 4. Complexity analysis
    print("\n4. COMPLEXITY COMPARISON")
    print("-" * 40)
    for n in [4, 8, 10, 12, 16, 20]:
        N = 2 ** n
        classical = N // 2
        quantum = optimal_iterations(N, 1)
        speedup = classical / quantum
        print(f"  {n} qubits ({N:>7} states): "
              f"Classical={classical:>7}, Grover={quantum:>4}, Speedup={speedup:.1f}x")

    print("\n" + "=" * 60)
    print("KEY TAKEAWAYS:")
    print("=" * 60)
    print("""
    1. Grover's provides quadratic speedup: O(√N) vs O(N)
    2. Works by amplifying "marked" states using interference
    3. Requires ~π/4 × √N iterations (not more, not less!)
    4. Applications: search, optimization, constraint satisfaction

    Connections to your interests:
    - Self-driving: Search collision-free paths in configuration space
    - Orbital dynamics: Find optimal transfer orbits
    - RF: Allocate spectrum avoiding interference
    - Crypto: Speed up brute-force (but "only" quadratic speedup)

    Note: Grover's is the BEST possible for unstructured search!
    No quantum algorithm can do better than O(√N).

    Next: vqe_basics.py - Variational algorithms for real problems
    """)

    # Run practical examples
    print("\n5. PRACTICAL EXAMPLES")
    print("-" * 40)
    search_example()
