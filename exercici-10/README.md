# Exercici 10: sortida estructurada en JSON

**Objectiu:** obtenir respostes que un programa pugui llegir. Quan un LLM forma part d'una aplicació, la resposta sovint ha de ser JSON vàlid, no text lliure.

**Predicció (abans de començar):** si demaneu al model que respongui en JSON, la resposta es podrà llegir directament amb `json.loads`?

**La vostra predicció:** No sempre es podrà llegir directament amb json.loads(), perquè els models tendeixen a afegir frases introductòries, cosa que provoca un error de sintaxi en intentar executar-lo.

Aquest exercici no necessita `lab.py`: feu servir directament l'ordre `ollama run`.

1. Deseu aquest prompt en una variable de PowerShell:

   ```powershell
   $prompt = "Extreu les dades d'aquesta línia de registre: «ERROR 2026-11-20 14:32 al servidor db-02: connexió rebutjada al port 5432.» Respon en JSON amb les claus nivell, data, hora, servidor i port."
   ```

2. Executeu-lo primer sense `--format` i després amb `--format json` (que demana a Ollama que la resposta sigui JSON), i compareu les dues respostes. Fixeu-vos en la primera i l'última línia de cada una:

   ```powershell
   ollama run gemma3:4b $prompt
   ollama run gemma3:4b --format json $prompt
   ```

3. Repetiu les dues ordres 3 vegades. La temperatura per defecte és 1, així que cada resposta pot ser diferent. La resposta amb `--format json` continua sent JSON pur cada vegada?
4. Mireu el valor del camp `port` a les respostes: és un número o un text?

## Preguntes

1. Per què fallaria `json.loads` amb la primera resposta (la de sense `--format`), si el contingut sembla correcte?

   **Resposta:** Perquè json.loads exigeix una cadena que comenci directament per "{" i acabi per "}". A les tres proves sense --format, el model envolta el JSON amb marques de bloc de codi ```. Aquestes cometes invertides i la paraula json no formen part de l'estàndard JSON i fan que json.loads llanci un JSONDecodeError.

2. Què fa `--format json`? Garanteix que les dades siguin correctes o només que el format sigui vàlid? (Penseu en el camp `port`.)

   **Resposta:** L'opció força al model a generar JSON net cada vegada, eliminant automàticament les marques (```json) o qualsevol text fora de les claus. Però només asegura la validesa del format, no el tipus de dada ni la seva exactitud així que el programa que el llegeixi hauria de convertir-lo a int() en cas de que sigui necesari o validar-lo abans de fer-lo servir.

3. En quin tipus d'aplicació necessitaríeu que el model respongués sempre en JSON?

   **Resposta:** En una aplicació on haguem d'inserir o obtenir dades a traves d'una API, ja que aquestes treballen amb format json per tal de comunicar-se amb el frontend. També pot servir per classificar dades en camps ja establerts al json.

