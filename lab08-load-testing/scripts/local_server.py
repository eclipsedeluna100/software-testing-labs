"""Threaded HTTP server for k6 load tests (port 8080)."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = '127.0.0.1'
PORT = 8080
STATIC_DIR = Path(__file__).resolve().parent.parent / 'static'


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)


def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f'Serving {STATIC_DIR} at http://{HOST}:{PORT}/', flush=True)
    server.serve_forever()


if __name__ == '__main__':
    main()
