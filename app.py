from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
   return 'Welcome to Flask Class'

@app.route('/about')
def about():
   return 'This is About Page'

@app.route('/contact')
def contact():
   return 'Contact Us Page'

@app.route('/student/<name>')
def student(name):
   return f'Hello {name}, Welcome to Flask'

@app.route('/square/<int:number>')
def square(number):
    result = number * number
    return f'Square is {result}'


@app.route('/cube/<int:number>')
def cube(number):
    result = number * number * number
    return f'Cube is {result}'

@app.route('/greet/<name>/<int:number>')
def greet(name,number):
   
    return f'My name is {name} my age is {number}'

if __name__ == '__main__':
  app.run(debug=True)




