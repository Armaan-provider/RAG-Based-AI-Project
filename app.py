from flask import Flask, render_template, request
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib
from process_incoming import create_embeddings, inference

app = Flask(__name__)

df = joblib.load('Embeddings.joblib')


def get_rag_response(question):
    question_embedding = create_embeddings([question])[0]
    similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
    top_result = 5
    max_indices = similarities.argsort()[::-1][0:top_result]
    new_df = df.loc[max_indices]

    prompt = f"""I am teaching a web developement course. The name of the course is "Sigma Web Developement Course" And here is the information about various lectures including their title, number, start, end, and the text that is between those start time and end time. 

    {new_df[['title', 'number', 'start', 'end', 'text']].to_json(orient = 'records')}

    The user asked this question related to this content:

    "{question}"

    Don't mention any topic when asked about the name of the course, just tell the name of the course. Otherwise, You have to tell the user about the topic he is asking. You must give a brief defination or information about the topic. Also refer the user to the video titled {new_df['title'].iloc[0]} for the specific topic to get the full information about that topic. Do say that If the user need any help, you are always here. If the user ask a question that is not related to web developement or this course, Tell him that you can't give answers to the questions that are not related to this course and don't randomly give the reference to any topic.(Don't mention it in your response. Just say this when asked the question not related to the course.). 
    """
    response = inference(prompt)['response']
    return response

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_question = request.form['question']
    rag_response = get_rag_response(user_question)
    return render_template('index.html', response=rag_response)

if __name__ == '__main__':
    app.run(debug=True)
