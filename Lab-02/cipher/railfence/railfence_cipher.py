class RailFenceCipher:
    def rail_fence_encrypt(self, plain_text, num_rails):
        if num_rails < 2: return plain_text
        rails=['' for _ in range(num_rails)]; row=0; direction=1
        for ch in plain_text:
            rails[row]+=ch
            if row==0: direction=1
            elif row==num_rails-1: direction=-1
            row+=direction
        return ''.join(rails)
    def rail_fence_decrypt(self, cipher_text, num_rails):
        if num_rails < 2: return cipher_text
        pattern=[]; row=0; direction=1
        for _ in cipher_text:
            pattern.append(row)
            if row==0: direction=1
            elif row==num_rails-1: direction=-1
            row+=direction
        counts=[pattern.count(i) for i in range(num_rails)]; rails=[]; pos=0
        for n in counts: rails.append(list(cipher_text[pos:pos+n])); pos+=n
        indexes=[0]*num_rails; out=[]
        for r in pattern: out.append(rails[r][indexes[r]]); indexes[r]+=1
        return ''.join(out)
    encrypt_text=rail_fence_encrypt
    decrypt_text=rail_fence_decrypt
