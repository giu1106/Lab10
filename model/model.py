from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold: float) -> bool:
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        filiali_map = DAO.get_all_filiali()
        collegamenti = DAO.get_collegamenti_medi()

        if filiali_map is None or collegamenti is None:
            return False

        self._nodes = list(filiali_map.values())
        self.G.add_nodes_from(self._nodes)

        for c in collegamenti:
            if c["importo_medio"] >= threshold:
                u = filiali_map[c["f1"]]
                v = filiali_map[c["f2"]]
                self.G.add_edge(u, v, weight=c["importo_medio"])

        self._edges = list(self.G.edges(data=True))
        return True

    def get_num_edges(self) -> int:
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self) -> int:
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))