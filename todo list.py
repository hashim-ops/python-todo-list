import sqlite3

conn = sqlite3.connect('todo.sqlite')
cur = conn.cursor()
op = input('Which operation would you like to take? Create task / Delete task / Clear table ')
try:
    cur.execute('CREATE TABLE Todo (id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE, name TEXT)')
    print('Table successfully created!')
except:
    pass
op = op.lower()
if op == 'create task':
    try:
        numberoftasks = int(input('Enter number of tasks (in digits only): '))
    except:
        print('Error, in digits ONLY')
        raise SystemExit

    for num in range(numberoftasks):
        task = input('Enter task: ')
        cur.execute('INSERT INTO Todo (name) VALUES (?)', (task,))
elif op == 'delete task':
    try:
        taskname = input('which task would you like to delete? ')
    except:
        print('Error, check if you typed the name correctly')
    cur.execute('DELETE FROM Todo WHERE name = ?', (taskname,))
    print('Task successfully deleted!')
elif op == 'clear table':
    cur.execute('DROP TABLE IF EXISTS Todo')
    print('Table successfully cleared!')
elif op == 'view table':
    cur.execute('SELECT (name) FROM Todo')
    rows = cur.fetchall()
    for row in rows:
        print(row[0])
else:
    print('Error, enter a valid operation from the ones listed')
conn.commit()
conn.close()