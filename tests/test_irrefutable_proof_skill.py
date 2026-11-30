from __future__ import annotations

import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills/irrefutable-proof/SKILL.md"


class IrrefutableProofSkillTests(unittest.TestCase):
    def test_frontmatter_is_valid_yaml(self) -> None:
        text = SKILL.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        self.assertGreaterEqual(len(parts), 3)
        frontmatter = parts[1].strip()

        try:
            import yaml
        except ImportError:
            yaml = None

        if yaml is not None:
            parsed = yaml.safe_load(frontmatter)
            self.assertEqual("irrefutable-proof", parsed["name"])
            self.assertTrue(parsed["description"])
        else:
            self.assertIn("name: irrefutable-proof", frontmatter)
            self.assertIn('description: "', frontmatter)

    def test_attach_media_example_attaches_both_image_and_video(self) -> None:
        text = SKILL.read_text(encoding="utf-8")

        self.assertIn(
            "gh pr edit <pr> --body-file body.md --attach ./rule-form.png --attach ./flow.mp4",
            text,
        )
        self.assertNotIn("this private repository", text)


if __name__ == "__main__":
    unittest.main()
