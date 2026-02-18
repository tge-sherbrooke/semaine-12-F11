# /// script
# requires-python = ">=3.9"
# dependencies = ["paho-mqtt"]
# ///
"""
F11 - Controleur IoT multi-thread
Cours 243-413-SH, Semaine 12

Integrez threading, Queue, et MQTT pour creer un controleur IoT
qui lit des capteurs, publie les donnees, et reagit aux commandes.

Execution : uv run main.py
"""

import os
import json
import time
# TODO: Importer threading
# TODO: Importer Queue (from queue import Queue)
# TODO: Importer paho.mqtt.client as mqtt

# TODO: Creer un stop_event (threading.Event)

# TODO: Creer une Queue pour la communication entre threads


# TODO: Implementer la fonction producteur (thread de lecture capteur)
# def producer(queue, stop_event, interval=5):
#     """Thread producteur : lit des donnees et les met dans la queue."""
#     while not stop_event.is_set():
#         # Lire un capteur (simule ou reel)
#         # Mettre la lecture dans la queue
#         # Sleep decompose (1s chunks) pour verifier stop_event
#         pass


# TODO: Implementer la fonction consommateur (thread de publication MQTT)
# def consumer(queue, client, stop_event):
#     """Thread consommateur : lit la queue et publie via MQTT."""
#     while not stop_event.is_set():
#         # Lire depuis la queue avec timeout
#         # Publier vers MQTT
#         # Gerer les erreurs avec try/except
#         pass


# TODO: Implementer le callback on_message
# def on_message(client, userdata, msg):
#     """Callback MQTT pour recevoir des commandes."""
#     # Parser le payload JSON avec json.loads
#     # Appliquer la commande (print pour simulation)
#     # try/except pour erreurs de parsing
#     pass


# TODO: Implementer la fonction principale
# def main():
#     """Fonction principale du controleur IoT."""
#     # Configurer le client MQTT
#     # Creer les threads (daemon=True)
#     # Demarrer les threads
#     # Attendre Ctrl+C (KeyboardInterrupt)
#     # Signaler stop_event.set() et join les threads
#     pass


if __name__ == '__main__':
    pass  # TODO: Appeler la fonction principale
