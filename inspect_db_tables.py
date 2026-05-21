import MySQLdb

conn = MySQLdb.connect(host='127.0.0.1', user='root', passwd='', db='keithabetse_profile', port=3306)
cur = conn.cursor()
cur.execute("SHOW TABLES;")
print('TABLES:', [row[0] for row in cur.fetchall()])
cur.execute("SHOW TABLES LIKE 'profile_app_profile';")
print('PROFILE_TABLE:', cur.fetchone())
cur.close()
conn.close()
