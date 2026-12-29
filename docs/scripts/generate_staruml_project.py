"""
Generate StarUML (.mdj) Project File for KG-RAG Campus Assistant
100% Tailored to Sphoorthy Engineering College Campus Knowledge Assistant
Exact Visual & Structural Match to the reference specification:
1. Use Case Diagram: AI Campus Knowledge Assistant with vertical «include» chain
2. Class Diagram: StudentUser -> submits query for resolution -> CollegeAdministrator
3. Activity Diagram: Straight vertical pipeline (● -> 10 campus AI actions -> ⦿)
4. Sequence Diagram: Student, Web UI, NLP Processor, KG Engine, Neo4j Service, Database
5. Deployment Diagram: Student Client Device, AI Processing Server, Database Server
"""
import json
import uuid

def gen_id():
    return "AAAAAA" + uuid.uuid4().hex[:18]

def build_staruml_project():
    project_id = gen_id()
    model_id = gen_id()

    # -------------------------------------------------------------
    # 1. USE CASE DIAGRAM (EXACT REFERENCE STYLE)
    # -------------------------------------------------------------
    uc_diagram_id = gen_id()
    
    actor_student_id = gen_id()
    actor_admin_id = gen_id()

    actor_student = {
        "_type": "UMLActor",
        "_id": actor_student_id,
        "_parent": {"$ref": model_id},
        "name": "Student / Campus User"
    }
    actor_admin = {
        "_type": "UMLActor",
        "_id": actor_admin_id,
        "_parent": {"$ref": model_id},
        "name": "College Administrator"
    }

    uc_list = [
        ("UC_WorkOrder", "Generate & Download Syllabus / Material PDF"),
        ("UC_Budget", "Calculate Semester Fees & Scholarship"),
        ("UC_Severity", "Retrieve Faculty Profile, Cabin & Timetable"),
        ("UC_Dimensions", "Query Campus Knowledge Graph"),
        ("UC_Detect", "Extract Entities & Dialogue Context"),
        ("UC_Intent", "Classify Query Intent"),
        ("UC_Submit", "Input Natural Language Campus Query"),
        ("UC_ViewResults", "View Interactive Graph & Campus Map")
    ]

    uc_objects = {}
    for key, name in uc_list:
        uc_objects[key] = {
            "_type": "UMLUseCase",
            "_id": gen_id(),
            "_parent": {"$ref": model_id},
            "name": name
        }

    include_chain = [
        ("UC_ViewResults", "UC_Submit"),
        ("UC_Submit", "UC_Intent"),
        ("UC_Intent", "UC_Detect"),
        ("UC_Detect", "UC_Dimensions"),
        ("UC_Dimensions", "UC_Severity"),
        ("UC_Severity", "UC_Budget"),
        ("UC_Budget", "UC_WorkOrder")
    ]
    includes = []
    for src_k, tgt_k in include_chain:
        inc_id = gen_id()
        includes.append({
            "_type": "UMLInclude",
            "_id": inc_id,
            "_parent": {"$ref": uc_objects[src_k]["_id"]},
            "source": {"$ref": uc_objects[src_k]["_id"]},
            "target": {"$ref": uc_objects[tgt_k]["_id"]}
        })

    uc_assocs = []
    for tgt_k in ["UC_Submit", "UC_ViewResults"]:
        aid = gen_id()
        uc_assocs.append({
            "_type": "UMLAssociation",
            "_id": aid,
            "_parent": {"$ref": actor_student_id},
            "end1": {"_type": "UMLAssociationEnd", "_id": gen_id(), "_parent": {"$ref": aid}, "reference": {"$ref": actor_student_id}},
            "end2": {"_type": "UMLAssociationEnd", "_id": gen_id(), "_parent": {"$ref": aid}, "reference": {"$ref": uc_objects[tgt_k]["_id"]}}
        })
    for tgt_k in ["UC_WorkOrder", "UC_Budget", "UC_Severity", "UC_Dimensions", "UC_Detect", "UC_ViewResults"]:
        aid = gen_id()
        uc_assocs.append({
            "_type": "UMLAssociation",
            "_id": aid,
            "_parent": {"$ref": actor_admin_id},
            "end1": {"_type": "UMLAssociationEnd", "_id": gen_id(), "_parent": {"$ref": aid}, "reference": {"$ref": actor_admin_id}},
            "end2": {"_type": "UMLAssociationEnd", "_id": gen_id(), "_parent": {"$ref": aid}, "reference": {"$ref": uc_objects[tgt_k]["_id"]}}
        })

    uc_views = [
        {"_type": "UMLActorView", "_id": gen_id(), "_parent": {"$ref": uc_diagram_id}, "model": {"$ref": actor_student_id}, "left": 40, "top": 600, "width": 140, "height": 95},
        {"_type": "UMLActorView", "_id": gen_id(), "_parent": {"$ref": uc_diagram_id}, "model": {"$ref": actor_admin_id}, "left": 730, "top": 300, "width": 150, "height": 95}
    ]
    y_uc = 60
    for key, name in uc_list:
        uc_views.append({
            "_type": "UMLUseCaseView",
            "_id": gen_id(),
            "_parent": {"$ref": uc_diagram_id},
            "model": {"$ref": uc_objects[key]["_id"]},
            "left": 240,
            "top": y_uc,
            "width": 420,
            "height": 55
        })
        y_uc += 85

    uc_diagram = {
        "_type": "UMLUseCaseDiagram",
        "_id": uc_diagram_id,
        "_parent": {"$ref": model_id},
        "name": "Use Case Diagram",
        "ownedViews": uc_views
    }

    # -------------------------------------------------------------
    # 2. CLASS DIAGRAM (ACTORS & ROLES: EXACT IMAGE 2 STYLE)
    # -------------------------------------------------------------
    class_diagram_id = gen_id()
    
    student_class_id = gen_id()
    admin_class_id = gen_id()

    student_attrs = [
        {"_type": "UMLAttribute", "_id": gen_id(), "_parent": {"$ref": student_class_id}, "name": "student_id", "type": "String", "visibility": "private"},
        {"_type": "UMLAttribute", "_id": gen_id(), "_parent": {"$ref": student_class_id}, "name": "department", "type": "String", "visibility": "private"},
        {"_type": "UMLAttribute", "_id": gen_id(), "_parent": {"$ref": student_class_id}, "name": "current_semester", "type": "int", "visibility": "private"},
        {"_type": "UMLAttribute", "_id": gen_id(), "_parent": {"$ref": student_class_id}, "name": "session_token", "type": "String", "visibility": "private"}
    ]
    student_opers = [
        {"_type": "UMLOperation", "_id": gen_id(), "_parent": {"$ref": student_class_id}, "name": "input_natural_language_query(): String", "visibility": "public"},
        {"_type": "UMLOperation", "_id": gen_id(), "_parent": {"$ref": student_class_id}, "name": "explore_interactive_graph(): GraphView", "visibility": "public"},
        {"_type": "UMLOperation", "_id": gen_id(), "_parent": {"$ref": student_class_id}, "name": "download_curriculum_syllabus(): File", "visibility": "public"},
        {"_type": "UMLOperation", "_id": gen_id(), "_parent": {"$ref": student_class_id}, "name": "submit_interaction_feedback(): void", "visibility": "public"}
    ]
    student_class = {
        "_type": "UMLClass",
        "_id": student_class_id,
        "_parent": {"$ref": model_id},
        "name": "StudentUser",
        "attributes": student_attrs,
        "operations": student_opers
    }

    admin_attrs = [
        {"_type": "UMLAttribute", "_id": gen_id(), "_parent": {"$ref": admin_class_id}, "name": "admin_id", "type": "String", "visibility": "private"},
        {"_type": "UMLAttribute", "_id": gen_id(), "_parent": {"$ref": admin_class_id}, "name": "role_type", "type": "String", "visibility": "private"},
        {"_type": "UMLAttribute", "_id": gen_id(), "_parent": {"$ref": admin_class_id}, "name": "privilege_zone", "type": "String", "visibility": "private"}
    ]
    admin_opers = [
        {"_type": "UMLOperation", "_id": gen_id(), "_parent": {"$ref": admin_class_id}, "name": "verify_kg_entities(): void", "visibility": "public"},
        {"_type": "UMLOperation", "_id": gen_id(), "_parent": {"$ref": admin_class_id}, "name": "review_nlp_intent_mapping(): void", "visibility": "public"},
        {"_type": "UMLOperation", "_id": gen_id(), "_parent": {"$ref": admin_class_id}, "name": "calculate_tuition_fee_structure(): void", "visibility": "public"},
        {"_type": "UMLOperation", "_id": gen_id(), "_parent": {"$ref": admin_class_id}, "name": "download_audit_latency_report(): void", "visibility": "public"}
    ]
    admin_class = {
        "_type": "UMLClass",
        "_id": admin_class_id,
        "_parent": {"$ref": model_id},
        "name": "CollegeAdministrator",
        "attributes": admin_attrs,
        "operations": admin_opers
    }

    assoc_class_id = gen_id()
    student_admin_assoc = {
        "_type": "UMLAssociation",
        "_id": assoc_class_id,
        "_parent": {"$ref": student_class_id},
        "name": "submits query for knowledge graph resolution",
        "end1": {"_type": "UMLAssociationEnd", "_id": gen_id(), "_parent": {"$ref": assoc_class_id}, "reference": {"$ref": student_class_id}},
        "end2": {"_type": "UMLAssociationEnd", "_id": gen_id(), "_parent": {"$ref": assoc_class_id}, "reference": {"$ref": admin_class_id}, "navigable": True}
    }

    class_views = [
        {"_type": "UMLClassView", "_id": gen_id(), "_parent": {"$ref": class_diagram_id}, "model": {"$ref": student_class_id}, "left": 150, "top": 60, "width": 400, "height": 200},
        {"_type": "UMLClassView", "_id": gen_id(), "_parent": {"$ref": class_diagram_id}, "model": {"$ref": admin_class_id}, "left": 150, "top": 360, "width": 400, "height": 200}
    ]

    class_diagram = {
        "_type": "UMLClassDiagram",
        "_id": class_diagram_id,
        "_parent": {"$ref": model_id},
        "name": "Class Diagram (Actor/Role-Based)",
        "ownedViews": class_views
    }

    # -------------------------------------------------------------
    # 3. ACTIVITY DIAGRAM (STRAIGHT VERTICAL PIPELINE: IMAGE 3 STYLE)
    # -------------------------------------------------------------
    activity_id = gen_id()
    act_diagram_id = gen_id()

    init_node_id = gen_id()
    final_node_id = gen_id()

    campus_action_names = [
        "Input Natural Language Campus Query",
        "Extract Tokens & Fetch Active Session Context",
        "Execute Intent Classification Engine",
        "Extract Named Entities and Slot Values",
        "Traverse Directed Knowledge Graph",
        "Query Multi-Hop Relationships and Properties",
        "Evaluate Multi-Hop Path & Grounded Graph Evidence",
        "Synthesize Verified Response with Subgraph Facts",
        "Plot Campus Infrastructure on Interactive Vis.js Map",
        "Generate Formatted Answer & PDF Material Download"
    ]

    act_node_objs = [
        {"_type": "UMLInitialNode", "_id": init_node_id, "_parent": {"$ref": activity_id}, "name": "Start"}
    ]
    act_views = [
        {"_type": "UMLControlNodeView", "_id": gen_id(), "_parent": {"$ref": act_diagram_id}, "model": {"$ref": init_node_id}, "left": 280, "top": 40, "width": 30, "height": 30}
    ]

    y_box = 100
    prev_id = init_node_id
    act_flows = []

    for name in campus_action_names:
        nid = gen_id()
        act_node_objs.append({"_type": "UMLAction", "_id": nid, "_parent": {"$ref": activity_id}, "name": name})
        act_views.append({
            "_type": "UMLActionView",
            "_id": gen_id(),
            "_parent": {"$ref": act_diagram_id},
            "model": {"$ref": nid},
            "left": 50,
            "top": y_box,
            "width": 500,
            "height": 44
        })
        act_flows.append((prev_id, nid))
        prev_id = nid
        y_box += 75

    act_node_objs.append({"_type": "UMLActivityFinalNode", "_id": final_node_id, "_parent": {"$ref": activity_id}, "name": "Final State"})
    act_views.append({
        "_type": "UMLControlNodeView",
        "_id": gen_id(),
        "_parent": {"$ref": act_diagram_id},
        "model": {"$ref": final_node_id},
        "left": 280,
        "top": y_box + 10,
        "width": 32,
        "height": 32
    })
    act_flows.append((prev_id, final_node_id))

    act_edges = []
    for s_id, t_id in act_flows:
        eid = gen_id()
        act_edges.append({
            "_type": "UMLControlFlow",
            "_id": eid,
            "_parent": {"$ref": activity_id},
            "source": {"$ref": s_id},
            "target": {"$ref": t_id}
        })

    activity_diagram = {
        "_type": "UMLActivityDiagram",
        "_id": act_diagram_id,
        "_parent": {"$ref": activity_id},
        "name": "Activity Diagram (Workflow Pipeline)",
        "ownedViews": act_views
    }

    activity_obj = {
        "_type": "UMLActivity",
        "_id": activity_id,
        "_parent": {"$ref": model_id},
        "name": "Campus Assistant Workflow Activity",
        "nodes": act_node_objs,
        "edges": act_edges,
        "ownedElements": [activity_diagram]
    }

    # -------------------------------------------------------------
    # 4. SEQUENCE DIAGRAM (EXACT IMAGE 4 STYLE)
    # -------------------------------------------------------------
    seq_collab_id = gen_id()
    seq_interaction_id = gen_id()
    seq_diagram_id = gen_id()

    lifeline_names = ["Student", "Web UI", "NLP Processor", "KG Engine", "Neo4j Service", "Database"]
    lifelines = []
    seq_views = []
    x_life = 60
    for name in lifeline_names:
        lid = gen_id()
        lifelines.append({"_type": "UMLLifeline", "_id": lid, "_parent": {"$ref": seq_interaction_id}, "name": name})
        seq_views.append({
            "_type": "UMLLifelineView",
            "_id": gen_id(),
            "_parent": {"$ref": seq_diagram_id},
            "model": {"$ref": lid},
            "left": x_life,
            "top": 50,
            "width": 170,
            "height": 760
        })
        x_life += 190

    seq_messages = [
        ("Input natural language campus query", 0, 1),
        ("Send input query and context", 1, 2),
        ("Classify intent & extract entities", 2, 2),
        ("Return resolved intent & entities", 2, 1),
        ("Query knowledge graph with entities", 1, 3),
        ("Traverse NetworkX DiGraph paths", 3, 3),
        ("Fetch graph properties & relationships", 3, 4),
        ("Return matched subgraphs & facts", 4, 1),
        ("Save conversation record & latency", 1, 5),
        ("Acknowledge record stored", 5, 1),
        ("Display verified answer and interactive graph", 1, 0)
    ]
    seq_msg_objs = []
    for mname, s_idx, t_idx in seq_messages:
        mid = gen_id()
        seq_msg_objs.append({
            "_type": "UMLMessage",
            "_id": mid,
            "_parent": {"$ref": seq_interaction_id},
            "name": mname,
            "source": {"$ref": lifelines[s_idx]["_id"]},
            "target": {"$ref": lifelines[t_idx]["_id"]}
        })

    sequence_diagram = {
        "_type": "UMLSequenceDiagram",
        "_id": seq_diagram_id,
        "_parent": {"$ref": seq_interaction_id},
        "name": "Sequence Diagram",
        "ownedViews": seq_views
    }

    interaction_obj = {
        "_type": "UMLInteraction",
        "_id": seq_interaction_id,
        "_parent": {"$ref": seq_collab_id},
        "name": "Campus Query Pipeline Interaction",
        "lifelines": lifelines,
        "messages": seq_msg_objs,
        "ownedElements": [sequence_diagram]
    }

    collab_obj = {
        "_type": "UMLCollaboration",
        "_id": seq_collab_id,
        "_parent": {"$ref": model_id},
        "name": "Interactions",
        "ownedElements": [interaction_obj]
    }

    # -------------------------------------------------------------
    # 5. DEPLOYMENT DIAGRAM (EXACT IMAGE 5 STYLE)
    # -------------------------------------------------------------
    dep_diagram_id = gen_id()
    dep_nodes = [
        {"_type": "UMLNode", "_id": gen_id(), "_parent": {"$ref": model_id}, "name": "Student Client Device"},
        {"_type": "UMLNode", "_id": gen_id(), "_parent": {"$ref": model_id}, "name": "AI Processing Server"},
        {"_type": "UMLNode", "_id": gen_id(), "_parent": {"$ref": model_id}, "name": "Database & Knowledge Storage Server"}
    ]

    dep_views = [
        {"_type": "UMLNodeView", "_id": gen_id(), "_parent": {"$ref": dep_diagram_id}, "model": {"$ref": dep_nodes[0]["_id"]}, "left": 150, "top": 50, "width": 420, "height": 130},
        {"_type": "UMLNodeView", "_id": gen_id(), "_parent": {"$ref": dep_diagram_id}, "model": {"$ref": dep_nodes[1]["_id"]}, "left": 50, "top": 240, "width": 560, "height": 200},
        {"_type": "UMLNodeView", "_id": gen_id(), "_parent": {"$ref": dep_diagram_id}, "model": {"$ref": dep_nodes[2]["_id"]}, "left": 660, "top": 240, "width": 480, "height": 200}
    ]

    dep_diagram = {
        "_type": "UMLDeploymentDiagram",
        "_id": dep_diagram_id,
        "_parent": {"$ref": model_id},
        "name": "Deployment Diagram",
        "ownedViews": dep_views
    }

    # -------------------------------------------------------------
    # 6. SYSTEM ARCHITECTURE DIAGRAM (4-TIER ENTERPRISE ARCHITECTURE)
    # -------------------------------------------------------------
    arch_diagram_id = gen_id()
    arch_layers = [
        ("Presentation Layer", "HTML5/CSS3 Glassmorphic UI\nJinja2 Templates\nVis.js Force-Directed Graph UI"),
        ("Application & Security Layer", "Flask 3.1.1 Modular Blueprints\nFlask-Login Session Auth | Role-Based Access Control RBAC\nFlask-WTF CSRF Protection | Flask-Limiter Rate Throttling\nPBKDF2-SHA256 Password Hash"),
        ("NLP & Intent Routing Layer", "Deterministic Keyword-Priority Matching\nScikit-learn TF-IDF Vectorizer & Cosine Similarity\nRegex Entity Extraction & difflib Fuzzy String Matching\nMulti-Turn Dialogue State Tracking"),
        ("Knowledge Graph & Persistence Layer", "In-Memory Engine: NetworkX 3.4.2 DiGraph Traversal\nCloud Graph DB: Neo4j Cloud Aura Cypher Engine\nRelational Storage: SQLite & PostgreSQL via Flask-SQLAlchemy\nFormal Ontology Validation: 24+ Types, 30+ Edges")
    ]

    pkg_objs = []
    pkg_views = []
    y_pkg = 50
    for title, doc in arch_layers:
        pid = gen_id()
        pkg_objs.append({
            "_type": "UMLPackage",
            "_id": pid,
            "_parent": {"$ref": model_id},
            "name": title,
            "documentation": doc
        })
        pkg_views.append({
            "_type": "UMLPackageView",
            "_id": gen_id(),
            "_parent": {"$ref": arch_diagram_id},
            "model": {"$ref": pid},
            "left": 80,
            "top": y_pkg,
            "width": 680,
            "height": 115
        })
        y_pkg += 155

    arch_diagram = {
        "_type": "UMLPackageDiagram",
        "_id": arch_diagram_id,
        "_parent": {"$ref": model_id},
        "name": "System Architecture (4-Tier Layered)",
        "ownedViews": pkg_views
    }

    # -------------------------------------------------------------
    # ASSEMBLE ALL ELEMENTS INTO STARUML ROOT PROJECT
    # -------------------------------------------------------------
    model_elements = [
        uc_diagram,
        class_diagram,
        activity_obj,
        collab_obj,
        dep_diagram,
        arch_diagram,
        actor_student,
        actor_admin,
        student_class,
        admin_class,
        student_admin_assoc
    ]
    model_elements.extend(list(uc_objects.values()))
    model_elements.extend(includes)
    model_elements.extend(uc_assocs)
    model_elements.extend(dep_nodes)
    model_elements.extend(pkg_objs)

    project = {
        "_type": "Project",
        "_id": project_id,
        "name": "KG_RAG_Campus_Assistant",
        "ownedElements": [
            {
                "_type": "UMLModel",
                "_id": model_id,
                "_parent": {"$ref": project_id},
                "name": "Sphoorthy_Engineering_College_KG_RAG_Model",
                "ownedElements": model_elements
            }
        ]
    }
    return project

if __name__ == "__main__":
    proj = build_staruml_project()
    out_path = r"C:\Users\lucky\JC-Rella Su-6372\major project\docs\diagrams\KG_RAG_Campus_Assistant.mdj"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(proj, f, indent=2)
    print(f"Successfully generated StarUML Project: {out_path}")
