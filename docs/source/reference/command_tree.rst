gregium.command_tree
====================

Making a Command Tree
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python3

    from gregium.command_tree import CommandTree

    def test(a:int) -> int:

        return a + 3

    tree = CommandTree()
    tree.add_command(test)

    # Use user input for command
    print(tree(input()))

API
~~~

A module with an interactive command-line like parser

.. autoclass:: gregium.command_tree.CommandTree
    :members:

    .. warning::

        When compiling a python program, it loses information on annotations and docs, meaning the 'help' command may work incorrectly or stop working outright
    
    .. automethod:: __call__