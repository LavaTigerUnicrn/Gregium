# ![Gregium](https://github.com/user-attachments/assets/bf3c96d2-e1aa-4117-91cb-93d896145211)

[![PyPi](https://img.shields.io/badge/pypi-2.3.0-%233775A9?style=for-the-badge&logo=pypi&logoColor=white)](https://pypi.org/project/gregium)
[![Github](https://img.shields.io/badge/github-2.3.0.1-%23181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/LavaTigerUnicrn/Gregium)
[![License](https://img.shields.io/badge/license-MIT-%233DA639?style=for-the-badge&logo=opensourceinitiative&logoColor=white)](https://opensource.org/license/MIT)
[![Discord](https://img.shields.io/badge/discord-LTU-%235865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/SeKhDF4m5W)
[![Docs](https://img.shields.io/badge/docs-%232980B9?style=for-the-badge&logo=readthedocs&logoColor=white)](https://gregium.readthedocs.io/en/stable/)

> Completely remade and ready to fail when you need it most

## What is Gregium

Gregium is a library of prebuilt code for various functions

**Check the [docs](https://gregium.readthedocs.io/en/stable/) for more details on the modules of Gregium**

Please note that Gregium is always in development, large changes can come at any time *(although you can read the [changelog](changelog.md) for most changes)*

### Features

AI Helper functions for [Ollama](https://ollama.com/) and [HuggingFace](https://huggingface.co/) Large-Language-Modules (And base code for adding other online APIs such as Claude or GPT)

AI Helper functions for [Vosk](https://alphacephei.com/vosk/) and [Speech Recognition](https://pypi.org/project/SpeechRecognition/) (specifically google) Speech-To-Text

Prebuilt Queue for [Edge-TTS](https://pypi.org/project/edge-tts/) and [RVC-TTS](https://pypi.org/project/tts-with-rvc/) Text-To-Speech

Rendering in terminal

Terminal style commands in Python

HTTP protocol for custom servers

Easy colored (and uncolored) logging formatter

Prebuilt Server-Client system

Additional controls from terminal for both Windows & Linux

And more

## Quick Start

Install Command:

> pip install gregium

To run Gregium testing examples, simply use

> python -m gregium

For an interactive test through all the Gregium functions

## Requirements

Since Gregium does not install all modules when installing from pip (done to conserve space and shorten install time), modules may be missing for certain functions, you can use the automatic installer from the next section, or install them manually

> Different modules are used in different locations and, as such, it is usually best to wait to install a package until you know you need it (the gregium module will tell you)

Name              | Pip Name        | Note                                                |
---               |   ---           | ---                                                 |
Edge-TTS          |edge-tts         |Required for RVC TTS as well                         |
Ollama            |ollama           |Must install [ollama](ollama.com)                    |
Beautiful Soup    |beautifulsoup4   |                                                     |
Python Imaging Lib|pillow           |                                                     |
Pygame            |pygame-ce        |Standard pygame should work too                      |
Speech Recognition|SpeechRecognition|                                                     |
TTS with RVC      |tts_with_rvc     | Must have python <=3.12                             |
Requests          |requests         |                                                     |
DotEnv            |python-dotenv    |                                                     |
Vosk              |vosk             |Must install a [model](https://alphacephei.com/vosk/)|
PyAudio           |PyAudio          |Might need additional installation on Linux          |

## Version Conflicts / Missing Libraries

Gregium has an automatic version conflict resolver called "library_checker"

In the case where you get any issues with packages on Gregium, use

> python -m gregium --verify

To automatically check for libraries

***Some modules may require additional setup to install, such as PyAudio for Linux, so be careful with using the automatic installer***

**This will install *all* libraries even ones that aren't installed by default**

## Help

If you need help on anything, have ideas, or found any bugs with Gregium feel free to join the [Discord](https://discord.gg/SeKhDF4m5W) for assistance or submit an issue to the repository
