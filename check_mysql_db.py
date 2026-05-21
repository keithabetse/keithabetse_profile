import MySQLdb
from MySQLdb import OperationalError
try:
    conn=MySQLdb.connect(host='127.0.0.1', user='root', passwd='', db='mysql', port=3306)
    cur=conn.cursor()
    cur.execute("SHOW DATABASES LIKE 'keithabetse_profile';")
    found=cur.fetchone()
    print('FOUND' if found else 'NOT_FOUND')
    if not found:
        cur.execute('CREATE DATABASE `keithabetse_profile`;')
        print('CREATED')
    cur.close()
    conn.close()
except OperationalError as e:
    print('ERROR', e)
