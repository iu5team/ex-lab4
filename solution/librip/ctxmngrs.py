import contextlib
from datetime import datetime


@contextlib.contextmanager
def timer():
    start = datetime.now()
    yield
    delta = datetime.now() - start
    print(delta.seconds + (delta.microseconds / (10 ** 6)))
