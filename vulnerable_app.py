from flask import Flask, request, render_template_string

app = Flask(__name__)

# THIS IS INTENTIONALLY VULNERABLE FOR LEARNING PURPOSES
@app.route('/')
def home():
    user_input = request.args.get('name', '')
    # Directly rendering input without sanitization
    return render_template_string(f'<h1>Hello, {user_input}</h1>')

if __name__ == '__main__':
    app.run(debug=True)