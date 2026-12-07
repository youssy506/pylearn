"""qtsim: a tiny, pure-Python stand-in for the parts of PyQt5 used in the Bro Code PyQt5 videos.

Why it exists: the browser (Pyodide) and the exercise checker can't open real windows, so GUI exercises
import these classes instead of PyQt5. Method names and signatures follow PyQt5, so the code you write is
the same code you'd write for real. To run it as a desktop app, replace

    from qtsim import QApplication, QMainWindow, QLabel, Qt, ...

with the real imports, e.g.

    from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
    from PyQt5.QtCore import Qt

What it does NOT do: draw anything, run an event loop (QApplication.exec_() returns immediately) or tick
timers on its own. Tests "click" buttons with button.click() and fire timers with timer.timeout.emit().
"""
import datetime
import inspect
import os
import re

__all__ = ["Qt", "Signal", "QApplication", "QWidget", "QMainWindow", "QLabel", "QPushButton", "QCheckBox",
           "QRadioButton", "QButtonGroup", "QLineEdit", "QVBoxLayout", "QHBoxLayout", "QGridLayout", "QFont",
           "QPixmap", "QIcon", "QTimer", "QTime", "QFontDatabase"]


class Qt:
    """Alignment flags and check states (same numeric values as PyQt5)."""
    AlignLeft = 0x0001
    AlignRight = 0x0002
    AlignHCenter = 0x0004
    AlignTop = 0x0020
    AlignBottom = 0x0040
    AlignVCenter = 0x0080
    AlignCenter = AlignHCenter | AlignVCenter
    Unchecked = 0
    PartiallyChecked = 1
    Checked = 2


_current_sender = [None]
_shown = []          # widgets whose show() was called (lets tests check that the window was shown)


def _max_args(slot, available):
    """Like PyQt5, call a slot with only as many signal arguments as it accepts
    (e.g. a toggled(bool) signal may be connected to def changed(self):)."""
    try:
        params = inspect.signature(slot).parameters.values()
    except (TypeError, ValueError):
        return available
    if any(p.kind == p.VAR_POSITIONAL for p in params):
        return available
    positional = [p for p in params if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]
    return min(available, len(positional))


class Signal:
    """A bound signal such as button.clicked: connect() slots, emit() calls them in order."""

    def __init__(self, owner=None):
        self._owner = owner
        self._slots = []

    def connect(self, slot):
        if not callable(slot):
            raise TypeError("connect() needs a function or method (without parentheses), "
                            f"not {type(slot).__name__}")
        self._slots.append(slot)

    def disconnect(self, slot=None):
        self._slots = [] if slot is None else [s for s in self._slots if s != slot]

    def emit(self, *args):
        previous = _current_sender[0]
        _current_sender[0] = self._owner
        try:
            for slot in list(self._slots):
                slot(*args[:_max_args(slot, len(args))])
        finally:
            _current_sender[0] = previous


class QApplication:
    _instance = None

    def __init__(self, argv):
        if not isinstance(argv, list):
            raise TypeError("QApplication(sys.argv) expects a list of strings")
        self.argv = argv
        QApplication._instance = self

    def exec_(self):
        return 0          # no real event loop in the simulator

    exec = exec_

    @staticmethod
    def instance():
        return QApplication._instance


class QFont:
    def __init__(self, family="", pointSize=-1):
        self._family, self._size, self._bold = family, pointSize, False

    def family(self):
        return self._family

    def pointSize(self):
        return self._size

    def setPointSize(self, size):
        self._size = size

    def setBold(self, bold):
        self._bold = bool(bold)

    def bold(self):
        return self._bold


class QPixmap:
    def __init__(self, path=""):
        self._path = path

    def path(self):          # not in PyQt5: lets tests see which file was loaded
        return self._path

    def isNull(self):
        return not self._path


class QIcon(QPixmap):
    pass


def _split_args(args, kwargs):
    """Many PyQt widgets accept (text, parent) or just (parent)."""
    text, parent = "", kwargs.get("parent")
    for a in args:
        if isinstance(a, QWidget):
            parent = a
        elif isinstance(a, str):
            text = a
    return text, parent


class QWidget:
    def __init__(self, parent=None):
        self._parent = parent
        self._children = []
        if isinstance(parent, QWidget):
            parent._children.append(self)
        self._geometry = (0, 0, 640, 480) if parent is None else (0, 0, 100, 30)
        self._title = ""
        self._icon = None
        self._style = ""
        self._name = ""
        self._layout = None
        self._visible = False
        self._enabled = True

    # geometry ---------------------------------------------------------
    def setGeometry(self, x, y, w, h):
        for v in (x, y, w, h):
            if not isinstance(v, int):
                raise TypeError(f"setGeometry() needs whole numbers (int), got {v!r}")
        self._geometry = (x, y, w, h)

    def move(self, x, y):
        self._geometry = (x, y) + self._geometry[2:]

    def resize(self, w, h):
        self._geometry = self._geometry[:2] + (w, h)

    def x(self):
        return self._geometry[0]

    def y(self):
        return self._geometry[1]

    def width(self):
        return self._geometry[2]

    def height(self):
        return self._geometry[3]

    # window -------------------------------------------------------------
    def setWindowTitle(self, title):
        self._title = title

    def windowTitle(self):
        return self._title

    def setWindowIcon(self, icon):
        self._icon = icon

    def windowIcon(self):
        return self._icon

    def show(self):
        self._visible = True
        _shown.append(self)

    def hide(self):
        self._visible = False

    def close(self):
        self._visible = False
        return True

    def isVisible(self):
        return self._visible

    # style, names, layout ---------------------------------------------
    def setStyleSheet(self, css):
        self._style = css

    def styleSheet(self):
        return self._style

    def setObjectName(self, name):
        self._name = name

    def objectName(self):
        return self._name

    def setLayout(self, layout):
        self._layout = layout
        layout._owner = self

    def layout(self):
        return self._layout

    def parent(self):
        return self._parent

    def setEnabled(self, enabled):
        self._enabled = bool(enabled)

    def setDisabled(self, disabled):
        self._enabled = not disabled

    def isEnabled(self):
        return self._enabled

    def sender(self):
        return _current_sender[0]


class QMainWindow(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._central = None

    def setCentralWidget(self, widget):
        self._central = widget

    def centralWidget(self):
        return self._central


class QLabel(QWidget):
    def __init__(self, *args, **kwargs):
        text, parent = _split_args(args, kwargs)
        super().__init__(parent)
        self._text = text
        self._font = None
        self._align = Qt.AlignLeft | Qt.AlignVCenter
        self._pixmap = None
        self._scaled = False

    def setText(self, text):
        self._text = str(text)

    def text(self):
        return self._text

    def clear(self):
        self._text = ""
        self._pixmap = None

    def setFont(self, font):
        self._font = font

    def font(self):
        return self._font

    def setAlignment(self, flags):
        self._align = flags

    def alignment(self):
        return self._align

    def setPixmap(self, pixmap):
        self._pixmap = pixmap

    def pixmap(self):
        return self._pixmap

    def setScaledContents(self, on):
        self._scaled = bool(on)

    def hasScaledContents(self):
        return self._scaled


class _AbstractButton(QWidget):
    def __init__(self, *args, **kwargs):
        text, parent = _split_args(args, kwargs)
        super().__init__(parent)
        self._text = text
        self._checked = False
        self.clicked = Signal(self)
        self.toggled = Signal(self)

    def setText(self, text):
        self._text = str(text)

    def text(self):
        return self._text

    def isChecked(self):
        return self._checked

    def click(self):
        """Simulate the user clicking (does nothing when disabled, like the real widget)."""
        if self._enabled:
            self._on_click()
            self.clicked.emit()

    def _on_click(self):
        pass


class QPushButton(_AbstractButton):
    pass


class QCheckBox(_AbstractButton):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.stateChanged = Signal(self)

    def setChecked(self, checked):
        checked = bool(checked)
        if checked != self._checked:
            self._checked = checked
            self.stateChanged.emit(Qt.Checked if checked else Qt.Unchecked)
            self.toggled.emit(checked)

    def checkState(self):
        return Qt.Checked if self._checked else Qt.Unchecked

    def _on_click(self):
        self.setChecked(not self._checked)


class QRadioButton(_AbstractButton):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._group = None

    def _exclusive_peers(self):
        if self._group is not None:
            return [b for b in self._group._buttons if b is not self]
        siblings = self._parent._children if isinstance(self._parent, QWidget) else []
        return [b for b in siblings if isinstance(b, QRadioButton) and b is not self and b._group is None]

    def setChecked(self, checked):
        checked = bool(checked)
        if checked == self._checked:
            return
        if checked:
            for peer in self._exclusive_peers():
                if peer._checked:
                    peer._checked = False
                    peer.toggled.emit(False)
        self._checked = checked
        self.toggled.emit(checked)

    def _on_click(self):
        self.setChecked(True)


class QButtonGroup:
    def __init__(self, parent=None):
        self._parent = parent
        self._buttons = []

    def addButton(self, button):
        button._group = self
        self._buttons.append(button)

    def buttons(self):
        return list(self._buttons)

    def checkedButton(self):
        return next((b for b in self._buttons if b.isChecked()), None)


class QLineEdit(QWidget):
    def __init__(self, *args, **kwargs):
        text, parent = _split_args(args, kwargs)
        super().__init__(parent)
        self._text = text
        self._placeholder = ""
        self.textChanged = Signal(self)
        self.returnPressed = Signal(self)

    def setText(self, text):
        self._text = str(text)
        self.textChanged.emit(self._text)

    def text(self):
        return self._text

    def clear(self):
        self.setText("")

    def setPlaceholderText(self, text):
        self._placeholder = text

    def placeholderText(self):
        return self._placeholder


class _Item:
    def __init__(self, widget=None, layout=None):
        self._w, self._l = widget, layout

    def widget(self):
        return self._w

    def layout(self):
        return self._l


class _BoxLayout:
    def __init__(self, parent=None):
        self._items = []
        self._owner = None
        if isinstance(parent, QWidget):
            parent.setLayout(self)

    def addWidget(self, widget, *args):
        if not isinstance(widget, QWidget):
            raise TypeError(f"addWidget() needs a widget, got {type(widget).__name__}")
        self._items.append(_Item(widget=widget))

    def addLayout(self, layout, *args):
        self._items.append(_Item(layout=layout))

    def count(self):
        return len(self._items)

    def itemAt(self, index):
        return self._items[index] if 0 <= index < len(self._items) else None

    def indexOf(self, widget):
        return next((i for i, it in enumerate(self._items) if it.widget() is widget), -1)


class QVBoxLayout(_BoxLayout):
    pass


class QHBoxLayout(_BoxLayout):
    pass


class QGridLayout(_BoxLayout):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._positions = []

    def addWidget(self, widget, row=0, column=0, rowSpan=1, columnSpan=1):
        super().addWidget(widget)
        self._positions.append((row, column, rowSpan, columnSpan))

    def getItemPosition(self, index):
        return self._positions[index]


class QTimer:
    def __init__(self, parent=None):
        self._interval = 0
        self._active = False
        self.timeout = Signal(self)

    def start(self, msec=None):
        if msec is not None:
            self._interval = msec
        self._active = True

    def stop(self):
        self._active = False

    def isActive(self):
        return self._active

    def interval(self):
        return self._interval

    def setInterval(self, msec):
        self._interval = msec


class QTime:
    _DAY = 24 * 60 * 60 * 1000

    def __init__(self, h=0, m=0, s=0, ms=0):
        self._ms = ((h * 60 + m) * 60 + s) * 1000 + ms

    @classmethod
    def _from_ms(cls, total):
        t = cls()
        t._ms = total % cls._DAY
        return t

    @classmethod
    def currentTime(cls):
        now = datetime.datetime.now()
        return cls(now.hour, now.minute, now.second, now.microsecond // 1000)

    def hour(self):
        return self._ms // 3_600_000

    def minute(self):
        return self._ms // 60_000 % 60

    def second(self):
        return self._ms // 1000 % 60

    def msec(self):
        return self._ms % 1000

    def addMSecs(self, ms):
        return QTime._from_ms(self._ms + ms)

    def addSecs(self, s):
        return QTime._from_ms(self._ms + s * 1000)

    def __eq__(self, other):
        return isinstance(other, QTime) and other._ms == self._ms

    def __repr__(self):
        return f"QTime({self.hour()}, {self.minute()}, {self.second()}, {self.msec()})"

    def toString(self, fmt="hh:mm:ss"):
        twelve = re.search(r"AP|ap|A|a", fmt) is not None
        h = self.hour()
        if twelve:
            h = h % 12 or 12
        ampm = "AM" if self.hour() < 12 else "PM"
        tokens = {"hh": f"{h:02}", "h": str(h), "mm": f"{self.minute():02}", "m": str(self.minute()),
                  "ss": f"{self.second():02}", "s": str(self.second()), "zzz": f"{self.msec():03}",
                  "z": str(self.msec()), "AP": ampm, "ap": ampm.lower(), "A": ampm, "a": ampm.lower()}
        return re.sub(r"hh|h|mm|m|ss|s|zzz|z|AP|ap|A|a", lambda mt: tokens[mt.group(0)], fmt)


class QFontDatabase:
    _families = []

    @staticmethod
    def addApplicationFont(path):
        if not os.path.exists(path):
            return -1
        QFontDatabase._families.append(os.path.splitext(os.path.basename(path))[0])
        return len(QFontDatabase._families) - 1

    @staticmethod
    def applicationFontFamilies(font_id):
        if 0 <= font_id < len(QFontDatabase._families):
            return [QFontDatabase._families[font_id]]
        return []
