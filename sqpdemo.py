import mysql.connector as mys
DupliFno= 519458958634
mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
cur=mycon.cursor()
query='SELECT PIN FROM accounts WHERE AccountNumber = %s'
params = (DupliFno,)
cur.execute(query, params)
result=cur.fetchone()[0]
print(result)