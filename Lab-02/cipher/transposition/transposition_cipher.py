class TranspositionCipher:
    def transposition_encrypt(self, plain_text, key):
        cols=int(key)
        if cols<1: raise ValueError('key phải >= 1')
        rows=[plain_text[i:i+cols] for i in range(0,len(plain_text),cols)]
        return ''.join(row[c] for c in range(cols) for row in rows if c<len(row))
    def transposition_decrypt(self, cipher_text, key):
        cols=int(key)
        if cols<1: raise ValueError('key phải >= 1')
        n=len(cipher_text); full,rem=divmod(n,cols); lengths=[full+(1 if c<rem else 0) for c in range(cols)]
        columns=[]; pos=0
        for size in lengths: columns.append(cipher_text[pos:pos+size]); pos+=size
        return ''.join(columns[c][r] for r in range(full+(1 if rem else 0)) for c in range(cols) if r<len(columns[c]))
    encrypt_text=transposition_encrypt
    decrypt_text=transposition_decrypt
