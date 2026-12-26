"""Loopback-only blind review demo. Run python3 -B -m review.app from the checkout."""

import argparse
import json
import re
from html import escape as esc
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

from .quiz import ASSET, OPTIONS, public, validate

CSS = """
*{box-sizing:border-box}body{margin:0;color:#192e37;background:#f5f6f3;font:16px/1.55 system-ui,sans-serif}
main{max-width:1080px;margin:auto;padding:34px 24px}header,.bar{display:flex;justify-content:space-between;gap:1em;align-items:center;flex-wrap:wrap}
header{padding:0 0 17px;border-bottom:1px solid #bdcbc8}header b,.kicker{color:#176860;font-weight:700;letter-spacing:.06em;font-size:13px}
h1{font:600 clamp(25px,4vw,39px)/1.24 Georgia,serif;overflow-wrap:anywhere;margin:.6em 0 .2em}
h2{font-size:21px;margin:.2em 0 .6em}p{margin:.6em 0 1em}a{color:#11665d}small{color:#506469}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
article,details,.panel{background:white;border-radius:13px;border:1px solid #cedad7;padding:20px;margin:10px 0}
article{display:flex;flex-direction:column;justify-content:space-between}
article p{font:19px/1.55 Georgia,serif}select,button,.next{font:inherit;border-radius:8px;padding:11px 15px}
select{border:1px solid #829c9a;width:100%;background:white;color:#172e35;margin-top:5px}
button,.next{cursor:pointer;background:#0d615b;color:white;border:none;text-decoration:none;font-weight:600}
button:hover,.next:hover{background:#084740}summary{cursor:pointer;font-weight:600}
code,pre{font:14px/1.5 ui-monospace,monospace}code{overflow-wrap:anywhere}pre{background:#f3f6f6;padding:15px;overflow:auto;border-radius:8px}
.panel{border-top:4px solid #11665d;margin-top:20px}details{padding:13px 18px}
strong{color:#124e48}.muted{font-size:14px;color:#506469}.bar{margin:15px 0 26px}label{font-weight:600}
@media(max-width:710px){.grid{grid-template-columns:1fr;gap:0}main{padding:18px 14px}article{padding:16px}}
"""


def files(title, src):
    return (
        "<details><summary>"
        + esc(title)
        + "</summary>"
        + "".join(
            f"<p><code>{esc(path)}</code></p><pre>{esc(text)}</pre>" for path, text in src.items()
        )
        + "</details>"
    )


def render(view, result=None, picks=None):
    # Before submission, this function has access only to the public projection.
    p = view["prompt"]
    num = view["number"]
    top = f"""<!doctype html><html lang="en"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Proof review · {num} / 10</title><style>{CSS}</style><main>
    <header><b>PAPERSPECDRIFT · REVIEW LAB</b><span>Case {num:02} of 10</span></header>
    <h1>{esc(p["target"])}</h1>
    <div class="muted"><a href="{esc(p["source_url"])}" rel="noreferrer">{esc(p["repository"])}</a>
    &nbsp; · &nbsp; <a href="{esc(p["license_url"])}" rel="noreferrer">{esc(p["license"])}</a>
    &nbsp; · &nbsp; <code>{esc(p["commit"])}</code></div>
    <p>{esc(view["question"])}</p>"""
    body = files("Read the revised Lean source", p["revision_lean"]) + files(
        "Compare the original Lean source", p["reference_lean"]
    )
    body += f'<form method="post" action="/{num}"><div class="grid">'
    for side in "AB":
        body += f'<article><div><span class="kicker">SIDE {side}</span><p>{esc(p["sides"][side])}</p></div>'
        if result:
            body += f"<div><small>Your choice &nbsp; {esc(picks[side])}</small><br><strong>{esc(result['truth'][side])}</strong></div>"
        else:
            options = "".join(
                f'<option value="{j}">{esc(option)}</option>'
                for j, option in enumerate(view["options"])
            )
            body += f'<label>Judgment for {side}<select name="{side}" required><option value="">Choose a judgment</option>{options}</select></label>'
        body += "</article>"
    body += "</div>"
    if not result:
        body += '<div class="bar"><small>Review both sides before revealing the evidence.</small><button type="submit">Reveal evidence</button></div>'
    body += "</form>"
    if result:
        body += f"""<section class="panel"><h2>What changed</h2><p>{esc(result["explanation"])}</p>
        <div class="kicker">SPECCONE 1.1.0 · {esc(result["outcome"])}</div>"""
        for f in result["findings"]:
            body += f"<p><b>{esc(f['rule'])}</b> &nbsp;{esc(f['message'])}</p>"
        for block in result["cone"]:
            body += f"<code>{esc(block['file'])} · {block['start']}–{block['end']}</code><pre>{esc(block['text'])}</pre>"
        direction = " → ".join(result["diff_order"])
        hit = "yes" if result["scoped_hit_on_dependency"] else "no"
        body += f"<p>{esc(result['scope_note'])} Scope comparison {direction}. Correct input localized by the supplied-scope comparison: {hit}.</p>"
        body += files(
            "Inspect exact diff rows",
            {k: json.dumps(v, indent=2, ensure_ascii=False) for k, v in result["diff"].items()},
        )
        body += f"<small>Reproduce from the benchmark root</small><pre>{esc(result['repro_command'])}</pre></section>"
        body += (
            f'<div class="bar"><small>Responses stay in this page.</small><a class="next" href="/{num % 10 + 1}">'
            + ("Next case →" if num < 10 else "Start again")
            + "</a></div>"
        )
    return (
        top
        + body
        + f"<small>Source credit · {esc(p['attribution'])}</small>"
        + files("License and notices", view["rights"])
        + "</main></html>"
    )


def handler(asset):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def route(self, submit):
            match = re.fullmatch(r"/(10|[1-9])?", self.path)
            if not match:
                self.send_error(404)
                return
            n = int(match[1] or 1)
            view = public(asset, n)
            if submit:
                size = self.headers.get("Content-Length", "")
                if not size.isdecimal() or len(size) > 3 or int(size) > 100:
                    self.send_error(400)
                    return
                raw = parse_qs(self.rfile.read(int(size)).decode("ascii", "replace"))
                if set(raw) != {"A", "B"} or not all(
                    len(v) == 1 and v[0] in ("0", "1", "2", "3") for v in raw.values()
                ):
                    self.send_error(400)
                    return
                picks = {side: OPTIONS[int(raw[side][0])] for side in "AB"}
                page = render(view, asset["cases"][n - 1]["reveal"], picks)
            else:
                page = render(view)
            data = page.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header(
                "Content-Security-Policy",
                "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'",
            )
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            self.route(False)

        def do_POST(self):
            self.route(True)

    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    asset = json.loads(ASSET.read_bytes())
    validate(asset)
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler(asset)) as server:
        print(f"Open http://127.0.0.1:{server.server_port}/", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
