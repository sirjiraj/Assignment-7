import psycopg2 as pg
conn=pg.connect(host='localhost', user='postgres', password='root',dbname='demo_jpr', port='5432') 
cr= conn.cursor()
print ('database connected')
cr.execute('create table if not exists emp1 (name text, id int, age int)')
conn.commit()
while True:
    print('1 Add employee.')
    print('2 View employee.')
    print('3 Exit')
    ch=input('Enter your choice::')
    if ch=='1':
        name=input('Enter Employee name:')
        eid=input('Enter Employee ID:')
        age=input('Enter Employee Age:')
        query='insert into emp values(%s, %s, %s)'
        values=(name, eid, age)
        cr.execute(query, values)
        conn.commit()
        print('Data inserted successfully.')
    elif ch=='2':
        query='select * from emp'
        cr.execute(query)
        data = cr.fetchall()
        for i in data:
            print(i)
    elif ch=='3':
        print('Thanks for using this application')
        conn.close()
        break
    else:
        print('Invalid choice.')
