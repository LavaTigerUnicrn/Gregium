gregium.ghttp
=============

.. toctree::
    :caption: Submodules
    :maxdepth: 1

    connector
    decoder

HTTP Server
~~~~~~~~~~~

.. code-block:: python3

    from gregium.ghttp import Server as BaseServer
    from gregium.ghttp.connector import HTTPReturn, Returns


    # Used to define custom methods
    class Server(BaseServer):

        def GET(self, redirect: str) -> HTTPReturn:

            return Returns.file("test.html") # You must have a file named "test.html"

    server = Server(8080)

    # Now you can see it by going to localhost:8080 on a web browser
    server.serve()

API
~~~

.. important::

    HTTPResponse refers to a response from the *client* side,

    HTTPReturn refers to a response from the *server* side (this is the one that the code creates)

.. note::

    The `Returns` class (found in the connector module) has a ton of stubs for common return types

.. automodule:: gregium.ghttp
    :members: