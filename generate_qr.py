import qrcode
import os
import csv

folder = "qr_codes"

if not os.path.exists(folder):
    os.makedirs(folder)

try:
    with open("links.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["nombre"]
            link = row["link"]

            filepath = os.path.join(folder, f"{name}.png")

            qr = qrcode.make(link)
            qr.save(filepath)

            print(f"QR generado: {filepath}")

except FileNotFoundError:
    print("Error: no se encontró el archivo links.csv")

except KeyError:
    print("Error: el archivo CSV debe tener columnas 'nombre' y 'link'")