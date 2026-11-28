import numpy as np
from numpy.linalg import inv
from numpy.random import randint

# Function to generate a random permutation matrix
def random_permutation_matrix(n):
    perm = np.random.permutation(n)
    P = np.zeros((n, n), dtype=int)
    for i, j in enumerate(perm):
        P[i, j] = 1
    return P

# Function to generate a random non-singular matrix
def random_non_singular_matrix(k):
    while True:
        S = randint(0, 2, size=(k, k))
        if np.linalg.matrix_rank(S) == k:
            return S

# Generate a random binary Goppa code (for simplicity, we use a random matrix)
def generate_goppa_code(n, k):
    G = randint(0, 2, size=(k, n))
    return G

# Peterson's algorithm for decoding (simplified)
def peterson_decode(c, G, t):
    n, k = G.shape[1], G.shape[0]
    syndromes = np.dot(c, G.T) % 2

    # Error locator polynomial (simplified for illustration)
    error_locator = np.zeros(t + 1, dtype=int)
    error_locator[0] = 1

    for i in range(1, t + 1):
        delta = syndromes[i - 1]
        for j in range(max(0, i - t), i // 2 + 1):
            delta = int(delta) ^ int(error_locator[j]) * int(syndromes[i - j - 1])
        error_locator[i] = delta

    # Find error positions (simplified for illustration)
    error_positions = []
    for i in range(n):
        if np.polyval(error_locator[::-1], 2**i) % 2 == 0:
            error_positions.append(i)

    # Correct errors
    corrected_c = c.copy()
    for pos in error_positions:
        corrected_c[pos] ^= 1

    return corrected_c

# Key Generation
n = 10  # Length of the code
k = 5   # Dimension of the code
t = 2   # Error-correcting capability

G = generate_goppa_code(n, k)
P = random_permutation_matrix(n)
S = random_non_singular_matrix(k)

G_prime = np.mod(np.dot(np.dot(S, G), P), 2)

# Public Key
public_key = G_prime

# Private Key
private_key = (S, G, P)

# Encryption
message = np.array([1, 0, 1, 0, 1])  # Example message
error_vector = randint(0, 2, size=n)

ciphertext = np.mod(np.dot(message, public_key) + error_vector, 2)

# Decryption
S_inv = inv(S)
P_inv = inv(P)

c_prime = np.mod(np.dot(ciphertext, P_inv.T), 2)
decoded_message = peterson_decode(c_prime, G, t)

# Retrieve the original message
original_message = np.mod(np.dot(decoded_message[:k], S_inv), 2)

print("Original Message:", message)
print("Ciphertext:", ciphertext)
print("Decoded Message:", original_message)
