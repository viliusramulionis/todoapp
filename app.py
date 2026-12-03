from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

todos = []  # in-memory storage (resets when the server restarts)

PAGE = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>To-Do</title>
  <style>
    body { font-family: sans-serif; max-width: 400px; margin: 40px auto; }
    li { margin: 6px 0; }
    .done { text-decoration: line-through; color: gray; }
    button { background: green; color: white; }
  </style>
</head>
<body>
  <h1>To-Do</h1>
  <form method="post" action="/add">
    <input name="task" placeholder="New task" required>
    <button>Add</button>
  </form>
  <ul>
    {% for t in todos %}
    <li>
      <span class="{{ 'done' if t.done }}">{{ t.task }}</span>
      <a href="/toggle/{{ loop.index0 }}">[{{ 'undo' if t.done else 'done' }}]</a>
      <a href="/delete/{{ loop.index0 }}">[x]</a>
    </li>
    {% endfor %}
  </ul>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(PAGE, todos=todos)


@app.route("/add", methods=["POST"])
def add():
    todos.append({"task": request.form["task"], "done": False})
    return redirect("/")


@app.route("/toggle/<int:i>")
def toggle(i):
    if 0 <= i < len(todos):
        todos[i]["done"] = not todos[i]["done"]
    return redirect("/")


@app.route("/delete/<int:i>")
def delete(i):
    if 0 <= i < len(todos):
        todos.pop(i)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
