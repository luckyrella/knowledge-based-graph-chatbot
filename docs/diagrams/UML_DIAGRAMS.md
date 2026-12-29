# 📐 UML Architectural Diagrams (Academic Project Specification)
## Project: Sphoorthy Engineering College — Campus Knowledge Assistant (KG-RAG)

> **Enhanced Typography & Full Text Visibility**:
> - All node labels include balanced `<br/>` linebreaks to provide generous internal breathing room and guarantee **100% full text visibility with zero missing/cut-off letters**.
> - **Use Case Diagram**: System boundary with vertical `«include»` chain connecting `Student` and `Administrator`.
> - **Class Diagram**: 3-compartment Actor/Role classes with directed association arrow `▼ submits query for knowledge graph resolution`.
> - **Activity Diagram**: Clean vertical pipeline with solid initial disc `●`, 10 action boxes, and UML bullseye `⦿`.
> - **Sequence Diagram**: Multi-lifeline interaction flow with right-angled orthogonal self-calls.
> - **Deployment Diagram**: 3-tier physical architecture with stacked execution blocks preventing horizontal squishing.
> 
> *StarUML `.mdj` model file: [`KG_RAG_Campus_Assistant.mdj`](file:///c:/Users/lucky/JC-Rella%20Su-6372/major%20project/docs/diagrams/KG_RAG_Campus_Assistant.mdj).*
> *High-Resolution Exported JPG Images folder: [`images/`](file:///c:/Users/lucky/JC-Rella%20Su-6372/major%20project/docs/diagrams/images).*
> - 🖼️ [01_use_case_diagram.jpg](file:///c:/Users/lucky/JC-Rella%20Su-6372/major%20project/docs/diagrams/images/01_use_case_diagram.jpg)
> - 🖼️ [02_class_diagram.jpg](file:///c:/Users/lucky/JC-Rella%20Su-6372/major%20project/docs/diagrams/images/02_class_diagram.jpg)
> - 🖼️ [03_activity_diagram.jpg](file:///c:/Users/lucky/JC-Rella%20Su-6372/major%20project/docs/diagrams/images/03_activity_diagram.jpg)
> - 🖼️ [04_sequence_diagram.jpg](file:///c:/Users/lucky/JC-Rella%20Su-6372/major%20project/docs/diagrams/images/04_sequence_diagram.jpg)
> - 🖼️ [05_deployment_diagram.jpg](file:///c:/Users/lucky/JC-Rella%20Su-6372/major%20project/docs/diagrams/images/05_deployment_diagram.jpg)
> - 🖼️ [06_system_architecture_diagram.jpg](file:///c:/Users/lucky/JC-Rella%20Su-6372/major%20project/docs/diagrams/images/06_system_architecture_diagram.jpg)

---

## 1. Use Case Diagram (AI Campus Knowledge Assistant)

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'linear', 'htmlLabels': true, 'useMaxWidth': false, 'nodeSpacing': 30, 'rankSpacing': 40, 'padding': 15}, 'themeVariables': {'background': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'fontSize': '13px', 'fontFamily': 'Arial, sans-serif'}}}%%
flowchart TD
    subgraph Boundary ["AI Campus Knowledge Assistant"]
        direction TB
        UC1(["Generate & Download<br/>Syllabus / Material PDF"])
        UC2(["Calculate Semester Fees<br/>& Scholarship Details"])
        UC3(["Retrieve Faculty Profile,<br/>Cabin & Timetable"])
        UC4(["Query Campus Knowledge Graph"])
        UC5(["Extract Entities &<br/>Dialogue Context"])
        UC6(["Classify Query Intent"])
        UC7(["Input Natural Language<br/>Campus Query"])
        UC8(["View Interactive Graph<br/>& Campus Map"])

        UC8 -.->|«include»| UC7
        UC7 -.->|«include»| UC6
        UC6 -.->|«include»| UC5
        UC5 -.->|«include»| UC4
        UC4 -.->|«include»| UC3
        UC3 -.->|«include»| UC2
        UC2 -.->|«include»| UC1
    end

    Student["Student /<br/>Campus User"]
    Admin["College<br/>Administrator"]

    Student --> UC7
    Student --> UC8

    Admin --> UC1
    Admin --> UC2
    Admin --> UC3
    Admin --> UC4
    Admin --> UC5
    Admin --> UC8
```

---

## 2. Class Diagram (Actor / Role-Based Model)

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'fontSize': '13px', 'fontFamily': 'Arial, sans-serif'}}}%%
classDiagram
    class StudentUser {
        -student_id : String
        -department : String
        -current_semester : int
        -session_token : String
        +input_natural_language_query() : String
        +explore_interactive_graph() : GraphView
        +download_curriculum_syllabus() : File
        +submit_interaction_feedback() : void
    }

    class CollegeAdministrator {
        -admin_id : String
        -role_type : String
        -privilege_zone : String
        +verify_kg_entities() : void
        +review_nlp_intent_mapping() : void
        +calculate_tuition_fee_structure() : void
        +download_audit_latency_report() : void
    }

    StudentUser --> CollegeAdministrator : ▼ submits query for knowledge graph resolution
```

---

## 3. Activity Diagram (Sequential Execution Pipeline)

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'linear', 'htmlLabels': true, 'useMaxWidth': false, 'nodeSpacing': 35, 'rankSpacing': 35, 'padding': 25}, 'themeVariables': {'background': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'fontSize': '13px', 'fontFamily': 'Arial, sans-serif'}}}%%
flowchart TD
    StartNode(( )) --> A1["Input Natural Language Campus Query"]
    A1 --> A2["Extract Tokens & Fetch Active Session Context"]
    A2 --> A3["Execute Intent Classification Engine"]
    A3 --> A4["Extract Named Entities and Slot Values"]
    A4 --> A5["Traverse Directed Knowledge Graph"]
    A5 --> A6["Query Multi-Hop Relationships and Properties"]
    A6 --> A7["Evaluate Multi-Hop Path & Grounded Graph Evidence"]
    A7 --> A8["Synthesize Verified Response with Subgraph Facts"]
    A8 --> A9["Plot Campus Infrastructure on Interactive Vis.js Map"]
    A9 --> A10["Generate Formatted Answer & PDF Material Download"]
    A10 --> FinalNode((( )))

    classDef initialNode fill:#000000,stroke:#000000,stroke-width:1px;
    classDef finalBullseye fill:#000000,stroke:#000000,stroke-width:2px;
    class StartNode initialNode;
    class FinalNode finalBullseye;
```

---

## 4. Sequence Diagram (Campus Query Interaction Pipeline)

```mermaid
%%{init: {'theme': 'base', 'sequence': {'mirrorActors': false, 'actorMargin': 65, 'boxMargin': 15, 'messageMargin': 46}, 'themeVariables': {'background': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'fontSize': '16px', 'fontFamily': 'Arial, sans-serif'}}}%%
sequenceDiagram
    participant Student as Student / User
    participant WebUI as Web UI
    participant NLP as NLP Processor
    participant KG as KG Query Engine
    participant Neo4j as Neo4j Service
    participant DB as Database

    Student->>WebUI: Input natural language campus query
    WebUI->>NLP: Send input query and context
    NLP->>NLP: Classify intent & extract entities
    NLP-->>WebUI: Return resolved intent & entities
    WebUI->>KG: Query knowledge graph with entities
    KG->>KG: Traverse NetworkX DiGraph paths
    KG->>Neo4j: Fetch graph properties & relationships
    Neo4j-->>WebUI: Return matched subgraphs & facts
    WebUI->>DB: Save conversation record & latency
    DB-->>WebUI: Acknowledge record stored
    WebUI-->>Student: Display verified answer and interactive graph
```

---

## 5. Deployment Diagram (3-Tier Physical Architecture)

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'linear', 'htmlLabels': true, 'useMaxWidth': false, 'nodeSpacing': 50, 'rankSpacing': 50, 'padding': 20}, 'themeVariables': {'background': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'fontSize': '13px', 'fontFamily': 'Arial, sans-serif'}}}%%
flowchart TD
    subgraph ClientNode ["Student Client Device"]
        C1["Web Browser<br/>Interface UI"]
        C2["Interactive Canvas<br/>Graph Visualizer"]
    end

    subgraph ServerNode ["AI Processing Server Engine"]
        subgraph ServerRow1 ["Execution Core Services"]
            S1["Flask Web<br/>Application Core"]
            S2["NLP Intent Engine<br/>Intent Classifier"]
        end
        subgraph ServerRow2 ["Graph Services Core"]
            S3["NetworkX DiGraph<br/>In-Memory Cache"]
            S4["KG Traversal<br/>Query Engine"]
            S5["Markdown Response<br/>Synthesizer Engine"]
        end
    end

    subgraph DBNode ["Database Server System"]
        subgraph StorageDir ["Storage Directory"]
            D1["college_data.json<br/>& faculty_data.json"]
            D2["Exported Syllabus &<br/>Study Material PDFs"]
        end
        DBCyl[("MySQL / SQLite DB<br/>& Neo4j Graph DB")]
    end

    ClientNode -- "HTTPS / REST API" --> ServerNode
    ServerNode -- "TCP / IP Connection" --> DBNode
```

---

## 6. System Architecture Diagram (4-Tier Enterprise Layered Architecture)

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'linear', 'htmlLabels': true, 'useMaxWidth': false, 'nodeSpacing': 30, 'rankSpacing': 45, 'padding': 20}, 'themeVariables': {'background': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'fontSize': '13px', 'fontFamily': 'Arial, sans-serif'}}}%%
flowchart TD
    subgraph L1 ["1. PRESENTATION LAYER"]
        direction LR
        P1["HTML5 / CSS3 Glassmorphic UI"]
        P2["Jinja2 Server Templates"]
        P3["Vis.js Force-Directed Graph UI"]
    end

    subgraph L2 ["2. APPLICATION & SECURITY LAYER"]
        direction TB
        subgraph L2_A ["Web Core & Auth"]
            A1["Flask 3.1.1 Modular Blueprints"]
            A2["Flask-Login Session Auth"]
            A3["Role-Based Access Control RBAC"]
        end
        subgraph L2_B ["Security & Hardening"]
            A4["Flask-WTF CSRF Protection"]
            A5["Flask-Limiter Rate Throttling"]
            A6["PBKDF2-SHA256 Password Hash"]
        end
    end

    subgraph L3 ["3. NLP & INTENT ROUTING LAYER"]
        direction TB
        N1["Deterministic Keyword-Priority Matching"]
        N2["Scikit-learn TF-IDF Vectorizer & Cosine Similarity"]
        N3["Regex Entity Extraction & difflib Fuzzy String Matching"]
        N4["Multi-Turn Dialogue State Tracking"]
    end

    subgraph L4 ["4. KNOWLEDGE GRAPH & PERSISTENCE LAYER"]
        direction TB
        G1["In-Memory Engine: NetworkX 3.4.2 DiGraph Traversal"]
        G2["Cloud Graph DB: Neo4j Cloud Aura Cypher Engine"]
        G3["Relational Storage: SQLite & PostgreSQL via Flask-SQLAlchemy"]
        G4["Formal Ontology Validation: 24+ Entity Types, 30+ Strict Typed Relational Edges"]
    end

    L1 -- "HTTP REST API Endpoints" --> L2
    L2 --> L3
    L3 -- "Dispatched Cypher / NetworkX Queries" --> L4
```
