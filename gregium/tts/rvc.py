"""
Realtime voice conversion text-to-speech queue

Note that this is VERY slow on lower end devices and that initialization takes a long time
"""

import logging
import os

from ..verification import verify_exists
from . import Queue, _generate_num, _QueueTicket
from .voices import Voice

verify_exists("tts_with_rvc", "tts_with_rvc")

import tts_with_rvc

logger = logging.getLogger(__name__)


class _RVCQueueTicket(_QueueTicket):

    index_rate: float
    "Pitch change (transpose) for RVC in semitones"

    resample_sr: int = 0
    "Sample rate to resample audio to. 0 means no resampling"

    rms_mix_rate: float
    "Volume envelope scaling (0-1). Lower values mimic original volume"

    protect: float = 0.33
    "Protection for voiceless consonants and breaths (0-1). Lower values increase protection. 0.5 disables"

    rvc_pitch: int
    "Pitch change (transpose) for RVC in semitones"

    filter_radius: int
    "Median filter radius for pitch results. Values >=3 reduce breathiness"

    file: str
    "The file name without the ./temp/ directory included"

    def __init__(
        self,
        text: str,
        path: str,
        cache: bool,
        volume: int = 0,
        rate: int = 0,
        pitch: int = 0,
        index_rate: float = 0.75,
        resample_sr: int = 0,
        rms_mix_rate: float = 0.5,
        protect: float = 0.33,
        rvc_pitch: int = 0,
        filter_radius: int = 3,
        priority: int = 0,
        timeout: float | None = None,
        file: str = "",
        play: bool = True
    ):

        self.index_rate = index_rate
        self.resample_sr = resample_sr
        self.protect = protect
        self.rvc_pitch = rvc_pitch
        self.filter_radius = filter_radius
        self.rms_mix_rate = rms_mix_rate

        self.file = file

        super().__init__(text, path, cache, volume, rate, pitch, priority, timeout, play)

    def __str__(self):

        return f"Queue Ticket\n{self.text} ({self.state})\nVolume: {self.volume}, Rate: {self.rate}, Pitch: {self.pitch}\nRVC Pitch: {self.rvc_pitch}, Filter Radius {self.filter_radius}, Resample SR: {self.resample_sr}, Protect: {self.protect}, RMS Mix Rate: {self.rms_mix_rate}\nPriority: {self.priority}, Timeout: {self.timeout}\nPath: {self.path} ({self.cache})\nPlay: {self.play}"

    def __repr__(self):

        return self.__str__()


class RVCQueue(Queue):
    """
    A queue using Edge-TTS servers with RVC
    
    :param voice: The voice (shortname) for the AI to use (https://github.com/bytectlgo/edge-tts/blob/main/voice-list.md)
    :type voice: str
    :param pth_path: The path to the .pth file
    :type pth_path: str
    :param index_path: The path to the .index file
    :type index_path: str, optional
    """

    pth_path: str
    "The path to the .pth file"

    index_path: str
    "The path to the .index file"

    generator: tts_with_rvc.TTS_RVC
    "The generator for RVC"

    _generate_queue: dict[int, list[_RVCQueueTicket]]
    _play_queue: dict[int, list[_RVCQueueTicket]]

    def __init__(self, voice: Voice, pth_path: str, index_path: str = ""):
        super().__init__(voice)

        self.pth_path = pth_path
        self.index_path = index_path

        self.generator = tts_with_rvc.TTS_RVC(
            pth_path, voice=voice, index_path=index_path
        )

    def generate(
        self,
        text: str,
        rvc_pitch: int = 0,
        rate: int = 0,
        volume: int = 0,
        pitch: int = 0,
        index_rate: float = 0.75,
        resample_sr: int = 0,
        rms_mix_rate: float = 0.5,
        protect: float = 0.33,
        filter_radius: int = 3,
        priority: int = 0,
        timeout: float | None = None,
        path: str | None = None,
        play: bool = True
    ) -> _RVCQueueTicket:
        """
        Generates speech from text using Edge TTS and converts it using RVC.

        :param text: The text to synthesize.
        :type text: str
        :param rvc_pitch: Pitch change (transpose) for RVC in semitones. Defaults to 0.
        :type rvc_pitch: int, optional
        :param rate: Speed adjustment for Edge TTS in percentage (+-). Defaults to 0.
        :type rate: int, optional
        :param volume: Volume adjustment for Edge TTS in percentage (+-). Defaults to 0.
        :type volume: int, optional
        :param pitch: Pitch adjustment for Edge TTS in Hz (+-). Defaults to 0.
        :type pitch: int, optional
        :param index_rate: Contribution of the RVC index file (0 to 1). Defaults to 0.75.
        :type index_rate: float, optional
        :param resample_sr: Sample rate to resample audio to. 0 means no resampling. Defaults to 0.
        :type resample_sr: int, optional
        :param rms_mix_rate: Volume envelope scaling (0-1). Lower values mimic original volume. Defaults to 0.5.
        :type rms_mix_rate: int, optional
        :param protect: Protection for voiceless consonants and breaths (0-1). Lower values increase protection. 0.5 disables. Defaults to 0.33.
        :type protect: float, optional
        :param filter_radius: Median filter radius for pitch results. Values >=3 reduce breathiness
        :type filter_radius: int, optional
        :param priority: The urgency of the audio to be played (lower will be played first)
        :type priority: int, optional
        :param timeout: How long until the generate request should be canceled (Seconds)
        :type timeout: int, optional
        :param path: The path to store the file under /temp (or autogenerated value)
        :param play: If the generated audio should be played or saved upon completion (A path must be specified for this to be false)
        :type play: bool, optional

            If a path is specified, the file will not be deleted upon completion and will be reused every time the same path is referenced
            The path must end in .wav and cannot be part of a subdirectory (test.wav would be valid, but test/one.mp3 would not)
        :type path: str, optional

        :return: The ticket
        :rtype: _RVCQueueTicket
        """

        # Autogenerate path
        cache = True
        if path is None:
            path = f"output{_generate_num()}.wav"
            cache = False
        if "/" in path or ".wav" not in path or "\\" in path:
            raise ValueError(
                "Path must be the path to a .wav file and cannot be in subdirectories"
            )
        file = path
        path = "./temp/" + path

        # Make ticket
        ticket: _RVCQueueTicket = _RVCQueueTicket(
            text,
            path,
            cache,
            volume,
            rate,
            pitch,
            index_rate,
            resample_sr,
            rms_mix_rate,
            protect,
            rvc_pitch,
            filter_radius,
            priority,
            timeout,
            file,
            play
        )

        # Add ticket
        if priority not in self._generate_queue:
            self._generate_queue[priority] = []
        self._generate_queue[priority].append(ticket)

        logger.debug(f"Generate ticket added for TTS Message with content: {text}")

        return ticket

    def _generate(self, ticket: _RVCQueueTicket):
        """
        Move the ticket to the play queue and generate the text
        """

        priority = ticket.priority
        self.generating = True

        # Update state
        ticket.state = 1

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

            ticket.state = 2

            return

        # Load values
        text = ticket.text
        rate = ticket.rate
        volume = ticket.volume
        pitch = ticket.pitch
        file = ticket.file
        index_rate = ticket.index_rate
        filter_radius = ticket.filter_radius
        resample_sr = ticket.resample_sr
        rms_mix_rate = ticket.rms_mix_rate
        protect = ticket.protect

        logger.debug(f"Generating for TTS Message with content: {text}")

        self.generator(
            text,
            ticket.rvc_pitch,
            tts_rate=rate,
            tts_volume=volume,
            tts_pitch=pitch,
            output_filename=file,
            index_rate=index_rate,
            filter_radius=filter_radius,
            resample_sr=resample_sr,
            rms_mix_rate=rms_mix_rate,
            protect=protect,
        )

        logger.debug(f"Generated TTS Message with content: {text}")

        # Update state
        self.generating = False
        ticket.state = 2