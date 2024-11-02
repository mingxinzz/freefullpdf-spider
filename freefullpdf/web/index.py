from flask import Flask, render_template, jsonify,request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return render_template('index.html', title='Welcome Page', name='FreeFull PDF')


@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()

    user_message = data['message']
    res_message = user_message + "s"
    data = {
        "code": "200",
        "message": res_message,
    }
    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True)
