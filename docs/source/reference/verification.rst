gregium.verification
====================

Library Verification
~~~~~~~~~~~~~~~~~~~~

On Import
^^^^^^^^^

.. code-block:: python3

    # (Example libraries)

    from gregium.verification import verify_exists

    verify_exists("pygame","pygame-ce") # Check for pygame
    verify_exists("pyglet","pyglet==2.1.8") # Check for pyglet 2.1.8

    import pygame

    ...

Install by User
^^^^^^^^^^^^^^^

.. code-block:: python3

    # (Example libraries)

    from gregium.verification import check_all

    check_all(["pygame-ce","pyglet==2.1.8"])

API
~~~

.. automodule:: gregium.verification
    :members: