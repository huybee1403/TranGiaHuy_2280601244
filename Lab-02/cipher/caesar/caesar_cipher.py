from cipher.caesar import ALPHABET

class CaesarCipher:
    def __init__(self): self.alphabet = ALPHABET
    def encrypt_text(self, plain_text: str, key: int) -> str:
        result=[]
        for ch in plain_text.upper():
            if ch in self.alphabet: result.append(self.alphabet[(self.alphabet.index(ch)+key)%26])
            else: result.append(ch)
        return ''.join(result)
    def decrypt_text(self, cipher_text: str, key: int) -> str:
        return self.encrypt_text(cipher_text, -key)
