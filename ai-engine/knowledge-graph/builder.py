"""
Knowledge Graph Builder for Yoruba Cultural Platform
Constructs and manages relationships between cultural concepts
"""

import json
import networkx as nx
from typing import Dict, List, Any, Optional, Tuple
import pickle
import os

class YorubaKnowledgeGraph:
    def __init__(self):
        """Initialize the knowledge graph"""
        self.graph = nx.DiGraph()  # Directed graph for relationships
        self.node_types = {}
        self.edge_types = {}
        
    def add_node(self, 
                node_id: str, 
                node_type: str, 
                properties: Dict[str, Any]) -> None:
        """
        Add a node to the knowledge graph
        
        Args:
            node_id: Unique identifier for the node
            node_type: Type of node (odu, orisa, concept, practice, etc.)
            properties: Dictionary of node properties
        """
        self.graph.add_node(node_id, **properties)
        self.node_types[node_id] = node_type
    
    def add_edge(self, 
                source: str, 
                target: str, 
                edge_type: str, 
                properties: Dict[str, Any] = None) -> None:
        """
        Add a relationship edge between nodes
        
        Args:
            source: Source node ID
            target: Target node ID
            edge_type: Type of relationship
            properties: Edge properties
        """
        if properties is None:
            properties = {}
        
        self.graph.add_edge(source, target, relationship=edge_type, **properties)
        self.edge_types[(source, target)] = edge_type
    
    def get_related_nodes(self, 
                        node_id: str, 
                        relationship_type: Optional[str] = None,
                        direction: str = "both") -> List[Dict[str, Any]]:
        """
        Get nodes related to a given node
        
        Args:
            node_id: Starting node
            relationship_type: Filter by relationship type
            direction: "incoming", "outgoing", or "both"
            
        Returns:
            List of related nodes with their relationships
        """
        related = []
        
        if direction in ["outgoing", "both"]:
            for target in self.graph.successors(node_id):
                edge_data = self.graph.get_edge_data(node_id, target)
                if relationship_type is None or edge_data.get('relationship') == relationship_type:
                    related.append({
                        'node_id': target,
                        'node_data': self.graph.nodes[target],
                        'relationship': edge_data.get('relationship'),
                        'direction': 'outgoing',
                        'properties': edge_data
                    })
        
        if direction in ["incoming", "both"]:
            for source in self.graph.predecessors(node_id):
                edge_data = self.graph.get_edge_data(source, node_id)
                if relationship_type is None or edge_data.get('relationship') == relationship_type:
                    related.append({
                        'node_id': source,
                        'node_data': self.graph.nodes[source],
                        'relationship': edge_data.get('relationship'),
                        'direction': 'incoming',
                        'properties': edge_data
                    })
        
        return related
    
    def find_path(self, source: str, target: str) -> List[Dict[str, Any]]:
        """
        Find shortest path between two nodes
        
        Args:
            source: Starting node
            target: Target node
            
        Returns:
            List of nodes and edges in the path
        """
        try:
            path = nx.shortest_path(self.graph, source, target)
            path_edges = []
            
            for i in range(len(path) - 1):
                edge_data = self.graph.get_edge_data(path[i], path[i + 1])
                path_edges.append({
                    'from': path[i],
                    'to': path[i + 1],
                    'relationship': edge_data.get('relationship'),
                    'properties': edge_data
                })
            
            return {
                'path': path,
                'edges': path_edges,
                'length': len(path) - 1
            }
        except nx.NetworkXNoPath:
            return []
    
    def get_subgraph(self, node_id: str, depth: int = 2) -> 'YorubaKnowledgeGraph':
        """
        Extract subgraph around a node
        
        Args:
            node_id: Center node
            depth: How many levels to include
            
        Returns:
            New YorubaKnowledgeGraph containing the subgraph
        """
        # Get nodes within specified depth
        subgraph_nodes = {node_id}
        current_level = {node_id}
        
        for _ in range(depth):
            next_level = set()
            for n in current_level:
                next_level.update(self.graph.successors(n))
                next_level.update(self.graph.predecessors(n))
            subgraph_nodes.update(next_level)
            current_level = next_level
        
        # Create subgraph
        subgraph = self.graph.subgraph(subgraph_nodes).copy()
        
        # Create new knowledge graph instance
        kg = YorubaKnowledgeGraph()
        kg.graph = subgraph
        
        # Copy node types and edge types
        for node in subgraph.nodes():
            kg.node_types[node] = self.node_types[node]
        
        for edge in subgraph.edges():
            kg.edge_types[edge] = self.edge_types[edge]
        
        return kg
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get graph statistics"""
        return {
            'total_nodes': self.graph.number_of_nodes(),
            'total_edges': self.graph.number_of_edges(),
            'node_types': list(set(self.node_types.values())),
            'edge_types': list(set(self.edge_types.values())),
            'density': nx.density(self.graph),
            'is_connected': nx.is_weakly_connected(self.graph),
            'average_clustering': nx.average_clustering(self.graph.to_undirected())
        }


class CulturalConceptBuilder:
    """Builder for creating cultural concept relationships"""
    
    def __init__(self, kg: YorubaKnowledgeGraph):
        self.kg = kg
    
    def build_odu_relationships(self, odu_data: List[Dict[str, Any]]) -> None:
        """Build relationships between Odù"""
        # Add Odù nodes
        for odu in odu_data:
            self.kg.add_node(
                f"odu_{odu['id']}",
                "odu",
                {
                    "name_yoruba": odu.get('name_yoruba'),
                    "name_english": odu.get('name_english'),
                    "number": odu.get('number'),
                    "element": odu.get('element'),
                    "symbolism": odu.get('symbolism')
                }
            )
        
        # Add relationships between Odù
        for i, odu1 in enumerate(odu_data):
            for j, odu2 in enumerate(odu_data):
                if i != j:
                    # Create relationships based on complementary elements
                    if self._are_elements_complementary(odu1.get('element'), odu2.get('element')):
                        self.kg.add_edge(
                            f"odu_{odu1['id']}",
                            f"odu_{odu2['id']}",
                            "complementary",
                            {"strength": 0.8, "reason": "elemental_compatibility"}
                        )
                    
                    # Create sequential relationships
                    if odu2.get('number') == odu1.get('number') + 1:
                        self.kg.add_edge(
                            f"odu_{odu1['id']}",
                            f"odu_{odu2['id']}",
                            "sequential",
                            {"strength": 0.9, "reason": "numerical_sequence"}
                        )
    
    def build_orisa_relationships(self, orisa_data: List[Dict[str, Any]]) -> None:
        """Build relationships between Orisa"""
        # Add Orisa nodes
        for orisa in orisa_data:
            self.kg.add_node(
                f"orisa_{orisa['id']}",
                "orisa",
                {
                    "name_yoruba": orisa.get('name_yoruba'),
                    "name_english": orisa.get('name_english'),
                    "domain": orisa.get('domain'),
                    "attributes": orisa.get('attributes'),
                    "symbols": orisa.get('symbols')
                }
            )
        
        # Add relationships between Orisa
        for orisa in orisa_data:
            # Family relationships
            if orisa.get('parent'):
                self.kg.add_edge(
                    f"orisa_{orisa['parent']}",
                    f"orisa_{orisa['id']}",
                    "parent_child",
                    {"strength": 1.0, "reason": "family_relationship"}
                )
            
            # Domain relationships
            for other_orisa in orisa_data:
                if orisa['id'] != other_orisa['id']:
                    if self._domains_related(orisa.get('domain'), other_orisa.get('domain')):
                        self.kg.add_edge(
                            f"orisa_{orisa['id']}",
                            f"orisa_{other_orisa['id']}",
                            "domain_related",
                            {"strength": 0.7, "reason": "domain_similarity"}
                        )
    
    def build_concept_relationships(self) -> None:
        """Build relationships between abstract concepts"""
        concepts = [
            {"id": "iwapele", "name": "Ìwàpẹ̀lẹ́", "category": "virtue"},
            {"id": "ase", "name": "Àṣẹ", "category": "energy"},
            {"id": "ori", "name": "Ori", "category": "consciousness"},
            {"id": "egungun", "name": "Egungun", "category": "ancestry"}
        ]
        
        # Add concept nodes
        for concept in concepts:
            self.kg.add_node(
                concept['id'],
                "concept",
                {
                    "name": concept['name'],
                    "category": concept['category']
                }
            )
        
        # Add relationships between concepts
        self.kg.add_edge("iwapele", "ase", "activates", {"strength": 0.9})
        self.kg.add_edge("ase", "ori", "empowers", {"strength": 0.8})
        self.kg.add_edge("ori", "egungun", "connects_to", {"strength": 0.7})
    
    def _are_elements_complementary(self, elem1: str, elem2: str) -> bool:
        """Check if two elements are complementary"""
        complementary_pairs = [
            ("light", "dark"),
            ("fire", "water"),
            ("earth", "air"),
            ("creation", "destruction")
        ]
        
        return (elem1, elem2) in complementary_pairs or (elem2, elem1) in complementary_pairs
    
    def _domains_related(self, domain1: str, domain2: str) -> bool:
        """Check if two domains are related"""
        related_domains = {
            "divination": ["wisdom", "knowledge", "destiny"],
            "justice": ["war", "technology", "iron"],
            "creation": ["wisdom", "purity", "white"],
            "water": ["fertility", "love", "beauty"],
            "lightning": ["fire", "justice", "power"],
            "messenger": ["communication", "crossroads", "opportunity"]
        }
        
        return domain2 in related_domains.get(domain1, [])


class KnowledgeGraphExporter:
    """Export knowledge graph in various formats"""
    
    @staticmethod
    def to_json(kg: YorubaKnowledgeGraph, file_path: str) -> None:
        """Export knowledge graph to JSON format"""
        data = {
            "nodes": [
                {
                    "id": node_id,
                    "type": kg.node_types[node_id],
                    "properties": node_data
                }
                for node_id, node_data in kg.graph.nodes(data=True)
            ],
            "edges": [
                {
                    "source": source,
                    "target": target,
                    "relationship": edge_data.get('relationship'),
                    "properties": edge_data
                }
                for source, target, edge_data in kg.graph.edges(data=True)
            ]
        }
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    @staticmethod
    def to_pickle(kg: YorubaKnowledgeGraph, file_path: str) -> None:
        """Export knowledge graph to pickle format"""
        with open(file_path, 'wb') as f:
            pickle.dump(kg, f)
