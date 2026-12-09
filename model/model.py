import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._id_map={}
        self._dao=DAO()

    def build_graph(self, year: int):
        self.G.clear()
        self._id_map={}

        stazioni=self._dao.get_all_stazioni()
        if stazioni!=None:
            for s in stazioni:
                self._id_map[s.id]=s

        tratte=self._dao.get_tratte_by_anno(year)
        if tratte!=None:
            for t in tratte:
                u=self._id_map[t.id_stazione1]
                v=self._id_map[t.id_stazione2]
                self.G.add_edge(u, v)

    def get_nodes(self):
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        return len(list(nx.connected_components(self.G)))

    def get_reachable(self, start):
        a=self.get_reachable_bfs_tree(start)
        b=self.get_reachable_iterative(start)
        return a

    def get_reachable_bfs_tree(self, start):
        tree=nx.bfs_tree(self.G, start)
        raggiungibili=list(tree.nodes())
        raggiungibili.remove(start)
        return raggiungibili

    def get_reachable_iterative(self, start):
        visitati=[start]
        da_visitare=[start]

        while len(da_visitare)>0:
            nodo=da_visitare.pop(0)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    visitati.append(vicino)
                    da_visitare.append(vicino)

        visitati.remove(start)
        return visitati
