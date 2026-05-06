from database import conectar
class Sistema:
  @staticmethod
  def guardar(n, obj):
    c = conectar()
    c.execute('INSERT INTO lealtad (cliente, compras, categoria, bono) VALUES (?,?,?,?)', (n, obj.compras, obj.cat, obj.bono))
    c.commit()