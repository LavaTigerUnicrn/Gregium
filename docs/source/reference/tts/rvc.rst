gregium.tts.rvc
===============

Making a Queue
~~~~~~~~~~~~~~

RVC queues have almost the same syntax but requires a pth file (and optional index file)

.. code-block:: python3

    from gregium.tts.rvc import RVCQueue

    queue = RVCQueue("en-US-AvaMultilingualNeural","path/to/file.pth","path/to/file.index")

    queue.start() # Start queues

    queue.generate("Hello, World!")
    queue.generate("Github")
    queue.generate("Palindrome")

    queue.wait() # Wait for completion

    queue.stop()
    
API
~~~

.. important::

    The `tts_with_rvc <https://pypi.org/project/tts-with-rvc/>`_ module only supports python below 3.13

.. hint::

    See the base Queue class for additional functions like .start and .stop for Queues

.. automodule:: gregium.tts.rvc
    :members: