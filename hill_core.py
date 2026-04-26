import random

ALPHABET = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
MOD = len(ALPHABET)
BLOCK_SIZE = 3
PADDING_CHAR = "Х"

Matrix = list[list[int]]
Vector = list[int]


def clean_text(text):
    result = ""

    for char in text.upper():
        if char in ALPHABET:
            result += char

    return result


def text_to_nums(text):
    return [ALPHABET.index(char) for char in text]


def nums_to_text(nums):
    return "".join(ALPHABET[num % MOD] for num in nums)


def pad_text(text):
    text = clean_text(text)

    while len(text) % BLOCK_SIZE != 0:
        text += PADDING_CHAR

    return text


def split_into_blocks(nums) -> list[list[int]]:
    return [nums[i:i + BLOCK_SIZE] for i in range(0, len(nums), BLOCK_SIZE)]


def gcd(a, b) -> int:
    while b != 0:
        a, b = b, a % b

    return abs(a)


def extended_gcd(a, b) -> (int, int, int):
    if b == 0:
        return a, 1, 0

    d, x1, y1 = extended_gcd(b, a % b)

    return d, y1, x1 - (a // b) * y1


def mod_inverse(a, mod=MOD) -> int:
    a %= mod
    d, x, _ = extended_gcd(a, mod)

    if d != 1:
        raise ValueError("No inverse element")

    return x % mod


def matrix_vector_multiply(matrix, vector) -> list[int]:
    result = []

    for row in matrix:
        value = 0
        for a, b in zip(row, vector):
            value += a * b
        result.append(value % MOD)

    return result


def matrix_multiply(a, b):
    n = len(a)
    result = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                result[i][j] += a[i][k] * b[k][j]

            result[i][j] %= MOD

    return result


def determinant3x3(m) -> int:
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def is_invertable_matrix(matrix) -> bool:
    det = determinant3x3(matrix) % MOD
    return gcd(det, MOD) == 1


def inverse_matrix_3x3(m):
    det = determinant3x3(m) % MOD

    if gcd(det, MOD) != 1:
        raise ValueError("Matrix is not invertable")

    det_inv = mod_inverse(det)

    cof = [
        [
            m[1][1] * m[2][2] - m[1][2] * m[2][1],
            -(m[1][0] * m[2][2] - m[1][2] * m[2][0]),
            m[1][0] * m[2][1] - m[1][1] * m[2][0],
        ],
        [
            -(m[0][1] * m[2][2] - m[0][2] * m[2][1]),
            m[0][0] * m[2][2] - m[0][2] * m[2][0],
            -(m[0][0] * m[2][1] - m[0][1] * m[2][0]),
        ],
        [
            m[0][1] * m[1][2] - m[0][2] * m[1][1],
            -(m[0][0] * m[1][2] - m[0][2] * m[1][0]),
            m[0][0] * m[1][1] - m[0][1] * m[1][0],
        ],
    ]

    adj = [[cof[j][i] for j in range(3)] for i in range(3)]

    inv = [[(det_inv * adj[i][j]) % MOD for j in range(3)] for i in range(3)]

    return inv


def generate_key_matrix():
    while True:
        m = [[random.randint(0, MOD - 1) for _ in range(3)] for _ in range(3)]
        if is_invertable_matrix(m):
            return m


def encrypt_hill(text, key):
    text = pad_text(text)
    nums = text_to_nums(text)
    blocks = split_into_blocks(nums)

    result = []

    for block in blocks:
        result.extend(matrix_vector_multiply(key, block))

    return nums_to_text(result)


def decrypt_hill(text, key):
    text = clean_text(text)
    inv = inverse_matrix_3x3(key)
    nums = text_to_nums(text)
    blocks = split_into_blocks(nums)

    result = []

    for block in blocks:
        result.extend(matrix_vector_multiply(inv, block))

    return nums_to_text(result)


def generate_recurrent_keys(k1, k2, count):
    keys = [k1, k2]

    while len(keys) < count:
        keys.append(matrix_multiply(keys[-2], keys[-1]))

    return keys


def encrypt_recurrent_hill(test, k1, k2):
    text = pad_text(test)
    nums = text_to_nums(text)
    blocks = split_into_blocks(nums)

    keys = generate_recurrent_keys(k1, k2, len(blocks))

    result = []

    for block, key in zip(blocks, keys):
        result.extend(matrix_vector_multiply(key, block))

    return nums_to_text(result)


def decrypt_recurrent_hill(text, k1, k2):
    text = clean_text(text)
    nums = text_to_nums(text)
    blocks = split_into_blocks(nums)

    keys = generate_recurrent_keys(k1, k2, len(blocks))

    result = []

    for block, key in zip(blocks, keys):
        inv = inverse_matrix_3x3(key)
        result.extend(matrix_vector_multiply(inv, block))

    return nums_to_text(result)
