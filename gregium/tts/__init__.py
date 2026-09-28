"""
Text-To-Speech using Edge-TTS Servers
"""

import logging
import os
import threading
import time
from typing import Literal, TypeAlias

from edge_tts.communicate import Communicate
from pygame import mixer

from .voices import Voice

mixer.init()

logger = logging.getLogger(__name__)

_generate_num_value = 0
_prev_num: str = ""

State: TypeAlias = Literal[0, 1, 2, 3, 4]


def _generate_num() -> str:
    global _generate_num_value, _prev_num

    num = str(int(time.time() % 16777216))

    num_buf = num

    if num == _prev_num:

        _generate_num_value += 1

        num += f"_{_generate_num_value}"

    else:

        _generate_num_value = 0

    _prev_num = num_buf

    return num


class _QueueTicket:

    text: str
    "The text to speak"

    volume: int
    "The additional volume of the voice (%) this can be positive or negative"

    rate: int
    "The additional speed of the voice (%) this can be positive or negative"

    pitch: int
    "The additional pitch of the voice (Hz) this can be positive or negative"

    priority: int
    "The urgency of the audio to be played (lower will be played first)"

    timeout: float | None
    "How long until the generate ticket be canceled (Seconds)"

    timeout_epoch: float | None
    "The epoch time the generate request should be removed"

    ready: bool
    "If the ticket is ready to be played (file is generated)"

    path: str
    "The path to the file"

    cache: bool
    "Will store the file for future generate requests"

    state: State
    "The current state of the ticket 0: awaiting generate, 1: generating, 2: awaiting play, 3: playing, 4: complete"

    play:bool
    "If the ticket should be played upon completion"

    def __init__(
        self,
        text: str,
        path: str,
        cache: bool,
        volume: int = 0,
        rate: int = 0,
        pitch: int = 0,
        priority: int = 0,
        timeout: float | None = None,
        play: bool = True
    ):

        self.text = text
        self.volume = volume
        self.rate = rate
        self.pitch = pitch
        self.priority = priority
        self.timeout = timeout

        self.path = path
        self.cache = cache

        self.state = 0

        self.timeout_epoch = None
        if timeout is not None:
            self.timeout_epoch = timeout + time.time()

        self.play = play

    @property
    def expired(self) -> bool:
        "If the ticket is expired (timeout reached)"

        if self.timeout_epoch is None:
            return False
        return time.time() >= self.timeout_epoch

    def __str__(self):

        return f"Queue Ticket\n{self.text} ({self.state})\nVolume: {self.volume}, Rate: {self.rate}, Pitch: {self.pitch}\nPriority: {self.priority}, Timeout: {self.timeout}\nPath: {self.path} ({self.cache})\nPlay: {self.play}"

    def __repr__(self):

        return self.__str__()


class Queue:
    """
    A queue using Edge-TTS servers

    :param voice: The voice (shortname) for the AI to use (https://github.com/bytectlgo/edge-tts/blob/main/voice-list.md)
    :type voice: str
    """

    voice: Voice
    "The Edge-TTS voice to use"

    _stop: bool
    "The stopped state of the Queue"

    _generate_queue: dict[int, list[_QueueTicket]]
    _play_queue: dict[int, list[_QueueTicket]]

    playing: bool
    "If the Queue is currently playing audio"

    generating: bool
    "If the Queue is currently generating audio"

    def __init__(self, voice: Voice):

        self.voice = voice
        self._stop = False

        self._generate_queue = {}
        self._play_queue = {}

        self.playing = False
        self.generating = False

    def start(self):
        """
        Begins the threads for generating and playing audio

        Stop the queue and playback using `.stop()` or by ending the program (stopping main thread)
        """

        def gen_thread():

            while not self._stop:
                self.check_generate()
                time.sleep(0.1)

        def play_thread():

            while not self._stop:
                self.check_play()
                time.sleep(0.1)

        threading.Thread(target=gen_thread, daemon=True).start()
        threading.Thread(target=play_thread, daemon=True).start()

    def wait(self):
        """
        Pauses execution until both the play and generate thread are empty
        """

        while (
            len(self._generate_queue) > 0 or len(self._play_queue) > 0 or self.playing or self.generating
        ):

            time.sleep(0.1)

    def generate(
        self,
        text: str,
        volume: int = 0,
        rate: int = 0,
        pitch: int = 0,
        priority: int = 0,
        timeout: float | None = None,
        path: str | None = None,
        play: bool = True
    ) -> _QueueTicket:
        """
        :param text: The text to speak
        :type text: str
        :param volume: The additional volume of the voice (%) this can be positive or negative
        :type volume: int, optional
        :param rate: The additional speed of the voice (%) this can be positive or negative
        :type rate: int, optional
        :param pitch: The additional pitch of the voice (Hz) this can be positive or negative
        :type pitch: int, optional
        :param priority: The urgency of the audio to be played (lower will be played first)
        :type priority: int, optional
        :param timeout: How long until the ticket should be removed (Seconds)
        :type timeout: float, optional
        :param path: The path to store the file under /temp (or autogenerated value)

            If a path is specified, the file will not be deleted upon completion and will be reused every time the same path is referenced
            The path must end in .wav and cannot be part of a subdirectory (test.wav would be valid, but test/one.mp3 would not)
        :type path: str, optional
        :param play: If the generated audio should be played or saved upon completion (A path must be specified for this to be false)
        :type play: bool, optional

        :return: The ticket
        :rtype: _QueueTicket
        """

        # Verify play/path state
        if (not play) and path is None:
            raise ValueError("A path must be specified for play to be False")

        # Autogenerate path
        cache = True
        if path is None:
            path = f"output{_generate_num()}.wav"
            cache = False
        if "/" in path or ".wav" not in path or "\\" in path:
            raise ValueError(
                "Path must be the path to a .wav file and cannot be in subdirectories"
            )
        path = "./temp/" + path

        # Make ticket
        ticket: _QueueTicket = _QueueTicket(
            text, path, cache, volume, rate, pitch, priority, timeout, play
        )

        # Add ticket
        if priority not in self._generate_queue:
            self._generate_queue[priority] = []
        self._generate_queue[priority].append(ticket)

        logger.debug(f"Generate ticket added for TTS Message with content: {text}")

        return ticket

    def _generate(self, ticket: _QueueTicket):
        """
        Move the ticket to the play queue and generate the text
        """

        priority = ticket.priority

        # Update state
        ticket.state = 1
        self.generating = True

        # Add ticket
        # Only if play is True
        if ticket.play:
            if priority not in self._play_queue:
                self._play_queue[priority] = []
            self._play_queue[priority].append(ticket)

        # Clean queue
        self._generate_queue[priority].pop(0)

        if len(self._generate_queue[priority]) == 0:

            self._generate_queue.pop(priority)

        # Check if already exists
        if os.path.exists(ticket.path):

            self.generating = False

            ticket.state = 2

            return

        # Load values
        text = ticket.text
        rate = _sign(ticket.rate) + "%"
        volume = _sign(ticket.volume) + "%"
        pitch = _sign(ticket.pitch) + "Hz"

        logger.debug(f"Generating for TTS Message with content: {text} (At: {ticket.path})")

        Communicate(text, self.voice, rate=rate, volume=volume, pitch=pitch).save_sync(
            ticket.path
        )

        logger.debug(f"Generated TTS Message with content: {text} (At: {ticket.path})")

        # Update state
        self.generating = False
        ticket.state = 2

    def _play(self, ticket: _QueueTicket):
        """
        Play the ticket and then remove it
        """

        priority = ticket.priority
        self.playing = True

        # Update state
        ticket.state = 3

        # Clean queue
        self._play_queue[priority].pop(0)

        if len(self._play_queue[priority]) == 0:

            self._play_queue.pop(priority)

        logger.debug(f"Playing audio for TTS Message with content: {ticket.text}")

        # Load sound
        sound = mixer.Sound(ticket.path)
        sound.play()

        time.sleep(sound.get_length())

        logger.debug(
            f"Finished playing audio for TTS Message with content: {ticket.text}"
        )

        # Unload sound
        sound.stop()
        self.playing = False

        # Remove file
        if not ticket.cache:
            os.remove(ticket.path)

        # Update state
        ticket.state = 4

    def check_generate(self):
        """
        Checks for current tickets waiting to be generated and processes them accordingly
        """

        if len(self._generate_queue) == 0:

            return

        # Check lowest priority for first item
        ticket: _QueueTicket = self._generate_queue[min(self._generate_queue.keys())][0]

        if ticket.state == 0:

            self._generate(ticket)

    def check_play(self):
        """
        Checks for current tickets waiting to be play and processes them accordingly
        """

        if len(self._play_queue) == 0 or self.playing:

            return

        # Check lowest priority for first item
        ticket: _QueueTicket = self._play_queue[min(self._play_queue.keys())][0]

        if ticket.state == 2:

            self._play(ticket)

    def stop(self):
        """
        Attempts to stop the queue as soon as all current generation / playing has ended
        """
        self._stop = True

    def clear_temp(self):
        """
        Adds the temp directory and clears it of .wav files
        """

        if not os.path.exists("./temp"):
            os.mkdir("./temp")

        for file in os.listdir("./temp"):

            if file.endswith(".wav"):
                os.remove(f"./temp/{file}")


def _sign(value: int) -> str:
    """
    Adds a sign to the value
    """

    return ("-" if value < 0 else "+") + str(value)
