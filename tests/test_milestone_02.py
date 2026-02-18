"""
Milestone 2: Integration avancee (60 points)
=============================================

This milestone verifies that the student has:
1. Defined producer/consumer functions with Queue usage
2. Implemented on_message callback with JSON parsing
3. Implemented graceful shutdown (KeyboardInterrupt + stop_event.set)
4. Used sleep decomposition (small sleep + stop_event check)
5. No hardcoded API credentials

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
# Test 2.1: Producer/Consumer Functions (12 points)
# ---------------------------------------------------------------------------
def test_producer_consumer_functions():
    """
    Verify that producer and consumer functions are defined.

    Expected: At least 2 function definitions related to data flow
    (producer/consumer pattern with Queue usage)

    Suggestion: Define producer and consumer functions:
        def producer(queue, stop_event, interval=5):
            while not stop_event.is_set():
                queue.put(reading)
                ...

        def consumer(queue, client, stop_event):
            while not stop_event.is_set():
                data = queue.get(timeout=1)
                ...
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    try:
        tree = ast.parse(content)
    except SyntaxError:
        pytest.skip("Syntax error in main.py")

    # Find all function definitions
    func_defs = [
        node.name
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    ]

    # Look for producer/consumer pattern names
    producer_names = [
        n for n in func_defs
        if any(kw in n.lower() for kw in ["produc", "read", "sensor", "lecture"])
    ]

    consumer_names = [
        n for n in func_defs
        if any(kw in n.lower() for kw in ["consum", "publish", "send", "envoi"])
    ]

    # Also check for queue usage in function bodies
    has_queue_usage = bool(
        re.search(r'queue\.put\s*\(', content)
        or re.search(r'\.put\s*\(', content)
    )
    has_queue_get = bool(
        re.search(r'queue\.get\s*\(', content)
        or re.search(r'\.get\s*\(.*timeout', content)
    )

    has_pattern = (
        (len(producer_names) >= 1 and len(consumer_names) >= 1)
        or (len(func_defs) >= 2 and has_queue_usage and has_queue_get)
    )

    assert has_pattern, (
        f"\n\n"
        f"Expected: Producer and consumer function definitions with Queue usage\n"
        f"Actual: Functions found: {func_defs}\n"
        f"  Producer-like: {producer_names}, Consumer-like: {consumer_names}\n"
        f"  Queue.put: {'found' if has_queue_usage else 'MISSING'}, "
        f"Queue.get: {'found' if has_queue_get else 'MISSING'}\n\n"
        f"Suggestion: Definissez les fonctions producteur et consommateur :\n"
        f"  def producer(queue, stop_event, interval=5):\n"
        f"      while not stop_event.is_set():\n"
        f"          queue.put(reading)\n"
        f"          ...\n\n"
        f"  def consumer(queue, client, stop_event):\n"
        f"      while not stop_event.is_set():\n"
        f"          data = queue.get(timeout=1)\n"
        f"          ...\n"
    )


# ---------------------------------------------------------------------------
# Test 2.2: on_message Callback (12 points)
# ---------------------------------------------------------------------------
def test_on_message_callback():
    """
    Verify that on_message callback is defined with JSON parsing.

    Expected: 'on_message' function definition AND json.loads usage

    WHY THIS MATTERS:
    The on_message callback enables bidirectional MQTT communication.
    JSON parsing allows structured command handling.

    Suggestion: Define the callback:
        def on_message(client, userdata, msg):
            payload = json.loads(msg.payload.decode())
            print(f"Command: {payload}")
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    # Look for on_message function (excluding comments)
    lines = content.split("\n")
    code_lines = [line for line in lines if not line.strip().startswith("#")]
    code_content = "\n".join(code_lines)

    has_on_message = bool(re.search(r'def\s+on_message\s*\(', code_content))
    has_json_loads = bool(
        re.search(r'json\.loads\s*\(', code_content)
        or re.search(r'import\s+json', code_content)
    )

    assert has_on_message and has_json_loads, (
        f"\n\n"
        f"Expected: on_message callback with JSON parsing\n"
        f"Actual: on_message={'found' if has_on_message else 'MISSING'}, "
        f"json={'found' if has_json_loads else 'MISSING'}\n\n"
        f"WHY THIS MATTERS:\n"
        f"  Le callback on_message active la communication MQTT bidirectionnelle.\n"
        f"  Le parsing JSON permet de traiter des commandes structurees.\n\n"
        f"Suggestion: Definissez le callback :\n"
        f"  def on_message(client, userdata, msg):\n"
        f"      try:\n"
        f"          payload = json.loads(msg.payload.decode())\n"
        f"          print(f\"Commande: {{payload}}\")\n"
        f"      except json.JSONDecodeError:\n"
        f"          print(\"Erreur parsing JSON\")\n"
    )


# ---------------------------------------------------------------------------
# Test 2.3: Graceful Shutdown (12 points)
# ---------------------------------------------------------------------------
def test_graceful_shutdown():
    """
    Verify that graceful shutdown is implemented.

    Expected: KeyboardInterrupt handling AND stop_event.set() call

    WHY THIS MATTERS:
    Without graceful shutdown, Ctrl+C leaves threads running,
    MQTT connections open, and resources leaked.

    Suggestion: Handle Ctrl+C properly:
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            stop_event.set()
            thread.join(timeout=5)
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    # Look for shutdown patterns (excluding comments)
    lines = content.split("\n")
    code_lines = [line for line in lines if not line.strip().startswith("#")]
    code_content = "\n".join(code_lines)

    has_keyboard_interrupt = bool(re.search(r'KeyboardInterrupt', code_content))
    has_stop_set = bool(
        re.search(r'stop_event\.set\s*\(\s*\)', code_content)
        or re.search(r'event\.set\s*\(\s*\)', code_content)
        or re.search(r'\.set\s*\(\s*\)', code_content)
    )

    assert has_keyboard_interrupt and has_stop_set, (
        f"\n\n"
        f"Expected: Graceful shutdown (KeyboardInterrupt + stop_event.set())\n"
        f"Actual: KeyboardInterrupt={'found' if has_keyboard_interrupt else 'MISSING'}, "
        f"stop_event.set()={'found' if has_stop_set else 'MISSING'}\n\n"
        f"WHY THIS MATTERS:\n"
        f"  Sans arret propre, Ctrl+C laisse les threads actifs,\n"
        f"  les connexions MQTT ouvertes, et les ressources non liberees.\n\n"
        f"Suggestion: Gerez Ctrl+C proprement :\n"
        f"  try:\n"
        f"      while True:\n"
        f"          time.sleep(1)\n"
        f"  except KeyboardInterrupt:\n"
        f"      stop_event.set()\n"
        f"      thread.join(timeout=5)\n"
    )


# ---------------------------------------------------------------------------
# Test 2.4: Sleep Decomposition (12 points)
# ---------------------------------------------------------------------------
def test_sleep_decomposition():
    """
    Verify that sleep is decomposed for responsive shutdown.

    Expected: A loop pattern with time.sleep(1) and stop_event checking

    WHY THIS MATTERS:
    time.sleep(30) blocks for 30 seconds, ignoring stop_event.
    Decomposed sleep (1-second chunks with stop check) allows
    the thread to react within 1 second of stop signal.

    Suggestion: Decompose long sleeps:
        for _ in range(interval):
            if stop_event.is_set():
                break
            time.sleep(1)
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    # Look for sleep decomposition patterns (excluding comments)
    lines = content.split("\n")
    code_lines = [line for line in lines if not line.strip().startswith("#")]
    code_content = "\n".join(code_lines)

    # Pattern 1: for loop near sleep(1) with stop check
    has_for_sleep = bool(
        re.search(r'for\s+.+\s+in\s+range\s*\(', code_content)
        and re.search(r'time\.sleep\s*\(\s*1\s*\)', code_content)
    )

    # Pattern 2: while loop with small sleep and stop check
    has_while_sleep = bool(
        re.search(r'while\s+not\s+.*stop.*\.is_set', code_content)
        and re.search(r'time\.sleep\s*\(\s*1\s*\)', code_content)
    )

    # Pattern 3: any small sleep near stop check
    has_decomposed = bool(
        re.search(r'time\.sleep\s*\(\s*[01]\s*\.?\d*\s*\)', code_content)
        and (
            re.search(r'stop.*\.is_set\s*\(\s*\)', code_content)
            or re.search(r'event\.is_set\s*\(\s*\)', code_content)
        )
    )

    assert has_for_sleep or has_while_sleep or has_decomposed, (
        f"\n\n"
        f"Expected: Sleep decomposition (small sleep + stop_event check)\n"
        f"Actual: No decomposed sleep pattern found\n\n"
        f"WHY THIS MATTERS:\n"
        f"  time.sleep(30) bloque pendant 30 secondes sans reagir.\n"
        f"  Le sleep decompose (1 seconde) permet de reagir en < 1s.\n\n"
        f"Suggestion: Decomposez les longs sleeps :\n"
        f"  # Au lieu de time.sleep(30) :\n"
        f"  for _ in range(interval):\n"
        f"      if stop_event.is_set():\n"
        f"          break\n"
        f"      time.sleep(1)\n"
    )


# ---------------------------------------------------------------------------
# Test 2.5: No Hardcoded Credentials (12 points)
# ---------------------------------------------------------------------------
def test_no_hardcoded_credentials():
    """
    SECURITY: Verify that no API keys are hardcoded in the code.

    Expected: No 'aio_xxxxx' patterns in code

    WHY THIS MATTERS:
    Hardcoded API keys in public repos are a security risk.
    Anyone can use your key and exhaust your quota or access your data.

    Suggestion: Use environment variables:
        AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    # Adafruit IO keys start with "aio_" followed by alphanumeric characters
    has_hardcoded_key = re.search(r'["\']aio_[a-zA-Z0-9]{20,}["\']', content)

    assert not has_hardcoded_key, (
        f"\n\n"
        f"SECURITY WARNING: Hardcoded API key detected!\n\n"
        f"Expected: No API keys in source code\n"
        f"Actual: Found pattern matching Adafruit IO key\n\n"
        f"WHY THIS MATTERS:\n"
        f"  - Les depots publics exposent vos cles a tout le monde\n"
        f"  - N'importe qui peut utiliser votre quota ou acceder a vos donnees\n"
        f"  - Les cles peuvent etre revoquees, cassant votre code\n\n"
        f"Suggestion: Utilisez des variables d'environnement :\n"
        f"  AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')\n"
        f"\n"
        f"Configurez la variable avant d'executer :\n"
        f"  export ADAFRUIT_IO_KEY='your_key_here'\n"
    )
