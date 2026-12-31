# Contributing

Corrections, clearer wording, and improvements to the templates or the router demo are welcome.

## Before you open a pull request

1. For anything larger than a small fix, open an issue first and describe the outcome you want.
2. Keep the demo deterministic: no network calls, no API keys, no model calls.
3. Run the tests from the repository root:

   ```bash
   python3 -m pip install pytest
   python3 -m pytest demo
   ```

4. Check your change against the [review gates](docs/review-gates.md). Source your claims, and leave out credentials, client information, and personal data.

Every pull request runs a secrets scan and the demo tests. The maintainer reviews and merges by hand.

By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).
