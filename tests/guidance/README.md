# Guidance smoke tests

From a trusted toolkit checkout, run `python3 -I -B tests/guidance/smoke.py /path/to/adopter`.
Use `--profile tests/guidance/profiles/utility-skills.json` when code and dependencies share python.md.
The default is offline and returns 1 for invalid guidance. Run the runner's own tests with
`python3 -I -B -m unittest discover -s tests/guidance`.
