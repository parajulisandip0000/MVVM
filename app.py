import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse

from model import StudentModel


model = StudentModel()
index_path = Path(__file__).with_name("index.html")


class MVVMRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self._send_html(index_path.read_text(encoding="utf-8"))
            return

        if self.path == "/viewmodel.js":
            script_path = Path(__file__).with_name("viewmodel.js")
            self._send_javascript(script_path.read_text(encoding="utf-8"))
            return

        if self.path == "/api/students":
            self._send_json({"students": model.get_students()})
            return

        self.send_error(404, "Page not found")

    def do_POST(self):
        if self.path != "/api/students":
            self.send_error(404, "Page not found")
            return

        content_length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(content_length).decode("utf-8")

        try:
            payload = json.loads(raw_body)
        except json.JSONDecodeError:
            self._send_json({"error": "Invalid JSON."}, status_code=400)
            return

        student = model.add_student(
            payload.get("name", ""),
            payload.get("subject", ""),
        )

        if student is None:
            self._send_json(
                {"error": "Name and subject are required."},
                status_code=400,
            )
            return

        self._send_json({"student": student}, status_code=201)

    def do_PUT(self):
        student_id = self._parse_student_id()
        if student_id is None:
            self.send_error(404, "Page not found")
            return

        payload = self._read_json_body()
        if payload is None:
            return

        student = model.edit_student(
            student_id,
            payload.get("name", ""),
            payload.get("subject", ""),
        )

        if student is None:
            self._send_json(
                {"error": "Name and subject are required."},
                status_code=400,
            )
            return

        if student is False:
            self._send_json({"error": "Student not found."}, status_code=404)
            return

        self._send_json({"student": student})

    def do_DELETE(self):
        student_id = self._parse_student_id()
        if student_id is None:
            self.send_error(404, "Page not found")
            return

        deleted = model.delete_student(student_id)
        if not deleted:
            self._send_json({"error": "Student not found."}, status_code=404)
            return

        self._send_json({"message": "Student deleted."})

    def _parse_student_id(self):
        parsed = urlparse(self.path)
        parts = parsed.path.strip("/").split("/")
        if len(parts) != 3 or parts[0] != "api" or parts[1] != "students":
            return None

        try:
            return int(parts[2])
        except ValueError:
            return None

    def _read_json_body(self):
        content_length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(content_length).decode("utf-8")

        try:
            return json.loads(raw_body)
        except json.JSONDecodeError:
            self._send_json({"error": "Invalid JSON."}, status_code=400)
            return None

    def _send_html(self, html_text, status_code=200):
        response = html_text.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def _send_json(self, data, status_code=200):
        response = json.dumps(data).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def _send_javascript(self, script_text, status_code=200):
        response = script_text.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/javascript; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8001), MVVMRequestHandler)
    print("MVVM demo running at http://127.0.0.1:8001")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()
