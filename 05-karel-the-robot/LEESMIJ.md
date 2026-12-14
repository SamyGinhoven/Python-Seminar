# Opdracht 5: Karel vindt de weg naar huis

Karel zit vast in een doolhof! Help hem het **groene vakje** te bereiken door een algoritme te schrijven dat de muur volgt.

## Aan de slag

1. Open `student.py`. Schrijf je oplossing in `main()`. Je mag ook extra functies maken.
2. Voer vanuit deze map `python student.py` uit.
3. Klik in het Karel-venster op **Run Program**. Pas je code aan en klik daarna op **Reset World** en **Run Program**.

Gebruik je een editor met een knop **Run**? Klik dan op die knop terwijl `student.py` geopend is. Houd na het uitpakken van het ZIP-bestand alle bestanden en mappen bij elkaar.

Verander de naam `student.py` niet. Die naam heeft het programma nodig om de instructies te vinden. Lever pas als je klaar bent een kopie in met de juiste bestandsnaam.

## Jouw opdracht

Karel begint linksonder en kijkt naar het oosten. Hij moet door het doolhof naar het groene vakje.

**Je mag geen vaste reeks bewegingen in de code zetten** waardoor het groene vakje bereikt wordt. Je oplossing moet ook werken in doolhoven met een andere (soort gelijke) indeling.

In plaats daarvan schrijf je een algoritme dat de muur volgt. Je mag aannemen dat het doolhof enkelvoudig samenhangend is en dat dit algoritme dus in dit doolhof werkt.

Stel je voor dat je door een doolhof loopt terwijl je je rechter- of linkerhand tegen de muur houdt. Bij elk kruispunt of elke hoek blijf je de muur aan die kant volgen. Naast de gegeven startcode mag je voorwaardelijke instructies gebruiken (`if`, `elif` en `else`) en de volgende Karel-opdrachten:

- `move()` — ga één vakje vooruit.
- `turn_left()` — draai 90 graden naar links.
- `right_is_clear()` — geeft alleen `True` terug als er rechts van Karel geen muur is.
- `left_is_clear()` — geeft alleen `True` terug als er links van Karel geen muur is.
- `front_is_clear()` — geeft alleen `True` terug als er voor Karel geen muur is.

Hernoem je programma van `student.py` naar `05_solution_[your name].py` **voordat je het inlevert**. Vervang `[your_name]` door je eigen naam en vervang alle spaties door `_`. Mijn naam is Sam van Ginhoven, dus mijn bestand heet `05_solution_Sam_van_Ginhoven.py`.

## Leerdoelen

- Voorwaardelijke instructies gebruiken om keuzes te maken.
- Een algoritme schrijven dat werkt voor verschillende soorten invoer.

## Hints

1. Bedenk wat je zou doen als je door een doolhof liep met je rechterhand tegen de muur.
2. Wat moet Karel doen als hij bij een hoek komt?
3. Wat gebeurt er als Karel een doodlopend pad inloopt?
4. Je kunt extra functies schrijven om dezelfde reeks opdrachten niet telkens opnieuw te hoeven schrijven.
