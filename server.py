import socket
import threading

def handle_client(client_socket, address):
    print(f"Connexion reçue de {address}")
    try:
        # Message de bienvenue
        client_socket.send("Bienvenue! Entrez deux nombres 'x,y' pour calculer x^y (ex: 2,3)".encode())
        
        while True:
            try:
                data = client_socket.recv(1024)
                if not data: break
                
                msg = data.decode().strip()
                if msg.lower() == 'q': break
                
                # Traitement du calcul
                print(f"Reçu de {address}: {msg}")
                if ',' in msg:
                    parts = msg.split(',')
                    x = float(parts[0])
                    y = float(parts[1])
                    res = x ** y  # Calcul de la puissance
                    client_socket.send(f"Resultat de {x}^{y} = {res}".encode())
                else:
                    client_socket.send("Erreur: Format incorrect. Utilisez 'x,y'".encode())

            except ValueError:
                client_socket.send("Erreur: Ce ne sont pas des nombres valides.".encode())
    except Exception as e:
        print(f"Erreur: {e}")
    finally:
        print(f"Déconnexion de {address}")
        client_socket.close()

# Démarrage du serveur
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 5000))
server.listen(5)
print("Serveur en écoute sur le port 5000...")

while True:
    client, addr = server.accept()
    # Multi-threading pour gérer plusieurs clients
    threading.Thread(target=handle_client, args=(client, addr)).start()