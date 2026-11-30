import os
import pymysql
from flask import Flask, render_template, request

app = Flask(__name__)


def get_db_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORT", "3306")),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        ssl_ca=os.environ["DB_SSL_CA"],
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=10
    )


@app.route("/")
def catalogue():
    search = request.args.get("search", "").strip()

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            if search:
                cursor.execute(
                    "SELECT book_id, title, price, stock "
                    "FROM books WHERE title LIKE %s "
                    "ORDER BY title",
                    ("%" + search + "%",)
                )
            else:
                cursor.execute(
                    "SELECT book_id, title, price, stock "
                    "FROM books ORDER BY book_id"
                )

            books = cursor.fetchall()

        return render_template(
            "index.html",
            books=books,
            search=search
        )

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
