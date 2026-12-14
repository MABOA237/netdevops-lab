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


Obligatoires = {
    "ip ssh version 2",
    "ntp server",
    "banner motd"
}

Interdites = {
    "transport input telnet",
    "transport input all"
}

for equipment in equipments :
    i = 0
    m = 0
    p = 0
    ip = equipment["host"]
    print (f"connexion a l'hote {ip}:")

    try:

        with ConnectHandler(**equipment) as connected:
            connected.enable()

            hostname = connected.find_prompt().replace('#',"")

            running = connected.send_command("show running-config")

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

        print (f"fin de l'evaluation de l'hote {hostname} {ip}: {i}/5")
        if i == 5 :
            print ("Bravo la configuration est conforme\n\n")
        else:
            if m != 0 :
                print (f"voici les regles manquantes\n{', '.join(manquantes)}\n")
            if p != 0 :
                print (f"voici les regles qui ne devraient pas etre presentes:\n{', '.join(presentes)}\n\n")

    except Exception as e:
        print (f"erreur de connexion a l'hote {ip}:{e}")