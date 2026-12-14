import csv
from datetime import datetime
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

file_name = "inventaire_parc.csv"

with open(file_name, 'w', newline="") as csvfile:
    writer = csv.writer(csvfile, delimiter=";")
    writer.writerow(["Hostname", "IP_Management","Modele","Version_IOS","Numero_Serie","Uptime"])

    for equipment in equipments :
            ip = equipment["host"]
            print (f"connexion a {ip}")

            try :
                with ConnectHandler(**equipment) as connected:
                    connected.enable()

                    hostname = connected.find_prompt().replace("#", "")

                    version_data = connected.send_command("show version", use_textfsm=True)[0]

                    writer.writerow([
                        hostname,
                        ip,
                        ", ".join(version_data.get("hardware", [])),
                        version_data.get("version", "N/A"),
                        version_data.get("serial", "N/A"),
                        version_data.get("uptime", "N/A")                     
                    ])

                print (f"{hostname} ajoute a l'annuaire")
                
            except Exception as e:
                print(f"connexion echouee a l'hote {ip}: {e}")

    print("ecriture du fichier inventaire_parc.csv termine")