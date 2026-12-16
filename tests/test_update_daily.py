"""What may go live with no person looking (audit 12-15, A9-15). No network: the page is given."""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import update_daily as u  # noqa: E402

QUOTE = "we will have a million robotaxis on the road next year"
GOOD = "On the call, Elon Musk said: “We will have a million robotaxis on the road next year.” Shares rose."


CLAIM = "A million robotaxis on the road next year"


def check(url="https://www.reuters.com/a", final=None, text=GOOD, quote=QUOTE, claim=CLAIM):
    return u.may_publish_alone(url, quote, {"url": final or url, "text": text}, claim)


class AutoPublish(unittest.TestCase):
    def test_a_named_outlet_with_the_quote_and_the_name_goes_live(self):
        self.assertEqual(check(), "")

    def test_an_unknown_site_waits_for_a_person(self):
        self.assertIn("trusted", check(url="https://promises.example.com/x"))
        self.assertIn("trusted", check(url="https://reuters.com.evil.example/x"))
        self.assertIn("trusted", check(url="https://notreuters.com/x"))

    def test_a_redirect_off_the_list_waits(self):
        self.assertIn("trusted", check(final="https://junk.example/landing"))

    def test_words_scattered_over_the_page_are_not_a_quote(self):
        self.assertIn("word for word", check(text="Musk. next year we road the on robotaxis million a have will"))

    def test_the_person_must_be_named_beside_the_quote(self):
        far = "Elon Musk. " + "filler words here " * 80 + "“" + QUOTE + "”, a rival boss said."
        self.assertIn("named", check(text=far))

    def test_a_short_quote_waits(self):
        self.assertTrue(check(quote="next year"))
        self.assertIn("short", check(quote="chief executive Elon Musk said", text="chief executive Elon Musk said so"))

    def test_a_quote_with_no_deadline_waits(self):
        q = "we will have a million robotaxis driving on the road"
        self.assertIn("deadline", check(quote=q, text="Elon Musk said " + q))

    def test_a_claim_the_page_does_not_make_waits(self):
        self.assertIn("claim", check(claim="Full refunds for every customer before spring arrives"))

    def test_forums_and_contributor_pages_wait(self):
        for url in ("https://arstechnica.com/civis/threads/x", "https://www.forbes.com/sites/someone/x",
                    "https://forums.tesla.com/x", "https://www.teslarati.com/forum/x"):
            self.assertIn("trusted", check(url=url), url)

    def test_a_headline_copy_does_not_hide_the_story(self):
        text = QUOTE + " " + "filler words here " * 80 + GOOD
        self.assertEqual(check(text=text), "")

    def test_the_run_queues_an_unknown_site_even_at_high_confidence(self):
        page = {}
        with mock.patch.object(u, "public_https", return_value=True), \
             mock.patch.object(u, "fetch_page", return_value=("https://junk.example/p", GOOD)):
            found, _ = u.quote_on_page("https://junk.example/p", QUOTE, page)
        self.assertTrue(found)                      # the old rule would have published this
        self.assertTrue(u.may_publish_alone("https://junk.example/p", QUOTE, page))


if __name__ == "__main__":
    unittest.main()
