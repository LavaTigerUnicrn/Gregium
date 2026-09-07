gregium.vector
==============

Standard vectors for math

Vectors
~~~~~~~

.. code-block:: python3

    from gregium.vector import Vector2, Vector

    vec1: Vector = Vector2(5,5)
    vec2: Vector = Vector2(25,25)

    print(vec1 + vec2)
    print(vec1.magnitude())

    # There are many more functions and operations

.. note::

    When performing operations on Vectors, each value of the Vector will run on the same placed other one.

    If one is a Vector and another is a number (float/int), the operation will be applied on all values of the Vector.

    When performing operations on two Vectors, the shorter length Vector is used as the length of the new Vector, truncating as required.

    .. code-block:: python3

        >>> from gregium.vector import Vector
        >>> Vector(3,5) + 5
        Vector(8, 10)
        >>> Vector(3,5) + Vector(2,9)
        Vector(5, 14)
        >>> Vector(3,9) + Vector(5,5,5) # Higher dimensions ignored
        Vector(8, 14)

.. important::

    Vectors are strictly typed as an integer or float vector, but mixing them may result in issues with linting, if you have to use `Vector(3.,2.)` to ensure the linter knows it is a float

.. hint::

    Vector2, Vector3, and Vector4 are generators for a standard Vector, making them functionally the same

    .. code-block:: python3

        Vector(0,0) == Vector2(0,0)
        Vector(4,3,2) == Vector3(4,3,2)
        ...

API
~~~

.. autoclass:: gregium.vector.Vector
    :members:

    .. note::

        Only a 2D vector have the functions `as_polar`, `angle`, and `from_polar`

.. autofunction:: gregium.vector.Vector2
.. autofunction:: gregium.vector.Vector3
.. autofunction:: gregium.vector.Vector4