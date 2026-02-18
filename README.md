# F11 -- Controleur IoT multi-thread (integration)

**Cours** : 243-413-SH -- Introduction aux objets connectes
**Semaine** : 12
**Type** : Formatif (non notee)
**Retries** : Illimites - poussez autant de fois que necessaire!

---

> **Pratique autonome** -- Ce formatif est une evaluation formative (non notee). Contrairement au laboratoire guide, vous devez completer les taches de maniere autonome. Les tests automatiques vous donnent une retroaction immediate a chaque push.

## Ce que vous avez appris en labo

Ce formatif d'integration combine des competences de trois laboratoires :

- **Semaine 4** (Threading) : Creer des threads, utiliser `Queue` pour communiquer entre threads, signaler l'arret avec `threading.Event`, decomposer les `sleep`
- **Semaine 5** (MQTT) : Configurer un client MQTT avec `paho.mqtt.client`, implementer des callbacks (`on_message`), publier et recevoir des donnees JSON
- **Semaine 12** (CI/CD) : Comprendre GitHub Actions, valider le code automatiquement a chaque push

Ce formatif vous demande de combiner ces competences dans un controleur IoT multi-thread.

---

## FORMATIF D'INTEGRATION

Ce formatif combine des competences de **plusieurs semaines** :

| Semaine | Concept | Utilisation dans F11 |
|---------|---------|---------------------|
| **Semaine 4** | Threading, Queue, stop_event | Threads producteur/consommateur |
| **Semaine 5** | MQTT, Adafruit IO | Publication/reception de donnees |
| **Semaine 12** | CI/CD, GitHub Actions | Autograding automatique |

---

## Progressive Milestones

Ce formatif utilise des **jalons progressifs** avec retroaction detaillee :

| Jalon | Points | Verification |
|-------|--------|-------------|
| **Milestone 1** | 40 pts | Patterns de base (imports threading, Queue, MQTT, Event) |
| **Milestone 2** | 60 pts | Integration avancee (producteur/consommateur, callback, arret propre, sleep decompose) |

**Chaque test echoue vous dit** :
- Ce qui etait attendu
- Ce qui a ete trouve
- Une suggestion pour corriger

---

## Objectifs

Ce formatif vise a verifier que vous etes capable de :

1. Creer des threads producteur et consommateur avec `threading.Thread`
2. Utiliser `queue.Queue` pour la communication entre threads
3. Implementer un callback MQTT avec parsing JSON
4. Gerer un arret propre avec `threading.Event` et `KeyboardInterrupt`
5. Decomposer les `sleep` pour reagir rapidement au signal d'arret

---

## Prerequis

- Avoir complete les labos semaine 4 (threading), semaine 5 (MQTT), et semaine 12 (CI/CD)
- Comprendre les patterns producteur/consommateur et stop_event

---

## Fichier a completer

**`main.py`** -- Le script contient des TODOs a remplir.

### Execution

```bash
uv run main.py
```

> `uv run` installe automatiquement `paho-mqtt` via le bloc `# /// script`.

---

## Milestone 1 : Patterns de base (40 pts)

### Ce qui est verifie

1. `main.py` existe dans le depot
2. `threading` est importe (`import threading` ou `from threading import`)
3. `Queue` est importe (`from queue import Queue` ou `import queue`)
4. `paho.mqtt.client` est importe
5. Un `threading.Event()` est cree (pour le signal d'arret)

### Ce que vous devez faire

```python
import threading
from queue import Queue
import paho.mqtt.client as mqtt

stop_event = threading.Event()
```

---

## Milestone 2 : Integration avancee (60 pts)

### Ce qui est verifie

1. Fonctions producteur/consommateur definies (avec usage de Queue)
2. Callback `on_message` avec parsing JSON (`json.loads`)
3. Arret propre (`KeyboardInterrupt` + `stop_event.set()`)
4. Sleep decompose (boucle avec `time.sleep(1)` et verification stop_event)
5. Aucune cle API codee en dur

### Ce que vous devez faire

```python
def producer(queue, stop_event, interval=5):
    """Thread producteur : lit des donnees et les met dans la queue."""
    while not stop_event.is_set():
        reading = {"temperature": 22.5}  # ou lecture reelle
        queue.put(reading)
        # Sleep decompose pour reagir vite a stop_event
        for _ in range(interval):
            if stop_event.is_set():
                break
            time.sleep(1)

def consumer(queue, client, stop_event):
    """Thread consommateur : publie les donnees via MQTT."""
    while not stop_event.is_set():
        try:
            data = queue.get(timeout=1)
            client.publish("feeds/temperature", json.dumps(data))
        except Exception:
            continue

def on_message(client, userdata, msg):
    """Callback MQTT pour recevoir des commandes."""
    try:
        payload = json.loads(msg.payload.decode())
        print(f"Commande: {payload}")
    except json.JSONDecodeError:
        print("Erreur parsing JSON")

# Dans main():
try:
    t_prod = threading.Thread(target=producer, args=(q, stop_event), daemon=True)
    t_cons = threading.Thread(target=consumer, args=(q, client, stop_event), daemon=True)
    t_prod.start()
    t_cons.start()
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    stop_event.set()
    t_prod.join(timeout=5)
    t_cons.join(timeout=5)
```

---

## Workflow de soumission

```
+-------------------------------------------------------------+
|                    WORKFLOW FORMATIF F11                     |
+-------------------------------------------------------------+
|                                                              |
|  1. Comprendre le patron producteur/consommateur             |
|     +-- Revoir les notes semaine 4 (threading, Queue)        |
|     +-- Revoir les notes semaine 5 (MQTT)                    |
|                                                              |
|  2. Completer main.py                                        |
|     +-- Imports (threading, Queue, MQTT)                     |
|     +-- stop_event et Queue                                  |
|     +-- Fonctions producteur et consommateur                 |
|     +-- Callback on_message avec json.loads                  |
|     +-- Arret propre avec KeyboardInterrupt                  |
|                                                              |
|  3. Tester localement                                        |
|     +-- uv run main.py                                       |
|     +-- Ctrl+C pour verifier l'arret propre                  |
|                                                              |
|  4. Pousser vers GitHub                                      |
|     +-- git add main.py                                      |
|     +-- git commit -m "feat: controleur IoT multi-thread"    |
|     +-- git push origin main                                 |
|                                                              |
+-------------------------------------------------------------+
```

---

## Validation

Les tests automatiques valident votre code a chaque push.

1. Aller sur votre depot GitHub
2. Cliquer sur l'onglet **Actions**
3. Verifier les resultats des 2 milestones

En cas d'echec, lisez les messages d'erreur : ils indiquent exactement quoi corriger.

---

## Livrables

- [ ] `main.py` complete avec threading, Queue, MQTT, stop_event
- [ ] Fonctions producteur et consommateur definies
- [ ] Callback on_message avec parsing JSON
- [ ] Arret propre avec KeyboardInterrupt + stop_event.set()
- [ ] Sleep decompose (pas de `time.sleep(30)`)
- [ ] **PAS DE CLES API DANS LE CODE!**

---

## Comment les tests valident votre code

Les tests automatiques de ce formatif utilisent l'**analyse statique** (AST et regex) uniquement. Aucun code etudiant n'est execute (le threading est peu fiable dans un environnement CI).

Concretement, les tests verifient :
- **Milestone 1** (40 pts) : `main.py` existe, `threading` est importe, `Queue` est importe, `paho.mqtt.client` est importe, un `threading.Event()` est cree
- **Milestone 2** (60 pts) : Fonctions producteur/consommateur definies avec usage de Queue, callback `on_message` avec `json.loads`, arret propre (`KeyboardInterrupt` + `stop_event.set()`), sleep decompose (boucle avec `time.sleep(1)` + verification stop_event), aucune cle API codee en dur

---

Bonne chance!
