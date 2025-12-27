import re
from flask import Flask, request, jsonify
import joblib 
import numpy as np
import load_model as ml

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello world"



@app.route('/similarity', methods=['POST'])
def predict():
    if request.method == 'POST':
        f = request.files['file']
        file_path = r'api\files/' + f.filename
        f.save(file_path)
        print(f.filename)
        
        txt = ml.read_text_from_file(file_path)
        res = ml.get_similar(txt)
        if len(res) == 0:
            res=[]
            res.append(
                {
                    'item':'No similar items found',
                    'Similarity':f'{0} %',
                }
            )
            
        return jsonify({'Outcome': res})

if __name__ == '__main__':
    app.run(debug=True)
