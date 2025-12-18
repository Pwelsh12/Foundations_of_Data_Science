from flask import Flask, request, jsonify
import sqlite3
import pandas as pd
import json

app = Flask(__name__)

@app.route("/companies")
def get_companies():
    query_string = request.args.get("q", "")
    conn = sqlite3.connect('Company_Data.db')

    query1 = """
        SELECT *
        FROM Company_Data
        WHERE city = "New York" AND LOWER(name) LIKE ?
        """


    query2 = """
        SELECT *
        FROM Company_Data
        WHERE city = "New York"
        """

    if query_string:
        df = pd.read_sql_query(query1, conn, index_col = None, params=('%'+query_string.lower() +'%',))
    else:
        df = pd.read_sql_query(query2, conn, index_col = None)

    dict_companies = df.to_dict(orient='records')
    return jsonify(dict_companies)

if __name__ == '__main__':
    app.run(host = 'localhost', port = 5011)





