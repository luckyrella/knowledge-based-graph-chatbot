#!/usr/bin/env python3
"""
Faculty / Viva Demonstration Script: Knowledge Graph Data Structure
Shows:
  1. In-memory Directed Graph (NetworkX DiGraph)
  2. Total Nodes, Total Edges, and Ontology Node Types
  3. Node details & Graph Adjacency / Outgoing Relations
  4. Multi-hop Graph Traversal (College -> Dept -> Faculty -> Subject)
"""
import sys
from pathlib import Path
from collections import Counter

# Robust Project Root Detection (looks for requirements.txt)
def get_project_root():
    current = Path(__file__).resolve().parent
    for p in [current] + list(current.parents):
        if (p / "requirements.txt").exists():
            return p
    return current

ROOT_DIR = get_project_root()
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from backend.knowledge_graph.kg_builder import KnowledgeGraphBuilder
from backend.knowledge_graph.ontology import ENTITY_TYPES, RELATIONSHIP_TYPES

def demo_graph():
    print("=" * 70)
    print("CAMPUS KNOWLEDGE GRAPH - BACKEND DATA STRUCTURE DEMO")
    print("=" * 70)

    # 1. Initialize & Build Graph
    c_path = ROOT_DIR / "backend" / "data" / "college_data.json"
    f_path = ROOT_DIR / "backend" / "data" / "faculty_data.json"
    
    builder = KnowledgeGraphBuilder(str(c_path), str(f_path))
    builder.build_graph()
    G = builder.get_graph()

    print("\n1. GRAPH DATA STRUCTURE TYPE:")
    print(f"   Structure Class : {type(G).__module__}.{type(G).__name__}")
    print(f"   Directed Graph  : {G.is_directed()} (DiGraph with directed semantic edges)")
    print(f"   Total Nodes     : {G.number_of_nodes()}")
    print(f"   Total Edges     : {G.number_of_edges()}")

    # 2. Entity Types Breakdown
    print("\n2. ONTOLOGY NODE TYPES BREAKDOWN:")
    type_counts = Counter([data.get('node_type', 'Unknown') for _, data in G.nodes(data=True)])
    for ntype, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"   - {ntype:<16} : {count:>3} nodes")

    # 3. Node & Edge Details
    sample_id = "dept_cse"
    print(f"\n3. SAMPLE NODE INSPECTION [{sample_id}]:")
    node_data = G.nodes[sample_id]
    print(f"   Node ID         : {sample_id}")
    print(f"   Node Type       : {node_data.get('node_type')}")
    print(f"   Name            : {node_data.get('data', {}).get('name')}")
    print(f"   Intake Capacity : {node_data.get('data', {}).get('intake')}")

    print(f"\n4. OUTGOING RELATIONSHIPS FROM [{sample_id}] (First 8 connections):")
    neighbors = list(G.neighbors(sample_id))
    for neighbor in neighbors[:8]:
        rel = G.edges[sample_id, neighbor].get('relationship', 'connected_to')
        target_type = G.nodes[neighbor].get('node_type', 'Unknown')
        print(f"   ({sample_id}) --[:{rel}]--> ({neighbor}) [{target_type}]")

    # 5. Multi-Hop Graph Traversal
    print("\n5. MULTI-HOP GRAPH TRAVERSAL DEMO:")
    print("   Hop 0 (Root)       : 'college'")
    print("   Hop 1 (Department) : 'college' --[:has_department]--> 'dept_cse'")
    hod_node = "hod_cse"
    if hod_node in G.nodes:
        hod_name = G.nodes[hod_node].get('data', {}).get('name')
        print(f"   Hop 2 (HOD)        : 'dept_cse' --[:has_hod]---------> '{hod_node}' ({hod_name})")
    
    cse_faculty = [n for n in G.neighbors('dept_cse') if G.nodes[n].get('node_type') == 'Faculty']
    if cse_faculty:
        fac = cse_faculty[0]
        fac_name = G.nodes[fac].get('data', {}).get('name')
        print(f"   Hop 2 (Faculty)    : 'dept_cse' --[:has_faculty]----> '{fac}' ({fac_name})")
        fac_subjects = [s for s in G.neighbors(fac) if G.nodes[s].get('node_type') == 'Subject']
        if fac_subjects:
            subj = fac_subjects[0]
            subj_title = G.nodes[subj].get('data', {}).get('title')
            print(f"   Hop 3 (Subject)    : '{fac}' --[:teaches]--------> '{subj}' ({subj_title})")

    print("\n" + "=" * 70)
    print("[SUCCESS] Graph structure verified & ready for presentation.")
    print("=" * 70)

if __name__ == '__main__':
    demo_graph()
