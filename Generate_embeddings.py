import requests
import os
import json
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embeddings(text_list):
    a = requests.post('http://localhost:11434/api/embed', json= {'model' : 'bge-m3', 'input': text_list})

    embedding =  a.json()['embeddings']

    return embedding

jsons = os.listdir('newjsons')
my_dict = []
chunk_id = 0

for json_file in jsons:
    with open(f'newjsons/{json_file}') as f:
        content = json.load(f)

    print(f'creating embeddings for : {json_file}')

    embeddings = create_embeddings([e['text'] for e in content['chunks']])

    for i, chunks in enumerate(content['chunks']):
        chunks['chunk_id'] = chunk_id
        chunks['embedding'] = embeddings[i]
        chunk_id += 1
        my_dict.append(chunks)

df = pd.DataFrame.from_records(my_dict)

#save the dataframe
joblib.dump(df, 'Embeddings.joblib')

