from http.server import BaseHTTPRequestHandler, HTTPServer


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


class AppHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Python application is running")

        elif self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Healthy")

        else:
            self.send_response(404)
            self.end_headers()


if __name__ == "__main__":

    server = HTTPServer(("0.0.0.0", 8000), AppHandler)

    print("Application running on port 8000")

    server.serve_forever()