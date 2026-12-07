"""Runtime helpers used by lessons 78-93: the browser thread fallback, the qtsim PyQt5 stand-in,
and the notebook checker CLI finding qtsim under `python -I`."""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "app" / "py")]
import checker  # noqa: E402
import qtsim  # noqa: E402


class BrowserThreadsTest(unittest.TestCase):
    def setUp(self):
        checker._browser_threads.force = True

    def tearDown(self):
        checker._browser_threads.force = False

    def test_threads_run_synchronously(self):
        code = ("import threading\n"
                "results = []\n"
                "def work(n):\n    results.append(n * 2)\n"
                "ts = [threading.Thread(target=work, args=(n,)) for n in range(3)]\n"
                "for t in ts:\n    t.start()\n"
                "for t in ts:\n    t.join()\n"
                "print(results, ts[0].is_alive())\n")
        ns, out, err = checker.run_program(code)
        self.assertIsNone(err)
        self.assertEqual(out.strip(), "[0, 2, 4] False")

    def test_start_twice_and_join_unstarted_raise(self):
        code = ("import threading\n"
                "t = threading.Thread(target=print)\n"
                "try:\n    t.join()\nexcept RuntimeError:\n    print('join-error')\n"
                "t.start()\n"
                "try:\n    t.start()\nexcept RuntimeError:\n    print('start-error')\n")
        ns, out, err = checker.run_program(code)
        self.assertIsNone(err)
        self.assertIn("join-error", out)
        self.assertIn("start-error", out)

    def test_real_thread_class_restored(self):
        import threading
        original = threading.Thread
        checker.run_program("import threading\nthreading.Thread(target=print).start()\n")
        self.assertIs(threading.Thread, original)


class QtSimTest(unittest.TestCase):
    def test_button_click_calls_slot(self):
        clicks = []
        button = qtsim.QPushButton("Go")
        button.clicked.connect(lambda: clicks.append(1))
        button.click()
        button.setEnabled(False)
        button.click()
        self.assertEqual(clicks, [1])

    def test_slot_receives_only_the_args_it_accepts(self):
        seen = []
        box = qtsim.QCheckBox("x")
        box.stateChanged.connect(lambda state: seen.append(state))
        box.toggled.connect(lambda: seen.append("toggled"))
        box.setChecked(True)
        self.assertEqual(seen, [qtsim.Qt.Checked, "toggled"])

    def test_radio_buttons_are_exclusive_in_a_group(self):
        window = qtsim.QWidget()
        a, b = qtsim.QRadioButton("A", window), qtsim.QRadioButton("B", window)
        group = qtsim.QButtonGroup(window)
        group.addButton(a)
        group.addButton(b)
        a.click()
        b.click()
        self.assertEqual((a.isChecked(), b.isChecked(), group.checkedButton()), (False, True, b))

    def test_timer_and_time(self):
        ticks = []
        timer = qtsim.QTimer()
        timer.timeout.connect(lambda: ticks.append(1))
        timer.start(1000)
        timer.timeout.emit()
        self.assertTrue(timer.isActive())
        self.assertEqual(ticks, [1])
        t = qtsim.QTime(23, 59, 59, 500).addMSecs(600)
        self.assertEqual(t.toString("hh:mm:ss.zzz"), "00:00:00.100")
        self.assertEqual(qtsim.QTime(13, 5, 0).toString("h:mm AP"), "1:05 PM")

    def test_line_edit_signals(self):
        texts = []
        edit = qtsim.QLineEdit()
        edit.textChanged.connect(texts.append)
        edit.setText("Bro")
        self.assertEqual((edit.text(), texts), ("Bro", ["Bro"]))


class CheckerCliTest(unittest.TestCase):
    def test_qtsim_importable_under_isolated_mode(self):
        work = tempfile.mkdtemp(prefix="cli_test_")
        prog = os.path.join(work, "prog.py")
        tests = os.path.join(work, "tests.json")
        with open(prog, "w", encoding="utf-8") as f:
            f.write("from qtsim import QLabel\nprint(QLabel('hi').text())\n")
        with open(tests, "w", encoding="utf-8") as f:
            json.dump([{"expect": ["hi"]}], f)
        proc = subprocess.run([sys.executable, "-I", str(ROOT / "app" / "py" / "checker.py"),
                               "--file", prog, "--tests", tests], capture_output=True, text=True, cwd=work)
        results = json.loads(proc.stdout)
        self.assertTrue(results[0]["passed"], results)


if __name__ == "__main__":
    unittest.main()
