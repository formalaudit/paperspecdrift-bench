"""Check every prompt, answer and local HTTP boundary without opening a browser."""

import copy
import http.client
import json
import threading
from html import escape

from .app import ThreadingHTTPServer, handler
from .quiz import ASSET, public, validate


def test_review():
    asset = json.loads(ASSET.read_bytes())
    validate(asset)
    # The prompt renderer must not depend on private fields.
    no_answers = copy.deepcopy(asset)
    for c in no_answers["cases"]:
        del c["reveal"]
    with ThreadingHTTPServer(("127.0.0.1", 0), handler(asset)) as httpd:
        server = threading.Thread(target=httpd.serve_forever, daemon=True)
        server.start()

        def fetch(url, payload=None):
            h = http.client.HTTPConnection("127.0.0.1", httpd.server_port, timeout=4)
            h.request("GET" if payload is None else "POST", url, payload)
            r = h.getresponse()
            info = r.status, r.read().decode()
            h.close()
            return info

        try:
            assert fetch("/hf_space_blind_quiz.json")[0] == 404
            assert fetch("/11")[0] == 404 and fetch("/1", "A=2")[0] == 400
            for num, c in enumerate(asset["cases"], 1):
                assert public(asset, num) == public(no_answers, num)
                code, pre = fetch(f"/{num}")
                code2, post = fetch(f"/{num}", "A=1&B=2")
                assert code == code2 == 200
                assert pre.count("<select ") == 2 and "Reveal evidence" in pre
                for key in ("repro_command", "explanation", "case"):
                    text = escape(c["reveal"][key])
                    assert text not in pre and text in post
                for side in "AB":
                    assert escape(c["prompt"]["sides"][side]) in pre
                assert "NARROWING_CANDIDATE" not in pre and "HIDDEN_INPUT_REVIEW" not in pre
        finally:
            httpd.shutdown()
            server.join()
    print(
        "PASS 10 GET/POST pairs, no answer in initial HTML, invalid routes and incomplete submissions denied"
    )


if __name__ == "__main__":
    test_review()
