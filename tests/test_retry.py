"""429 / 503 answers are retried (honouring Retry-After) instead of being reported as broken."""
import http.server, threading
import link_check_lite as lcl


def _server(responses):
    hits = []

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _go(self):
            hits.append(self.command)
            code, headers = responses[min(len(hits) - 1, len(responses) - 1)]
            self.send_response(code)
            for k, v in headers.items():
                self.send_header(k, v)
            self.send_header("Content-Length", "0")
            self.end_headers()

        do_HEAD = do_GET = _go

    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, hits


def test_429_then_ok_is_ok():
    s, hits = _server([(429, {"Retry-After": "0"}), (200, {})])
    r = lcl.check_link(f"http://127.0.0.1:{s.server_port}/x", timeout=5)
    s.shutdown()
    assert r["ok"] and r["status"] == 200 and len(hits) == 2


def test_always_503_gives_up_after_retries():
    s, hits = _server([(503, {"Retry-After": "0"})])
    r = lcl.check_link(f"http://127.0.0.1:{s.server_port}/x", timeout=5)
    s.shutdown()
    assert r["status"] == 503 and not r["ok"] and len(hits) == lcl.RETRIES + 1


def test_retry_after_parsing():
    assert lcl._retry_after({"Retry-After": "3"}) == 3.0
    assert lcl._retry_after({"Retry-After": "soon"}) is None
    assert lcl._retry_after({}) is None


def test_404_is_not_retried():
    s, hits = _server([(404, {})])
    r = lcl.check_link(f"http://127.0.0.1:{s.server_port}/x", timeout=5)
    s.shutdown()
    assert r["status"] == 404 and len(hits) == 1
