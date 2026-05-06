import os, sqlite3

# 👇 1. PEGA LA RUTA DE LA CARPETA DONDE ESTÁS TRABAJANDO
ruta_maestra = r"C:\Users\kwdy\OneDrive\Documentos\Proyectos PowerBI\Proyecto Mercadeo Juliana" 

carpeta = os.path.join(ruta_maestra, "FitLife_Mercadeo")
os.makedirs(carpeta, exist_ok=True)

archivos = {
    "datos.py": "niveles = ['Bronce', 'Plata', 'Oro']",
    "database.py": "import sqlite3\ndef conectar(): return sqlite3.connect('fidelizacion.db')",
    "clientes.py": "class Cliente:\n  def __init__(self, c):\n    self.compras = c\n    self.cat = 'Bronce' if c<100000 else 'Plata' if c<=500000 else 'Oro'\n    self.bono = c*0.10 if self.cat=='Oro' else 0",
    "recompensas.py": "from database import conectar\nclass Sistema:\n  @staticmethod\n  def guardar(n, obj):\n    c = conectar()\n    c.execute('INSERT INTO lealtad (cliente, compras, categoria, bono) VALUES (?,?,?,?)', (n, obj.compras, obj.cat, obj.bono))\n    c.commit()",
    "main.py": "from clientes import Cliente\nfrom recompensas import Sistema\ndef menu():\n  while True:\n    try:\n      n = input('Cliente (o salir): ')\n      if n=='salir': break\n      obj = Cliente(float(input('Compras acumuladas: ')))\n      Sistema.guardar(n, obj)\n      print(f'✅ Nivel {obj.cat}. Bono: ${obj.bono}')\n    except ValueError: print('❌ Digite números válidos.')\nif __name__ == '__main__': menu()"
}

for nom, cont in archivos.items():
    with open(os.path.join(carpeta, nom), "w", encoding="utf-8") as f: f.write(cont.strip())

os.chdir(carpeta)
conn = sqlite3.connect('fidelizacion.db')
conn.execute("CREATE TABLE IF NOT EXISTS lealtad (id INTEGER PRIMARY KEY, cliente TEXT, compras REAL, categoria TEXT, bono REAL)")
datos_mock = [('Carlos', 85000, 'Bronce', 0), ('Ana', 600000, 'Oro', 60000), ('Luis', 250000, 'Plata', 0), ('Marta', 120000, 'Plata', 0), ('Pedro', 900000, 'Oro', 90000), ('Sofia', 45000, 'Bronce', 0), ('Juan', 550000, 'Oro', 55000), ('Diana', 320000, 'Plata', 0), ('Andres', 70000, 'Bronce', 0), ('Laura', 1500000, 'Oro', 150000), ('Diego', 480000, 'Plata', 0), ('Valeria', 95000, 'Bronce', 0), ('Camilo', 750000, 'Oro', 75000), ('Lucia', 200000, 'Plata', 0), ('Mateo', 1100000, 'Oro', 110000)]
conn.executemany("INSERT INTO lealtad (cliente, compras, categoria, bono) VALUES (?,?,?,?)", datos_mock)
conn.commit(); conn.close()
print(f"✅ ¡ÉXITO! Proyecto FitLife actualizado en: {carpeta}")