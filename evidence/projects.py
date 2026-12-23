"""Recheck the three published examples in saved UTF-8 documents, offline."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys


def clean(text):
    return " ".join(text.split())


class Document(HTMLParser):
    """Extract the specific fields used by these sites. Never execute scripts."""
    def __init__(self, source):
        super().__init__()
        self.links, self.forms, self.nodes = [], [], []
        self.labels, self.values, self.locations, self.text = [], [], [], []
        self.records, self.record_start = [], None
        self.active = None
        self.skip = 0
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('svg', 'style', 'template', 'noscript'):
            self.skip += 1
        if self.skip:
            return
        if tag == 'script' and a.get('type') != 'application/ld+json':
            self.skip += 1
            return
        if tag == 'form':
            self.forms.append(a.get('data-lead-msg', ''))
        items = a.get('class', '').split()
        if tag == 'section' and 'r-source-record' in items:
            self.record_start = len(self.text)
        key = ''
        if tag == 'a' and a.get('href'):
            key = a['href']
        elif tag in ('script', 'loc', 'summary'):
            key = tag
        elif tag == 'div' and 'sv-a' in items:
            key = 'answer'
        if key:
            self.active = (tag, key, [])

    def handle_data(self, data):
        if self.skip:
            return
        if self.active:
            self.active[2].append(data)
            if self.active[0] == 'script':
                return
        self.text.append(data)

    def handle_endtag(self, tag):
        if self.skip:
            if tag in ('svg', 'style', 'template', 'noscript', 'script'):
                self.skip -= 1
            return
        if tag == 'section' and self.record_start is not None:
            self.records.append(clean(' '.join(self.text[self.record_start:])))
            self.record_start = None
        if not self.active or tag != self.active[0]:
            return
        _, key, parts = self.active
        self.active = None
        value = clean(' '.join(parts))
        if tag == 'a':
            self.links.append((key, value))
        elif key == 'loc':
            self.locations.append(value)
        elif key == 'summary':
            self.labels.append(value)
        elif key == 'answer':
            self.values.append(value)
        elif key == 'script':
            payload = json.loads(''.join(parts))
            self.nodes.extend(payload.get('@graph', [payload]))

    def node(self, kind):
        matches = [n for n in self.nodes if n.get('@type') == kind]
        if len(matches) != 1:
            raise ValueError(f'Expected one {kind}, found {len(matches)}')
        return matches[0]


def run(root):
    def read(name):
        return Document((root / (name + '.html')).read_text(encoding='utf-8-sig'))

    failures = []

    def check(ok, message):
        print('OK  ' if ok else 'DIFF', message)
        if not ok:
            failures.append(message)

    base = 'https://spz4.ru'
    numbers = {u[len(base):] for u in read('sp-map').locations
               if re.fullmatch(r'https://spz4\.ru/analog/[0-9]+', u)}
    links = {u.removeprefix(base) for u, _ in read('analog').links}
    missing = numbers - links
    check(bool(numbers) and not missing,
          f'СПЗ-4 · в справочнике есть ссылки на {len(numbers & links)} из {len(numbers)} адресов с номером')
    for path in sorted(missing)[:10]:
        print('    ', path)
    page, item = read('sp-6204'), read('sp-60204')
    body = clean(' '.join(page.text))
    for iso, number, shields in [('6204 Z', '60204', 'одной защитной шайбой'),
                                 ('6204 ZZ', '80204', 'двумя защитными шайбами')]:
        pair = f'{iso} — {number}'
        row = f'Обозначение ГОСТ {number} Обозначение ISO {iso} d мм 20 D мм 47 B мм 14'
        records = [r for r in page.records if row in r]
        check(pair in body and len(records) == 1 and shields in records[0], pair)
    card = '/katalog/sharikovye-radialnye/60204'
    check('/analog/6204' in numbers and card in dict(page.links)
          and '/analog/6204' in links and '/analog/6204' in dict(item.links), '6204 → 60204 → 6204')

    catalog = read('sd-proj')
    for slug, name, area, price in [('madina', 'Мадина', 49, '3,5'), ('tim', 'Тим', 76, '6,7'),
                                    ('markus', 'Маркус', 94, '8,3')]:
        project = read('sd-' + slug)
        label = f'от {price} млн ₽'
        entries = [v for k, v in catalog.links if k == f'/proekty/{slug}/']
        offer = project.node('Product')['offers']
        description = clean(offer['priceSpecification']['description'])
        question = f'Дом «{name}» — {label} за комплектацию «коробка»'
        check(bool(entries) and all(f'{label} за коробку' in v for v in entries)
              and question in clean(' '.join(project.text))
              and description == f'{label} · комплектация «коробка»',
              f'{name} · {label} за коробку в каталоге, ответе и описании предложения')
        msg = f'Смета по проекту «{name}», {area} м²'
        check(msg in project.forms, 'Форма · ' + msg)

    for slug, material, price in [('pvc', 'ПВХ', 1290), ('al', 'Алюминий', 1490)]:
        service = read('lw-' + slug)
        spec = service.node('Service')['offers']['priceSpecification']
        check((spec['price'], spec['priceCurrency'], spec['unitText']) == (price, 'RUB', 'погонный метр'),
              f'{material} · JSON-LD · {price} RUB за погонный метр')
        pairs = [(clean(e['name']), clean(e['acceptedAnswer']['text']))
                 for e in service.node('FAQPage')['mainEntity']]
        html = list(zip(service.labels, service.values, strict=True))
        matched = len(set(pairs) & set(html))
        check(0 < matched == len(html) == len(pairs),
              f'{material} · совпадений {matched}, в HTML {len(html)}, в FAQPage {len(pairs)}')
    return int(bool(failures))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python3 evidence/projects.py DIRECTORY', file=sys.stderr)
        sys.exit(2)
    try:
        sys.exit(run(Path(sys.argv[1])))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f'Невозможно сопоставить документы: {error}', file=sys.stderr)
        sys.exit(2)
