# import sqlite3

# conn = sqlite3.connect("data/db/bluestock_mf.db")

# cursor = conn.cursor()

# cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

# tables = cursor.fetchall()

# print(tables)

# conn.close()

import sqlite3

conn = sqlite3.connect("data/db/bluestock_mf.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM '02_nav_history'")
print("NAV History Rows:", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(*) FROM '08_investor_transactions'")
print("Investor Transactions Rows:", cursor.fetchone()[0])

conn.close()