import sqlite3
import pandas as pd
import json
from flask import Flask, render_template, request

conn = sqlite3.connect('Company_Data.db')

company_df = pd.read_csv('crunchbase_odm_orgs.csv')

company_df.to_sql('Company_Data', conn, if_exists='replace', index=False)

query1 = """
SELECT *
FROM Company_Data
WHERE country_code = 'USA' AND name LIKE 'Ac%' AND city = 'New York'
"""

ac_ny_df = pd.read_sql(query1, conn, index_col = None)

html_table = ac_ny_df.to_html(index = False)
app = Flask(__name__)

@app.route('/companies', methods=['GET'])
def companies():
    return render_template("companies2.html", table_html = html_table)

if __name__ == '__main__':
    app.run(host='localhost', port=5015, debug=True)

