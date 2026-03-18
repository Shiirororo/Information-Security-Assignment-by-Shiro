def rc4_ksa(key):
    # Khởi tạo S
    S = list(range(256))
    
    j = 0
    key_length = len(key)
    
    for i in range(256):
        j = (j + S[i] + key[i % key_length]) % 256
        # swap
        S[i], S[j] = S[j], S[i]
    
    return S

key = [2, 4, 1, 7]
S = rc4_ksa(key)

print(S[:10])