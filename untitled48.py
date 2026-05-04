# Elliptic Curve parameters
p = 17   # prime
a = 2
b = 2

# Define a point
O = None  # Point at infinity

# Modular inverse
def mod_inverse(k, p):
    return pow(k, -1, p)

# Point addition
def point_add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P

    x1, y1 = P
    x2, y2 = Q

    if P == Q:
        return point_double(P)

    if x1 == x2 and y1 != y2:
        return None

    m = ((y2 - y1) * mod_inverse(x2 - x1, p)) % p

    x3 = (m*m - x1 - x2) % p
    y3 = (m*(x1 - x3) - y1) % p

    return (x3, y3)

# Point doubling
def point_double(P):
    if P is None:
        return None

    x, y = P

    m = ((3*x*x + a) * mod_inverse(2*y, p)) % p

    x3 = (m*m - 2*x) % p
    y3 = (m*(x - x3) - y) % p

    return (x3, y3)

# Scalar multiplication
def scalar_mult(k, P):
    result = None
    temp = P

    while k:
        if k & 1:
            result = point_add(result, temp)
        temp = point_double(temp)
        k >>= 1

    return result

# Base point
G = (5, 1)

# Private key
d = 3

# Public key
Q = scalar_mult(d, G)

print("Private Key:", d)
print("Public Key:", Q)

# -------- Encryption (Simplified EC-ElGamal) --------
message = 7  # small number

k = 2  # random

C1 = scalar_mult(k, G)
C2 = message + scalar_mult(k, Q)[0]  # simplified

print("\nEncrypted:")
print("C1:", C1)
print("C2:", C2)

# -------- Decryption --------
shared = scalar_mult(d, C1)[0]
decrypted = C2 - shared

print("\nDecrypted Message:", decrypted)

