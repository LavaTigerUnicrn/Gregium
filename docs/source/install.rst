Installation
============

Gregium must be installed using pip::

    python3 -m pip install --upgrade gregium

.. note::
    
    Gregium should support python versions at least 3.9+ (and may support older versions too), but is primarily tested on 3.12, some modules may have unexpected behavior on different versions, or require specific library installations

Gregium automatically will install some dependencies, but not all are installed due to size. To fix this issue you can either run::

    python3 -m gregium --verify

Which will scan for all missing libraries that don't come pre-installed

Alternatively, whenever a module attempts to import a library that might not exist, it will check and inform the user if it is missing

Requirements
~~~~~~~~~~~~

Since Gregium does not install all modules when installing from pip (done to conserve space and shorten install time), modules may be missing for certain functions, you can use the automatic installer from the next section, or install them manually

| Different modules are used in different locations and, as such, it is usually best to wait to install a package until you know you need it (the gregium module will tell you)

================== ================= ======================================================
Name               Pip Name          Note 
================== ================= ======================================================
Edge-TTS           edge-tts          Required for RVC TTS as well                         
Ollama             ollama            Must install [ollama](ollama.com)                    
Beautiful Soup     beautifulsoup4                                                         
Python Imaging Lib pillow                                                                 
Pygame             pygame-ce         Standard pygame should work too                      
Speech Recognition SpeechRecognition                                                      
TTS with RVC       tts_with_rvc       Must have python <=3.12                             
Requests           requests                                                               
DotEnv             python-dotenv                                                          
Vosk               vosk              Must install a [model](https://alphacephei.com/vosk/)
PyAudio            PyAudio           Might need additional installation on Linux          
================== ================= ======================================================