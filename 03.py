# GF(2^10) with m(x) = x^10 + x^3 + 1

MOD = (1 << 10) | (1 << 3) | 1   # x^10 + x^3 + 1


def poly_deg(p):
    return p.bit_length() - 1


def poly_mul(a, b):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def poly_divmod(a, b):
    q = 0
    r = a

    while poly_deg(r) >= poly_deg(b):
        shift = poly_deg(r) - poly_deg(b)
        q ^= (1 << shift)
        r ^= (b << shift)

    return q, r


def poly_to_str(p):
    if p == 0:
        return "0"

    terms = []
    for i in range(poly_deg(p), -1, -1):
        if p & (1 << i):
            if i == 0:
                terms.append("1")
            elif i == 1:
                terms.append("x")
            else:
                terms.append(f"x^{i}")

    return " + ".join(terms)


def extended_euclid(a, m):
    r0, r1 = m, a
    s0, s1 = 0, 1

    step = 0

    print("Initial:")
    print(f"r0 = {poly_to_str(r0)}")
    print(f"r1 = {poly_to_str(r1)}")
    print()

    while r1 != 0:
        q, r = poly_divmod(r0, r1)

        print(f"Step {step}")
        print(f"q = {poly_to_str(q)}")
        print(f"r = {poly_to_str(r)}")

        r0, r1 = r1, r

        s = s0 ^ poly_mul(q, s1)

        print(f"s = s0 + q*s1")
        print(f"s = {poly_to_str(s0)} + {poly_to_str(q)} * {poly_to_str(s1)}")
        print(f"s = {poly_to_str(s)}")

        s0, s1 = s1, s

        print("-" * 40)

        step += 1

    return s0


def gf_inverse(a):
    inv = extended_euclid(a, MOD)
    return inv


a = 523
b = 1015

print("Inverse of a = ", a)
ainv = gf_inverse(a)
print("a^-1 =", ainv)
print()

print("Inverse of b = ", b)
binv = gf_inverse(b)
print("b^-1 =", binv)