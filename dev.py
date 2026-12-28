import errno
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

host = "127.0.0.1"
for port in range(8000, 8100):
    try:
        server = ThreadingHTTPServer((host, port), SimpleHTTPRequestHandler)
    except OSError as error:
        if error.errno != errno.EADDRINUSE:
            raise
        continue
    break
else:
    raise SystemExit("All local ports from 8000 to 8099 are busy.")

with server:
    print(f"Mumbai 3D City running at http://{host}:{port}/", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
