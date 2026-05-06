from clientes import Cliente
from recompensas import Sistema
def menu():
  while True:
    try:
      n = input('Cliente (o salir): ')
      if n=='salir': break
      obj = Cliente(float(input('Compras acumuladas: ')))
      Sistema.guardar(n, obj)
      print(f'✅ Nivel {obj.cat}. Bono: ${obj.bono}')
    except ValueError: print('❌ Digite números válidos.')
if __name__ == '__main__': menu()