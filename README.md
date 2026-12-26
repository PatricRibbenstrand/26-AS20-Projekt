#Logganalysator för detektering av misslyckade inloggningar´.

## Syfte med projektet
Syftet med detta skript är att skapa ett automatiserat säkerhetsverktyg i Python som analyserar autentiseringsloggar och identifierar misstänkta inloggningsförsök. När en IP-adress uppnår ett inställt maxantal inloggningsförsök flaggas IP-adressen som en säkerhetsrisk.

## Projektet just nu
Kontrollerad testmiljö.Då testerna genomförs i en isolerad miljö utan riktiga attacker har ett loggenereringsskript skapats som skapar realistisk och anonymiserad testdata. Dessa har hittills gjorts:

-**test_users.json**: En konfigurationsfil med användaridentiteter och IP-adresser. Vanliga användare och attackerare.
-**generate_logs.py**: Skript som läser data från `test_users.json` och skapar loggrader med tidsstämplar med slumpmässiga inloggningsförsök
-**.gitignore**- En säkerhetsfil som ser till att temporära filer, Python-cache eller testfiler inte laddas upp till Github
-**README.md**- Dokumentation som beskriver syfte, systemkrav och testinstruktioner

## Systemkrav
-**OS**: Rekommenderas att köras i Linux-miljö, men fungerar på alla OS med Python 3 stöd
-**Python-version**: Python 3.8 eller nyare (kontrollera med `python3 --version`)

## Körning

Standardkörning:
```bash
python3 generate_logs.py
```
Loggfilen sparas som `sample_auth.log` om inget annat filnamn anges.

### Flaggor

| Flagga | Beskrivning |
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
