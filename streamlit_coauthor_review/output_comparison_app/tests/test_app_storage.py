"""Exercise the Streamlit forms against a simulated persistent GitHub service."""
from pathlib import Path
import base64
import json
import sys
import unittest
from unittest.mock import patch

APP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP))
from streamlit.testing.v1 import AppTest
import durable_storage
from storage_admin import build_baseline
from test_durable_storage import FakeGithub, KEY


class AppStorageTests(unittest.TestCase):
    def setUp(self):
        seed = build_baseline(APP)
        self.state = {"saved_edits/baseline.json": {"sha": "baseline", "content": base64.b64encode(json.dumps(seed).encode()).decode()}}
        state = self.state

        def request(store, method, path, payload=None, raw=False):
            store.state, store.fail = state, False
            return FakeGithub._request(store, method, path, payload, raw)

        self.patch = patch.object(durable_storage.GithubStore, "_request", request)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        import streamlit as st
        st.cache_resource.clear()

    def app(self):
        at = AppTest.from_file(str(APP / "app.py"))
        at.secrets["persistent_storage"] = {"token": "test-only", "repository": "owner/repo", "branch": "comparison-data", "editor_password": "test-pass"}
        at.run(timeout=40)
        self.assertFalse(at.exception)
        return at

    def unlock(self, at):
        next(x for x in at.text_input if x.label == "Editing password").input("test-pass").run()
        next(x for x in at.toggle if x.label == "Edit proposed excerpts").set_value(True).run()
        self.assertFalse(at.exception)

    def test_browser_save_survives_new_session_and_keeps_prepost(self):
        before_prepost = (APP / "comparison_first_pass/feds-2019-002/pre_post.json").read_bytes()
        at = self.app()
        self.assertEqual(len(at.selectbox[0].options), 50)
        self.unlock(at)
        next(x for x in at.text_area if x.label == "Generalist — Opus 5.5").input("Persistent Opus 5.5 consolidation")
        next(x for x in at.button if x.label == "Save proposed excerpts").click().run()
        self.assertFalse(at.exception)
        self.assertTrue(any("stored in GitHub" in x.value for x in at.success))
        fresh = self.app()
        self.assertIn("Persistent Opus 5.5 consolidation", [x.value for x in fresh.markdown])
        remote = FakeGithub(self.state).read(KEY)
        self.assertEqual(remote.history[0]["content"]["source_metadata"]["generalist_model"], "us.anthropic.claude-opus-5-5-api3")
        self.assertEqual((APP / "comparison_first_pass/feds-2019-002/pre_post.json").read_bytes(), before_prepost)
        self.assertEqual(remote.content["source_metadata"]["generalist_model"], "us.anthropic.claude-opus-5-5-api3")

    def test_consecutive_saves_keep_latest_editor_text(self):
        at = self.app()
        self.unlock(at)
        backend = FakeGithub(self.state)
        for text in ("First revision", "Second revision", "Third revision"):
            next(x for x in at.text_area if x.label == "Generalist — Opus 5.5").input(text)
            next(x for x in at.button if x.label == "Save proposed excerpts").click().run()
            self.assertFalse(at.exception)
            self.assertEqual(next(x for x in at.text_area if x.label == "Generalist — Opus 5.5").value, text)
            self.assertEqual(backend.read(KEY).content["left"], text)
        self.assertEqual(
            [revision["content"]["left"] for revision in backend.read(KEY).history[-3:]],
            ["First revision", "Second revision", "Third revision"],
        )

    def test_stale_browser_keeps_text_and_cannot_overwrite_backend_edit(self):
        at = self.app()
        self.unlock(at)
        next(x for x in at.text_area if x.label == "Generalist — Opus 5.5").input("My unsaved browser text")
        backend = FakeGithub(self.state)
        backend.write(KEY, {"left": "Newer backend text", "right": "MAD"}, backend.read(KEY), "Backend change")
        next(x for x in at.button if x.label == "Save proposed excerpts").click().run()
        self.assertFalse(at.exception)
        self.assertTrue(any("Concurrent update" in x.value for x in at.error))
        self.assertEqual(next(x for x in at.text_area if x.label == "Generalist — Opus 5.5").value, "My unsaved browser text")
        self.assertEqual(backend.read(KEY).content["left"], "Newer backend text")

    def test_saving_is_disabled_without_editor_password(self):
        at = self.app()
        next(x for x in at.toggle if x.label == "Edit proposed excerpts").set_value(True).run()
        self.assertTrue(next(x for x in at.button if x.label == "Save proposed excerpts").disabled)


if __name__ == "__main__":
    unittest.main()
