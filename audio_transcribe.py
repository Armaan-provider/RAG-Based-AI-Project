import whisper
import json
import os

model = whisper.load_model('large-v2')

audios = os.listdir('audios')

for audio in audios:
    num = audio.split('_')[0]
    title = audio.split('_')[1][:-4]

    print(num, title)
    
    result = model.transcribe(audio= f'audios/{audio}', language = 'hi', task = 'translate', word_timestamps= False)
    
    chunks = []

    for segment in result['segments']:
        chunks.append({'number': num, 'title': title, 'start' : segment['start'], 'end' : segment['end'], 'text' : segment['text']})

    chunks_with_metadata = {'chunks': chunks, 'text': result['text']}

    with open(f'jsons/{num}_{title}.json', 'w') as f:
        json.dump(chunks_with_metadata, f)