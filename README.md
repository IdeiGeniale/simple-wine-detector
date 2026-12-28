# simple-wine-detector
A simple Wine detector that detects whether Wine is installed, and if it is, location, version, prefix and prefix architecture!

## How to use
Simply just download the AppImage (run ``` chmod +x simple-wine-detector-1.0-x86_64.AppImage ``` to make it executable) and run!

## Compiling this project
To compile the project yourself, you need:
- Python itself (recommended 3.11 or later)
- Tkinter and other libraries (all libs that this project uses are present in standard Python installs.)
- venv (for compiling on Linux)
If Tkinter or venv aren't present for you on Linux, run:
```
sudo apt install python3-tk python3-venv
```

**How to compile it yourself on Windows, macOS and Linux (run these commands in the same directory where the source python file is located)**:

Windows:
``` 
pip install pyinstaller
pyinstaller --onefile --windowed simple-wine-detector.py
```
(the Windows output is in /dist/simple-wine-detector.exe)

macOS:
```
python3 -m pip install pyinstaller
pyinstaller --onedir --windowed simple-wine-detector.py
```
(the macOS output is in /dist/simple-wine-detector.app)

Linux (executable):
```
python3 -m venv .venv && source .venv/bin/activate && pip install pyinstaller && pyinstaller --clean --noconfirm --onedir --windowed simple-wine-detector.py
```
(the Linux output is in /dist/simple-wine-detector)

Linux (AppImage, optional (you NEED to have appimagetool in the directory that you're compiling the source in):
```
mkdir -p SimpleWineDetector.AppDir/usr/bin && cp -r dist/simple-wine-detector SimpleWineDetector.AppDir/usr/bin/ && printf '#!/bin/bash\nHERE="$(dirname "$(readlink -f "$0")")"\nexec "$HERE/usr/bin/simple-wine-detector/simple-wine-detector" "$@"\n' > SimpleWineDetector.AppDir/AppRun && chmod +x SimpleWineDetector.AppDir/AppRun && printf '[Desktop Entry]\nName=Simple Wine Detector\nExec=simple-wine-detector\nIcon=simple-wine-detector\nType=Application\nCategories=Utility;\nTerminal=false\n' > SimpleWineDetector.AppDir/simple-wine-detector.desktop && chmod +x appimagetool-x86_64.AppImage && ./appimagetool-x86_64.AppImage SimpleWineDetector.AppDir SimpleWineDetector-x86_64.AppImage && chmod +x SimpleWineDetector-x86_64.AppImage
```
(the Linux output is in the directory where the source is)

## Licensing
This program is licensed under the GNU General Public License, which allows you to copy, inspect, change and redistribute my code, but you will need to credit me, but you will need to redistribute it with the same license, and you aren't allowed to add extra restrictions (like NDAs). I am also not legally responsible for anyone that gets infected by a third-party's modified version of my code. You also need to keep the license text and copyright notices present.

