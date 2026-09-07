gregium.server
==============

Making a Simple Server
~~~~~~~~~~~~~~~~~~~~~~

server.py
^^^^^^^^^

.. code-block:: python3

    from gregium.server import Server

    server = Server(8080)

    # Runs a single time on instantiating client
    def START(self:Server,client:ClientInst):
        client.data = "HELLO!" # Data can be set at any time and will be the parameter in RUN
        # Generally data should be in an instantiated class or object
    server.START = START

    # Runs constantly
    @server.event
    def RUN(self:Server,client:ClientInst,data:str): # Note that data type is known to be a string from the START function
        print(client.recv())
        client.send(data.encode('utf-8')) # Will send "HELLO!"

client.py
^^^^^^^^^

.. code-block:: python3

    from gregium.server import Client, HOST_ADDRESS

    client = Client(8080, HOST_ADDRESS)

    client.connect()

    client.send(b"hi server!")

    print(client.recv().decode("utf-8")) # Will return back HELLO!

    client.disconnect()

.. warning::

    HOST_ADDRESS will only match the server if it is on the same device; it is best to find a fixed machine IP of the device to use on the same network if you are using it across devices.

API
~~~

.. automodule:: gregium.server
    :members: