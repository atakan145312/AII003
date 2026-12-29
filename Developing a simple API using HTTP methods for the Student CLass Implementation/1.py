from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Student:
    def __init__(self, student_id, name, department, gpa):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.gpa = float(gpa)

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "department": self.department,
            "gpa": self.gpa
        }

students = []

class StudentAPI(BaseHTTPRequestHandler):
    def send_json(self, code, data):
        self.send_response(code)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):
        self.send_json(200, [s.to_dict() for s in students])

    def do_POST(self):
        length = int(self.headers["Content-Length"])
        data = json.loads(self.rfile.read(length))
        s = Student(data["student_id"], data["name"], data["department"], data["gpa"])
        students.append(s)
        self.send_json(201, s.to_dict())

    def do_PUT(self):
        s_id = self.path.strip("/")
        length = int(self.headers["Content-Length"])
        data = json.loads(self.rfile.read(length))
        for s in students:
            if s.student_id == s_id:
                s.name = data.get("name", s.name)
                s.department = data.get("department", s.department)
                s.gpa = float(data.get("gpa", s.gpa))
                self.send_json(200, s.to_dict())
                return
        self.send_json(404, {"error": "Student not found"})

    def do_DELETE(self):
        s_id = self.path.strip("/")
        for s in students:
            if s.student_id == s_id:
                students.remove(s)
                self.send_json(200, {"message": "Student deleted"})
                return
        self.send_json(404, {"error": "Student not found"})

server = HTTPServer(("127.0.0.1", 8000), StudentAPI)
server.serve_forever()