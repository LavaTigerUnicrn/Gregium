gregium.tts
===========

.. toctree::
    :caption: Submodules
    :maxdepth: 1

    rvc

Making a Queue
~~~~~~~~~~~~~~

.. code-block:: python3

    from gregium.tts import Queue

    queue = Queue("en-US-AvaMultilingualNeural")

    queue.start() # Start queues

    queue.generate("Hello, World!")
    queue.generate("Github")
    queue.generate("Palindrome")

    queue.wait() # Wait for completion

    queue.stop()

API
~~~

.. warning::

    Edge-TTS works only when internet is enabled due to its reliance on the Microsoft Edge servers

.. automodule:: gregium.tts
    :members: