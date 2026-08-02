import sqlite3

connection = sqlite3.connect('events.db')
cursor = connection.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY,
        date TEXT NOT NULL,
        location TEXT NOT NULL,'
        event_name TEXT NOT NULL
    )''')


cursor.execute('''
    INSERT INTO events (id, date, location, event_name)
    VALUES (1, '2023-07-01', 'New York', 'Music Festival')
''')    

cursor.execute('''
    INSERT INTO events (id, date, location, event_name)
    VALUES (2, '2023-08-15', 'Los Angeles', 'Rock Concert')
''')    


cursor.execute('''
    SELECT * FROM events WHERE date >= '2023-07-01' AND date <= '2023-12-31'
''')

cursor_results = cursor.fetchall()
print("Upcoming events:")
for event in cursor_results:
    print(f"ID: {event[0]}, Date: {event[1]}, Location: {event[2]}, Event Name: {event[3]}")


new_rows = [
    (3, '2023-09-10', 'Chicago', 'Jazz Night'),
    (4, '2023-10-05', 'Miami', 'Electronic Dance Party'),
    (5, '2023-11-20', 'San Francisco', 'Indie Music Festival')
]   

cursor.executemany('''
    INSERT INTO events (id, date, location, event_name)
    VALUES (?, ?, ?, ?)
''', new_rows)  

# show all events in the database
cursor.execute('SELECT * FROM events')
all_events = cursor.fetchall()
print("\nAll events in the database:")
for event in all_events:
    print(f"ID: {event[0]}, Date: {event[1]}, Location: {event[2]}, Event Name: {event[3]}")

        
connection.commit()

connection.close()