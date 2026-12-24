Random Beethoven
================


Voraussetzungen
---------------
Python3 mit dem NumPy Modul (womöglich schon vorinstalliert)
Siehe: 
Python3: https://www.python.org/downloads/
NumPy: https://numpy.org/install/


Beschreibung
------------
Es wird ein Beethoven durch Pseudozufall generiert. Als Vorlage dient das berühmte Gemälde von Joseph Karl Stieler (Siehe Beethoven_small.jpeg).

Du kannst bei jeder Ausführung des Programms den Seed setzen und damit das Aussehen deines Random Beethoven deterministisch festlegen.
Das macht den Beethoven einzigartig und zu DEINEM Beethoven.
Beachte: 
    Unterschiedliche Seeds haben wenig Einfluss, wie der Beethoven im Großen und Ganzen am Ende aussehen wird. 
    Verschiedene Seeds haben eher einen Einfluss auf kleine Details.

Es gibt drei Verfahren, aus denen du wählen kannst, um einen Random Beethoven zu generieren:

1. Übermalen durch zufällig platzierte Quadrate
    Quadrate mit zufälliger Größe und Farbe werden auf zufällige Positionen auf der Leinwand platziert.
    Dabei übermalt ein Quadrat alles, was vorher auf der Leinwand war.
    Falls ein solches Quadrat das Gemälde "verbessert", wird es akzeptiert.
    Das wird ganz oft wiederholt.
    Beethovens, die nach diesem Verfahren generiert worden sind, sehen rau und abstrakt aus.

2. Übermalen durch zufällig platzierte Pixel
    Pixel mit zufälliger Farbe werden auf zufällige Positionen auf der Leinwand platziert.
    Dabei übermalt ein Pixel den vorherigen Pixel an der Position.
    Falls ein solcher Pixel das Gemälde "verbessert", wird er akzeptiert.
    Das wird ganz oft wiederholt.
    Beethovens, die nach diesem Verfahren generiert worden sind, ähneln dem Original von Joseph Karl Stieler, aber mit etwas "Rauschen".

3. Überlappen durch zufällig platzierte Quadrate
    Quadrate mit zufälliger Größe und Farbe werden auf zufällige Positionen auf der Leinwand platziert.
    Dabei vermischt sich die Farbe des Quadrats mit allem, was vorher auf der Leinwand war.
    Falls ein solches Quadrat das Gemälde "verbessert", wird es akzeptiert.
    Das wird ganz oft wiederholt.
    Beethovens, die nach diesem Verfahren generiert worden sind, sehen grau und weich aus.


Einrichtung und Ausführung des Programms
----------------------------------------
- Oben bei "<> Code" auswählen: "Download ZIP".
- Im Verzeichnis deiner Wahl entpacken und im Terminal in das entsprechende Projektverzeichnis navigieren.
    (Nutzte "cd" und "ls" im Terminal oder Rechtsklick auf das Verzeichnis und wähle "Im Terminal öffnen" aus)
- Im Terminal eingeben:

    python3 main.py

- Weiter den Anweisungen im Terminal folgen.


Materialisierung der Ausgabe
----------------------------
Sobald du einen random Beethoven generiert hast, ist es dir überlassen, ob und in welcher Form du ihn ausdruckst.
Mein Geschenk an dich ist das Gedankengut dieses Projekts.
Du darfst auch mit sämtlichen Dateien dieses Projekts machen, was du willst. 


Troubleshooting
---------------
Bei Problemen melde dich gerne bei Albert.


Keine Nutzung von KI
--------------------
Jeglicher Code dieses Projekts wurde ohne Hilfe von KI geschrieben. 
Es wurden gelegentlich Code-Snippets aus dem Internet kopiert und für den Use Case dieses Programms angepasst. 
Beim Programmieren wurde Beethoven gehört.


Mögliche Weiterentwicklung
--------------------------
Auf Wunsch kann das Projekt weiterentwickelt werden. Ausbaufähige Punkte wären:
- Effizientere Datenstruktur für bessere Laufzeit.
- Nutzung anderer Formen als Quadrate (Kreise, Dreiecke, Sterne, ...).
- Andere zufällige Verfahren. Etwa zufällige, stetige Vertauschung von Farben im Original.
- Anpassung in der zufälligen Größe der Quadrate:
    Aktuell ist der Radius eines jeden Quadrats gleichverteilt.
    Die Wahrscheinlichkeit für eine Größe könnte auch antiproportional zur Fläche sein.
    (Man braucht mehr kleine Quadrate um eine Fläche abzudecken für die nur ein großes Quadrat reichen würde)
- Nutzerfreundlichere grafische Nutzeroberfläche. Drag and Drop für andere Bilder als Vorlage.
- Einsatz von machinelearning (sobald ich gelernt habe, wie das funktioniert).
- ...