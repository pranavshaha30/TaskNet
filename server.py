import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
from database import get_tasks, add_task, update_task, toggle_task, delete_task

class TaskNetHandler(BaseHTTPRequestHandler):
    def send_content(self, content, content_type):
        if isinstance(content, str):
            content = content.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def send_json(self, data):
        self.send_content(json.dumps(data), "application/json")

    def do_GET(self):
        path = urlparse(self.path).path
        files = {
            "/": ("static/index.html", "text/html"),
            "/style.css": ("static/style.css", "text/css"),
            "/app.js": ("static/app.js", "text/javascript")
        }
        if path in files:
            filename, content_type = files[path]
            with open(filename, "rb") as file:
                self.send_content(file.read(), content_type)
        elif path == "/api/tasks":
            self.send_json(get_tasks())
        else:
            self.send_error(404)

    def do_POST(self):
        path = urlparse(self.path).path
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length) or b"{}")
        try:
            if path == "/api/tasks":
                add_task(data)
            elif path.startswith("/api/tasks/"):
                task_id = int(path.split("/")[-1])
                action = data.get("action")
                if action == "toggle":
                    toggle_task(task_id)
                elif action == "delete":
                    delete_task(task_id)
                else:
                    update_task(task_id, data)
            else:
                self.send_error(404)
                return
            self.send_json({"success": True})
        except Exception as error:
            self.send_json({"error": str(error)})

    def log_message(self, format, *args):
        print(format % args)

def run_server():
    print("TaskNet is running at http://127.0.0.1:8000")
    print("Press Ctrl+C to stop.")
    HTTPServer(("127.0.0.1", 8000), TaskNetHandler).serve_forever()
