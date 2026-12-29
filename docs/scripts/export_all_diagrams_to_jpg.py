import os
import re
import io
import json
import base64
import subprocess
import requests
from PIL import Image

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "diagrams", "images"))
os.makedirs(OUT_DIR, exist_ok=True)
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
TEMP_USER_DATA = os.path.join(OUT_DIR, "temp_edge_user_data")

def render_svg_with_edge(svg_content, out_jpg_path, width=1050, height=1150):
    temp_html = os.path.join(OUT_DIR, "_temp_render.html")
    temp_png = os.path.join(OUT_DIR, "_temp_render.png")
    
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
    background: #ffffff;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 30px;
    font-family: Arial, Helvetica, sans-serif;
}}
</style>
</head>
<body>
{svg_content}
</body>
</html>"""

    with open(temp_html, "w", encoding="utf-8") as f:
        f.write(html)
        
    cmd = [
        EDGE_PATH,
        "--headless=new",
        f"--user-data-dir={TEMP_USER_DATA}",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={width},{height}",
        f"--screenshot={temp_png}",
        f"file:///{temp_html.replace(os.sep, '/')}"
    ]
    subprocess.run(cmd, check=True)
    
    img = Image.open(temp_png)
    # Autocrop whitespace if needed, or keep clean padding
    bbox = img.getbbox()
    if bbox:
        # Add 25px margin around bbox
        w, h = img.size
        crop_box = (
            max(0, bbox[0] - 25),
            max(0, bbox[1] - 25),
            min(w, bbox[2] + 25),
            min(h, bbox[3] + 25)
        )
        img = img.crop(crop_box)
        
    rgb_img = Image.new("RGB", img.size, (255, 255, 255))
    if img.mode == "RGBA":
        rgb_img.paste(img, mask=img.split()[3])
    else:
        rgb_img.paste(img)
        
    rgb_img.save(out_jpg_path, "JPEG", quality=96)
    print(f"Generated: {os.path.basename(out_jpg_path)} | Size: {rgb_img.size} | {os.path.getsize(out_jpg_path)} bytes")
    
    for tmp in [temp_html, temp_png]:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except Exception:
                pass

def render_mermaid_to_jpg(mermaid_code, out_jpg_path, theme_vars=None):
    if theme_vars is None:
        theme_vars = {
            "background": "#ffffff",
            "primaryColor": "#ffffff",
            "primaryBorderColor": "#000000",
            "primaryTextColor": "#000000",
            "lineColor": "#000000",
            "secondaryColor": "#ffffff",
            "tertiaryColor": "#ffffff",
            "fontSize": "14px",
            "fontFamily": "Arial, sans-serif"
        }
        
    payload = {
        "code": mermaid_code,
        "mermaid": {
            "theme": "base",
            "themeVariables": theme_vars
        }
    }
    
    b64 = base64.b64encode(json.dumps(payload).encode("utf-8")).decode("utf-8")
    url = f"https://mermaid.ink/img/{b64}"
    
    resp = requests.get(url, timeout=25)
    resp.raise_for_status()
    
    img = Image.open(io.BytesIO(resp.content))
    rgb_img = Image.new("RGB", img.size, (255, 255, 255))
    if img.mode == "RGBA":
        rgb_img.paste(img, mask=img.split()[3])
    else:
        rgb_img.paste(img)
        
    rgb_img.save(out_jpg_path, "JPEG", quality=96)
    print(f"Generated: {os.path.basename(out_jpg_path)} | Size: {rgb_img.size} | {os.path.getsize(out_jpg_path)} bytes")

def main():
    viewer_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "diagrams", "uml_viewer.html"))
    with open(viewer_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    # 1. USE CASE DIAGRAM (Extract exact vector SVG from viewer)
    uc_match = re.search(r'(<svg viewBox="0 0 940 1020".*?</svg>)', html_content, re.DOTALL)
    if uc_match:
        render_svg_with_edge(uc_match.group(1), os.path.join(OUT_DIR, "01_use_case_diagram.jpg"), width=1050, height=1150)
    else:
        print("Warning: Use Case SVG not found in viewer HTML")

    # 2. CLASS DIAGRAM
    class_code = """classDiagram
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

    StudentUser --> CollegeAdministrator : submits query for knowledge graph resolution"""
    render_mermaid_to_jpg(class_code, os.path.join(OUT_DIR, "02_class_diagram.jpg"))

    # 3. ACTIVITY DIAGRAM (Exact Vector SVG with Wide Horizontally Long Blocks & Official UML Endpoints)
    act_steps = [
        "Input Natural Language Campus Query",
        "Extract Tokens and Fetch Active Session Context",
        "Execute Intent Classification Engine",
        "Extract Named Entities and Slot Values",
        "Traverse Directed Knowledge Graph",
        "Query Multi-Hop Relationships and Properties",
        "Evaluate Multi-Hop Path and Grounded Graph Evidence",
        "Synthesize Verified Response with Subgraph Facts",
        "Plot Campus Infrastructure on Interactive Vis.js Map",
        "Generate Formatted Answer and PDF Material Download"
    ]
    
    act_svg_parts = [
        '<svg viewBox="0 0 660 980" width="100%" height="960" style="background:#ffffff; max-width:660px; display:block; margin:0 auto;" xmlns="http://www.w3.org/2000/svg">',
        '  <defs>',
        '    <marker id="act-arrow" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">',
        '      <path d="M 0 1.5 L 7 5 L 0 8.5" fill="none" stroke="#000000" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
        '    </marker>',
        '  </defs>',
        '  <!-- Initial Node: Solid Black Disc -->',
        '  <circle cx="330" cy="35" r="14" fill="#000000" stroke="#000000" stroke-width="1.5"/>',
        '  <line x1="330" y1="49" x2="330" y2="78" stroke="#000000" stroke-width="1.5" marker-end="url(#act-arrow)"/>'
    ]
    
    y_act = 80
    for i, step in enumerate(act_steps):
        act_svg_parts.append(f'  <!-- Action Step {i+1} -->')
        act_svg_parts.append(f'  <rect x="50" y="{y_act}" width="560" height="46" rx="2" fill="#ffffff" stroke="#000000" stroke-width="1.6"/>')
        act_svg_parts.append(f'  <text x="330" y="{y_act + 28}" font-family="Arial, Helvetica, sans-serif" font-size="13.5" font-weight="500" text-anchor="middle" fill="#000000">{step}</text>')
        
        if i < len(act_steps) - 1:
            next_y = y_act + 46
            arrow_end = y_act + 83
            act_svg_parts.append(f'  <line x1="330" y1="{next_y}" x2="330" y2="{arrow_end}" stroke="#000000" stroke-width="1.5" marker-end="url(#act-arrow)"/>')
        y_act += 85
        
    # Final Bullseye Node
    final_arrow_end = y_act - 15
    bullseye_y = y_act + 20
    act_svg_parts.append(f'  <line x1="330" y1="{y_act - 39}" x2="330" y2="{final_arrow_end}" stroke="#000000" stroke-width="1.5" marker-end="url(#act-arrow)"/>')
    act_svg_parts.append(f'  <!-- Final Node: UML Bullseye -->')
    act_svg_parts.append(f'  <circle cx="330" cy="{bullseye_y}" r="15" fill="#ffffff" stroke="#000000" stroke-width="2"/>')
    act_svg_parts.append(f'  <circle cx="330" cy="{bullseye_y}" r="9" fill="#000000" stroke="#000000" stroke-width="1"/>')
    act_svg_parts.append('</svg>')
    
    act_svg = "\n".join(act_svg_parts)
    render_svg_with_edge(act_svg, os.path.join(OUT_DIR, "03_activity_diagram.jpg"), width=750, height=1050)

    # 4. SEQUENCE DIAGRAM (Exact Vector SVG: Top Boxes Only, Sharp 90° Orthogonal Self-Calls)
    seq_participants = [
        ("Student / User", 100),
        ("Web UI", 280),
        ("NLP Processor", 470),
        ("KG Query Engine", 660),
        ("Neo4j Service", 850),
        ("Database", 1030)
    ]
    
    seq_svg_parts = [
        '<svg viewBox="0 0 1130 730" width="100%" height="700" style="background:#ffffff; max-width:1130px; display:block; margin:0 auto;" xmlns="http://www.w3.org/2000/svg">',
        '  <defs>',
        '    <marker id="seq-arrow" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">',
        '      <path d="M 0 1.5 L 7 5 L 0 8.5" fill="none" stroke="#000000" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
        '    </marker>',
        '    <marker id="seq-arrow-filled" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">',
        '      <path d="M 0 1.5 L 7 5 L 0 8.5 z" fill="#000000" stroke="#000000"/>',
        '    </marker>',
        '  </defs>',
        '  <!-- 1. Top Participant Boxes Only (Zero Bottom Boxes) -->',
    ]
    
    for name, cx in seq_participants:
        seq_svg_parts.append(f'  <rect x="{cx - 70}" y="25" width="140" height="42" rx="2" fill="#ffffff" stroke="#000000" stroke-width="1.6"/>')
        seq_svg_parts.append(f'  <text x="{cx}" y="51" font-family="Arial, Helvetica, sans-serif" font-size="13.5" font-weight="600" text-anchor="middle" fill="#000000">{name}</text>')
        # Vertical Dashed Lifeline running down from top box to y=695 with NO bottom box
        seq_svg_parts.append(f'  <line x1="{cx}" y1="67" x2="{cx}" y2="695" stroke="#000000" stroke-width="1.2" stroke-dasharray="4,4"/>')
        
    seq_svg_parts.extend([
        '  <!-- 2. Message 1: Student -> WebUI -->',
        '  <line x1="100" y1="110" x2="275" y2="110" stroke="#000000" stroke-width="1.5" marker-end="url(#seq-arrow-filled)"/>',
        '  <text x="190" y="100" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Input natural language campus query</text>',

        '  <!-- Message 2: WebUI -> NLP -->',
        '  <line x1="280" y1="160" x2="465" y2="160" stroke="#000000" stroke-width="1.5" marker-end="url(#seq-arrow-filled)"/>',
        '  <text x="375" y="150" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Send input query and context</text>',

        '  <!-- Message 3: NLP Self-Call (Sharp 90° Orthogonal Right-Angled Straight Line, NO CURVES) -->',
        '  <path d="M 470 200 L 525 200 L 525 240 L 475 240" fill="none" stroke="#000000" stroke-width="1.5" stroke-linejoin="miter" stroke-linecap="square" marker-end="url(#seq-arrow-filled)"/>',
        '  <text x="535" y="225" font-family="Arial, Helvetica, sans-serif" font-size="12" font-weight="500" fill="#000000">Classify intent &amp; extract entities</text>',

        '  <!-- Message 4: NLP --> WebUI -->',
        '  <line x1="470" y1="280" x2="285" y2="280" stroke="#000000" stroke-width="1.4" stroke-dasharray="4,4" marker-end="url(#seq-arrow)"/>',
        '  <text x="375" y="270" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Return resolved intent &amp; entities</text>',

        '  <!-- Message 5: WebUI -> KG -->',
        '  <line x1="280" y1="330" x2="655" y2="330" stroke="#000000" stroke-width="1.5" marker-end="url(#seq-arrow-filled)"/>',
        '  <text x="467" y="320" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Query knowledge graph with entities</text>',

        '  <!-- Message 6: KG Self-Call (Sharp 90° Orthogonal Right-Angled Straight Line, NO CURVES) -->',
        '  <path d="M 660 370 L 715 370 L 715 410 L 665 410" fill="none" stroke="#000000" stroke-width="1.5" stroke-linejoin="miter" stroke-linecap="square" marker-end="url(#seq-arrow-filled)"/>',
        '  <text x="725" y="395" font-family="Arial, Helvetica, sans-serif" font-size="12" font-weight="500" fill="#000000">Traverse NetworkX DiGraph paths</text>',

        '  <!-- Message 7: KG -> Neo4j -->',
        '  <line x1="660" y1="450" x2="845" y2="450" stroke="#000000" stroke-width="1.5" marker-end="url(#seq-arrow-filled)"/>',
        '  <text x="755" y="440" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Fetch graph properties &amp; relationships</text>',

        '  <!-- Message 8: Neo4j --> WebUI -->',
        '  <line x1="850" y1="500" x2="285" y2="500" stroke="#000000" stroke-width="1.4" stroke-dasharray="4,4" marker-end="url(#seq-arrow)"/>',
        '  <text x="565" y="490" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Return matched subgraphs &amp; facts</text>',

        '  <!-- Message 9: WebUI -> DB -->',
        '  <line x1="280" y1="550" x2="1025" y2="550" stroke="#000000" stroke-width="1.5" marker-end="url(#seq-arrow-filled)"/>',
        '  <text x="655" y="540" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Save conversation record &amp; latency</text>',

        '  <!-- Message 10: DB --> WebUI -->',
        '  <line x1="1030" y1="600" x2="285" y2="600" stroke="#000000" stroke-width="1.4" stroke-dasharray="4,4" marker-end="url(#seq-arrow)"/>',
        '  <text x="655" y="590" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Acknowledge record stored</text>',

        '  <!-- Message 11: WebUI --> Student -->',
        '  <line x1="280" y1="650" x2="105" y2="650" stroke="#000000" stroke-width="1.4" stroke-dasharray="4,4" marker-end="url(#seq-arrow)"/>',
        '  <text x="190" y="640" font-family="Arial, Helvetica, sans-serif" font-size="12.5" font-weight="500" text-anchor="middle" fill="#000000">Display verified answer and interactive graph</text>',
        '</svg>'
    ])
    
    seq_svg = "\n".join(seq_svg_parts)
    render_svg_with_edge(seq_svg, os.path.join(OUT_DIR, "04_sequence_diagram.jpg"), width=1200, height=800)

    # 5. DEPLOYMENT DIAGRAM
    deployment_code = """flowchart TD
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
    ServerNode -- "TCP / IP Connection" --> DBNode"""
    render_mermaid_to_jpg(deployment_code, os.path.join(OUT_DIR, "05_deployment_diagram.jpg"))

    # 6. SYSTEM ARCHITECTURE DIAGRAM (Extract exact vector SVG from viewer)
    arch_match = re.search(r'(<svg viewBox="0 0 940 700".*?</svg>)', html_content, re.DOTALL)
    if arch_match:
        render_svg_with_edge(arch_match.group(1), os.path.join(OUT_DIR, "06_system_architecture_diagram.jpg"), width=1050, height=800)
    else:
        print("Warning: System Architecture SVG not found in viewer HTML")

    # Cleanup temp directory
    if os.path.exists(TEMP_USER_DATA):
        import shutil
        try:
            shutil.rmtree(TEMP_USER_DATA, ignore_errors=True)
        except Exception:
            pass

    print("\n--- ALL 6 DIAGRAMS SUCCESSFULLY GENERATED IN JPG FORMAT ---")
    for f in sorted(os.listdir(OUT_DIR)):
        if f.endswith(".jpg"):
            fpath = os.path.join(OUT_DIR, f)
            print(f"-> {f} ({os.path.getsize(fpath):,} bytes)")

if __name__ == "__main__":
    main()
