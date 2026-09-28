"""
A method of speech-to-text on the microphone using online tools (google stt)
"""

import importlib.util
import logging
import sys

from ..verification import verify_exists

logger = logging.getLogger(__name__)

verify_exists("speech_recognition", "SpeechRecognition")
if sys.platform.startswith("linux") and importlib.util.find_spec("pyaudio") is None:
    logger.warning(
        "Missing module PyAudio, this module requires extra installation for Linux machines, see https://pypi.org/project/PyAudio/"
    )
else:
    verify_exists("pyaudio","PyAudio")

import speech_recognition as sr

recognizer = sr.Recognizer()


def adjust(duration: float = 1) -> None:
    """
    Adjusts current ambient noise level

    :param duration: The max amount of time to adjust in sections (must be at least 0.5s)
    :type duration: float, optional
    """

    with sr.Microphone() as source:
        logger.debug(f"Adjusting noise level duration: {duration}")
        recognizer.adjust_for_ambient_noise(source, duration=duration)
        logger.debug("Adjusted noise level")


def get() -> str:
    """
    Runs Speech-To-Text using Google STT

    If an error happens, will return a blank string
    """
    try:
        with sr.Microphone() as source:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio)
            return text
    except Exception:
        logger.exception("Error whilst recognizing speech")
    return ""

def get_safe() -> str:
    """
    Runs Speech-To-Text using Google STT
    
    If an error happens, it will repeat attempting to get audio until valid audio is found
    """

    text = ""
    while text == "":
        try:
            with sr.Microphone() as source:
                audio = recognizer.listen(source)
                text = recognizer.recognize_google(audio)
                return text
        except sr.exceptions.UnknownValueError:
            pass
    return text