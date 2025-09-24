import requests

def create_embeddings(text_list):
    a = requests.post('http://localhost:11434/api/embed', json= {'model' : 'bge-m3', 'input': text_list})
    embedding =  a.json()['embeddings']
    return embedding

def inference(prompt):
    a = requests.post('http://localhost:11434/api/generate', json= {
        'model' : 'gemma3',
        'prompt': prompt, 
        'stream' : False})
    result = a.json()
    return result