TaskNet modular version: Python + SQLite + HTML/CSS/JavaScript.

Folder layout:
app.py - starts the application
server.py - handles browser requests and routes
 database.py - database functions
static/index.html - page structure
static/style.css - styling
static/app.js - frontend behavior

Run: py -3 app.py
Then visit http://127.0.0.1:8000
No Flask, MySQL, Tkinter, or third-party packages required. SQLite database is created automatically.
