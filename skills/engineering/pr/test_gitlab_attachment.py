import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location("gitlab_attachment", Path(__file__).with_name("gitlab-attachment.py"))
attachment = importlib.util.module_from_spec(spec)
spec.loader.exec_module(attachment)


class AttachmentTests(unittest.TestCase):
    def test_caption_preserves_gitlabs_project_relative_url(self):
        upload = {
            "url": "/uploads/secret/before.png",
            "full_path": "/-/project/34/uploads/secret/before.png",
            "markdown": "![before](/uploads/secret/before.png)",
        }
        self.assertEqual(attachment.attachment_markdown(upload), upload["markdown"])
        self.assertEqual(
            attachment.attachment_markdown(upload, "До [правки]"),
            r"![До \[правки\]](/uploads/secret/before.png)",
        )

    def test_rejects_noncanonical_full_path(self):
        upload = {"url": "/uploads/secret/before.png", "markdown": "![x](/-/project/34/uploads/secret/before.png)"}
        with self.assertRaises(ValueError):
            attachment.attachment_markdown(upload, "До")


if __name__ == "__main__":
    unittest.main()
