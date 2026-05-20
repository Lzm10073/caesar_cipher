def caesar_encrypt(text, shift):
    """凯撒加密函数"""
    result = ""
    text = text.lower()
    for char in text:
        if char.isalpha():
            shifted = ord(char) + shift
            if shifted > ord('z'):
                shifted -= 26
            result += chr(shifted)
        else:
            result += char
    return result

def caesar_decrypt(ciphertext, shift):
    """凯撒解密函数"""
    return caesar_encrypt(ciphertext, 26 - shift)

if __name__ == "__main__":
    plaintext = "information security"
    shift = 3
    
    ciphertext = caesar_encrypt(plaintext, shift)
    print(f"原文: {plaintext}")
    print(f"加密结果: {ciphertext}")
    
    decrypted = caesar_decrypt(ciphertext, shift)
    print(f"解密结果: {decrypted}")