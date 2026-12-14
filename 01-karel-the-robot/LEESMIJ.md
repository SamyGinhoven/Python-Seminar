# Opdracht 1: Karel vindt de weg naar huis

Begeleid Karel naar het **groene vakje**, nadat hij alle **beepers** heeft opgepakt.

## Aan de slag

1. Open `student.py`. Pas alleen de code in `main()` aan.
2. Run vanuit deze map `python student.py`.
3. Klik in het Karel-venster op **Run Program**. Pas je code aan en klik daarna op **Reset World** en **Run Program**.

Gebruik je een editor met een knop **Run**? Klik dan op die knop terwijl `student.py` geopend is. Houd na het uitpakken van het ZIP-bestand alle bestanden en mappen bij elkaar.

Verander de naam `student.py` niet. Die naam heeft het programma nodig om de instructies te vinden. Lever pas als je klaar bent een kopie in met de juiste bestandsnaam.

## Jouw opdracht

Karel begint linksonder en kijkt naar het oosten. Een muur blokkeert de directe route. Vind een pad naar het groene vakje zonder door een muur te lopen, of buiten het speelveld te komen. Maar let op: Karel moet eerst de beeper oppakken voordat hij thuiskomt op het groene vakje. Gebruik alleen de volgende opdrachten:

- `move()` — ga één vakje vooruit.
- `turn_left()` — draai 90 graden naar links.
- `pick_beeper()` — pak een beeper op van het vakje waarop Karel staat.

Schrijf in `main()` één opdracht per regel. In het venster zie je alleen een succesmelding als Karel eindigt op het groene vakje.

Hernoem je programma van `student.py` naar `01_solution_[your name].py` **voordat je het inlevert**. Vervang `[your_name]` door je eigen naam en vervang alle spaties door `_`. Mijn naam is Sam van Ginhoven, dus mijn bestand heet `01_solution_Sam_van_Ginhoven.py`.

## Voorbeeld van invoer en uitvoer

In het startbestand `student.py` staat:

```python
def main():
    move()
    turn_left()
```

Nadat je op **Run Program** hebt geklikt, gaat Karel één vakje naar rechts en draait hij naar links. Hij kijkt nu naar het noorden. In de statusregel staat:

```text
Keep going: Karel has not reached the green square.
```

## Leerdoelen

- Python-functies aanroepen.
- Een route plannen als een reeks opdrachten.
- Het Karel-venster gebruiken om elke beweging te controleren.
- Begrijpen dat je de eindpositie van een programma kunt controleren.

## Hints

1. Teken eventueel de stappen die Karel moet zetten.
2. Om naar rechts te draaien, kun je ook drie keer naar links draaien.
