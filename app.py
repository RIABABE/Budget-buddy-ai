from flask import Flask, request, jsonify, render_template_string
from pyngrok import ngrok
import openai
import os

# REPLACE WITH YOUR OPENAI API KEY (get from platform.openai.com/api-keys)
openai.api_key = 'sk-your-key-here'  # ← PUT YOUR KEY HERE

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html><head><title>Budget Buddy AI</title>
<style>body{font-family:Arial; max-width:600px;margin:50px auto;}
input{width:70%;padding:10px;} button{padding:10px 20px;background:#4CAF50;color:white;border:none;cursor:pointer;}
#reply{margin-top:20px;padding:20px;border:1px solid #ddd;min-height:100px;}</style></head>
<body>
<h1>💰 Budget Buddy AI - Capstone Demo</h1>
<p><b>SDG 4/8:</b> Financial Literacy Chatbot for Ghanaian Youth</p>
<input id="msg" placeholder="e.g., How to budget 500 GHC salary?">
<button onclick="sendMsg()">Ask AI</button>
<div id="reply">Ask me about budgeting!</div>

<script>
async function sendMsg() {
  const msg = document.getElementById('msg').value;
  if(!msg) return;
  document.getElementById('reply').innerHTML = '🤖 AI thinking...';
  try {
    const res = await fetch('/chat', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({message: msg})
    });
    const data = await res.json();
    document.getElementById('reply').innerHTML = '<b>🤖 AI:</b> ' + data.reply;
  } catch(e) {
    document.getElementById('reply').innerHTML = 'Error: Check API key';
  }
}
</script>
</body></html>
'''

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json['message']
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are Budget Buddy, a friendly financial coach for Ghanaian youth. Give simple, actionable budgeting tips using Ghanaian examples (GHC). Keep answers short and practical."},
                {"role": "user", "content": user_message}
            ],
            max_tokens=150
        )
        return jsonify({"reply": response.choices[0].message.content})
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}. Check your OpenAI API key."})

if __name__ == '__main__':
    print("🌐 LOCAL DEMO: http://localhost:5000")
    print("✅ Open in browser + screenshot for GitHub!")
    print("💡 For group: Share screen or record OBS video")
    app.run(host='0.0.0.0', port=5000, debug=True)

