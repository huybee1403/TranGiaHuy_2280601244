from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes,serialization
class ECCCipher:
    def __init__(self,key_dir=None): self.key_dir=Path(key_dir or Path(__file__).parent/'keys'); self.key_dir.mkdir(parents=True,exist_ok=True)
    @property
    def private_path(self): return self.key_dir/'privateKey.pem'
    @property
    def public_path(self): return self.key_dir/'publicKey.pem'
    def generate_keys(self):
        private=ec.generate_private_key(ec.SECP256R1()); public=private.public_key()
        self.private_path.write_bytes(private.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
        self.public_path.write_bytes(public.public_bytes(serialization.Encoding.PEM,serialization.PublicFormat.SubjectPublicKeyInfo))
        return {'public_key':str(self.public_path),'private_key':str(self.private_path)}
    def _private(self): return serialization.load_pem_private_key(self.private_path.read_bytes(),password=None)
    def _public(self): return serialization.load_pem_public_key(self.public_path.read_bytes())
    def sign(self,text): return self._private().sign(text.encode(),ec.ECDSA(hashes.SHA256())).hex()
    def verify(self,text,signature):
        try: self._public().verify(bytes.fromhex(signature),text.encode(),ec.ECDSA(hashes.SHA256())); return True
        except Exception: return False
