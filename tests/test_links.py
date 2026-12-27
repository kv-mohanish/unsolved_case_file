import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

class DocumentLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.extend(value for key, value in attrs if key == "href" and value)

class TestDocumentLibrary(unittest.TestCase):
    def test_index_links_to_existing_documents(self):
        parser = DocumentLinks()
        parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        paths = {urlsplit(link).path for link in parser.links}
        self.assertEqual(paths, {p.name for p in ROOT.glob("*.html") if p.name != "index.html"})
        for path in paths:
            self.assertTrue((ROOT / path).is_file())

if __name__ == "__main__":
    unittest.main()
