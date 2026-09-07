import logging
import time
from collections.abc import Callable
from typing import Any, TypeVar, overload

logger = logging.getLogger(__name__)

T = TypeVar("T")


class TestCheckout:
    """
    The stored value of the test completion
    """

    _output: Any
    _error: bool
    _name: str
    _args: tuple[Any]
    _kwargs: dict[str, Any]
    _correct_output: bool
    _locked: bool = False
    _checked: bool
    _end_time: float
    _elapsed: float
    _elapsed_start: float

    @property
    def output(self) -> Any:
        "The output of the function"
        return self._output

    @property
    def error(self) -> bool:
        "If the function had an exception while running (If this is the case the output will be None)"
        return self._error

    @property
    def name(self) -> str:
        "The function name"
        return self._name

    @property
    def correct_output(self) -> bool:
        "A value for if the output was the same as the specified output on test creation (defaults to True)"
        return self._correct_output

    @property
    def args(self) -> tuple[Any]:
        "The arguments on the function call"
        return self._args

    @property
    def kwargs(self) -> dict[str, Any]:
        "The keyword arguments on the function call"
        return self._kwargs

    @property
    def checked(self) -> bool:
        "If the output was checked by the one specified upon creation"
        return self._checked

    @property
    def end_time(self) -> float:
        "The epoch time that the test ended"
        return self._end_time

    @property
    def elapsed(self) -> float:
        "The time the test took in seconds"
        return self._elapsed

    @property
    def elapsed_start(self) -> float:
        "The time from the test completing to the tests starting starting in seconds"
        return self._elapsed_start

    def __init__(
        self,
        name: str,
        args: tuple[Any],
        kwargs: dict[str, Any],
        output: Any,
        error: bool = False,
        correct_output: bool = True,
        checked: bool = False,
    ):

        self._name = name
        self._args = args
        self._kwargs = kwargs
        self._output = output
        self._error = error
        self._correct_output = correct_output
        self._checked = checked

        # Calculate time
        self._end_time = time.time()
        self._elapsed = self._end_time - curr_start_time
        self._elapsed_start = self._end_time - start_time

        # Lock checkout to prevent value changes
        self._locked = True

    def _format_call(self) -> str:

        # Format arguments
        formatted_args = ""

        for arg in self._args:

            formatted_args += f"{arg!r}, "

        for kwarg, kwarg_value in self._kwargs.items():

            formatted_args += f"{kwarg} = {kwarg_value!r}, "

        # Remove last comma and space
        formatted_args = formatted_args[:-2]

        return f"{self._name}({formatted_args}) -> {self._output!r} | {self._elapsed:.4}s"

    def __str__(self):

        if self._error:
            return f"\x1b[31m[Exception]   \x1b[0m {self._format_call()}"

        if not self._correct_output:

            return f"\x1b[33m[Wrong Output]\x1b[0m {self._format_call()}"

        if self._checked:
            return f"\x1b[32m[Success]     \x1b[0m {self._format_call()}"

        return f"\x1b[34m[Unchecked]   \x1b[0m {self._format_call()}"

    def __setattr__(self, name: str, value: Any) -> None:

        if self._locked:
            raise ValueError("Checkout is locked")

        super().__setattr__(name, value)


@overload
def test(*, output: Callable[..., bool] | Any = lambda _: True) -> Callable[...,Callable[...,TestCheckout]]:
    """
    A decorator for defining tests

    :param output: A function to verify the output of the function or a literal
    :type output: Callable|Any, Optional

    .. code-block:: python

        from gregium.test import test, begin_tests, complete_tests

        @test(output = 5)
        def func1():

            return 5

        begin_tests()
        func1()
        complete_tests()
    """


@overload
def test(func: Callable[..., object], /) -> Callable[..., TestCheckout]:
    """
    A decorator for defining tests

    .. code-block:: python

        from gregium.test import test, begin_tests, complete_tests

        @test
        def func1():

            return 5

        begin_tests()
        func1()
        complete_tests()
    """


def _test_gen(output: Callable = lambda x: True, checked: bool = False):

    def test_gen_inner(func: Callable[..., T]) -> Callable[..., TestCheckout]:

        def inner(*args, **kwargs) -> TestCheckout:

            global curr_start_time

            name = func.__name__

            logger.info(f"Running test: {name}")

            out = None
            try:

                curr_start_time = time.time()

                out = func(*args, **kwargs)

                checkout = TestCheckout(
                    name, args, kwargs, out, False, output(out), checked
                )

                _store_test(checkout)

                logger.info(f"Completed Test: {name}")

                return checkout

            # Finish with error
            except Exception:

                logger.exception(f"Error during test: {name}")

                checkout = TestCheckout(name, args, kwargs, None, True, False, checked)

                _store_test(checkout)

                return checkout

        return inner

    return test_gen_inner


_default_output = lambda x: True


def test(*args, **kwargs):

    if len(args) == 0:

        output: Callable = _default_output
        if "output" in kwargs:
            _output: Callable | str = kwargs["output"]

            if not callable(_output):

                output = lambda x: _output == x

            else:

                output = _output

        return _test_gen(output=output, checked=True)

    else:

        return _test_gen()(args[0])


def _store_test(checkout: TestCheckout):

    if test_buffer is None:

        raise ValueError("Call `begin_tests` to start tests")

    test_buffer.append(checkout)


test_buffer: list | None = None
curr_start_time = 0
start_time = 0

def begin_tests():
    """
    Creates a new test buffer to store test checkouts
    """

    global test_buffer, start_time

    test_buffer = []

    start_time = time.time()

def complete_tests():
    """
    Prints out all info for the tests that ran
    """

    end_time = time.time()

    print(f"Tests Complete\n------------\n{(end_time - start_time):.4}s")

    if test_buffer is None:

        raise ValueError("Tests not started. Call `begin_tests` to start tests")

    for checkout in test_buffer:

        print(checkout)
