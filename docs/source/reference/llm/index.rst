gregium.llm
===========

.. toctree::
    :caption: Submodules
    :maxdepth: 1

    hf
    ollama
    ai_tools
    tool_loader

.. note::

    When making custom ChatBots use this as a base

Using a ChatBot
~~~~~~~~~~~~~~~

.. code-block:: python3

    from gregium.llm import ChatBot

    bot = ChatBot() # The base ChatBot has no function and thus cannot be instantiated, instead you would have to use ChatBotOllama or HFChatBot

    bot.tell("Always respond with \"Potato\"")

    print(bot.chat("Hello!"))

API
~~~

.. automodule:: gregium.llm
    :members: