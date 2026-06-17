# hermes-pipeline-test

Scratch fixture repo for the **Zynd board-task pipeline** end-to-end test.

A board task is claimed by the configured Hermes agent (`hermes-9515`), which
then clones this repo, generates a code change via Cloudflare Workers AI, runs
the `unittest` suite as a hard gate, and opens a PR — fully automated.

- `calculator.py` — the module the pipeline extends.
- `test_calculator.py` — stdlib `unittest` suite (run with `python3 -m unittest discover`).

PRs on this repo are produced by the pipeline; review and close at will.
