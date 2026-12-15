# Python Seminar · Karel the Robot

Schrijf je Python-code in GitHub Codespaces.

## 1. Open je Codespace

1. Log in op GitHub. Kies **Use this template → Open in a codespace**. Zie je die optie niet? Kies **Code → Codespaces → Create codespace on main**.
2. Wacht tot VS Code en de installatie klaar zijn. Het Karel-venster voor opdracht 01 start automatisch. Dit kan een aantal minuten duren.
3. Het tabblad met het Karel-venster opent meestal vanzelf. Zo niet, open onderin VS Code **Ports** en klik op het wereldbolletje naast **Karel window** op poort **6080**. Zie je **Ports** niet, druk dan op `F1` en kies **Ports: Focus on Ports View**.
4. Klik op **Connect** als die knop in het Karel-tabblad verschijnt. Vraagt noVNC om een wachtwoord, gebruik dan `vscode`.

<details>
<summary>Screenshots - Open Codespace</summary>
  
![Kies Use this template en daarna Open in a codespace](Instruction_use_Codespace/01-Open_Template_in_Codespace.png)

![Vertrouw de werkmap als VS Code daarom vraagt](Instruction_use_Codespace/02-Trust_Folder.png)
</details>

<details>
<summary>Screenshots - Open het Karel-tabblad en maak verbinding</summary>
Blokkeert Firefox het nieuwe tabblad? Open de geblokkeerde link via de melding bovenin de browser. Je kunt het Karel-tabblad ook openen via **Ports** in VS Code.

![Open het geblokkeerde Karel-tabblad via de melding in Firefox](Instruction_use_Codespace/03-Open_New_Tab(1).png)

![Open Karel window op poort 6080 via Ports in VS Code](Instruction_use_Codespace/04-Open_New_Tab_via_Ports.png)

![Klik op Connect in het noVNC-tabblad](Instruction_use_Codespace/05-Connect_noVNC.png)

</details>

## 2. Kies je opdracht

- **Opdracht 01** · Het eerste Karel-venster hoort bij deze opdracht. Sluit je het venster, dan kun je het opnieuw openen via **Terminal → Run Task → Karel: opdracht 01 starten**.
- **Opdracht 05** · Sluit het venster van opdracht 01 via het kruisje op het venster zelf. Ga in VS Code naar **Terminal → Run Task → Karel: opdracht 05 starten**. Het doolhof verschijnt in hetzelfde Karel-tabblad.

<details>
<summary>Screenshots - Ga verder met opdracht 05</summary>

![Voer student.py van opdracht 05 uit in dezelfde Codespace](Instruction_use_Codespace/10-Start_Exercise_5.png)

Je kunt daarna opdracht 05 gewoon uitvoeren.

![Het doolhof van opdracht 05 verschijnt in het bestaande Karel-tabblad](Instruction_use_Codespace/11-Exercise_5_will_be_Loaded.png)

</details>

## 3. Schrijf en test je code

1. Open in VS Code de map van jouw opdracht. Lees `LEESMIJ.md` en bewerk `student.py`.
2. Sla je wijzigingen op en klik in het Karel-tabblad op **Run Program**.
3. Klik na elke wijziging en opslag op **Reset World** en daarna weer op **Run Program**.
4. Tijdens het testen, verander **NIET** de naam `student.py`. Lever een kopie in met de bestandsnaam die in de opdracht staat.

<details>
<summary>Screenshots - Lees de opdracht en test je code</summary>

![Ga terug naar het VS Code-tabblad](Instruction_use_Codespace/06-Go_Back_to_Code.png)

![Lees LEESMIJ.md in de map van je opdracht](Instruction_use_Codespace/07-README_for_Exercise.png)

![Open student.py en gebruik Run Python File als het Karel-venster gesloten is](Instruction_use_Codespace/08-Run_Student-py.png)

![Klik op Reset World om Karel te resetten voordat je opnieuw test](Instruction_use_Codespace/09-Run_World.png)

</details>

## 4. Bewaar je werk en ga een andere keer verder
1. Sla `student.py` op in VS Code met `Ctrl+S`.
2. Open [Your codespaces](https://github.com/codespaces), klik op **…** naast je Codespace en kies **Stop codespace**. Je opgeslagen bestanden blijven bewaard.
3. Open de volgende keer via [Your codespaces](https://github.com/codespaces) **dezelfde Codespace**. Ga verder met je opdracht of open de map van opdracht 05. Gebruik **Use this template → Open in a codespace** alleen als je met een nieuwe werkruimte wilt beginnen.

<details>
<summary>Screenshots - Stop je Codespace en open hem later opnieuw</summary>

![Kies Stop codespace in het menu naast je Codespace](Instruction_use_Codespace/12-Stop_Codespace.png)

![Klik de volgende keer op de naam van dezelfde Codespace](Instruction_use_Codespace/13-Restart_Codespace.png)

</details>

Wil je een reservekopie bewaren? Klik in VS Code met de rechtermuisknop op jouw `student.py` en kies **Download**. Als je Codespace wordt verwijderd, raak je alleen werk kwijt dat daar is opgeslagen.
