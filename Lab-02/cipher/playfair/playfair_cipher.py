class PlayFairCipher:
    def create_playfair_matrix(self, key):
        key=''.join(c for c in key.upper().replace('J','I') if c.isalpha() and c.isascii())
        alphabet='ABCDEFGHIKLMNOPQRSTUVWXYZ'; seq=[]
        for c in key+alphabet:
            if c not in seq: seq.append(c)
        return [seq[i:i+5] for i in range(0,25,5)]
    def find_letter_coords(self, matrix, letter):
        letter='I' if letter.upper()=='J' else letter.upper()
        for r in range(5):
            for c in range(5):
                if matrix[r][c]==letter: return r,c
        raise ValueError(f'Ký tự không hợp lệ: {letter}')
    def _prepare(self,text):
        s=''.join(c for c in text.upper().replace('J','I') if c.isalpha() and c.isascii()); pairs=[]; i=0
        while i<len(s):
            a=s[i]; b=s[i+1] if i+1<len(s) else 'X'
            if a==b: pairs.append((a,'X')); i+=1
            else: pairs.append((a,b)); i+=2
        if pairs and len(pairs[-1])==1: pairs[-1]=(pairs[-1][0],'X')
        return pairs
    def playfair_encrypt(self, plain_text, matrix):
        out=''
        for a,b in self._prepare(plain_text):
            r1,c1=self.find_letter_coords(matrix,a); r2,c2=self.find_letter_coords(matrix,b)
            if r1==r2: out+=matrix[r1][(c1+1)%5]+matrix[r2][(c2+1)%5]
            elif c1==c2: out+=matrix[(r1+1)%5][c1]+matrix[(r2+1)%5][c2]
            else: out+=matrix[r1][c2]+matrix[r2][c1]
        return out
    def playfair_decrypt(self, cipher_text, matrix):
        s=''.join(c for c in cipher_text.upper() if c.isalpha()); out=''
        if len(s)%2: raise ValueError('Ciphertext Playfair phải có số ký tự chẵn')
        for i in range(0,len(s),2):
            a,b=s[i],s[i+1]; r1,c1=self.find_letter_coords(matrix,a); r2,c2=self.find_letter_coords(matrix,b)
            if r1==r2: out+=matrix[r1][(c1-1)%5]+matrix[r2][(c2-1)%5]
            elif c1==c2: out+=matrix[(r1-1)%5][c1]+matrix[(r2-1)%5][c2]
            else: out+=matrix[r1][c2]+matrix[r2][c1]
        return out
    create_matrix=create_playfair_matrix
    encrypt_text=playfair_encrypt
    decrypt_text=playfair_decrypt
PlayfairCipher=PlayFairCipher
