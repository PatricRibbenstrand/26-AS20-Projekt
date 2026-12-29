# Logganalysator för detektering av misslyckade inloggningar.

## Syfte med projektet
Syftet med detta skript är att skapa ett automatiserat säkerhetsverktyg i Python som analyserar autentiseringsloggar och identifierar misstänkta inloggningsförsök. När ett konto eller IP-adress uppnår ett inställt maxantal på 5 misslyckade inloggningsförsök flaggas entiteten.

Projektet består av två skript som arbetar tillsammans:
- `generate_logs.py`: Skapar testloggar utifrån `test_users.json`
- `log_analyzer.py`: Analyserar loggfilen rad för rad och sammanställer rapporten i terminalen.


## Flödesschema
![Flödesschema över skriptets logik](Flödesschema.projekt.png)

## Systemkrav, installation & användning
### Systemkrav
- **OS:** Linux, macOS eller Windows (valideras i koden)
- **Python-version:** 3.6 eller nyare
- **Verifiering:** Testat och verifierat på samtliga tre operativsystem

### Installation & körning

### Klona repot
```bash
git clone https://github.com/PatricRibbenstrand/26-AS20-Projekt
```
```bash
cd 26-AS20-Projekt
```

### Generera testlogg i `generate_logs.py`
```bash
python3 generate_logs.py
```
### Analysera den genererade loggfilen i `log_analyzer.py`
```bash
python3 log_analyzer.py
```
### Skapar loggfilen och kör analysskriptet
``` bash
python3 generate_logs.py && python3 log_analyzer.py
```

## Flaggor
Båda skripten använder `argparse`

### Flaggor för `generate_logs.py`

|Flagga | Kortform | Beskrivning |
|---|---|---|
| `--help` | `-h` | Visar hjälpinformation och tillgängliga flaggor. |
| `--output` | `-o` | Anger ett eget namn på loggfilen. |

**Visa hjälp:**
```bash
python3 generate_logs.py -h
```

**Generera en loggfil med eget filnamn:**
```bash
python3 generate_logs.py -o custom.log
```
Använd gärna filändelsen `.log` så att loggfilen ignoreras av Git.

Observera att en befintlig fil med samma namn skrivs över vid körning. Välj därför filnamn med omsorg.

### Flaggor för `log_analyzer.py`

|Flagga | Kortform | Beskrivning |
|---|---|---|
| `--help` | `-h` | Visar hjälpinformation och tillgängliga flaggor. | 
|`--file` | `-f` | Sökväg till loggfilen som ska analyseras. |

**Visa hjälp:**
```bash
python3 log_analyzer.py -h
```

**Analysera en specifik loggfil:**
```bash
python3 log_analyzer.py -f custom.log
```

## Demo av skriptet
![Demo av test_user.json, loggenerering och logganalys](demo.gif)

