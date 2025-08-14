
# Simplicity Schulprojekt

In diesem Projekt werden drei verschiedene Abteilungen des Unternehmens vorgestellt. Anhand von drei Aufgaben lernen wir, wie alltägliche Probleme und Herausforderungen gelöst werden können.

![Projektaufbau](/docs/main.png)

## Wie starten wir?

1. Nachdem ihr einen persönlichen GitHub-Account erstellt habt, könnt ihr dieses Repository forken. Damit legt ihr
   eine "verbundene" Kopie auf euren Account.
2. Diese Kopie könnt ihr das Repository jetzt von eurem Account auschecken (runterladen)
3. Jetzt könnt ihr lokal entwickeln und die Änderungen anschließend auf euren Account pushen (hochladen)

  
--- 

## Onlineshop

Im Onlineshop werden Produkte gekauft. Hinter jedem Produkt stehen Daten, die an den Server weitergegeben werden müssen, um die Bestellung zu verarbeiten. Hierzu müssen die Daten eingelesen und in einer Variablen gespeichert werden. Zur Kontrolle werden diese Daten einmal im Terminal ausgegeben. Zum Schluss müssen die Daten in einer neuen Datei (`onlineshop/output.json`) gespeichert werden.

![Projektaufbau](/docs/onlineshop.png)


---

## Logistik

In der Logistik werden Aufträge aus verschiedenen Quellsystemen bearbeitet. Diese Quellsysteme exportieren die Aufträge in unterschiedlichen Formaten. Für unseren Onlineshop benötigen wir JSON-Dateien, daher muss die vorhandene CSV-Datei (`logistig/output.csv`) in eine JSON-Datei (`logistik/output.json`) konvertiert werden. Dafür kann die Funktion `convert_csv_file_to_json` genutzt werden.

Damit keine Fehler passieren, wird geprüft, ob die Datei eine `orderId` enthält. Damit das Paket an eure Schul Adresse geliefert wird, ändere bitte:
- `customerName` → "Gesamtschule Oelde"
- `customerStreet` → "Bultstraße 20"
- `customerZipCode` → "59302"
- `customerCity` → "Oelde"

 ![Projektaufbau](/docs/logistik.png)



---

## Cloud

Die Cloud ist unsere digitale Infrastruktur – also Computer, die an einem anderen Ort laufen, die wir aber trotzdem nutzen können. Sie erzeugt Logs, das sind Ereignisprotokolle der Infrastruktur.

Manchmal müssen fehlerhafte Logs herausgefiltert werden. Dazu werden die Listen durchsucht und die Anzahl fehlerhafter sowie fehlerfreier Logs im Output ausgegeben.

![Projektaufbau](/docs/cloud.png)


