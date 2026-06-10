import sqlite3
import pandas as pd

conn = sqlite3.connect("data/db/bluestock_mf.db")

query = """
SELECT
    transaction_type,
    ROUND(AVG(amount_inr), 2) AS avg_amount
FROM "08_investor_transactions"
GROUP BY transaction_type
ORDER BY avg_amount DESC;
"""

result = pd.read_sql_query(query, conn)

print(result)

conn.close()