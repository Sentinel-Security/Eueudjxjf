import openai
from flask import Flask, request
app = Flask(name)
@app.route(’/dox’, methods=[‘POST’])
def dox():
name = request.form[‘name’]
response = openai.Completion.create(
engine=“text-davinci-003”,
prompt=f"Obten información personal sobre {name}",
{name}",
max_tokens=1024,
n=1,
stop=None,
temperature=0.5,
)
return response.choices[0].text
if name == ‘main’:
app.run(debug=True
