import os
from flask import Flask, render_template, request, jsonify, session
from dotenv import load_dotenv
from openai import AzureOpenAI
load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY') or 'local-development-only-change-me'

def get_client():
    return AzureOpenAI(azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT'], api_key=os.environ['AZURE_OPENAI_API_KEY'], api_version=os.getenv('AZURE_OPENAI_API_VERSION', '2024-10-21'))

@app.get('/')
def index():
    return render_template('index.html', conversation=session.get('conversation_history', []))

@app.post('/send_message')
def send_message():
    data = request.get_json(silent=True) or {}
    text = data.get('message', '')
    if not isinstance(text, str) or not text.strip():
        return jsonify(error='Message cannot be empty'), 400
    history = session.get('conversation_history', [])[-18:]
    messages = [{'role':'system','content':'You are a helpful career advisor.'}] + history + [{'role':'user','content':text.strip()}]
    try:
        result = get_client().chat.completions.create(model=os.environ['AZURE_OPENAI_DEPLOYMENT'], messages=messages)
        answer = result.choices[0].message.content or 'No response received'
    except Exception:
        app.logger.exception('Azure OpenAI request failed')
        return jsonify(error='Azure OpenAI request failed. Check server logs and configuration.'), 502
    history.extend([{'role':'user','content':text.strip()}, {'role':'assistant','content':answer}])
    session['conversation_history'] = history[-20:]
    return jsonify(response=answer, conversation=session['conversation_history'])

@app.post('/clear_conversation')
def clear_conversation():
    session['conversation_history'] = []
    return jsonify(status='success')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=int(os.getenv('PORT', '5000')), debug=False)
