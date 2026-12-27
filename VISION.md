# VISION.md

## Problemområde
Brute force-attacker och upprepade felaktiga inloggningsförsök sker ofta i bakgrunden på Linux-servrar. Att leta manuellt i stora loggfiler tar tid och gör det lätt att missa när konton eller system utsätts för attacker.

## Mål och syfte 
Målet med detta projekt är att skapa ett enkelt och automatiserat verktyg för att simulera och upptäcka misslyckade inloggningsförsök i en Linux-miljö. Verktyget ska hjälpa administratörer eller studenter att snabbt flagga konton som uppvisar misstänkt beteende (t.ex. när tröskeln på 5 misslyckade försök nås).

## Målbild för projektet
Målbild är att bygga en första fungerande version uppdelade på två Python-skript
* `generate_logs.py` som skapar en syntetisk loggfil (`sample_auth.log`) baserat på användare i `test_users.json`. 
* `log_analyzer.py\` som läser loggfilen, sammanställer statistik och flaggar konton med 5 eller fler misslyckade försök direkt i terminalen.

## Långsiktig vision
Den långsiktiga visionen är att verktyget i framtiden ska fungera som en komplett och automatisk säkerhetsagent i skarpa Linux-miljöer, som i realtid upptäcker intrångsförsök och skyddar servrar utan att det krävs manuell övervakning.

## Framtida utveckling och färdriktning
För att ta skripten närmare den långsiktiga visionen planeras följande utvecklingssteg:
* Ge stöd för att läsa skarpa systemloggar i realtid (t.ex. `/var/log/auth.log`). 
* Exportera rapporter till andra format, som JSON och CSV. 
* Automatisk blockering av IP-adresser som genomför brute force-attacker.
