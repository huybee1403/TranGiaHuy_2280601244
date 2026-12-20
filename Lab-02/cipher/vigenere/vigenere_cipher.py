class VigenereCipher:
    def _run(self, text, key, decrypt=False):
        if not key or not key.isalpha(): raise ValueError('Key phải chứa chữ cái A-Z')
        out=[]; j=0; key=key.upper()
        for ch in text:
            if ch.isalpha() and ch.isascii():
                shift=ord(key[j%len(key)])-65
                if decrypt: shift=-shift
                base=65 if ch.isupper() else 97
                out.append(chr((ord(ch)-base+shift)%26+base)); j+=1
            else: out.append(ch)
        return ''.join(out)
    def vigenere_encrypt(self, plain_text, key): return self._run(plain_text,key)
    def vigenere_decrypt(self, encrypted_text, key): return self._run(encrypted_text,key,True)
    encrypt_text=vigenere_encrypt
    decrypt_text=vigenere_decrypt
