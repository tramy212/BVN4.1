#k=13, ten:LeNguyenTraMy
def caesar_encrypt(plaintext, k):
    result = ""
    for char in plaintext.upper():
        if char.isalpha():  # chỉ mã hóa chữ cái
            result += chr((ord(char) - ord('A') + k) % 26 + ord('A'))
        else:
            result += char
    return result

# Cấu hình theo yêu cầu đề
plaintext = "LENGUYENTRAMY".upper()
k = 13
ciphertext = caesar_encrypt(plaintext, k)
print("Plaintext:", plaintext)
print("Ciphertext:", ciphertext)
