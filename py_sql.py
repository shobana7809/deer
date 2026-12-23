import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="1097",
    database="empdb"
)
print("connected successfully")
cursor=conn.cursor()
query="SELECT*FROM Employee"
cursor.execute(query)
rows=cursor.fetchall()
for row in rows:
    print(row)
import pandas as pd
query="SELECT*FROM Employee"
df=pd.read_sql(query,conn)
print(df)
query="""SELECT *FROM Employee WHERE salary>40000"""
df=pd.read_sql(query,conn)
print(df)
query="""INSERT INTO Employee VALUES(51,'Rahul','IT','Mumbai',55000)"""
cursor.execute(query)
conn.commit()
print("data inserted successfully")