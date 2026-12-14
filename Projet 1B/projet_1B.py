import os
from difflib import unified_diff
from netmiko import ConnectHandler

equipments = [
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.2",
        "username": "admin",
        "password": "Mejj_2064",
        "secret": "cisco"
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.3",
        "username": "admin",
        "password": "Mejj_2064",
        "secret": "cisco"
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.4",
        "username": "admin",
        "password": "Mejj_2064",
        "secret": "cisco"
    },    
]

path = "/home/mejj/netdevops-lab/Projet 1B/backups_ref"

os.makedirs(path, exist_ok=True)

for equipment in equipments:
    ip = equipment["host"]
    print (f"Connexion a l'hote{ip}")

    try:

        with ConnectHandler(**equipment) as connected:
            connected.enable()

            hostname = connected.find_prompt().replace("#", "")

            file = f"{path}/{hostname}_ref.txt"

            running = connected.send_command("show running-config | begin version")

            if not os.path.exists(file) :
                with open(file, 'w', encoding="Utf-8") as ref:
                    ref.write(running)
                    print (f"Ajout du fichier de configuration de l'hote {ip}")
                    continue
            
            with open(file, 'r', encoding="Utf-8") as ref:
                references = ref.read().splitlines()

            difference = list(unified_diff(references, running.splitlines(), fromfile=f"{hostname} ref de base", tofile=f"{hostname} ref actuel", lineterm="\n"))

            if difference == [] :
                print (f"Le fichier de configuration courant de l'hote{ip} n'a pas ete modifie")
            else:
                print (f"Alerte, changement dans le fichier de configuration")
                for ligne in difference :
                    print(ligne)
                

    except Exception as e:
        print (f"erreur de l'operation pour l'hote {ip}: {e}")