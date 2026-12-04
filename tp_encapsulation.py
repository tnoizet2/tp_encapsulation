class Ordinateur:


    def __init__(self, nom, ram):
        self._nom = nom
        self._ram = ram
        self._en_panne = False

    def declarer_panne(self):
        self._en_panne = True

    def declarer_reparer(self):
        self._en_panne = False

    def est_puissant(self):
        if self._ram >= 16:
            return True
        else:
            return False  
        

    def ajouter_ram(self, go):
        if go > 0:
            self._ram += go
            return True
        else:
            return False
    def __str__(self):
        texte = self._nom + " (" + str(self._ram) + " Go)"
        if self._en_panne:
         texte = texte + " - EN PANNE"
        return texte
    
    def set_ram(self, ram):
         if ram > 0:
          self._ram = ram
          return True
         return False            
    def get_nom(self):
        return self._nom

    def get_ram(self):
        return self._ram        
             
pc1 = Ordinateur("PC01", 8)
pc2 = Ordinateur("PC02", 16)
pc3 = Ordinateur("PC03", 3)

print(pc1,pc2,pc3)
print(pc1.set_ram(16))
print(pc2.set_ram(0))
print(pc1.set_ram(-4))
