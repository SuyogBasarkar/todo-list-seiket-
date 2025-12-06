from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import csv

tasks = []


class TodoHandler(BaseHTTPRequestHandler):

    def export_excel(self):
        """Create CSV file for download."""
        self.send_response(200)
        self.send_header("Content-Type", "text/csv")
        self.send_header("Content-Disposition", "attachment; filename=todo_list.csv")
        self.end_headers()

        writer = csv.writer(self.wfile)
        writer.writerow(["Task"])
        for t in tasks:
            writer.writerow([t])

    def do_GET(self):
        if self.path == "/export":
            return self.export_excel()

        task_html = ""
        for index, task in enumerate(tasks):
            task_html += f"""
                <div class="task-row">
                    <span>{task}</span>
                    <form method="POST" style="display:inline;">
                        <input type="hidden" name="index" value="{index}">
                        <button class="delete">Delete</button>
                    </form>
                </div>
            """

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>To-Do App</title>
            <style>
                body {{
                    background: linear-gradient(135deg,#8ef3bf,#69c9ff);
                    height: 100vh;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    margin: 0;
                    font-family: Arial, sans-serif;
                }}

                .container {{
                    width: 450px;
                    background: white;
                    padding: 25px;
                    border-radius: 12px;
                    box-shadow: 0px 4px 20px rgba(0,0,0,0.15);
                }}

                h2 {{
                    margin-top: 0;
                    margin-bottom: 10px;
                    display: inline-block;
                }}

                .excel-btn {{
                    float: right;
                    background: #007bff;
                    padding: 8px 14px;
                    color: white;
                    border-radius: 5px;
                    text-decoration: none;
                }}
                .excel-btn:hover {{
                    background: #005ec2;
                }}

                form {{
                    margin-top: 10px;
                }}

                input[type="text"] {{
                    width: 72%;
                    padding: 10px;
                    border-radius: 6px;
                    border: 1px solid #ccc;
                }}

                .add-btn {{
                    width: 20%;
                    padding: 10px;
                    border: none;
                    background: #28a745;
                    color: white;
                    border-radius: 6px;
                    cursor: pointer;
                }}

                .add-btn:hover {{
                    background: #1e8d38;
                }}

                .task-row {{
                    display: flex;
                    justify-content: space-between;
                    margin-top: 10px;
                    padding: 10px;
                    border: 1px solid #dcdcdc;
                    border-radius: 6px;
                }}

                .delete {{
                    background: #eee;
                    border: 1px solid #444;
                    padding: 5px 10px;
                    cursor: pointer;
                    border-radius: 5px;
                }}
                .delete:hover {{
                    background: #ff5959;
                    color: white;
                }}
            </style>
        </head>
        <body>

            <div class="container">
                <h2>To-Do List</h2>
                <a href="/export" class="excel-btn">Export to Excel</a>

                <form method="POST">
                    <input type="text" name="task" placeholder="Add a new task..." required>
                    <button class="add-btn">Add</button>
                </form>

                {task_html}
            </div>

        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

    def do_POST(self):
        length = int(self.headers.get("Content-Length"))
        data = parse_qs(self.rfile.read(length).decode())

        if "task" in data:
            tasks.append(data["task"][0])

        if "index" in data:
            idx = int(data["index"][0])
            if 0 <= idx < len(tasks):
                tasks.pop(idx)

        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()


server = HTTPServer(("localhost", 8080), TodoHandler)
print("Server Running on http://localhost:8080")
server.serve_forever()
