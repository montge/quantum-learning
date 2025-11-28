"""
Shor's Algorithm & Post-Quantum Cryptography

Shor's algorithm breaks RSA, ECC, and other integer-factorization/
discrete-log based cryptography in polynomial time.

Classical factoring: O(exp(n^(1/3))) - sub-exponential
Shor's algorithm: O(n³) - polynomial!

This module explains:
1. Why Shor's breaks current crypto
2. The mathematical structure of Shor's
3. Post-quantum alternatives
4. NIST PQC standards

Critical for your cryptography background!
"""

import numpy as np
from typing import Tuple, List
from math import gcd, isqrt


# ============================================================================
# MATHEMATICAL FOUNDATIONS
# ============================================================================

def classical_period_finding(a: int, N: int, max_iterations: int = 1000) -> int:
    """
    Find the period r of f(x) = a^x mod N.

    This is what Shor's algorithm does exponentially faster!

    The period r is the smallest positive integer such that:
    a^r ≡ 1 (mod N)

    Why is period finding useful for factoring?
    If we find r (even) such that a^r ≡ 1 (mod N), then:
    a^r - 1 ≡ 0 (mod N)
    (a^(r/2) - 1)(a^(r/2) + 1) ≡ 0 (mod N)

    So gcd(a^(r/2) - 1, N) or gcd(a^(r/2) + 1, N) might be factors of N!
    """
    result = a % N
    for r in range(1, max_iterations):
        if result == 1:
            return r
        result = (result * a) % N
    return -1  # Period not found in limit


def shors_factoring_classical_part(N: int, a: int = None) -> Tuple[int, int]:
    """
    Classical reduction: Factoring → Period Finding

    Shor's insight: If we can efficiently find periods, we can factor!

    Steps:
    1. Pick random a < N where gcd(a, N) = 1
    2. Find period r of a^x mod N (QUANTUM PART - exponential speedup)
    3. If r is even and a^(r/2) ≢ -1 (mod N):
       - Compute gcd(a^(r/2) ± 1, N)
       - At least one will be a nontrivial factor

    This works because of number theory (group structure of Z_N^*)
    """
    # Try to find a coprime base
    if a is None:
        for a in range(2, N):
            if gcd(a, N) == 1:
                break

    # Check if we got lucky (a shares a factor with N)
    g = gcd(a, N)
    if g > 1:
        return g, N // g

    # Find the period classically (would be quantum in real Shor's)
    r = classical_period_finding(a, N)

    if r == -1:
        return None, None

    # Check if period is useful
    if r % 2 != 0:
        print(f"Period {r} is odd, need different base a")
        return None, None

    # Compute a^(r/2) mod N
    half_power = pow(a, r // 2, N)

    if half_power == N - 1:  # a^(r/2) ≡ -1 (mod N)
        print(f"a^(r/2) ≡ -1 (mod N), need different base a")
        return None, None

    # Find factors!
    factor1 = gcd(half_power - 1, N)
    factor2 = gcd(half_power + 1, N)

    if factor1 > 1 and factor1 < N:
        return factor1, N // factor1
    if factor2 > 1 and factor2 < N:
        return factor2, N // factor2

    return None, None


def quantum_fourier_transform(state: np.ndarray) -> np.ndarray:
    """
    Quantum Fourier Transform (QFT) - The heart of Shor's algorithm.

    QFT transforms amplitudes to reveal periodicity in the state.
    It's the quantum version of FFT, but on amplitudes, not data.

    For a state encoding a periodic function with period r:
    QFT will produce peaks at multiples of N/r

    Classical FFT: O(N log N)
    QFT: O(log² N) gates (exponentially fewer!)

    The efficiency comes from quantum parallelism - we apply
    the transform to a superposition of all 2^n values at once.
    """
    n = len(state)
    # Build QFT matrix
    omega = np.exp(2j * np.pi / n)
    indices = np.arange(n)
    qft_matrix = omega ** np.outer(indices, indices) / np.sqrt(n)
    return qft_matrix @ state


def inverse_qft(state: np.ndarray) -> np.ndarray:
    """Inverse Quantum Fourier Transform."""
    n = len(state)
    omega = np.exp(-2j * np.pi / n)
    indices = np.arange(n)
    iqft_matrix = omega ** np.outer(indices, indices) / np.sqrt(n)
    return iqft_matrix @ state


# ============================================================================
# WHY RSA BREAKS
# ============================================================================

def rsa_security_analysis():
    """
    RSA security is based on the hardness of factoring N = p × q.

    Key sizes and their security:
    - 2048-bit: ~10^600 classical operations to factor
    - Shor's: ~10^10 operations (for sufficiently large quantum computer)

    Timeline estimates (as of 2024):
    - Current largest RSA factored by classical: ~829 bits (2020)
    - Current quantum computers: ~1000 qubits (but very noisy)
    - Cryptographically relevant quantum computer: ~20-30 years?

    HARVEST NOW, DECRYPT LATER attack:
    Adversaries may be storing encrypted traffic now,
    waiting for quantum computers to decrypt it later.
    This is why migration to PQC is urgent for long-term secrets.
    """
    print("RSA Security Analysis")
    print("-" * 50)

    for bits in [512, 1024, 2048, 4096]:
        classical_ops = 2 ** (bits ** (1/3) * 1.9)  # Rough GNFS estimate
        shor_ops = bits ** 3  # Shor's is O(n³)
        shor_qubits = 2 * bits  # Rough qubit requirement

        print(f"\nRSA-{bits}:")
        print(f"  Classical factoring: ~10^{np.log10(classical_ops):.0f} operations")
        print(f"  Shor's algorithm: ~{shor_ops:,} operations")
        print(f"  Qubits needed: ~{shor_qubits:,}")


# ============================================================================
# POST-QUANTUM CRYPTOGRAPHY
# ============================================================================

class PostQuantumOverview:
    """
    NIST Post-Quantum Cryptography Standards (2024)

    After 8 years of competition, NIST selected these algorithms:

    KEY ENCAPSULATION (replacing RSA, ECDH):
    ├── ML-KEM (CRYSTALS-Kyber) - PRIMARY STANDARD
    │   ├── Based on: Module Learning With Errors (MLWE)
    │   ├── Key size: ~1,500 bytes (vs 256 bytes for ECC)
    │   ├── Ciphertext: ~1,500 bytes
    │   └── Speed: Very fast (faster than RSA!)
    │
    └── ML-KEM Security Levels:
        ├── ML-KEM-512: ~AES-128 equivalent
        ├── ML-KEM-768: ~AES-192 equivalent
        └── ML-KEM-1024: ~AES-256 equivalent

    DIGITAL SIGNATURES (replacing RSA, ECDSA):
    ├── ML-DSA (CRYSTALS-Dilithium) - PRIMARY
    │   ├── Based on: Module LWE
    │   ├── Signature: ~2,500 bytes
    │   └── Fast signing and verification
    │
    ├── SLH-DSA (SPHINCS+) - CONSERVATIVE
    │   ├── Based on: Hash functions only
    │   ├── Signature: ~8,000-49,000 bytes
    │   └── Most conservative security assumptions
    │
    └── FN-DSA (FALCON) - COMPACT (upcoming)
        ├── Based on: NTRU lattices
        └── Smaller signatures but complex implementation
    """

    @staticmethod
    def lattice_intuition():
        """
        Understanding Lattice-Based Crypto

        A lattice is a regular grid of points in n-dimensional space.
        Example in 2D: All points (a×v1 + b×v2) for integers a, b

        HARD PROBLEMS:
        1. Shortest Vector Problem (SVP):
           Given a lattice basis, find the shortest non-zero vector.
           Easy in 2D, exponentially hard in high dimensions!

        2. Learning With Errors (LWE):
           Given: A×s + e = b  (where e is small random noise)
           Find: secret vector s

           This is like solving a system of noisy linear equations.
           Small noise makes classical and quantum algorithms fail!

        Why secure against quantum?
        - No known quantum speedup for lattice problems
        - Unlike factoring, no algebraic structure to exploit
        - Best quantum algorithms: Only polynomial improvement
        """
        print("\nLattice Crypto Intuition")
        print("-" * 50)
        print("""
        2D Lattice (easy to visualize):
        .  .  .  .  .
        .  .  .  .  .
        .  .  O  .  .   ← Finding the closest lattice point
        .  .  .  .  .      to O is HARD in high dimensions!
        .  .  .  .  .

        In 500+ dimensions (used in real crypto):
        - Brute force: exponential time
        - Best algorithms: exp(n) time
        - Quantum: Still exp(n) time (maybe slightly faster)
        """)

    @staticmethod
    def hash_based_signatures():
        """
        Hash-Based Signatures (SPHINCS+/SLH-DSA)

        Security assumption: Hash functions are one-way.
        This is the most conservative assumption possible!

        Structure: Merkle trees of one-time signatures
        - Use hash function to create one-time key pairs
        - Build a tree where each node commits to children
        - Root = public key
        - Signature = path through tree + one-time sig

        Pros: Very confident in security (only needs hash security)
        Cons: Large signatures (8-49 KB vs 2.5 KB for lattice)

        Use case: Long-term secrets, root certificates
        """
        pass


def compare_crypto_algorithms():
    """
    Comparison: Classical vs Post-Quantum Cryptography
    """
    print("\n" + "=" * 70)
    print("CRYPTOGRAPHIC ALGORITHM COMPARISON")
    print("=" * 70)

    headers = ["Algorithm", "Type", "Pub Key", "Sig/CT", "Quantum Safe"]
    data = [
        ["RSA-2048", "Classic", "256 B", "256 B", "NO"],
        ["ECDSA-256", "Classic", "64 B", "64 B", "NO"],
        ["ML-KEM-768", "PQC Lattice", "1,184 B", "1,088 B", "YES"],
        ["ML-DSA-65", "PQC Lattice", "1,952 B", "3,293 B", "YES"],
        ["SLH-DSA-128s", "PQC Hash", "32 B", "7,856 B", "YES"],
    ]

    # Print table
    print(f"\n{'Algorithm':<15} {'Type':<12} {'Pub Key':<10} {'Sig/CT':<10} {'QS':<5}")
    print("-" * 55)
    for row in data:
        qs_mark = "✓" if row[4] == "YES" else "✗"
        print(f"{row[0]:<15} {row[1]:<12} {row[2]:<10} {row[3]:<10} {qs_mark}")


# ============================================================================
# PRACTICAL IMPLICATIONS
# ============================================================================

def migration_timeline():
    """
    Post-Quantum Migration Timeline

    This is critical for organizations handling:
    - Financial data (your Black-Scholes background!)
    - Medical records
    - Government secrets
    - Long-term business plans
    """
    print("\n" + "=" * 60)
    print("POST-QUANTUM MIGRATION TIMELINE")
    print("=" * 60)
    print("""
    2024-2025: NIST standards finalized
    ├── ML-KEM, ML-DSA, SLH-DSA published
    ├── Start crypto inventory
    └── Begin testing in non-production

    2025-2027: Early adoption
    ├── Hybrid mode (classical + PQC)
    ├── Update TLS libraries
    └── New hardware with PQC support

    2028-2030: Widespread deployment
    ├── PQC becomes default
    ├── Phase out RSA/ECC for new systems
    └── Update legacy systems

    2030+: Full transition
    ├── Classical crypto deprecated
    └── Quantum computers may be cryptographically relevant

    KEY POINT: "Harvest Now, Decrypt Later"
    Data encrypted today with RSA/ECC might be stored
    by adversaries for future quantum decryption.
    Transition timeline should match data sensitivity lifetime.
    """)


# ============================================================================
# DEMONSTRATIONS
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("SHOR'S ALGORITHM & POST-QUANTUM CRYPTOGRAPHY")
    print("=" * 60)

    # 1. Demonstrate period finding (classical simulation)
    print("\n1. PERIOD FINDING (Classical Simulation)")
    print("-" * 40)
    N = 15  # = 3 × 5
    a = 7
    print(f"Finding period of {a}^x mod {N}")
    print(f"Sequence: ", end="")
    val = 1
    for i in range(10):
        val = pow(a, i, N)
        print(f"{val}", end=" ")
    period = classical_period_finding(a, N)
    print(f"\nPeriod r = {period}")

    # 2. Factor a small number
    print("\n2. FACTORING USING PERIOD FINDING")
    print("-" * 40)
    N = 21  # = 3 × 7
    print(f"Factoring N = {N}")
    p, q = shors_factoring_classical_part(N, a=2)
    if p and q:
        print(f"Factors found: {p} × {q} = {p * q}")
    else:
        print("Trying different base...")
        p, q = shors_factoring_classical_part(N, a=5)
        if p and q:
            print(f"Factors found: {p} × {q} = {p * q}")

    # 3. QFT demonstration
    print("\n3. QUANTUM FOURIER TRANSFORM")
    print("-" * 40)
    # Create a periodic state
    n = 8  # 8 states
    period = 2
    state = np.zeros(n, dtype=complex)
    for i in range(0, n, period):
        state[i] = 1
    state = state / np.linalg.norm(state)

    print(f"Input state (periodic with period {period}):")
    print(f"  Amplitudes: {np.abs(state)}")

    qft_state = quantum_fourier_transform(state)
    print(f"After QFT (peaks reveal period):")
    print(f"  Amplitudes: {np.abs(qft_state).round(3)}")
    print("Note: Peaks at positions 0 and 4 = N/period = 8/2")

    # 4. RSA security analysis
    print("\n4. RSA SECURITY ANALYSIS")
    print("-" * 40)
    rsa_security_analysis()

    # 5. Lattice intuition
    print("\n5. LATTICE-BASED CRYPTOGRAPHY")
    print("-" * 40)
    PostQuantumOverview.lattice_intuition()

    # 6. Algorithm comparison
    compare_crypto_algorithms()

    # 7. Migration timeline
    migration_timeline()

    print("\n" + "=" * 60)
    print("KEY TAKEAWAYS:")
    print("=" * 60)
    print("""
    1. Shor's algorithm breaks RSA/ECC in polynomial time
       - Uses quantum period finding + number theory
       - QFT is the key quantum component

    2. Post-Quantum Cryptography (PQC) is the solution
       - ML-KEM (Kyber): Key exchange, lattice-based
       - ML-DSA (Dilithium): Signatures, lattice-based
       - SLH-DSA (SPHINCS+): Signatures, hash-based

    3. Migration is URGENT due to "Harvest Now, Decrypt Later"
       - Adversaries may store today's traffic
       - Decrypt when quantum computers arrive
       - Long-term secrets need PQC NOW

    4. Your cryptography background is valuable!
       - Understand the mathematical foundations
       - Help organizations assess crypto inventory
       - Guide migration to quantum-resistant systems

    Libraries to explore:
    - liboqs: Open Quantum Safe (C library with Python bindings)
    - pqcrypto: Python PQC implementations
    - OpenSSL 3.x: Adding PQC support
    """)
