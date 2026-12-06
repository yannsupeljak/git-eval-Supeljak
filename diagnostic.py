#!/usr/bin/env python3
"""Mini-outil de diagnostic réseau pour le projet BTS CIEL."""

ADRESSE_IP = "192.168.10.20"
MASQUE = "255.255.255.0"
PASSERELLE = "192.168.10.1"

def afficher_config():
    print("Adresse IP :", ADRESSE_IP)
    print("Masque     :", MASQUE)
    print("Passerelle :", PASSERELLE)


if __name__ == "__main__":
    afficher_config()

