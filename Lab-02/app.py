from flask import Flask, render_template, request
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher
app=Flask(__name__,template_folder='templates')
algorithms={'caesar':CaesarCipher(),'vigenere':VigenereCipher(),'railfence':RailFenceCipher(),'playfair':PlayFairCipher(),'transposition':TranspositionCipher()}
@app.get('/')
def index(): return render_template('index.html')
@app.route('/cipher/<name>',methods=['GET','POST'])
def cipher_page(name):
    if name not in algorithms: return 'Không tìm thấy thuật toán',404
    result=''; error=''; matrix=None
    if request.method=='POST':
        mode=request.form.get('mode','encrypt'); value=request.form.get('message',''); key=request.form.get('key','3'); obj=algorithms[name]
        try:
            if name=='caesar': result=obj.encrypt_text(value,int(key)) if mode=='encrypt' else obj.decrypt_text(value,int(key))
            elif name=='vigenere': result=obj.vigenere_encrypt(value,key) if mode=='encrypt' else obj.vigenere_decrypt(value,key)
            elif name=='railfence': result=obj.rail_fence_encrypt(value,int(key)) if mode=='encrypt' else obj.rail_fence_decrypt(value,int(key))
            elif name=='transposition': result=obj.transposition_encrypt(value,int(key)) if mode=='encrypt' else obj.transposition_decrypt(value,int(key))
            else:
                matrix=obj.create_playfair_matrix(key)
                result=obj.playfair_encrypt(value,matrix) if mode=='encrypt' else obj.playfair_decrypt(value,matrix)
        except Exception as exc: error=str(exc)
    return render_template('caesar.html',name=name,result=result,error=error,matrix=matrix)
if __name__=='__main__': app.run(host='127.0.0.1',port=5050,debug=True)
