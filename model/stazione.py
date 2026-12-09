class Stazione:
    def __init__(self, id, nome, localita, altitudine, binari, attiva):
        self.id=id
        self.nome=nome
        self.localita=localita
        self.altitudine=altitudine
        self.binari=binari
        self.attiva=attiva

    def __eq__(self, other):
        return isinstance(other, Stazione) and self.id==other.id

    def __hash__(self):
        return hash(self.id)

    def __str__(self):
        return self.nome