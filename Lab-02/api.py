from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app=Flask(__name__)
caesar_cipher=CaesarCipher(); vigenere_cipher=VigenereCipher(); railfence_cipher=RailFenceCipher(); playfair_cipher=PlayFairCipher(); transposition_cipher=TranspositionCipher()

def body():
    data=request.get_json(silent=True)
    if not isinstance(data,dict): raise ValueError('Body phải là JSON object')
    return data
def text_field(data,name):
    value=data.get(name)
    if not isinstance(value,str): raise ValueError(f'{name} phải là chuỗi')
    return value
def run(fn, out_key):
    try: return jsonify({out_key:fn(body())})
    except (ValueError,TypeError,KeyError) as e: return jsonify({'error':str(e)}),400

@app.get('/')
def home(): return jsonify({'message':'Lab 02 Cipher API','algorithms':['caesar','vigenere','railfence','playfair','transposition']})

@app.post('/api/caesar/encrypt')
def caesar_encrypt(): return run(lambda d:caesar_cipher.encrypt_text(text_field(d,'plain_text'),int(d['key'])),'encrypted_message')
@app.post('/api/caesar/decrypt')
def caesar_decrypt(): return run(lambda d:caesar_cipher.decrypt_text(text_field(d,'cipher_text'),int(d['key'])),'decrypted_message')
@app.post('/api/vigenere/encrypt')
def vigenere_encrypt(): return run(lambda d:vigenere_cipher.vigenere_encrypt(text_field(d,'plain_text'),text_field(d,'key')),'encrypted_text')
@app.post('/api/vigenere/decrypt')
def vigenere_decrypt(): return run(lambda d:vigenere_cipher.vigenere_decrypt(text_field(d,'cipher_text'),text_field(d,'key')),'decrypted_text')
@app.post('/api/railfence/encrypt')
def railfence_encrypt(): return run(lambda d:railfence_cipher.rail_fence_encrypt(text_field(d,'plain_text'),int(d['key'])),'encrypted_text')
@app.post('/api/railfence/decrypt')
def railfence_decrypt(): return run(lambda d:railfence_cipher.rail_fence_decrypt(text_field(d,'cipher_text'),int(d['key'])),'decrypted_text')
@app.post('/api/playfair/creatematrix')
def playfair_matrix(): return run(lambda d:playfair_cipher.create_playfair_matrix(text_field(d,'key')),'playfair_matrix')
@app.post('/api/playfair/encrypt')
def playfair_encrypt(): return run(lambda d:playfair_cipher.playfair_encrypt(text_field(d,'plain_text'),d['matrix']),'encrypted_text')
@app.post('/api/playfair/decrypt')
def playfair_decrypt(): return run(lambda d:playfair_cipher.playfair_decrypt(text_field(d,'cipher_text'),d['matrix']),'decrypted_text')
@app.post('/api/transposition/encrypt')
def transposition_encrypt(): return run(lambda d:transposition_cipher.transposition_encrypt(text_field(d,'plain_text'),int(d['key'])),'encrypted_text')
@app.post('/api/transposition/decrypt')
def transposition_decrypt(): return run(lambda d:transposition_cipher.transposition_decrypt(text_field(d,'cipher_text'),int(d['key'])),'decrypted_text')

if __name__=='__main__': app.run(host='127.0.0.1',port=5000,debug=True)
