
from flask import Flask, request, redirect

app = Flask(__name__)

books = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        books.append({
            "name": request.form["book"],
            "author": request.form["author"],
            "status": "Available"
        })
        return redirect("/")

    total = len(books)
    available = sum(b["status"] == "Available" for b in books)
    issued = total - available

    rows = ""

    for i, b in enumerate(books):
        rows += f"""
        <tr>
            <td>{b['name']}</td>
            <td>{b['author']}</td>
            <td>{b['status']}</td>
            <td>
                <a href="/issue/{i}">Issue</a> |
                <a href="/return/{i}">Return</a>
            </td>
        </tr>
        """

    return f"""
    <html>
    <head>
    <title>Library Management</title>
    <style>
        body {{
            font-family: Arial;
            background: #eef2f7;
            margin: 35px;
        }}
        h1 {{ color: #193b63; }}
        .cards {{
            display: flex;
            gap: 20px;
            margin: 25px 0;
        }}
        .card {{
            background: white;
            padding: 25px;
            width: 180px;
            border-radius: 10px;
            box-shadow: 0 2px 8px #ccc;
        }}
        .form, .books {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            margin-top: 20px;
        }}
        input, button {{
            padding: 10px;
            margin: 5px;
        }}
        button {{
            background: #193b63;
            color: white;
            border: none;
            cursor: pointer;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        th, td {{
            padding: 14px;
            border-bottom: 1px solid #ddd;
            text-align: left;
        }}
        th {{ background: #193b63; color: white; }}
        a {{ color: #245b9b; }}
    </style>
    </head>

    <body>

    <h1>Library Management System</h1>
    <p>Manage your library books easily</p>

    <div class="cards">
        <div class="card">
            <h3>Total Books</h3>
            <h2>{total}</h2>
        </div>
        <div class="card">
            <h3>Available</h3>
            <h2>{available}</h2>
        </div>
        <div class="card">
            <h3>Issued</h3>
            <h2>{issued}</h2>
        </div>
    </div>

    <div class="form">
        <h2>Add New Book</h2>
        <form method="POST">
            <input name="book" placeholder="Book Name" required>
            <input name="author" placeholder="Author Name" required>
            <button type="submit">Add Book</button>
        </form>
    </div>

    <div class="books">
        <h2>Book Inventory</h2>
        <table>
            <tr>
                <th>Book Name</th>
                <th>Author</th>
                <th>Status</th>
                <th>Action</th>
            </tr>
            {rows}
        </table>
        {"<p>No books added yet.</p>" if not books else ""}
    </div>

    </body>
    </html>
    """


@app.route("/issue/<int:i>")
def issue(i):
    if 0 <= i < len(books):
        books[i]["status"] = "Issued"
    return redirect("/")


@app.route("/return/<int:i>")
def return_book(i):
    if 0 <= i < len(books):
        books[i]["status"] = "Available"
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
