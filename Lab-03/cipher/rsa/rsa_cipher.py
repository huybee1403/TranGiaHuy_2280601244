from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
class RSACipher:
    def __init__(self, key_dir=None): self.key_dir=Path(key_dir or Path(__file__).parent/'keys'); self.key_dir.mkdir(parents=True,exist_ok=True)
    @property
    def private_path(self): return self.key_dir/'privateKey.pem'
    @property
    def public_path(self): return self.key_dir/'publicKey.pem'
    def generate_keys(self):
        private=rsa.generate_private_key(public_exponent=65537,key_size=2048); public=private.public_key()
        self.private_path.write_bytes(private.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
        self.public_path.write_bytes(public.public_bytes(serialization.Encoding.PEM,serialization.PublicFormat.SubjectPublicKeyInfo))
        return {'public_key':str(self.public_path),'private_key':str(self.private_path)}
    def _private(self): return serialization.load_pem_private_key(self.private_path.read_bytes(),password=None)
    def _public(self): return serialization.load_pem_public_key(self.public_path.read_bytes())
    def encrypt(self,text): return self._public().encrypt(text.encode(),padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None)).hex()
    def decrypt(self,data): return self._private().decrypt(bytes.fromhex(data),padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None)).decode()
    def sign(self,text): return self._private().sign(text.encode(),padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=padding.PSS.MAX_LENGTH),hashes.SHA256()).hex()
    def verify(self,text,signature):
        try: self._public().verify(bytes.fromhex(signature),text.encode(),padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=padding.PSS.MAX_LENGTH),hashes.SHA256()); return True
        except Exception: return False
