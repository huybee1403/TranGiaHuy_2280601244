from flask import Flask,request,jsonify
from cipher.rsa import RSACipher
from cipher.ecc import ECCCipher
app=Flask(__name__); rsa_cipher=RSACipher(); ecc_cipher=ECCCipher()
def data():
 d=request.get_json(silent=True)
 if not isinstance(d,dict): raise ValueError('Body phải là JSON object')
 return d
def execute(fn):
 try: return jsonify(fn(data()))
 except Exception as e: return jsonify({'error':str(e)}),400
@app.get('/')
def home(): return jsonify({'message':'Lab 03 RSA/ECC API'})
@app.post('/api/rsa/generate_keys')
def rsa_keys(): return jsonify(rsa_cipher.generate_keys())
@app.post('/api/rsa/encrypt')
def rsa_encrypt(): return execute(lambda d:{'encrypted_text':rsa_cipher.encrypt(str(d['plain_text']))})
@app.post('/api/rsa/decrypt')
def rsa_decrypt(): return execute(lambda d:{'decrypted_text':rsa_cipher.decrypt(d['cipher_text'])})
@app.post('/api/rsa/sign')
def rsa_sign(): return execute(lambda d:{'signature':rsa_cipher.sign(str(d['message']))})
@app.post('/api/rsa/verify')
def rsa_verify(): return execute(lambda d:{'is_valid':rsa_cipher.verify(str(d['message']),d['signature'])})
@app.post('/api/ecc/generate_keys')
def ecc_keys(): return jsonify(ecc_cipher.generate_keys())
@app.post('/api/ecc/sign')
def ecc_sign(): return execute(lambda d:{'signature':ecc_cipher.sign(str(d['message']))})
@app.post('/api/ecc/verify')
def ecc_verify(): return execute(lambda d:{'is_valid':ecc_cipher.verify(str(d['message']),d['signature'])})
if __name__=='__main__': app.run(host='127.0.0.1',port=5001,debug=True)
