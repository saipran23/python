## put and Delete - HTTP verbs
### Working with API's json

import json
import re
from tkinter import NO

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


items = [
    {"id": 1, "name": "Item 1", "description": "This is item 1"},
    {"id": 2, "name": "Item 2", "description": "This is item 2"},
    {"id": 3, "name": "Item 3", "description": "This is item 3"}
]

@app.route('/')
def home():
    return f"Welcome to teh sample todo page"


@app.route('/items', methods = ['GET'])
def get_items():
    return jsonify(items)


# retieve a item by id

@app.route('/items/<int:item_id>', methods = ['GET'])
def get_item(item_id):
    item = next((item for item in items if item['id'] == item_id), None)
    
    if item == None:
        return jsonify({"error": "Item not found"})
    else:
        return jsonify(item)
    

@app.route('/items', methods = ['POST'])
def create_item():
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"})
    
    else:
        new_item = {
            "id": len(items) + 1,
            "name": request.json.get("name"),
            "description": request.json.get("description")
        }
        items.append(new_item)
    
    return jsonify(new_item)



# put : Update an exisitng item
@app.route('/items/<int:item_id>', methods = ['PUT'])
def update_item(item_id):
    item = next((item for item in items if item.id == item_id), None)
    if item is NOne:
        return jsonify({"error": "Item not found"})
    
    item['name'] = request.json.get("name", item['name'])
    item['description'] = request.json.get("description", item['description'])
    return jsonify(item)
    
    
# Delete

@app.route('/items/<int:item_id>', methods = ['DELETE'])
def delete_item(item_id):
    item  = next((item for item in items if item['id'] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"})
    items.remove(item)
    return jsonify({"message": "Item deleted successfully"})

if __name__ == '__main__':
    app.run(debug = True)