"""
Milestone 1: Patterns de base (40 points)
==========================================

This milestone verifies that the student has:
1. Created a valid main.py script
2. Imported threading
3. Imported Queue
4. Imported paho.mqtt.client
5. Created a threading.Event for stop signaling

These tests use AST and regex analysis on main.py.
No student code is executed (threading execution unreliable in CI).
"""

import ast
import re
from pathlib import Path

import pytest


# ---------------------------------------------------------------------------
# Helper: Get repository root
# ---------------------------------------------------------------------------
def get_repo_root():
    """Find the repository root by looking for .github folder."""
    current = Path(__file__).parent.parent
    if (current / ".github").exists():
        return current
    return current


REPO_ROOT = get_repo_root()


# ---------------------------------------------------------------------------
# Test 1.1: Script Exists (8 points)
# ---------------------------------------------------------------------------
def test_script_exists():
    """
    Verify that main.py exists in the repository.

    Expected: main.py file present

    Suggestion: Create main.py with your IoT controller code.
    """
    script_path = REPO_ROOT / "main.py"

    assert script_path.exists(), (
        f"\n\n"
        f"Expected: main.py file in repository root\n"
        f"Actual: File not found at {script_path}\n\n"
        f"Suggestion: Completez le fichier main.py avec votre controleur IoT.\n"
    )


# ---------------------------------------------------------------------------
# Test 1.2: Threading Import (8 points)
# ---------------------------------------------------------------------------
def test_threading_import():
    """
    Verify that threading is imported.

    Expected: 'import threading' or 'from threading import'

    Suggestion: Add:
        import threading
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    has_threading = bool(
        re.search(r'import\s+threading', content)
        or re.search(r'from\s+threading\s+import', content)
    )

    assert has_threading, (
        f"\n\n"
        f"Expected: import threading (or from threading import ...)\n"
        f"Actual: threading not imported\n\n"
        f"Suggestion: Ajoutez en haut du script :\n"
        f"  import threading\n"
        f"\n"
        f"Le module threading permet de creer des threads pour\n"
        f"executer du code en parallele (producteur/consommateur).\n"
    )


# ---------------------------------------------------------------------------
# Test 1.3: Queue Import (8 points)
# ---------------------------------------------------------------------------
def test_queue_import():
    """
    Verify that Queue is imported.

    Expected: 'from queue import Queue' or 'import queue'

    Suggestion: Add:
        from queue import Queue
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    has_queue = bool(
        re.search(r'from\s+queue\s+import', content)
        or re.search(r'import\s+queue', content)
    )

    assert has_queue, (
        f"\n\n"
        f"Expected: from queue import Queue (or import queue)\n"
        f"Actual: Queue not imported\n\n"
        f"Suggestion: Ajoutez en haut du script :\n"
        f"  from queue import Queue\n"
        f"\n"
        f"La Queue est thread-safe et permet la communication\n"
        f"entre le thread producteur et le thread consommateur.\n"
    )


# ---------------------------------------------------------------------------
# Test 1.4: MQTT Import (8 points)
# ---------------------------------------------------------------------------
def test_mqtt_import():
    """
    Verify that paho.mqtt.client is imported.

    Expected: 'import paho.mqtt.client' or 'from paho.mqtt'

    Suggestion: Add:
        import paho.mqtt.client as mqtt
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    has_mqtt = bool(
        re.search(r'import\s+paho\.mqtt', content)
        or re.search(r'from\s+paho\.mqtt', content)
    )

    assert has_mqtt, (
        f"\n\n"
        f"Expected: import paho.mqtt.client (or from paho.mqtt ...)\n"
        f"Actual: paho.mqtt not imported\n\n"
        f"Suggestion: Ajoutez en haut du script :\n"
        f"  import paho.mqtt.client as mqtt\n"
        f"\n"
        f"Le client MQTT permet de publier des donnees capteur\n"
        f"et de recevoir des commandes depuis le broker.\n"
    )


# ---------------------------------------------------------------------------
# Test 1.5: Event Usage (8 points)
# ---------------------------------------------------------------------------
def test_event_usage():
    """
    Verify that threading.Event() is used for stop signaling.

    Expected: 'threading.Event()' or 'Event()' pattern in code

    WHY THIS MATTERS:
    threading.Event is the standard way to signal threads to stop.
    Without it, threads can't be stopped cleanly (Ctrl+C hangs).

    Suggestion: Create a stop event:
        stop_event = threading.Event()
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    # Look for Event() creation (excluding comments)
    lines = content.split("\n")
    code_lines = [line for line in lines if not line.strip().startswith("#")]
    code_content = "\n".join(code_lines)

    has_event = bool(
        re.search(r'threading\.Event\s*\(\s*\)', code_content)
        or re.search(r'\bEvent\s*\(\s*\)', code_content)
    )

    assert has_event, (
        f"\n\n"
        f"Expected: threading.Event() creation for stop signaling\n"
        f"Actual: No Event() found in code\n\n"
        f"WHY THIS MATTERS:\n"
        f"  threading.Event est le mecanisme standard pour signaler\n"
        f"  l'arret propre des threads. Sans lui, Ctrl+C bloque.\n\n"
        f"Suggestion: Creez un evenement d'arret :\n"
        f"  stop_event = threading.Event()\n"
        f"\n"
        f"Puis dans vos threads :\n"
        f"  while not stop_event.is_set():\n"
        f"      # travail...\n"
    )
