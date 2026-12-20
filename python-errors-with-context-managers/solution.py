from contextlib import contextmanager
class Recorder:
    """
    A context manager that records events in a list.

    __init__(self, log): store the list `log`.
    __enter__(self): append "enter" to the log and return self.
    __exit__(self, exc_type, exc_value, traceback):
        Append "exit" to the log. If an exception occurred
        (exc_type is not None), also append
        "error:" followed by the exception type's label
        (exc_type.__name__), for example "error:ValueError",
        AFTER "exit". Do not suppress the exception (return
        False).
    """

    def __init__(self, log):
        self.log = log

    def __enter__(self):
        self.log.append("enter")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        self.log.append("exit")
        if exc_type is not None:
            self.log.append(f"error:{exc_type.__name__}")
        return False



class SuppressAndRecord:
    """
    A context manager that suppresses one kind of exception.

    __init__(self, exception_type): store the type.
    __enter__(self): initialize an attribute `caught` to None
        and return self.
    __exit__(self, exc_type, exc_value, traceback):
        If an exception occurred and it is an instance of the
        stored type (use issubclass(exc_type, stored_type)),
        store the exception object in self.caught and return
        True (suppress it). Otherwise return False.
    """

    def __init__(self, exception_type):
        self.exception_type = exception_type

    def __enter__(self):
        self.caught = None
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None and issubclass(exc_type, self.exception_type):
            self.caught = exc_value
            return True
        return False


@contextmanager
def temporary_value(settings: dict, key, value):
    old = settings[key]
    settings[key] = value
    try:
        yield
    finally:
        settings[key] = old


def write_lines(path: str, lines: list) -> None:
    with open(path, "w") as f:
        for line in lines:
            f.write(line + "\n")


def read_lines(path: str) -> list:
    with open(path, "r") as f:
        return [line.rstrip("\n") for line in f]
