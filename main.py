import sqlite3

conn = None
curs = None

def open():
    global conn, curs
    conn = sqlite3.connect('quiz.sqlite')
    curs = conn.cursor()

def close():
    curs.close()
    conn.close()

def do(request):
    curs.execute(request)
    conn.commit()

def clear_db():
    open()
    do("DROP TABLE IF EXISTS quiz_content")
    do("DROP TABLE IF EXISTS question")
    do("DROP TABLE IF EXISTS quiz")
    close()

def create():
    open()
    curs.execute("PRAGMA foreign_keys = on")

    do("""
    CREATE TABLE IF NOT EXISTS quiz(
        id INTEGER PRIMARY KEY,
        name TEXT
    )
    """)

    do("""
    CREATE TABLE IF NOT EXISTS question(
        id INTEGER PRIMARY KEY,
        question TEXT,
        right_answer TEXT,
        wrong_answer1 TEXT,
        wrong_answer2 TEXT,
        wrong_answer3 TEXT
    )
    """)

    do("""
    CREATE TABLE IF NOT EXISTS quiz_content(
        id INTEGER PRIMARY KEY,
        quiz_id INTEGER,
        question_id INTEGER,
        FOREIGN KEY (quiz_id) REFERENCES quiz(id),
        FOREIGN KEY (question_id) REFERENCES question(id)
    )
    """)
    close()

def add_quiz():
    quizzes = [
        ("Math quiz",),
        ("Python quiz",),
        ("History quiz",)
    ]
    open()
    curs.executemany("INSERT INTO quiz(name) VALUES (?)", quizzes)
    conn.commit()
    close()

def add_question():
    questions = [
        ("2+2*2:", "6", "8", "5", "4"),
        ("5*2:", "10", "8", "12", "15"),
        ("10-7:", "3", "2", "13", "17"),
        ("9/3:", "3", "6", "4", "5"),
        ("3^2:", "9", "6", "4", "12"),

        ("Python is:", "language", "animal", "car", "game"),
        ("print does:", "output", "input", "delete", "save"),
        ("len returns:", "length", "sum", "type", "index"),
        ("list is:", "collection", "number", "string", "bool"),
        ("int is:", "number", "text", "list", "dict"),

        ("WW2 starts:", "1939", "1941", "1918", "1945"),
        ("First president of USA:", "Washington", "Lincoln", "Adams", "Jefferson"),
        ("Where is statue of liberty:", "New York", "New Delhi", "Kyiv", "London"),
        ("Roman god of war:", "Mars", "Zeus", "Odin", "Thor"),
        ("Middle Ages(century):", "5-15", "1-5", "15-20", "10-18")
    ]
    open()
    curs.executemany("""
    INSERT INTO question(question, right_answer, wrong_answer1, wrong_answer2, wrong_answer3)
    VALUES (?,?,?,?,?)
    """, questions)
    conn.commit()
    close()

def link_quiz_questions():
    links = []
    q_id = 1
    for quiz_id in range(1, 4):
        for _ in range(5):
            links.append((quiz_id, q_id))
            q_id += 1
    open()
    curs.executemany("""
    INSERT INTO quiz_content(quiz_id, question_id)
    VALUES (?,?)
    """, links)
    conn.commit()
    close()

def add_links():
    links = [
        (1,1), (1,5), (1,4), (1,3), (1,2),
        (2,5), (2,2), (2,1), (2,3), (2,4),
        (3,3), (3,2), (3,4), (3,5), (3,1)
    ]
    open()
    curs.executemany("""
                    INSERT INTO quiz_content (quiz_id, question_id)
                    VALUES (?, ?)
                    """, links)
    conn.commit()
    close()

def show_quiz():
    open()
    curs.execute("SELECT id, name FROM quiz")
    result = curs.fetchall()
    close()
    return result

def next_question(quiz, question):
    open()
    curs.execute("""SELECT id, question, question.right_answer, question.wrong_answer1, question.wrong_answer2, question.wrong_answer3
                FROM question, quiz_content
                WHERE question.id == (?) AND quiz_content.quiz_id == (?) AND quiz_content.question_id == question.id""", (question, quiz))
    result = curs.fetchall()
    close()
    return result

def main():
    clear_db()
    create()
    add_question()
    add_quiz()
    add_links()

if __name__== "__main__":
    main()
    open()
    print(curs.execute("SELECT * FROM question, quiz WHERE quiz.name == 'Math quiz'"))
    print(curs.fetchall())
