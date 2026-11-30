# Exercici 9: la mida del model

**Objectiu:** comparar un model petit i un de més gran amb els mateixos prompts i la mateixa configuració.

**Predicció (abans de començar):** en què creieu que es notarà més la diferència entre el model petit i el gran?

**La vostra predicció:**

1. Descarregueu la versió d'1B paràmetres (la de 4B ja la teniu de la Preparació):

   ```
   ollama pull gemma3:1b
   ```

2. **Actualitzeu `lab.py`:** demaneu al model aquests dos canvis:
   - `--model`: el model que es fa servir (per defecte, `gemma3:4b`).
   - Després de cada resposta, imprimeix els **tokens per segon**: `eval_count / eval_duration * 1e9` (`eval_duration` és en nanosegons).

   *Pista:* després de cada resposta ha de sortir una línia nova amb els tokens per segon, calculada amb els camps `eval_count` i `eval_duration` de la resposta d'Ollama (que no mesuri el temps ell mateix).

3. **Comproveu-ho** amb aquesta ordre:

   ```powershell
   python lab.py "Hola" --vegades 1 --temperature 0 --num_predict 10 --model gemma3:1b
   ```

   Ha de mostrar els tokens generats, `prompt_eval_count` **i** els tokens per segon. Si en falta alguna cosa de les anteriors, demaneu-li al model que la recuperi.

4. Feu els quatre prompts a cada model, amb temperatura 0. Aquest bucle de PowerShell ho fa tot d'una vegada (8 execucions):

   ```powershell
   $prompts = @(
       "Quantes lletres «r» hi ha a la paraula «strawberry»?",
       "Quantes lletres «r» hi ha a la paraula «ferrocarril»?",
       "Escriu una frase en català sobre Barcelona.",
       "Quant fa 17 × 23? Explica-ho pas a pas."
   )
   foreach ($model in "gemma3:1b", "gemma3:4b") {
       foreach ($p in $prompts) {
           python lab.py $p --vegades 1 --temperature 0 --model $model
       }
   }
   ```

5. Anoteu a la taula la resposta i la velocitat (tokens per segon) de cada model. La velocitat depèn molt de l'ordinador: sense targeta gràfica serà bastant més baixa.

| Prompt | gemma3:1b | gemma3:4b |
| :- | :- | :- |
| Lletres «r» a «strawberry» (la resposta correcta és 3) |2 (Incorrecte; escriu "A paraula")|2 (Incorrecte)|
| Lletres «r» a «ferrocarril» (la resposta correcta és 4) |2 (Incorrecte; escriu "A paraula")|2 (Incorrecte)|
| Frase en català (s'entén? té errors?) |S'entén, però no fa 4 frases i té errors ("vibrante", "Potig")|Sí, en fa una sola, natural i sense cap falta|
| 17 × 23 (la resposta correcta és 391) |85 (Incorrecte i canvia d'idioma a l'italià)|391 (Correcte)|
| Ha respost en català? |No sempre (a la multiplicació passa a l'italià)|Sí|
| Velocitat (tokens per segon) |55,4 t/s (entre 49,25 i 59,59 t/s)|20,7 t/s (entre 18,39 i 22,09 t/s)|

## Preguntes

1. Quines diferències de qualita observeu entre els dos models?

   **Resposta:**

   - Compliment d'instruccions i idioma: gemma3:4b respon sempre en un català i fa cas quan li demanem una frase. En canvi, gemma3:1b comet errors gramaticals, genera 4 frases en lloc d'una i a la multiplicació canvia directament a l'italià.

   - Raonament matemàtic: gemma3:4b resol correctament 17 × 23 = 391, mentre que gemma3:1b s'equivoca multiplicant.

   - Comptar lletres: Aquí fallen tots dos models (cap dels dos encerta el 3 de strawberry ni el 4 de ferrocarril).

2. I de velocitat? Quin és l'equilibri entre mida, qualitat i recursos?

   **Resposta:** El model gemma3:1b va a uns 55 tokens/s de mitjana, gairebé 3 vegades més ràpid que gemma3:4b, i ocupa molta menys memòria. L'equilibri depèn de l'aplicació: si necessitem velocitat extrema o executem el model en un dispositiu amb pocs recursos per a tasques molt bàsiques, un model d'1B serveix; però si necessitem fiabilitat, seguir instruccions complexes o fer raonaments lògics, cal assumir el consum extra de memòria i el temps d'espera d'un model més gran.

3. Per què creieu que comptar lletres és difícil per a un LLM? (Pista: el model veu tokens, no lletres.)

   **Resposta:** Perquè els models de llenguatge no llegeixen el text lletra per lletra, sinó dividit en tokens. Quan el model rep el token, el processa com un únic identificador numèric i no veu les lletres individuals que el formen per dins, per això no pot comptar-les directament i acaba endevinant un número segons el que ha vist més sovint al seu entrenament.

