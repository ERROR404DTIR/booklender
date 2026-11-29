<div align="center">

<img src="assets/flow.svg" alt="BookLender workflow" width="100%">

# BookLender

**A home library catalogue that remembers who borrowed a book and when it is due back.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-8b9cfb)

</div>

## Why it exists

A personal shelf is useful even without a library platform. BookLender keeps a simple catalogue and a clear loan state for each copy.

## Features

- Catalogue titles and authors in a local SQLite database.
- Lend a copy to a borrower with an optional return date.
- List available and loaned books; find overdue loans in one command.
- Return operations are validated so a book cannot be loaned twice.

## Quick start

Python 3.10 or newer. Python standard library only.

~~~bash
python3 main.py add "The Hobbit" --author "J. R. R. Tolkien"
python3 main.py lend 1 "Alex" --due 2026-12-20
python3 main.py overdue
~~~

Run `python3 main.py --help` for the command reference.

## Tests

~~~bash
python3 -m unittest discover -s tests -v
~~~

## Project layout

- `main.py` — command-line application.
- `tests/test_main.py` — regression tests using temporary or in-memory data.
- `assets/flow.svg` — animated workflow graphic.
- `LICENSE` — MIT.

## Privacy

All records stay in local files or a local SQLite database. No network connection or API key is required.

## Contributing

Include a small reproducible test case with bug reports and run the test suite before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
