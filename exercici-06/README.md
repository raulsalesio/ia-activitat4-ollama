# Exercici 6: num_predict i tokens

**Objectiu:** entendre que el model compta en **tokens**, no en paraules, i que podem limitar la longitud de la resposta.

**Predicció (abans de començar):** si limiteu la resposta a 20 tokens, el model farà una resposta més curta o quedarà tallada?

**La vostra predicció:**

1. **Actualitzeu `lab.py`:** afegiu l'opció `--num_predict` (va dins d'`options` i només s'ha d'enviar si s'indica) i feu que, després de cada resposta, l'script imprimeixi el nombre de tokens generats (el camp `eval_count` de la resposta d'Ollama). **Comproveu** que el valor surt després de cada resposta: `python lab.py "Hola" --vegades 1 --temperature 0 --seed 1 --num_predict 10` ha de mostrar `seed` i `num_predict` entre les opcions i, després de la resposta, els tokens generats.
2. Feu aquest prompt amb temperatura 0 i tres límits de tokens diferents: 20, 200 i sense límit (`-1`):

   ```powershell
   $prompt = "Explica què és una xarxa neuronal."
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 20
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 200
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict -1
   ```

3. A cada resposta, compareu el nombre de tokens generats (`eval_count`) amb el nombre de paraules de la resposta.

## Preguntes

1. Què passa amb la resposta quan `num_predict` és 20?

   **Resposta:** La resposta es talla abruptament a mitja frase just en arribar als 20 tokens (D'acord, intentaré explicar-te què és una xarxa neuronal de la manera), deixant la frase incompleta i sense ni tan sols arribar a donar la definició.

2. Compareu el començament de la resposta amb `num_predict` 200 i sense límit. El model «sap» que té un límit o simplement es talla? Com aconseguiríeu una resposta curta però completa?

   **Resposta:** El començament de la resposta amb num_predict 200 i sense límit (-1) és exactament idèntic (D'acord, anem a desglosar què és una xarxa neuronal, explicant-ho de manera clara i amb exemples:...). Això demostra que el model no sap quin límit de tokens té configurat. Genera text amb normalitat i simplement atura la generació en sec en arribar als 200 tokens (tallant-se just a «Són els valors que la»). Per aconseguir una resposta curta però completa cal demanar-ho al prompt (per exemple: Explica què és una xarxa neuronal en un màxim de 2 frases).

3. El valor d'`eval_count` coincideix amb el nombre de paraules? Per què creieu que no?

   **Resposta:** No coincideix, el valor d'eval_count és sempre superior al nombre de paraules. Per exemple, a la prova de num_predict 20 s'han generat 20 tokens, però només hi ha 11 paraules. Això passa perquè el model no compta paraules senceres, sinó tokens (trossos de paraules, apòstrofs, guions, accents i signes de puntuació). Com que el català té molts apòstrofs i paraules llargues, una sola paraula pot ocupar 2 o 3 tokens.

4. En quin cas us interessaria limitar els tokens d'una resposta (cost, temps, interfície)?

   **Resposta:** 
   - En xats interactius o assistents de veu en temps real, per evitar que l'usuari hagi d'esperar massa segon mentre el model escriu paràgrafs llargs.
   - Quan s'utilitzen APIs comercials de pagament per ús (que cobren per cada token generat) o per estalviar consum de recursos i GPU en servidors locals.
   -  Quan la resposta s'ha de mostrar dins d'un espai reduït de la pantalla (una targeta resum, una notificació o un títol) i volem evitar que desbordi el disseny.

