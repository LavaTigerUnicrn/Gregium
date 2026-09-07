gregium.ascii_render
====================

Rendering to Terminal
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python3

    import gregium.ascii_render as render

    # Generate window
    window = render.display.set_mode(201,201)

    # my pfp
    image = render.image.load_web("https://avatars.githubusercontent.com/u/136033914?v=4")

    # Blit image to window
    window.blit(image,(0,0))

    # Write to stdout
    render.display.write(0.6) # 0.6 is about the ratio of a character width : height ratio
    render.display.flip()

API
~~~

.. autoclass:: gregium.ascii_render.display
    :members:

.. autoclass:: gregium.ascii_render.Surface
    :members:

.. autoclass:: gregium.ascii_render.image
    :members:

.. autoclass:: gregium.ascii_render.transform
    :members: