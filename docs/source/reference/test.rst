gregium.test
============

Making tests
~~~~~~~~~~~~

To make tests, first define each using the `test` decorator

Then `begin_tests()`, run each test function (any number of times) and `complete_tests()` to see the output

Test completion
^^^^^^^^^^^^^^^

.. code-block:: python3

    from gregium.test import test, begin_tests, complete_tests

    @test
    def test1(a: int):

        return a + 3

    # Make sure to wrap all tests in begin_tests and end_tests
    begin_tests()
    test1(5)
    complete_tests()

Test value
^^^^^^^^^^

.. code-block:: python3

    from gregium.test import test, begin_tests, complete_tests

    @test(output = 8)
    def test1(a: int):

        return a + 3

    # Make sure to wrap all tests in begin_tests and end_tests
    begin_tests()
    test1(5)
    complete_tests()

Test by function
^^^^^^^^^^^^^^^^

.. code-block:: python3

    from gregium.test import test, begin_tests, complete_tests

    @test(output = lambda x : x > 5 and x < 10)
    def test1(a: int):

        return a + 3

    # Make sure to wrap all tests in begin_tests and end_tests
    begin_tests()
    test1(5)
    complete_tests()

.. hint::

    All individual tests will be logged using logging for starting (debug), ending (info), or exiting with exception (exception)

API
~~~

.. py:function:: test(output)

    A decorator for any function to make it into a working test

    :param output: A function to verify the output of the function or a literal
    :type output: int, optional
    :return: The function represented as a test
    :rtype: Callable[...,TestCheckout]

.. automodule:: gregium.test
    :members: