import json

equipos = [
    {"nombre": "Barcelona", "pais": "España", "nivelAtaque": 90, "nivelDefensa": 85},
    {"nombre": "Boca", "pais": "Argentina", "nivelAtaque": 80, "nivelDefensa": 88},
    {"nombre": "Alianza", "pais": "Perú", "nivelAtaque": 70, "nivelDefensa": 65}
]

json_data = json.dumps(equipos, indent=4)
print(json_data)