import os
import csv
from datetime import datetime
from netmiko import ConnectHandler

USER = os.getenv("CISCO_USER", "admin")
PASS = os.getenv("CISCO_PASS", "cisco")
SECRET = os.getenv("CISCO_SECRET", "cisco")


equipments = [
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.2",
        "username": USER,
        "password": PASS,
        "secret": SECRET
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.3",
        "username": USER,
        "password": PASS,
        "secret": SECRET
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.4",
        "username": USER,
        "password": PASS,
        "secret": SECRET
    },
]

Obligatoires = {
    "ip ssh version 2",
    "ntp server",
    "banner motd"
}

Interdites = {
    "transport input telnet",
    "transport input all"
}

file_name = "rapport_parc_reseau.csv"

with open(file_name, 'w', newline="") as csvfile:
    writer = csv.writer(csvfile, delimiter=";")
    writer.writerow(["Hostname", "IP_Management","Modele","Version_IOS","Numero_Serie","Uptime","Conformite","Ecarts detecters"])

    for equipment in equipments :
            i = 0
            m = 0
            p = 0
            ip = equipment["host"]
            print (f"connexion a l'hote {ip}:")

            try :
                with ConnectHandler(**equipment) as connected:
                    connected.enable()

                    hostname = connected.find_prompt().replace("#", "")

                    version_data = connected.send_command("show version", use_textfsm=True)[0]

                    running = connected.send_command("show running-config")

                print (f"{hostname} ajoute a l'annuaire")

                manquantes = []

                presentes = []

                for ligne in Obligatoires :
                    if ligne in running :
                        i = i+1
                    else:
                        m = m+1
                        manquantes.append(ligne)

                for ligne in Interdites :
                    if ligne not in running:
                        i = i+1
                    else:
                        p = p + 1
                        presentes.append(ligne)


                ecarts = [f"Manques: {ligne}" for ligne in manquantes] + [f"Interdit: {ligne}" for ligne in presentes]


                writer.writerow([
                    hostname,
                    ip,
                    ", ".join(version_data.get("hardware", [])),
                    version_data.get("version", "N/A"),
                    version_data.get("serial", "N/A"),
                    version_data.get("uptime", "N/A"),
                    f"{i}/5",
                    ", ".join(ecarts) if ecarts else "Aucun"                 
                    ])
            except Exception as e:
                print(f"connexion echouee a l'hote {ip}: {e}")

    print(f"ecriture du fichier {file_name} le {datetime.now():%Y-%m-%d} termine")