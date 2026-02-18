import socket

try:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('127.0.0.1', 5000))
    
    # Lire le message de bienvenue
    print(client.recv(1024).decode())

    while True:
        msg = input("Votre calcul (x,y) ou 'q' pour quitter : ")
        client.send(msg.encode())
        
        if msg == 'q':
            break
            
        # Lire la réponse du serveur
        reponse = client.recv(1024).decode()
        print(f"Serveur > {reponse}")

except ConnectionRefusedError:
    print("Erreur : Le serveur n'est pas démarré !")
finally:
    client.close()