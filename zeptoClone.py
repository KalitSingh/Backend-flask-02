from flask import Flask, request
app = Flask(__name__) # server instance 

# Data to be send and recieve 
product_list = [
    {"id": 1, "name": "Chopping board", "price": 100},
    {"id": 2, "name": "White board", "price": 200},
    {"id": 3, "name": "Cabbage", "price": 10}

]

# get_product api for single multiple product
@app.route("/products", methods=["GET"])
def get_products():
    return product_list


# Product api for single product 
@app.route("/product/<product_id>", methods=["GET"])
def get_product_byID(product_id):
    product_id = int(product_id) # also can convert in url path like, <int:product_id>

    for product in product_list:
        if (product["id"] == product_id):
            return product

# post api to add product for single multiple product
@app.route("/products", methods=["POST"])
def create_product():
    new_product = request.get_json() # getting json data sent by user or adminestretor

    # generating id for that new product 
    new_product["id"] = len(product_list) + 1
    # adding to the existing product_list database 
    product_list.append(new_product)

    # printing to check in the terminal, is added succesfully ?
    print(product_list[len(product_list)-1])

    return {"Message": "New Product added succesfully.", "product": new_product}, 201



# update details api in the existing product
@app.route("/product/<product_id>", methods=["PUT"])
def update_product(product_id):
    product_id = int(product_id) 

    # getting new data for updates 
    new_details = request.get_json()

    # privious product and updated product to send in response 
    update_product_with_newDetails = {}
    previous_product = {}
    for eachProduct in product_list:
        if (eachProduct["id"] == product_id):
            # storing that matching product to a privious_product
            previous_product = eachProduct 
            # updating that product with new details
            eachProduct["name"] = new_details["name"] 
            eachProduct["price"] = new_details["price"] 
            # after updating storing it inside update_product_with_newDetails 
            update_product_with_newDetails = eachProduct
            
    print(previous_product)
    
    return {"Message" : "New Details Updated", "Previous Product": previous_product, "Updated Product": update_product_with_newDetails}, 201








app.run(debug=True) # to start server