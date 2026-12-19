#!/usr/bin/env bash
# Lance le site en local et l'ouvre dans le navigateur. Ctrl+C pour arrêter.
#   ./lancer.sh          accessible depuis cet ordinateur seulement
#   ./lancer.sh --wifi   accessible aussi depuis un téléphone sur le même réseau
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
command -v python3 >/dev/null || { echo "Python 3 est nécessaire (python3 introuvable)." >&2; exit 1; }

case "${1:-}" in
  "") hote=127.0.0.1 ;;
  --wifi) hote=0.0.0.0 ;;
  *) echo "Usage : ./lancer.sh [--wifi]" >&2; exit 2 ;;
esac

exec python3 -u -c '
import http.server, socket, sys, webbrowser
hote = sys.argv[1]
for port in range(8080, 8100):  # premier port libre
    try:
        serveur = http.server.ThreadingHTTPServer((hote, port), http.server.SimpleHTTPRequestHandler)
        break
    except OSError:
        pass
else:
    sys.exit("Aucun port libre entre 8080 et 8099.")
url = f"http://localhost:{port}/"
print(f"Site lancé : {url}   (Ctrl+C pour arrêter)")
if hote == "0.0.0.0":
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1", 9))  # aucun envoi : sert à connaître l adresse locale
            print(f"Sur le téléphone : http://{s.getsockname()[0]}:{port}/")
    except OSError:
        print("Adresse Wi-Fi introuvable : êtes-vous connecté au réseau ?")
webbrowser.open(url)
try:
    serveur.serve_forever()
except KeyboardInterrupt:
    print("\nArrêté.")
' "$hote"
