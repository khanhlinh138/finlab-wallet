from html.parser import HTMLParser
from pathlib import Path
import sys

class KiemTraHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.ids = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        attr = dict(attrs)

        if "id" in attr:
            self.ids.append(attr["id"])

        if tag == "img" and "alt" not in attr:
            self.errors.append("The img tag is missing alt.")

        if tag == "a" and "href" not in attr:
            self.errors.append("The a tag is missing href.")

file = Path(sys.argv[1] if len(sys.argv) > 1 else "web/index.html")

if not file.exists():
    print("KHONG TIM THAY FILE HTML")
    sys.exit(1)

content = file.read_text(encoding="utf-8")
parser = KiemTraHTML()
parser.feed(content)

required = ["html", "head", "body", "header", "nav",
            "main", "section", "article", "footer", "table"]

missing = [tag for tag in required if tag not in parser.tags]

if 'lang="vi"' not in content:
    parser.errors.append("Missing lang='vi'.")

if "noi-dung" not in parser.ids:
    parser.errors.append("Missing id='noi-dung'.")

if missing:
    parser.errors.append("Missing tags: " + ", ".join(missing))

if parser.errors:
    print("KET QUA: CAN KIEM TRA")
    for error in parser.errors:
        print("-", error)
else:
    print("KET QUA: CAC KIEM TRA CO BAN DA DAT")
