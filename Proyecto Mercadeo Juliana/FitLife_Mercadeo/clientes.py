class Cliente:
  def __init__(self, c):
    self.compras = c
    self.cat = 'Bronce' if c<100000 else 'Plata' if c<=500000 else 'Oro'
    self.bono = c*0.10 if self.cat=='Oro' else 0