#Logganalysator för detektering av misslyckade inloggningar´.

## Syfte med projektet
Syftet med detta skript är att skapa ett automatiserat säkerhetsverktyg i Python som analyserar autentiseringsloggar och identifierar misstänkta inloggningsförsök. När en IP-adress uppnår ett inställt maxantal på 5 misslyckade  inloggningsförsök flaggas IP-adressen.

## Flödesschema

## Systemkrav, installation & användning
### Systemkrav
- OS: Linux
- Python 3.11 eller nyare

### Installation & körning
```bash
# Klona repot
git clone https://github.com/PatricRibbenstrand/26-AS20-Projekt
cd 26-AS20-Projekt

# Generera testdata
`python3 generate_logs.py`

# Analysera loggfilen
`python3 log_analyzer.py

## Flaggor 

|Flagga | Beskrivning |
|---|---|
| `--help` | Visar instruktioner för hur skriptet används. |
| `--output` | Anger ett eget namn på loggfilen. |

Visa hjälp:
```bash
python3 generate_logs.py --help
```

Generera en loggfil med eget filnamn:
```bash
python3 generate_logs.py --output custom.log
```

Använd gärna filändelsen `.log` så att loggfilen ignoreras av Git.

Observera att en befintlig fil med samma namn skrivs över vid körning. Välj därför filnamn med omsorg.

## Skärmdump på skriptet
