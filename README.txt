Random Beethoven
================


Voraussesetzungen
-----------------
Python3 mit dem NumPy Modul (womöglich schon vorinstalliert)
Siehe: 
Python3: https://www.python.org/downloads/
NumPy: https://numpy.org/install/


Beschreibung
------------
Es wird ein Beethoven durch Pseudozufall generiert. Als Vorlage dient das berühmte Gemählde von Joseph Karl Stieler (Siehe Beethoven_small.jpeg).

Du kannst bei jeder Ausführung des Programms den Seed setzen und damit das Aussehen deines Random Beethoven deterministisch festlegen.
Das macht den Beethoven einzigartig und zu DEINEM Beethoven.
Beachte: Unterschiedliche Seeds haben wenig Einfluss, wie der Beethoven im Großen und Ganzen am Ende aussehen wird.

Es gibt drei Verfahren, von denen du wählen kannst, um einen Random Beethoven zu generieren:

1. Übermalen durch zufällig platzierte Quadrate
    Quadrate mit zufälliger Größe und Farbe werden auf zufällige Positionen auf der Leinwand platziert.
    Dabei übermalt ein Quadrat alles, was vorher auf der Leinwand war.
    Falls ein solches Quadrat das Gemählde "verbessert", wird es akzeptiert.
    Das wird ganz oft wiederholt.
    Beethovens, die nach diesem Verfahren generiert worden sind, sehen rau und abstrakt aus.

2. Übermalen durch zufällig platzierte Pixel
    Pixel mit zufälliger Farbe werden auf zufällige Positionen auf der Leinwand platziert.
    Dabei übermalt ein Pixel den vorherigen Pixel an der Position.
    Falls ein solcher Pixel das Gemählde "verbessert", wird er akzeptiert.
    Das wird ganz oft wiederholt.
    Beethovens, die nach diesem Verfahren generiert worden sind, ähneln dem Original von Joseph Karl Stieler, aber mit etwas "Rauschen".

3. Überlappen durch zufällig platzierte Quadrate
    Quadrate mit zufälliger Größe und Farbe werden auf zufällige Positionen auf der Leinwand platziert.
    Dabei vermischt sich die Farbe des Quadrats mit allem, was vorher auf der Leinwand war.
    Falls ein solches Quadrat das Gemählde "verbessert", wird es akzeptiert.
    Das wird ganz oft wiederholt.
    Beethovens, die nach diesem Verfahren generiert worden sind, sehen grau und weich aus.


Ausführung des Programms
------------------------
Im Terminal eingeben:

    python3 main.py


Troubleshooting
---------------
Bei Probelmen melde dich gerne bei Albert.