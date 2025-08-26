import itertools

import flask as flask
import requests
import json
from flask import render_template, redirect

fruits= "https://fruityvice.com/api/fruit/all"


def get_all_fruits():
    response = requests.get(fruits)
    if response.status_code == 200:
        print("Connection is successfull! ", response.status_code)

        data = response.json()
        return data

    else:
        print("Bad connection! ", response.status_code)
        return ""

app = flask.Flask(__name__)





@app.route('/')
def get_all():
    response = requests.get(fruits)
    if response.status_code == 200:
        print("Connection is successfull! ", response.status_code)
        return redirect("/all_fruits")

    else:
        print("Bad connection! ", response.status_code)
        return ""
@app.route('/all_fruits')
def show_all_fruits():
    connection = requests.get(fruits)
    if connection.status_code == 200:
        print("Connection is successfull! ", connection.status_code)

        jsonData = connection.json()
        Data = []
        for fruit in jsonData:
            Data.append(
                dict(id=fruit['id'], name=fruit['name'], family=fruit['family'], order=fruit['order'], genus=fruit['genus'])
            )
        print(Data)


        return render_template("all_fruits.html", fruits=Data)

    else:
        print("Bad connection! ", connection.status_code)
        return ""
@app.route('/fruit/<id>', methods=['GET', 'POST'])
def find_fruit(id):
    print(id)
    data_fruits = get_all_fruits()
    print(data_fruits)
    new_fruit=''
    for fruit in data_fruits:
        # print(int(fruit['id']) == int(id))
        if int(fruit['id']) == int(id):
            new_fruit = fruit
            break
    print(new_fruit)
    return render_template("fruit.html", fruit=new_fruit)
if __name__ == '__main__':
    app.run(debug=True)