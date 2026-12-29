# AGENTS.md - Instruktioner och regler för AI-agenter

## Info
Denna fil dokumenterar strukturen i projektet, exekveringskommandon, kodstandarder och regler för AI-agenter som arbetar i repot.

## Repokarta & arkitektur

Projektet bygger på på två Python-skript  där loggenerering och logganalys är separerade i fristående Python-skript:
* **`generate_logs.py`**: Läser indata från `test_users.json` och genererar loggfilen `sample_auth.log`. Skriptet simulerar autentiseringshändelser och brute force-attacker där målkonton genererar misslyckade inloggningsförsök 
* **`log_analyzer.py`**: Analyserar `sample_auth.log`, sammanställer inloggningsstatistik och flaggar misstänkta konton och IP-adresser som uppnår maxantal på minst 5 misslyckade försök utan lyckad inloggning. 
* **`test_users.json`**: Strukturerad JSON-fil med testanvändare och tillhörande IP-adresser. 
* **`sample_auth.log`**: Den genererade loggfilen som används som indata för analysskriptet. 

## Exekverings- och testkommandon
Följande terminalkommandon ska användas för att exekvera och verifiera ändringar i Linux-miljö:

## Generera testlogg i `generate_logs.py`
```bash
python3 generate_logs.py
```

## Analysera den genererade loggfilen i `log_analyzer.py`
```bash
python3 log_analyzer.py
```

## Skapar loggfilen och kör analysskriptet
```bash
python3 generate_logs.py && python3 log_analyzer.py
```

## Kodstandard och riktlinjer
* **Språk och beroenden**: Python 3.6 och nyare. Enbart standardbibliotek. Inga externa tunga tredjepartsbibliotek får läggas till utan godkännande
* **Miljövalidering och POSIX-felhantering**: Skriptet ska kontrollera sina miljöförutsättningar innan filer öppnas eller körs. Vid saknad fil eller felaktig indata ska tydliga felmeddelande skrivas och skriptet ska avslutas kontrollerat med exit-kod (`sys.exit(1)`).
* **Kodstil**: Skriv ren, läsbar och modulär Python-kod med förklarande variabelnamn.

## Guardrails och Säkerhetsregler
* **Inga direkta commits till `main`**: Inga ändringar får commitas eller pushas direkt till huvudgrenen `main`. Alla ändringar ska skapas på grenar och skickas in via en PR.
* **Mänsklig granskning**: AI fungerar som en assistent. Alla ändringar, PR måste granskas, testas och godkännas manuellt av utvecklaren innan merge sker.
* **Inga hemligheter eller känslig data**: Lösenord, API-nycklar, tokens eller personuppgifter enligt GDPR får inte hårdkodas i skriptet eller commitas till repot.
* **Inga ohanterade kraschar**: Agenten får inte lämna kod med ohanterade undantag som kraschar skriptet.
* **Issue-standard**: Alla issues som skapas via GitHub CLI (`gh issue create`) ska automatiskt tilldelas labeln `ai-assisted` samt innehålla vilken AI-modell som använts, beskrivning, förslag, acceptanskriterier och miljö.
* **PR-standard**: Alla PR-beskrivningar ska tilldelas labeln `ai-assisted` samt ska innehålla: Skapad av, AI-modell som använts (ex OpenCode), Hur AI används, Syfte med ändringen och Utförda tester.
