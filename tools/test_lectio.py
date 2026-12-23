"""Redirect contract, independent of JavaScript or a redirect service."""
import unittest
from html.parser import HTMLParser
from content_search import content_security_policy
from lectio import render

TARGET = 'https://lectio.apppentagramapublicacoes.workers.dev/'


class Tags(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.tags = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class LectioTests(unittest.TestCase):
    def setUp(self):
        self.tags = Tags(render('')).tags

    def test_fixed_immediate_destination(self):
        refresh = [a['content'] for t, a in self.tags if t == 'meta' and a.get('http-equiv') == 'refresh']
        self.assertEqual(refresh, ['0; url=' + TARGET])
        canonical = [a['href'] for t, a in self.tags if t == 'link' and a.get('rel') == 'canonical']
        self.assertEqual(canonical, [TARGET])

    def test_manual_fallback_same_tab_without_referrer(self):
        links = [a for t, a in self.tags if t == 'a' and a.get('href') == TARGET]
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0].get('rel'), 'noreferrer')
        self.assertNotIn('target', links[0])

    def test_no_scripts_frames_forms_or_handlers(self):
        for tag, attrs in self.tags:
            self.assertNotIn(tag, {'script', 'iframe', 'object', 'embed', 'base', 'form'})
            self.assertFalse(any(k.lower().startswith('on') for k in attrs))
        self.assertEqual(sum(t == 'h1' for t, _ in self.tags), 1)

    def test_privacy_indexing_and_unchanged_csp(self):
        meta = {a.get('name', a.get('http-equiv')): a.get('content') for t, a in self.tags if t == 'meta'}
        self.assertEqual(meta['robots'], 'noindex,follow')
        self.assertEqual(meta['referrer'], 'no-referrer')
        self.assertEqual(meta['Content-Security-Policy'], content_security_policy(False))

    def test_all_build_bases(self):
        for base in ['', '/pentagrama', '/pentagrama-dev', '/pentagrama-staging']:
            with self.subTest(base=base):
                tags = Tags(render(base)).tags
                self.assertIn(('link', {'rel': 'stylesheet', 'href': base + '/assets/styles.css'}), tags)
                self.assertIn(('a', {'href': base + '/'}), tags)
                self.assertIn(('meta', {'http-equiv': 'refresh', 'content': '0; url=' + TARGET}), tags)


if __name__ == '__main__':
    unittest.main()
