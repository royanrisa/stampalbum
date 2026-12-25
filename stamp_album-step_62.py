# === Stage 62: Проверка типов ===
# Project: StampAlbum
import inspect
from functools import wraps


def type_check(*expected):
    """Runtime argument type-checking decorator.

    Wraps a public function so that, at call time, each positional and
    keyword argument is validated against the expected types declared in
    ``expected``.  ``expected`` is a sequence of (name, type) pairs.  When
    a mismatch is found the original exception is raised with an extended
    message; otherwise the wrapped function runs unchanged.
    """

    def decorator(func):
        signature = inspect.signature(func)
        expected = dict(expected)

        @wraps(func)
        def wrapper(*args, **kwargs):
            actual = {name: default for name, default in zip(signature.parameters, args)}
            actual.update(kwargs)
            for name, expected_type in expected.items():
                if name not in actual:
                    continue
                value = actual[name]
                if not isinstance(value, expected_type):
                    raise TypeError(
                        f"argument '{name}' of '{func.__name__}' expected "
                        f"'{expected_type.__name__}', got '{type(value).__name__}'"
                    )
            return func(*args, **kwargs)

        return wrapper

    return decorator
