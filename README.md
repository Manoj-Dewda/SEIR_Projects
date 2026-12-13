# SEIR Projects: Web Page Scraper

Assignment 1 for **SEIR** (Search Engines & Information Retrieval).
A small command-line tool that downloads a web page and pulls out the three
things a search engine cares about first: the **title**, the **visible body
text**, and the **outgoing links**.

## Features

- Fetches any `http(s)` URL with a 10-second timeout
- Prints the page `<title>`
- Prints the readable body text, with `<script>` and `<style>` content removed
- Lists every `href` from the page's `<a>` tags, which are the links a crawler would follow next
- Shows a clear error and exits with code `1` for bad URLs, network failures or HTTP errors

## Quick start

```bash
git clone https://github.com/Manoj-Dewda/SEIR_Projects.git
cd SEIR_Projects

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python scraper.py https://example.com
```

## Example output

Scraping [info.cern.ch](http://info.cern.ch), the home of the first website:

```text
$ python scraper.py http://info.cern.ch

#Page-Title
http://info.cern.ch

#Page-Body
http://info.cern.ch
http://info.cern.ch - home of the first website
From here you can:
Browse the first website
Browse the first website using the line-mode browser simulator
Learn about the birth of the web
Learn about CERN, the physics laboratory where the web was born

#Page-Link
http://info.cern.ch/hypertext/WWW/TheProject.html
http://line-mode.cern.ch/www/hypertext/WWW/TheProject.html
http://home.web.cern.ch/topics/birth-web
http://home.web.cern.ch/about
```

Save the output to a file:

```bash
python scraper.py https://example.com > output.txt
```

## How it works

```
URL ──► requests.get ──► BeautifulSoup (html.parser)
                              │
          ┌───────────────────┼────────────────────┐
          ▼                   ▼                    ▼
     <title> text     body text minus         href of every
                      <script>/<style>        <a> tag
```

1. **Fetch**: `requests.get(url, timeout=10)`, then `raise_for_status()` turns HTTP 4xx and 5xx responses into errors.
2. **Parse**: BeautifulSoup builds a tree from the HTML.
3. **Clean**: `<script>` and `<style>` tags are removed so only human-readable text is left.
4. **Extract**: the title, the body text (one block per line) and all link targets are printed.

## Project structure

```
SEIR_Projects/
├── scraper.py         # the scraper (CLI entry point)
├── test_scraper.py    # offline unit tests (HTTP is mocked)
├── requirements.txt   # requests, beautifulsoup4
├── LICENSE            # MIT
└── README.md
```

## Running the tests

The tests run offline because the HTTP call is mocked:

```bash
python -m unittest -v
```

## Limitations

- Links are printed as they appear in the page, so relative links like `/about` are not turned into full URLs.
- Pages that build their content with JavaScript will look mostly empty, because the scraper reads only the raw HTML.

## License

Released under the [MIT License](LICENSE).

## Author

**Manoj Dewda**: [@Manoj-Dewda](https://github.com/Manoj-Dewda)
