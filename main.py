from gregium.tts import Queue
import logging

logging.basicConfig(level=0)

q = Queue("en-US-EmmaMultilingualNeural")

q.start()

q.clear_temp()

q.generate("Hello, world",play=False,path="cheese.wav")

q.wait()