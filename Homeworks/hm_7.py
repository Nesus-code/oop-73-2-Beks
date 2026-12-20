import sqlite3
conn = sqlite3.connect('library.db')
cur = conn.cursor()
cur.execute('''
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL)
''')
conn.commit()
def create_book(title, price, stock):
    cur.execute(
        'INSERT INTO books (title, price, stock) VALUES (?, ?, ?)',
        (title, price, stock))
    conn.commit()
def read_books():
    cur.execute('SELECT * FROM books')
    rows = cur.fetchall()
    for row in rows:
        print(row)
    return rows
def update_book(book_id, price):
    cur.execute(
        'UPDATE books SET price = ? WHERE id = ?',
        (price, book_id))
    conn.commit()
def delete_book(book_id):
    cur.execute('DELETE FROM books WHERE id = ?', (book_id,))
    conn.commit()
if __name__ == '__main__':
    create_book('книга для новичков', 500.0, 10)
    create_book('sql на практике', 750.0, 5)
    read_books()
    update_book(1, 550.0)
    read_books()
    delete_book(2)
    read_books()
    conn.close()