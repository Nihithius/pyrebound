import atexit
import os
import sys

IS_WINDOWS = os.name == "nt"

if IS_WINDOWS:
    import msvcrt
else:
    import select 
    import termios


class InputHandler:

    def __init__(self):
        self.active = False
        self.foreD = None
        self.old_term = None

        if not IS_WINDOWS:
            if not sys.stdin.isatty():
                raise RuntimeError("stdin is not a terminal: run the game in real terminal ")
            self.foreD = sys.stdin.fileno()
        self.start_setup()

        # Safety net (restore terminal even is the program crashes)
        atexit.register(self.stop)


    # setup
    def start_setup(self):
        if self.active:
            return
        if not IS_WINDOWS:
            self.old_term = termios.tcgetattr(self.foreD)
            new = termios.tcgetattr(self.foreD)

            # index 3 = lflags: disable line buffering and echo.
            new[3] &= ~(termios.ICANON | termios.ECHO)
            new[6][termios.VMIN] = 1
            new[6][termios.VTIME] = 0
            termios.tcsetattr(self.foreD,termios.TCSADRAIN, new)

        self.active = True


    def stop(self):
        if not self.active:
            return 
        if not IS_WINDOWS and self.old_term is not None:
            termios.tcsetattr(self.foreD, termios.TCSADRAIN, self.old_term)
        self.active = False

    ''' context manager support '''
    def __enter__(self):
        self.start_setup()
        return self

    def __exit__(self, *exc):
        self.stop()
  
  # input
    def is_pending(self):
        # True if at least one key is waiting to be read
        if IS_WINDOWS:
            return msvcrt.kbhit()
        r, _, _ = select.select([self.foreD], [], [], 0)
        return bool(r)
 
    def get_key(self):
         # return one key (blocking if none pending or check is_pending() first)
        return self._get_key_windows() if IS_WINDOWS else self._get_key_posix()
 
    def get_keys(self):
         # return a list of all pending keys (empty list if none)
        keys = []
        while self.is_pending():
            keys.append(self.get_key())
        return keys
 
    def flush(self):
         # discard any pending keys
        self.get_keys()
 
    # FOR Windows
    _WIN_ARROWS = {"H": "UP", "P": "DOWN", "K": "LEFT", "M": "RIGHT"}
 
    def _get_key_windows(self):
        ch = msvcrt.getwch()
        if ch in ("\x00", "\xe0"):          # prefix for arrows / function keys
            return self._WIN_ARROWS.get(msvcrt.getwch(), "")
        if ch == "\x1b":
            return "ESC"
        if ch == "\x03":                    # Ctrl+C is not auto-raised by getwch
            raise KeyboardInterrupt
        return ch
 
    # FOR Linux / Mac
    _POSIX_ARROWS = {"A": "UP", "B": "DOWN", "C": "RIGHT", "D": "LEFT"}
 
    def _read_byte(self, timeout=None):
        """Read one byte from the foreD, or None on timeout."""
        if timeout is not None:
            r, _, _ = select.select([self.foreD], [], [], timeout)
            if not r:
                return None
        data = os.read(self.foreD, 1)
        return data.decode("utf-8", errors="ignore") if data else None
 
    def _get_key_posix(self):
        ch = self._read_byte()
        if ch is None:
            return ""
        if ch != "\x1b":
            return ch
        
        # ESC may be a lone Esc press or the start of an arrow-key sequence
        nxt = self._read_byte(timeout=0.02)
        if nxt not in ("[", "O"):
            return "ESC"
        code = self._read_byte(timeout=0.02)
        return self._POSIX_ARROWS.get(code, "")
 
 
if __name__ == "__main__":
    import time
    print("Press keys (arrows, letters). 'q' to quit.")
   
    with InputHandler() as inp:
        while True:
            for k in inp.get_keys():
                print("key:", repr(k), end="\r\n", flush=True)
                if k == "q":
                    sys.exit(0)
            time.sleep(0.03)
