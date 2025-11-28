from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()


# ---------- HOME PAGE (LIST BOOKS) ----------
@app.route("/")
def home():
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM books")
    books = cur.fetchall()
    conn.close()
    return render_template("home.html", books=books)


# ---------- ADD BOOK ----------
@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]

        conn = sqlite3.connect("library.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO books (title, author) VALUES (?, ?)", (title, author))
        conn.commit()
        conn.close()

        return redirect("/")
    return render_template("add_book.html")


# ---------- EDIT BOOK ----------
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_book(id):
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()

    if request.method == "POST":
        new_title = request.form["title"]
        new_author = request.form["author"]

        cur.execute("UPDATE books SET title=?, author=? WHERE id=?", (new_title, new_author, id))
        conn.commit()
        conn.close()
        return redirect("/")

    cur.execute("SELECT * FROM books WHERE id=?", (id,))
    book = cur.fetchone()
    conn.close()
    return render_template("edit_book.html", book=book)


# ---------- DELETE BOOK ----------
@app.route("/delete/<int:id>")
def delete_book(id):
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM books WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")


# ---------- RUN SERVER ----------
if __name__ == "__main__":
    app.run(debug=True)
