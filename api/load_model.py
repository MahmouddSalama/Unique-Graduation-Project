import joblib
import fitz  
from docx import Document

import os


vectorizer=joblib.load(r"api\vectorizer")
model=joblib.load(r"api\knn_model")
data=joblib.load(r"api\data")

def find_most_similar_items(query_abstract, top_n=5):
    
    query_vector = vectorizer.transform([query_abstract])
    
    
    distances, indices = model.kneighbors(query_vector, n_neighbors=top_n)
    
    similar_items = [(data.iloc[indices.flatten()[i]]['Topic'], 1 - distances.flatten()[i]) 
                     for i in range(top_n)]
    
    return similar_items


def get_similar(query_abstract):
    res=[]
    similar_items = find_most_similar_items(query_abstract)

    print(f"Top {5} similar items to the query abstract:")
    for item, similarity in similar_items:
        s=similarity
        similarity="{:.2f}".format(similarity*100)
       
        if float(s*100)>=30:
            res.append(
                {
                    'item':item,
                    'Similarity':f'{similarity} %',
                }
            )
       
    return res
    



def read_pdf(file_path):
    text = ""
    with fitz.open(file_path) as pdf_file:
        for page_num in range(pdf_file.page_count):
            page = pdf_file.load_page(page_num)
            text += page.get_text()
    return text


def read_docx(file_path):
    doc = Document(file_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

def read_text_file(file_path):
    with open(file_path, 'r') as file:
        text = file.read()
    return text

def read_text_from_file(file_path):
    
    ext = file_path.split('.')[-1]

    if ext == "pdf":
        return read_pdf(file_path)
    elif ext == "docx":
        return read_docx(file_path)
    elif ext == "txt":
        return read_text_file(file_path)
    else:
        return "Unsupported file format"