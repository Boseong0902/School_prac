import pymysql
conn = pymysql.connect(host='localhost', user='root', password='RootUser', db='university', charset='utf8mb4')
cursor = conn.cursor()
sql = "select * from professor"
cursor.execute(sql)
rows = cursor.fetchall()
print(rows)
conn.close()