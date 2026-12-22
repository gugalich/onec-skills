import os
from pathlib import Path
import pty
import select
import subprocess
import time
import unittest


LIBRARY = Path(__file__).with_name("template.sh").read_text().split("\nrun_wizard() {", 1)[0]
CONFIRM = LIBRARY + '''
if confirm "Apply?"; then printf "Accepted\\n"; else printf "Declined\\n"; fi
'''


def read_until(fd, marker, timeout=5):
    received = bytearray()
    deadline = time.monotonic() + timeout
    while marker not in received:
        remaining = deadline - time.monotonic()
        if remaining <= 0 or not select.select([fd], [], [], remaining)[0]:
            raise AssertionError(f"Terminal did not emit {marker!r}")
        received.extend(os.read(fd, 4096))
    return bytes(received)


class WizardTerminalTests(unittest.TestCase):
    def test_confirmation_after_hidden_input(self):
        script = LIBRARY + '''
ask_secret PASSWORD "Password:"
[[ "$PASSWORD" = "test-password-only" ]]
if confirm "Apply?"; then printf "Accepted\\n"; else printf "Declined\\n"; fi
'''
        for answer, expected in ((b"y\r", b"Accepted"), (b"\x1b[200~yes\x1b[201~\r", b"Accepted"),
                                 (b"N\r", b"Declined"), (b"\r", b"Declined"),
                                 (b"yellow\r", b"Declined")):
            with self.subTest(answer=answer):
                master, slave = pty.openpty()
                process = subprocess.Popen(
                    ["bash", "-c", script], stdin=slave, stdout=slave, stderr=slave,
                    env={**os.environ, "TERM": "dumb", "ENV_FILE": "/dev/null"},
                )
                try:
                    read_until(master, b"Password:")
                    os.write(master, b"test-password-only\r")
                    output = read_until(master, b"[y/N]")
                    self.assertNotIn(b"test-password-only", output)
                    os.write(master, answer)
                    read_until(master, expected)
                    self.assertEqual(process.wait(timeout=5), 0)
                finally:
                    if process.poll() is None:
                        process.kill()
                        process.wait(timeout=5)
                    os.close(master)
                    os.close(slave)

    def test_end_of_input_declines(self):
        run = subprocess.run(["bash", "-c", CONFIRM], input=b"", stdout=subprocess.PIPE, check=True, timeout=5)
        self.assertIn(b"Declined", run.stdout)


if __name__ == "__main__":
    unittest.main()
