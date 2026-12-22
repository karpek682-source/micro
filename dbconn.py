import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port="5432",
    user="postgres",
    password="12345678",
    database = "company"
)

cur = conn.cursor()

cur.execute("select * from EMPdata")
print(cur.fetchall())

conn.commit()

cur.close()
conn.close()