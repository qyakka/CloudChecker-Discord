import tempfile
import unittest
from pathlib import Path
from unittest import mock

from config import ENDPOINT, MAX_CONCURRENCY, is_valid_username
from engine import Checker
from proxy import ProxyManager
import wizard


class FakeResponse:
    def __init__(self, status: int, json_data=None) -> None:
        self.status = status
        self._json_data = json_data or {}

    async def __aenter__(self):
        return self

    async def __aexit__(self, *_args) -> None:
        return None

    async def json(self):
        return self._json_data


class FakeSession:
    def __init__(self, response: FakeResponse) -> None:
        self.response = response
        self.calls = []

    def post(self, url: str, **kwargs):
        self.calls.append(("POST", url, kwargs))
        return self.response


class UsernameRulesTests(unittest.TestCase):
    def test_worker_cap(self):
        self.assertEqual(MAX_CONCURRENCY, 3000)

    def test_valid_discord_usernames(self):
        self.assertTrue(is_valid_username("valid.name"))
        self.assertTrue(is_valid_username("user_name"))
        self.assertTrue(is_valid_username("user123"))

    def test_invalid_discord_usernames(self):
        self.assertFalse(is_valid_username("a"))
        self.assertFalse(is_valid_username("bad name"))
        self.assertFalse(is_valid_username(".leading"))
        self.assertFalse(is_valid_username("trailing."))
        self.assertFalse(is_valid_username("two..dots"))


class UsernameGeneratorTests(unittest.TestCase):
    def test_generates_only_valid_discord_usernames(self):
        class FakeConfig:
            def __init__(self):
                self.values = {}

            def set(self, key, value):
                self.values[key] = value

        config = FakeConfig()
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "names.txt"
            with (
                mock.patch.object(wizard, "NAMES_FILE", output),
                mock.patch.object(wizard.Prompt, "ask", return_value="g"),
                mock.patch.object(wizard.IntPrompt, "ask", return_value=2),
            ):
                usernames = wizard._step_usernames(config)

            self.assertTrue(usernames)
            self.assertEqual(len(usernames), len(set(usernames)))
            self.assertTrue(all(is_valid_username(name) for name in usernames))
            self.assertTrue(all(len(name) == 2 for name in usernames))
            self.assertEqual(config.values["last_names_file"], str(output))


class CheckerRequestTests(unittest.IsolatedAsyncioTestCase):
    async def test_available_username(self):
        session = FakeSession(FakeResponse(200, json_data={"taken": False}))
        checker = Checker(ProxyManager([]))

        result, _data, status = await checker.check(session, "example")

        self.assertTrue(result)
        self.assertEqual(status, 200)
        self.assertEqual(session.calls[0][0], "POST")
        self.assertEqual(session.calls[0][1], ENDPOINT)
        self.assertEqual(session.calls[0][2]["json"], {"username": "example"})

    async def test_taken_username(self):
        session = FakeSession(FakeResponse(200, json_data={"taken": True}))
        checker = Checker(ProxyManager([]))

        result, _data, status = await checker.check(session, "example")

        self.assertFalse(result)
        self.assertEqual(status, 200)

    async def test_invalid_username_response(self):
        session = FakeSession(FakeResponse(400))
        checker = Checker(ProxyManager([]))

        result, _data, status = await checker.check(session, "invalid")

        self.assertFalse(result)
        self.assertEqual(status, 400)


class ProxyManagerTests(unittest.IsolatedAsyncioTestCase):
    async def test_proxyless_mode(self):
        manager = ProxyManager([])

        self.assertTrue(manager.is_proxyless)
        self.assertIsNone(await manager.next())

    async def test_single_proxy_is_formatted(self):
        manager = ProxyManager(["127.0.0.1:8080"])

        self.assertTrue(manager.is_single)
        self.assertEqual(await manager.next(), "http://127.0.0.1:8080")


if __name__ == "__main__":
    unittest.main()
