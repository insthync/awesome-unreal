import os
import tempfile
import unittest

from check_description_length import MAX_DESCRIPTION_LENGTH, find_long_descriptions, main


def entry(description, name="Thing"):
    return f"- [{name}](https://github.com/owner/repo) - {description}"


class FindLongDescriptions(unittest.TestCase):
    def test_description_at_limit_passes(self):
        self.assertEqual(find_long_descriptions([entry("x" * MAX_DESCRIPTION_LENGTH)]), [])

    def test_description_over_limit_is_reported_with_line_name_and_length(self):
        lines = ["## Plugins", "", entry("x" * (MAX_DESCRIPTION_LENGTH + 1), name="TooLong")]
        self.assertEqual(find_long_descriptions(lines), [(3, "TooLong", MAX_DESCRIPTION_LENGTH + 1)])

    def test_name_and_url_do_not_count_toward_the_limit(self):
        line = entry("x" * MAX_DESCRIPTION_LENGTH, name="N" * 200)
        self.assertEqual(find_long_descriptions([line]), [])

    def test_star_bullets_and_dash_variants_are_checked(self):
        long = "x" * (MAX_DESCRIPTION_LENGTH + 1)
        lines = [
            f"* [A](https://a.example) - {long}",
            f"- [B](https://b.example) – {long}",
            f"- [C](https://c.example) -- {long}",
        ]
        self.assertEqual([name for _, name, _ in find_long_descriptions(lines)], ["A", "B", "C"])

    def test_contents_links_headings_and_prose_are_ignored(self):
        lines = [
            "- [Plugins](#plugins)",
            "### " + "x" * 400,
            "x" * 400,
        ]
        self.assertEqual(find_long_descriptions(lines), [])

    def test_crlf_line_endings_do_not_count(self):
        line = entry("x" * MAX_DESCRIPTION_LENGTH) + "\r"
        self.assertEqual(find_long_descriptions([line]), [])


class Main(unittest.TestCase):
    def run_on(self, text):
        fd, path = tempfile.mkstemp(suffix=".md")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        try:
            return main(path)
        finally:
            os.remove(path)

    def test_exits_nonzero_when_any_description_is_too_long(self):
        self.assertEqual(self.run_on(entry("x" * (MAX_DESCRIPTION_LENGTH + 1)) + "\n"), 1)

    def test_exits_zero_when_all_descriptions_fit(self):
        self.assertEqual(self.run_on(entry("short") + "\n"), 0)


if __name__ == "__main__":
    unittest.main()
