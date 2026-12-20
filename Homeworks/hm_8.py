import sqlite3
conn = sqlite3.connect('cinema.db')
cur = conn.cursor()
cur.execute('PRAGMA foreign_keys = ON')
cur.execute('''
CREATE TABLE IF NOT EXISTS users (
id INTEGER PRIMARY KEY AUTOINCREMENT,
 name TEXT NOT NULL)
''')
cur.execute('''
CREATE TABLE IF NOT EXISTS movies (
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
genre TEXT NOT NULL)
''')
cur.execute('''
CREATE TABLE IF NOT EXISTS reviews (
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER NOT NULL,
movie_id INTEGER NOT NULL,
rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 10),
FOREIGN KEY (user_id) REFERENCES users (id),
FOREIGN KEY (movie_id) REFERENCES movies (id))
''')
cur.execute('DELETE FROM reviews')
cur.execute('DELETE FROM users')
cur.execute('DELETE FROM movies')
cur.execute('DELETE FROM sqlite_sequence')
users = [('Айбек',),
('Алина',),
('Тимур',),
('Камила',),
('Бекс',),]
cur.executemany('INSERT INTO users (name) VALUES (?)', users)
movies = [('Интерстеллар', 'Фантастика'),
    ('Начало', 'Триллер'),
    ('Хатико', 'Драма'),
    ('Мстители', 'Фантастика'),
    ('ЧП', 'Фантастика'),]
cur.executemany('INSERT INTO movies (title, genre) VALUES (?, ?)', movies)
reviews = [
    (1, 1, 10),
    (2, 1, 9),
    (3, 2, 8),
    (4, 2, 9),
    (5, 3, 10),
    (1, 3, 7),
    (2, 4, 9),
    (3, 4, 8),
    (4, 1, 8),
    (5, 2, 6),
]
cur.executemany('INSERT INTO reviews (user_id, movie_id, rating) VALUES (?, ?, ?)',
reviews)
conn.commit()
print('1. Имя пользователя + фильм + оценка:')
cur.execute('''
SELECT users.name, movies.title, reviews.rating
FROM reviews
INNER JOIN users ON reviews.user_id = users.id
INNER JOIN movies ON reviews.movie_id = movies.id
''')
for row in cur.fetchall():
    print(row)
print('2. ысе фильмы (даже без отзывов):')
cur.execute('''
SELECT movies.title, movies.genre, reviews.rating
FROM movies
LEFT JOIN reviews ON movies.id = reviews.movie_id
''')
for row in cur.fetchall():
    print(row)
cur.execute('''
SELECT
    ROUND(AVG(rating), 2),
    MAX(rating),
    MIN(rating)
FROM reviews
''')
avg_rating, max_rating, min_rating = cur.fetchone()
print('3. Агрегации по оценкам:')
print('Средняя оценка:', avg_rating)
print('Максимальная оценка:', max_rating)
print('Минимальная оценка:', min_rating)
conn.close()