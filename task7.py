import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. Create database and table, and insert data
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY,
        product TEXT,
        quantity INTEGER,
        price REAL
    )
''')

# Clear existing data just in case
cursor.execute('DELETE FROM sales')

sales_data = [
    ('Apple', 10, 1.5),
    ('Banana', 20, 0.5),
    ('Orange', 15, 1.0),
    ('Apple', 5, 1.5),
    ('Banana', 10, 0.5)
]

cursor.executemany('INSERT INTO sales (product, quantity, price) VALUES (?, ?, ?)', sales_data)
conn.commit()

# 2. Run basic SQL
query = "SELECT product, SUM(quantity) AS total_qty, SUM(quantity * price) AS revenue FROM sales GROUP BY product"

# 3. Load into pandas
df = pd.read_sql_query(query, conn)

# 4. Print results
print("Sales Summary:")
print(df)

# 5. Plot simple bar chart
df.plot(kind='bar', x='product', y='revenue', title='Revenue by Product')
plt.ylabel('Revenue')
plt.tight_layout()
plt.savefig("sales_chart.png")
print("Chart saved as sales_chart.png")

conn.close()
