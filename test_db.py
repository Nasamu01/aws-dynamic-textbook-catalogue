import os
import pymysql

connection = pymysql.connect(
    host=os.environ["DB_HOST"],
    port=int(os.environ["DB_PORT"]),
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    database=os.environ["DB_NAME"],
    ssl_ca=os.environ["DB_SSL_CA"],
    ssl_verify_cert=True,
    ssl_verify_identity=True,
    connect_timeout=10
)

try:
    print("Database connection successful!")

    with connection.cursor() as cursor:
        cursor.execute("SELECT CURRENT_USER()")
        print("Database user:", cursor.fetchone()[0])

        cursor.execute("SHOW SESSION STATUS LIKE 'Ssl_cipher'")
        print("TLS encryption:", cursor.fetchone()[1])

        cursor.execute("SHOW GRANTS")
        print("\nDatabase permissions:")

        for grant in cursor.fetchall():
            print(grant[0])

        cursor.execute(
            "SELECT book_id, title, price, stock FROM books"
        )

        books = cursor.fetchall()

        print("\nTEXTBOOK CATALOGUE")
        print("-" * 60)

        for book in books:
            print(book)

        print("-" * 60)
        print("Total textbook titles:", len(books))

finally:
    connection.close()
    print("Database connection closed.")
