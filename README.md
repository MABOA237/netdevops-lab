# NetDevOps Lab — Automatisation Réseau Cisco IOS avec Python

Collection de scripts Python développés pour automatiser l'exploitation, la sauvegarde, l'audit de sécurité et le contrôle de conformité d'une infrastructure réseau Cisco IOS (lab émulé sous GNS3 / PNETLab).

## Architecture du Lab
- **Topologie :** 2 routeurs (`R1`, `R2` - IOSv) et 1 commutateur (`S1` - IOSv-L2)
- **Réseau d'administration :** `192.168.122.0/24` (accès SSHv2)
- **Technologies :** Python 3, Netmiko, TextFSM, `difflib`, CSV

---

## Structure du Dépôt

### 1. `Projet 1A/` — Inventaire dynamique du parc
- **Script :** `projet_1A.py`
- **Fonctionnement :** Connexion SSH multi-équipements et extraction structurée des informations système (`show version` via **TextFSM**).
- **Livrable :** Export automatique vers `inventaire_parc.csv` (Hostname, IP, modèle matériel, version IOS, numéro de série, uptime).

### 2. `Projet 1B/` — Détection de dérive de configuration (*Drift Detection*)
- **Script :** `projet_1B.py`
- **Fonctionnement :** Sauvegarde d'une configuration de référence (`backups_ref/`) nettoyée via `| begin version`, puis comparaison avec la `running-config` actuelle à l'aide de `difflib.unified_diff`.
- **Livrable :** Affichage ciblé des lignes ajoutées (`+`) ou supprimées (`-`) en cas de modification non autorisée.

### 3. `Projet 1C/` — Audit de conformité sécurité
- **Script :** `projet_1C.py`
- **Fonctionnement :** Analyse de la `running-config` face à une politique de sécurité :
  - *Règles obligatoires :* `ip ssh version 2`, `ntp server`, `banner motd`
  - *Règles interdites :* `transport input telnet`, `transport input all`
- **Livrable :** Calcul d'un score de conformité (`/5`) et listing des écarts par équipement.

### 4. `Projet R1/` — Outil unifié Inventaire & Audit
- **Script :** `projet_R1.py`
- **Fonctionnement :** Fusion des modules **1A** et **1C** en une seule session SSH par équipement pour optimiser le temps d'exécution.
- **Livrable :** Génération d'un rapport consolidé `rapport_parc_reseau.csv` incluant l'inventaire matériel/logiciel, le score de conformité et le détail précis des règles manquantes ou interdites.

---