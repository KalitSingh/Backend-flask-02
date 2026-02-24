# print("helloworld") 

# importing Flask from flask framework
from flask import Flask 

app = Flask(__name__) 
# print(__name__)  


''' Writing Api's 
@ - say decorator 
api writing syntax 
- @app.route(path, methods=["method_name"])

''' 

@app.route("/", methods=["GET"]) 
def testing():
    return "Hello World !!"

@app.route("/home", methods=["GET"])
def homePage():
    return "Welcome to my home Page ..."

@app.route("/carts", methods=["GET"])
def cartsPage():
    return '''There are 20 Carts in my Page 
    1. Cart-One
    2. Cart-Two 
    3. Cart-Three 
    ...... Twenty Carts in Total'''




app.run(debug=True) # to start server we use .run()

