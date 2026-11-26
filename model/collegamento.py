from dataclasses import dataclass
from model.filiale import Filiale

@dataclass
class Collegamento:
    filiale1: Filiale
    filiale2: Filiale
    importo_medio: float

    def __str__(self):
        return f"{self.filiale1} <-> {self.filiale2} | Importo medio: €{self.importo_medio:.2f}"

    def __repr__(self):
        return f"{self.filiale1} <-> {self.filiale2} | Importo medio: €{self.importo_medio:.2f}"