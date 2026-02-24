class Playfair:
    def __init__(self, key: str):
        self.key = self.remove_space(key)
        self.matrix = self.create_init_matrix()

    def remove_space(self, key):
        new_key = ""
        for char in key:
            if char == " ":
                continue
            if not char.isalpha():
                continue
            new_key += char.lower()
        return new_key

    def create_init_matrix(self) -> list[list[str]]:
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        appear_letter = set()
        matrix = [[]]
        i = 0

        def normalize(c: str) -> str:
            return "i" if c == "j" else c

        for char in self.key:
            char = normalize(char)
            if char in appear_letter:
                continue
            if len(matrix[i]) == 5:
                matrix.append([])
                i += 1
            matrix[i].append(char)
            appear_letter.add(char)

        for char in alphabet:
            char = normalize(char)
            if char in appear_letter:
                continue
            if len(matrix[i]) == 5:
                matrix.append([])
                i += 1
            matrix[i].append(char)
            appear_letter.add(char)

        return matrix

    def encode(self, plaintext: str) -> str:
        text = plaintext.lower()
        text = ''.join(c for c in text if c.isalpha())
        text = text.replace("j", "i")

        pairs = []
        i = 0
        while i < len(text):
            a = text[i]
            if i + 1 < len(text):
                b = text[i + 1]
                if a == b:
                    pairs.append((a, "x"))
                    i += 1
                else:
                    pairs.append((a, b))
                    i += 2
            else:
                pairs.append((a, "x"))
                i += 1

        pos = {}
        for r in range(5):
            for c in range(5):
                pos[self.matrix[r][c]] = (r, c)

        cipher = []
        for a, b in pairs:
            r1, c1 = pos[a]
            r2, c2 = pos[b]

            if r1 == r2:
                cipher.append(self.matrix[r1][(c1 + 1) % 5])
                cipher.append(self.matrix[r2][(c2 + 1) % 5])
            elif c1 == c2:
                cipher.append(self.matrix[(r1 + 1) % 5][c1])
                cipher.append(self.matrix[(r2 + 1) % 5][c2])
            else:
                cipher.append(self.matrix[r1][c2])
                cipher.append(self.matrix[r2][c1])

        return ''.join(cipher)

playfair = Playfair("hellofromshiro")
text = "Welcome To Python"
print(playfair.encode(text))