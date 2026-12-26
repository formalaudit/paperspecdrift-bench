# Blind review of ten paired claims

Run the demo from the repository root and open [the local page](http://127.0.0.1:8080/).

```sh
python3 -B -m review.app
```

Review each version of the English claim against the same revised Lean files. You can also inspect the original proof. Submit both judgments to see the relevant input, use sites, static evidence and reproduction command. The demo binds to the loopback interface, uses no remote scripts and keeps no response log.

## Wiring the Space

Treat [the JSON asset](hf_space_blind_quiz.json) as **server-side data**. Never ship the whole file to a browser, embed it in initial state, or hide the answer with CSS. Load it on the server, validate it, and call `review.quiz.public(asset, number)` for a one-based item. On submission return only that item's `reveal`. The [preview](app.py) illustrates this boundary. The key is public research material, so the exercise provides interface blinding only.

- Each prompt includes the pinned source, license, attribution, root, original and revised Lean modules and side texts. The reference claim would match one side verbatim and is withheld. All upstream licenses and applicable notices are supplied.
- The original pairing program fixes the ten-item permutation and balances sides 5/5. Both sides share revised Lean bytes. Neither side repairs the inserted dependency. One claims the derivation and one discloses the requirement. The inserted changes and claims are benchmark constructions. No repair recall can be measured with these ten pairs.
- The answer gives the full per-root diff rows, new S0/S1/S2 evidence and selected one-based source ranges. The cone is a reading excerpt, without a claim of globally minimal dependency closure. The supplied-scope arm uses a template label. The raw and neutral arms receive no such label. The template verb is a known shortcut.
- To evaluate generalization, hold out unrelated projects and claim templates. No reviewer data, adjudication or agreement scores are included.

## Checks

```sh
python3 -B verify.py --track-b
python3 -B verify.py --case Q01
python3 -B -m review.test_quiz
```

The verifier replays the sealed pairing convention and compares the entire regenerated object with the saved JSON. It checks side hashes, labels, the public-field allowlist, absence of answer metadata, the 5/5 balance, cited lines and licenses. It also validates the [JSON Schema](quiz.schema.json) if the optional `jsonschema` package is installed. The loopback test checks all ten initial pages and submissions. To regenerate the key deliberately use `python3 -B verify.py --build-quiz`.
