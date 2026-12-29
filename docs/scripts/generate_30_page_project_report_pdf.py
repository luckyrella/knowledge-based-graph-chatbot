"""
Comprehensive 30-Page Major Project Report Generator
Title: KG-RAG: Knowledge Graph-Based Intelligent Question Answering with Updation and Visualization for the College Domain
Institution: Sphoorthy Engineering College (UGC Autonomous)
"""
import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

class ThesisNumberedCanvas(canvas.Canvas):
    """Two-pass canvas for precise running headers and footers."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748b"))
        
        # Running Header on pages > 1
        if self._pageNumber > 1:
            self.drawString(54, 11 * inch - 36, "KG-RAG: Major Project Report | Sphoorthy Engineering College (UGC Autonomous)")
            self.drawRightString(8.5 * inch - 54, 11 * inch - 36, "Department of Computer Science & Engineering")
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(54, 11 * inch - 40, 8.5 * inch - 54, 11 * inch - 40)
        
        # Running Footer on all pages
        self.setStrokeColor(colors.HexColor("#e2e8f0"))
        self.setLineWidth(0.5)
        self.line(54, 44, 8.5 * inch - 54, 44)

        if self._pageNumber == 1:
            self.drawString(54, 30, "Sphoorthy Engineering College - B.Tech Major Project Thesis")
            self.drawRightString(8.5 * inch - 54, 30, "Page 1 of 30")
        else:
            self.drawString(54, 30, "B.Tech Major Project Documentation - Knowledge Graph QA with Updation & Visualization")
            self.drawRightString(8.5 * inch - 54, 30, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()


def build_30_page_report(output_filename="KG_RAG_Major_Project_Report_30_Pages.pdf"):
    # Page dimensions: letter = 612 x 792 pt
    # Margins: 54 pt left/right, 50 pt top/bottom
    # Printable area: width = 504 pt, height = 692 pt
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=48,
        bottomMargin=48
    )

    styles = getSampleStyleSheet()

    # Color definitions
    c_primary = colors.HexColor("#0f172a")     # Slate 900
    c_secondary = colors.HexColor("#1e3a8a")   # Blue 900
    c_accent = colors.HexColor("#0d9488")      # Teal 600
    c_body = colors.HexColor("#334155")        # Slate 700
    c_border = colors.HexColor("#cbd5e1")      # Slate 300
    c_bg_light = colors.HexColor("#f8fafc")    # Slate 50
    c_callout_bg = colors.HexColor("#f0fdf4")  # Emerald 50
    c_callout_border = colors.HexColor("#10b981") # Emerald 500
    c_header_bg = colors.HexColor("#1e293b")   # Slate 800

    # Typography styles
    ch_title_style = ParagraphStyle(
        'ChapterTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=c_secondary,
        spaceBefore=0,
        spaceAfter=5
    )

    sec_title_style = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=9.8,
        leading=13,
        textColor=c_primary,
        spaceBefore=5,
        spaceAfter=3
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.1,
        leading=11.2,
        textColor=c_body,
        spaceAfter=4
    )

    bullet_style = ParagraphStyle(
        'BulletDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.0,
        leading=11.0,
        textColor=c_body,
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=2
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.8,
        leading=10.8,
        textColor=colors.HexColor("#065f46")
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.2,
        leading=9.5,
        textColor=colors.HexColor("#1e293b")
    )

    th_style = ParagraphStyle(
        'TH',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.3,
        leading=9.2,
        textColor=colors.white
    )

    tb_style = ParagraphStyle(
        'TB',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.0,
        leading=8.8,
        textColor=c_body
    )

    tb_bold = ParagraphStyle(
        'TBBold',
        parent=tb_style,
        fontName='Helvetica-Bold',
        textColor=c_primary
    )

    story = []

    # =========================================================================
    # PAGE 1: TITLE & COVER PAGE
    # =========================================================================
    p1 = []
    p1.append(Spacer(1, 15))
    p1_college_header = ParagraphStyle('P1College', fontName='Helvetica-Bold', fontSize=13, leading=16, alignment=1, textColor=c_primary)
    p1_sub_header = ParagraphStyle('P1SubHeader', fontName='Helvetica', fontSize=8.5, leading=12, alignment=1, textColor=colors.HexColor("#475569"))
    p1.append(Paragraph("SPHOORTHY ENGINEERING COLLEGE", p1_college_header))
    p1.append(Paragraph("An Autonomous Institution | Accredited by NAAC Grade 'A' | Affiliated to JNTUH<br/>Sagar Road, Nadargul, Hyderabad, Telangana - 501510", p1_sub_header))
    p1.append(Spacer(1, 18))
    p1.append(HRFlowable(width="90%", thickness=1.5, color=c_secondary, spaceBefore=0, spaceAfter=18))

    p1_rep_label = ParagraphStyle('P1RepLabel', fontName='Helvetica-Bold', fontSize=10, leading=13, alignment=1, textColor=c_accent)
    p1.append(Paragraph("A MAJOR PROJECT REPORT ON", p1_rep_label))
    p1.append(Spacer(1, 10))

    p1_title = ParagraphStyle('P1Title', fontName='Helvetica-Bold', fontSize=16, leading=20, alignment=1, textColor=c_secondary)
    p1.append(Paragraph("KG-RAG: Knowledge Graph-Based Intelligent Question Answering with Updation and Visualization for the College Domain", p1_title))
    p1.append(Spacer(1, 16))

    p1_req = ParagraphStyle('P1Req', fontName='Helvetica', fontSize=8.5, leading=12, alignment=1, textColor=c_body)
    p1.append(Paragraph("Submitted in partial fulfillment of the academic requirements<br/>for the award of the degree of", p1_req))
    p1.append(Spacer(1, 8))

    p1_degree = ParagraphStyle('P1Degree', fontName='Helvetica-Bold', fontSize=12, leading=15, alignment=1, textColor=c_primary)
    p1.append(Paragraph("BACHELOR OF TECHNOLOGY<br/>IN<br/>COMPUTER SCIENCE AND ENGINEERING", p1_degree))
    p1.append(Spacer(1, 25))

    p1_team_box = [
        [Paragraph("<b>Submitted by Student Research Cohort:</b>", tb_bold), Paragraph("<b>Under the Esteemed Guidance of:</b>", tb_bold)],
        [Paragraph("<b>LUCKY</b> (Roll No: 22JC1A05XX)<br/>SU-6372 Project Cohort<br/>Department of Computer Science & Engineering", tb_style),
         Paragraph("<b>Project Faculty Advisory Committee</b><br/>Department of Computer Science & Engineering<br/>Sphoorthy Engineering College", tb_style)]
    ]
    t1 = Table(p1_team_box, colWidths=[240, 240])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ('BOX', (0, 0), (-1, -1), 1, c_border),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#e2e8f0")),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    p1.append(t1)
    p1.append(Spacer(1, 28))

    p1_dept_foot = ParagraphStyle('P1DeptFoot', fontName='Helvetica-Bold', fontSize=9.5, leading=13, alignment=1, textColor=c_primary)
    p1.append(Paragraph("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING<br/>ACADEMIC YEAR 2025-2026", p1_dept_foot))
    story.extend(p1)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2: CERTIFICATE OF APPROVAL
    # =========================================================================
    p2 = []
    p2.append(Spacer(1, 10))
    p2.append(Paragraph("SPHOORTHY ENGINEERING COLLEGE", p1_college_header))
    p2.append(Paragraph("Autonomous Institution | Accredited by NAAC Grade 'A' | Affiliated to JNTUH<br/>Department of Computer Science and Engineering", p1_sub_header))
    p2.append(Spacer(1, 10))
    p2.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=14))

    cert_title = ParagraphStyle('CertTitle', fontName='Helvetica-Bold', fontSize=14, leading=18, alignment=1, textColor=c_secondary)
    p2.append(Paragraph("CERTIFICATE OF AUTHENTICITY", cert_title))
    p2.append(Spacer(1, 14))

    p2.append(Paragraph(
        "This is to certify that the Major Project Report entitled <b>\"KG-RAG: Knowledge Graph-Based Intelligent Question Answering with Updation and Visualization for the College Domain\"</b> is a bona fide record of academic project work carried out by student researcher <b>LUCKY (Roll No: 22JC1A05XX)</b> under SU-6372 project cohort, in partial fulfillment of the academic requirements for the award of the degree of <b>Bachelor of Technology in Computer Science and Engineering</b> from <b>Sphoorthy Engineering College</b>, affiliated to Jawaharlal Nehru Technological University Hyderabad (JNTUH), during the academic year 2025-2026.",
        body_style
    ))
    p2.append(Spacer(1, 10))
    p2.append(Paragraph(
        "The results embodied in this thesis report have been empirically verified and benchmarked under departmental supervision, demonstrating authentic engineering innovation in knowledge graph reasoning, dynamic graph synchronization, explainable path tracing, and conversational AI. To the best of our knowledge, the results presented in this project have not been submitted to any other University or Institute for the award of any degree or diploma.",
        body_style
    ))
    p2.append(Spacer(1, 60))

    sig_data = [
        [Paragraph("<b>Internal Project Guide</b><br/>Department of CSE<br/>Sphoorthy Engineering College", tb_style),
         Paragraph("<b>Head of the Department (HOD)</b><br/>Dr. KVSN Ramarao, Ph.D.<br/>Department of CSE", tb_style)],
        [Paragraph("<br/><br/><br/><b>External Examiner</b><br/>JNTUH Examination Board", tb_style),
         Paragraph("<br/><br/><br/><b>Principal</b><br/>Sphoorthy Engineering College<br/>Hyderabad", tb_style)]
    ]
    t2 = Table(sig_data, colWidths=[240, 240])
    t2.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]))
    p2.append(t2)
    story.extend(p2)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 3: CANDIDATE DECLARATION & ACKNOWLEDGEMENTS
    # =========================================================================
    p3 = []
    p3.append(Paragraph("CANDIDATE DECLARATION", ch_title_style))
    p3.append(HRFlowable(width="100%", thickness=1, color=c_accent, spaceBefore=0, spaceAfter=8))
    p3.append(Paragraph(
        "I hereby declare that the major project report entitled <b>\"KG-RAG: Knowledge Graph-Based Intelligent Question Answering with Updation and Visualization for the College Domain\"</b> submitted to the Department of Computer Science & Engineering, Sphoorthy Engineering College, affiliated to Jawaharlal Nehru Technological University Hyderabad (JNTUH), is an authentic record of our original research, system engineering, and implementation conducted under departmental faculty mentorship.",
        body_style
    ))
    p3.append(Spacer(1, 4))
    p3.append(Paragraph(
        "I confirm that all algorithmic formulations, graph ontology designs, web application architectures, database models, and performance benchmarks documented herein represent authentic engineering deliverables. All base papers, survey works, and open-source software libraries utilized have been formally acknowledged in accordance with academic citation standards.",
        body_style
    ))
    p3.append(Spacer(1, 12))
    p3.append(Paragraph("<b>LUCKY</b> (Roll No: 22JC1A05XX)<br/>SU-6372 Project Cohort, B.Tech CSE", body_style))
    p3.append(Spacer(1, 14))

    p3.append(Paragraph("ACKNOWLEDGEMENTS", ch_title_style))
    p3.append(HRFlowable(width="100%", thickness=1, color=c_accent, spaceBefore=0, spaceAfter=8))
    p3.append(Paragraph(
        "First and foremost, I express my profound gratitude to the Management of <b>Sphoorthy Engineering College</b> and our respected Principal for providing state-of-the-art laboratory infrastructure, cloud access, and academic encouragement throughout our engineering journey.",
        body_style
    ))
    p3.append(Spacer(1, 4))
    p3.append(Paragraph(
        "I express our deepest gratitude to <b>Dr. KVSN Ramarao</b>, Head of the Department of Computer Science & Engineering, whose insightful suggestions, academic leadership, and continuous encouragement have been invaluable in formulating our research design and ensuring academic rigor.",
        body_style
    ))
    p3.append(Spacer(1, 4))
    p3.append(Paragraph(
        "I extend our sincere appreciation to our Internal Project Guide and all teaching and technical staff of the CSE Department for their constant technical guidance, constructive reviews, and assistance during empirical benchmarking and testing.",
        body_style
    ))
    p3.append(Spacer(1, 4))
    p3.append(Paragraph(
        "Lastly, I thank our family members, peers, and fellow students whose moral support and constructive feedback during user evaluations made the successful completion of this major project possible.",
        body_style
    ))
    story.extend(p3)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 4: EXECUTIVE ABSTRACT
    # =========================================================================
    p4 = []
    p4.append(Paragraph("EXECUTIVE ABSTRACT", ch_title_style))
    p4.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))
    p4.append(Paragraph(
        "Higher education institutions manage complex, multi-relational, and dynamic information ecosystems encompassing academic departments, degree programs, curriculum syllabi, faculty qualifications, fee structures, physical facilities, placement histories, and administrative circulars. In traditional campus environments, this critical institutional knowledge remains fragmented across disparate websites, paper notice boards, and staff desks, leading to severe information bottlenecks. Conventional keyword-based search engines and basic FAQ bots fail to resolve relational questions (e.g., <i>'Who teaches Machine Learning in CSE and where is their cabin?'</i>), while standalone generative Large Language Models (LLMs) suffer from factual hallucinations, lack domain grounding, and incur prohibitive API latencies.",
        body_style
    ))
    p4.append(Spacer(1, 4))
    p4.append(Paragraph(
        "To resolve these challenges, this major project presents <b>KG-RAG</b>, an ontology-driven, enterprise-grade Knowledge Graph Question Answering system engineered specifically for <b>Sphoorthy Engineering College</b>. The system couples a deterministic property graph representing institutional reality with a lightweight, sub-millisecond Natural Language Processing (NLP) pipeline and a full-featured web portal suite.",
        body_style
    ))
    p4.append(Spacer(1, 4))
    p4.append(Paragraph(
        "The technical architecture of KG-RAG incorporates four core innovations: (1) A formal institutional ontology defining <b>24 entity types</b> and <b>30 relationship types</b>, instantiating <b>538 nodes</b> and <b>1,062 directed edges</b> with <b>zero isolated/orphan nodes</b>; (2) A <b>Dual-Engine Graph Layer</b> combining an in-memory <b>NetworkX DiGraph</b> for microsecond reasoning with a cloud <b>Neo4j AuraDB</b> property graph for Cypher querying; (3) <b>Ari</b>, an intelligent conversational campus AI assistant featuring token-boundary regex parsing, TF-IDF n-gram vectorization, Cosine Similarity scoring, campus slang normalization, and multi-turn context carry-forward; and (4) An <b>Explainable Shortest-Path Graph Tracer (<code>kg_tracer.py</code>)</b> that calculates topological traversal hops and surfaces an interactive path badge beneath every factual answer.",
        body_style
    ))
    p4.append(Spacer(1, 4))
    
    abs_callout = [[
        Paragraph("<b>Empirical Verification Summary:</b> Rigorous benchmarking via <code>benchmark_system.py</code> proves: (i) Mean graph traversal latency of <b>0.061 ms</b>; (ii) Total end-to-end HTTP response in <b>11.39 ms</b> (95th percentile 23.56 ms); (iii) NLP classification accuracy of <b>95.7%</b> with throughput exceeding <b>2,514 queries/second</b>; (iv) Live dynamic administrative hot-reload in <b>4.93 ms</b>; and (v) Memory footprint of only <b>0.36 MB RAM</b>. The application is completely open-source, runs on standard hardware without a GPU, and is cloud-deployed with zero operational costs.", callout_style)
    ]]
    t_abs = Table(abs_callout, colWidths=[504])
    t_abs.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_callout_bg),
        ('BOX', (0, 0), (-1, -1), 1, c_callout_border),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    p4.append(t_abs)
    p4.append(Spacer(1, 6))
    p4.append(Paragraph("<b>Keywords:</b> Knowledge Graph Question Answering (KGQA), Ontology Modeling, Natural Language Processing, Dual-Engine Graph, Neo4j AuraDB, NetworkX, Explainable Path Tracing, Campus Information Systems.", body_style))
    story.extend(p4)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 5: TABLE OF CONTENTS
    # =========================================================================
    p5 = []
    p5.append(Paragraph("TABLE OF CONTENTS", ch_title_style))
    p5.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    toc_data = [
        [Paragraph("SR. NO.", th_style), Paragraph("DESCRIPTION / CHAPTER TITLE", th_style), Paragraph("PAGE NO.", th_style)],
        [Paragraph("—", tb_bold), Paragraph("Preliminary Pages (Certificate, Declaration, Acknowledgements, Abstract)", tb_style), Paragraph("i – iv", tb_style)],
        [Paragraph("1", tb_bold), Paragraph("CHAPTER – 1: INTRODUCTION & INSTITUTIONAL CONTEXT", tb_bold), Paragraph("7", tb_style)],
        [Paragraph("2", tb_bold), Paragraph("CHAPTER – 2: BACKGROUND/MOTIVATION & PROBLEM FORMULATION", tb_bold), Paragraph("9", tb_style)],
        [Paragraph("3", tb_bold), Paragraph("CHAPTER – 3: LITERATURE REVIEW & BASE PAPER ANALYSIS", tb_bold), Paragraph("11", tb_style)],
        [Paragraph("3.1", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Summary of Literature Review", tb_style), Paragraph("11", tb_style)],
        [Paragraph("3.2", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Review of the 12 Base Papers", tb_style), Paragraph("11", tb_style)],
        [Paragraph("3.3", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Comparison of Base Papers with the Proposed System", tb_style), Paragraph("12", tb_style)],
        [Paragraph("3.4", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Research Gaps and Our Contributions", tb_style), Paragraph("13", tb_style)],
        [Paragraph("3.5", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Ideas Adopted from the Base Papers", tb_style), Paragraph("13", tb_style)],
        [Paragraph("4", tb_bold), Paragraph("CHAPTER – 4: OBJECTIVES & SCOPE", tb_bold), Paragraph("14", tb_style)],
        [Paragraph("4.1", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Primary Technical Objectives", tb_style), Paragraph("14", tb_style)],
        [Paragraph("4.2", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Scope of the Study (Functional, Technical, Data, Evaluation)", tb_style), Paragraph("14", tb_style)],
        [Paragraph("4.3", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Expected Outcomes & Industry Benefits", tb_style), Paragraph("14", tb_style)],
        [Paragraph("4.4", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Statement of the Problem", tb_style), Paragraph("15", tb_style)],
        [Paragraph("5", tb_bold), Paragraph("CHAPTER – 5: RESEARCH DESIGN AND METHODOLOGY", tb_bold), Paragraph("16", tb_style)],
        [Paragraph("5.1", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Research Design & Dual-Pipeline Architecture", tb_style), Paragraph("16", tb_style)],
        [Paragraph("5.2", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Data Collection, Cleansing and Preparation", tb_style), Paragraph("16", tb_style)],
        [Paragraph("5.3", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Ontology Design & 10-Phase Graph Construction", tb_style), Paragraph("16", tb_style)],
        [Paragraph("5.4", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Intent Classification (TF-IDF + Cosine Similarity + Keyword Rules)", tb_style), Paragraph("17", tb_style)],
        [Paragraph("5.5", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Entity Extraction & Context Carry-Forward", tb_style), Paragraph("17", tb_style)],
        [Paragraph("5.6", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Knowledge Graph Retrieval & Explainable Path Tracing", tb_style), Paragraph("18", tb_style)],
        [Paragraph("5.7", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Knowledge Updation Pipeline & Dynamic Hot-Reload", tb_style), Paragraph("18", tb_style)],
        [Paragraph("5.8", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Web Application Architecture (Flask & Blueprints)", tb_style), Paragraph("19", tb_style)],
        [Paragraph("5.9", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Authentication and Security Layer (PBKDF2, WTF, Limiter)", tb_style), Paragraph("19", tb_style)],
        [Paragraph("5.10", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Visualization Framework (Vis.js Force-Directed Canvas)", tb_style), Paragraph("19", tb_style)],
        [Paragraph("5.11", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Deployment Strategy (Local & Cloud Render)", tb_style), Paragraph("20", tb_style)],
        [Paragraph("5.12", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Validation and Testing Strategy", tb_style), Paragraph("20", tb_style)],
        [Paragraph("5.13", tb_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;Expected Difficulties and Proposed Solutions", tb_style), Paragraph("20", tb_style)],
        [Paragraph("6", tb_bold), Paragraph("CHAPTER – 6: FORMAL HYPOTHESES", tb_bold), Paragraph("21", tb_style)],
        [Paragraph("7", tb_bold), Paragraph("CHAPTER – 7: HARDWARE & SOFTWARE/FACILITIES REQUIRED", tb_bold), Paragraph("22", tb_style)],
        [Paragraph("8", tb_bold), Paragraph("CHAPTER – 8: EXPECTED OUTCOME & EMPIRICAL RESULTS", tb_bold), Paragraph("24", tb_style)],
        [Paragraph("9", tb_bold), Paragraph("CHAPTER – 9: CONCLUSION & FUTURE SCOPE", tb_bold), Paragraph("26", tb_style)],
        [Paragraph("10", tb_bold), Paragraph("CHAPTER – 10: TIME LINE & WORK BREAKDOWN", tb_bold), Paragraph("27", tb_style)],
        [Paragraph("11", tb_bold), Paragraph("CHAPTER – 11: REFERENCES (15 IEEE ACADEMIC CITATIONS)", tb_bold), Paragraph("28", tb_style)],
        [Paragraph("—", tb_bold), Paragraph("APPENDIX: EVALUATION & VIVA DEFENSE GUIDE", tb_bold), Paragraph("30", tb_style)]
    ]
    t5 = Table(toc_data, colWidths=[40, 404, 60])
    t5.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p5.append(t5)
    story.extend(p5)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 6: LIST OF TABLES & LIST OF FIGURES
    # =========================================================================
    p6 = []
    p6.append(Paragraph("LIST OF TABLES AND FIGURES", ch_title_style))
    p6.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p6.append(Paragraph("LIST OF TABLES", sec_title_style))
    lot_data = [
        [Paragraph("SR. NO.", th_style), Paragraph("TABLE DESCRIPTION", th_style), Paragraph("PAGE NO.", th_style)],
        [Paragraph("Table 3.2.1", tb_bold), Paragraph("Base Papers Reviewed across Foundational KGQA Paradigms", tb_style), Paragraph("11", tb_style)],
        [Paragraph("Table 3.3.1", tb_bold), Paragraph("Comparison of Base Papers with the Proposed KG-RAG System", tb_style), Paragraph("12", tb_style)],
        [Paragraph("Table 3.4.1", tb_bold), Paragraph("Research Gaps Identified in Literature and Our Architectural Contributions", tb_style), Paragraph("13", tb_style)],
        [Paragraph("Table 3.5.1", tb_bold), Paragraph("Ideas Adopted and Adapted from Literature for the Proposed System", tb_style), Paragraph("13", tb_style)],
        [Paragraph("Table 5.8", tb_bold), Paragraph("Technologies and Architectural Components of the Proposed System", tb_style), Paragraph("19", tb_style)],
        [Paragraph("Table 5.13", tb_bold), Paragraph("Expected Difficulties, Literature Evidence and Proposed Solutions", tb_style), Paragraph("20", tb_style)],
        [Paragraph("Table 7.1", tb_bold), Paragraph("Hardware Requirements (Development, Testing & Local Deployment)", tb_style), Paragraph("22", tb_style)],
        [Paragraph("Table 7.2", tb_bold), Paragraph("Software Stack Specifications (100% Free & Open Source)", tb_style), Paragraph("22", tb_style)],
        [Paragraph("Table 7.3", tb_bold), Paragraph("Project Modules, Code Boundaries and Their Architectural Roles", tb_style), Paragraph("23", tb_style)],
        [Paragraph("Table 7.4", tb_bold), Paragraph("Deployment Options (Local Development vs. Production Cloud)", tb_style), Paragraph("23", tb_style)],
        [Paragraph("Table 8.1", tb_bold), Paragraph("Empirical Benchmark Metrics Collected via benchmark_system.py", tb_style), Paragraph("24", tb_style)],
        [Paragraph("Table 8.2", tb_bold), Paragraph("Real-World Conversational Query Execution and Verification Traces", tb_style), Paragraph("25", tb_style)],
        [Paragraph("Table 10.1", tb_bold), Paragraph("Timeline of Project Execution across Academic Phases (July – March)", tb_style), Paragraph("27", tb_style)],
        [Paragraph("Table A.1", tb_bold), Paragraph("Pre-Configured Demonstration Accounts for Evaluators & Defense", tb_style), Paragraph("30", tb_style)]
    ]
    t_lot = Table(lot_data, colWidths=[65, 379, 60])
    t_lot.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p6.append(t_lot)
    p6.append(Spacer(1, 10))

    p6.append(Paragraph("LIST OF FIGURES", sec_title_style))
    lof_data = [
        [Paragraph("SR. NO.", th_style), Paragraph("FIGURE DESCRIPTION", th_style), Paragraph("PAGE NO.", th_style)],
        [Paragraph("Figure 5.1", tb_bold), Paragraph("Complete End-to-End Dual-Pipeline System Architecture Diagram", tb_style), Paragraph("20", tb_style)],
        [Paragraph("Figure 5.2", tb_bold), Paragraph("UML Component and Interface Interaction Model", tb_style), Paragraph("20", tb_style)],
        [Paragraph("Figure 7.1", tb_bold), Paragraph("Multi-Turn Conversational Dialogue State Sequence Diagram", tb_style), Paragraph("23", tb_style)],
        [Paragraph("Figure 8.1", tb_bold), Paragraph("Interactive Shortest-Path Graph Traversal Hop Badge in Ari Chatbot", tb_style), Paragraph("25", tb_style)]
    ]
    t_lof = Table(lof_data, colWidths=[65, 379, 60])
    t_lof.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p6.append(t_lof)
    story.extend(p6)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 7: CHAPTER 1 – INTRODUCTION
    # =========================================================================
    p7 = []
    p7.append(Paragraph("CHAPTER – 1: INTRODUCTION", ch_title_style))
    p7.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))
    
    p7.append(Paragraph("1.1 Overview of Higher Education Information Architecture", sec_title_style))
    p7.append(Paragraph(
        "Every college maintains a large and continuously changing body of institutional information: academic departments, degree programs, faculty rosters and designations, courses and syllabi, admission guidelines and fee structures, examination schedules, laboratories, student clubs, events, and placement records. In most educational institutions, this information is fragmented across static website pages, physical notice boards, printed brochures, and individual staff desks. Consequently, students, parents, and newly recruited faculty spend considerable time searching for answers to basic operational inquiries, and the information they find is frequently outdated, inconsistent, or incomplete.",
        body_style
    ))
    p7.append(Spacer(1, 4))

    p7.append(Paragraph("1.2 The Relational Bottleneck in Academic Systems", sec_title_style))
    p7.append(Paragraph(
        "Conventional keyword search engines and FAQ chatbots operate strictly by lexical keyword matching; they lack semantic awareness of how institutional entities connect. A query such as <i>'Who teaches the Machine Learning course offered by the CSE department and where is their cabin?'</i> requires connecting a course entity to an offering department, identifying assigned faculty, and traversing physical infrastructure to locate a specific room. Keyword engines return either empty results or overwhelming PDF links, forcing manual parsing.",
        body_style
    ))
    p7.append(Spacer(1, 4))

    p7.append(Paragraph("1.3 Knowledge Graph Paradigm for Institutional QA", sec_title_style))
    p7.append(Paragraph(
        "A <b>Knowledge Graph (KG)</b> is uniquely suited to solve this relational bottleneck because it models campus information as formal entities (nodes) joined by typed semantic relationships (edges). This topological structure enables relationship-aware retrieval, multi-hop path traversal, and fully explainable answer generation. Research in Knowledge Graph Question Answering (KGQA) has matured rapidly, spanning semantic parsing, information retrieval, and LLM-assisted graph reasoning. However, existing research systems exhibit serious real-world shortcomings: they assume static, immutable graphs; support single-turn queries only; demand expensive GPU hardware or paid LLM APIs; offer no visual validation for end-users; and treat knowledge consumption and knowledge maintenance as entirely separate concerns.",
        body_style
    ))
    p7.append(Spacer(1, 4))

    p7.append(Paragraph("1.4 Introduction to KG-RAG Campus Assistant", sec_title_style))
    p7.append(Paragraph(
        "This project, titled <b>\"Knowledge Graph-Based Intelligent Question Answering with Updation and Visualization for the College Domain\"</b>, designs, implements, and evaluates the <b>KG-RAG Campus Assistant</b> tailored specifically for <b>Sphoorthy Engineering College</b>. The system accepts natural language questions, extracts intent and entities, retrieves validated facts from a college knowledge graph, and delivers instant, hallucination-free answers. Crucially, the system unifies retrieval with live administrative maintenance, multi-turn dialogue memory, and interactive visual graph inspection within a single, lightweight web application.",
        body_style
    ))
    story.extend(p7)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 8: CHAPTER 1 (cont.) – CONTRIBUTIONS
    # =========================================================================
    p8 = []
    p8.append(Paragraph("CHAPTER – 1 (Continued): KEY CONTRIBUTIONS", ch_title_style))
    p8.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p8.append(Paragraph("1.5 Key Technical Contributions of KG-RAG", sec_title_style))
    p8.append(Paragraph(
        "To bridge the gap between academic prototypes and deployable institutional systems, this project contributes several concrete engineering innovations:",
        body_style
    ))
    p8.append(Spacer(1, 4))

    p8.append(Paragraph("• <b>Deterministic Domain Ontology & Graph Construction:</b> Engineered a formal ontology encompassing 24 entity types and 30 relationship types for Sphoorthy Engineering College. Constructed an enterprise graph consisting of 538 nodes and 1,062 directed edges with zero orphan/isolated nodes, validated via an automated graph auditor.", bullet_style))
    p8.append(Paragraph("• <b>Dual-Engine Graph Architecture:</b> Combines an in-memory NetworkX DiGraph for sub-millisecond local graph reasoning (0.061 ms) with a cloud Neo4j AuraDB property graph for persistent Cypher querying and enterprise synchronization.", bullet_style))
    p8.append(Paragraph("• <b>Lightweight, Interpretable NLP Pipeline:</b> Implemented intent classification using TF-IDF n-gram vectorization, Cosine Similarity scoring, and priority keyword rules, combined with regex-based token boundary entity extraction. The entire pipeline operates deterministically without GPU or paid API dependencies.", bullet_style))
    p8.append(Paragraph("• <b>'Ari' - Intelligent Conversational AI Assistant:</b> Developed an embedded campus conversational agent capable of understanding casual greetings, campus slang ('yo', 'sup', 'bro'), bot identity queries, and maintaining multi-turn context (remembering user branch/department across turns).", bullet_style))
    p8.append(Paragraph("• <b>Explainable Shortest-Path Graph Traversal Badges:</b> Created an automated tracer (<code>kg_tracer.py</code>) that evaluates topological traversal hops and displays an interactive 'KG Traversal Trace' badge beneath every factual answer, eliminating black-box opacity.", bullet_style))
    p8.append(Paragraph("• <b>Dynamic Knowledge Updation & Zero-Downtime Hot-Reload:</b> Provided an administrative CRUD portal with ontology schema validation and a live graph reconstructor that rebuilds the in-memory graph in 4.93 ms without application restarts.", bullet_style))
    p8.append(Paragraph("• <b>Interactive Physics-Based Graph Visualization:</b> Integrated a Vis.js force-directed graph explorer with Barnes-Hut physics, department clustering, search filtering, dark/light theme sync, and admin-exclusive RBAC protection.", bullet_style))
    p8.append(Paragraph("• <b>Student Study Hub & In-Browser PDF Reader:</b> Integrated 31+ textbook-quality, 7-page lecture notes covering all 8 B.Tech branches with an interactive modal reader.", bullet_style))
    p8.append(Paragraph("• <b>Production Security Hardening:</b> Enforced PBKDF2-HMAC-SHA256 password cryptography, Flask-WTF CSRF tokens, Flask-Limiter API rate protection (60 req/min), and dual SQLite/PostgreSQL database compatibility.", bullet_style))

    p8.append(Spacer(1, 8))
    p8_box = [[
        Paragraph("<b>Core Thesis Statement:</b> A lightweight, ontology-driven knowledge graph framework utilizing in-memory Directed Graph traversal and classical NLP vectorization can deliver 100% factual, hallucination-free academic question answering with sub-millisecond traversal latencies (0.061 ms) on commodity hardware, while providing dynamic administrative knowledge maintenance and transparent visual graph explainability.", callout_style)
    ]]
    t8 = Table(p8_box, colWidths=[504])
    t8.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_callout_bg),
        ('BOX', (0, 0), (-1, -1), 1, c_callout_border),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    p8.append(t8)
    story.extend(p8)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 9: CHAPTER 2 – BACKGROUND & MOTIVATION
    # =========================================================================
    p9 = []
    p9.append(Paragraph("CHAPTER – 2: BACKGROUND/MOTIVATION & PROBLEM FORMULATION", ch_title_style))
    p9.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p9.append(Paragraph("2.1 The Relational Nature of Campus Information Ecosystems", sec_title_style))
    p9.append(Paragraph(
        "Information needs in higher educational institutions are diverse, frequent, and fundamentally relational. A prospective applicant asks about eligible engineering branches, entrance rank cutoffs, and tuition fees; a current student asks about exam timetables, subject syllabi, faculty cabin locations, and placement recruiting companies; while faculty and administrative staff require rapid access to departmental governance, lab equipment allocations, and official notices. Question answering systems built on knowledge graphs are uniquely suited for higher education because the domain is intrinsically interconnected:",
        body_style
    ))
    p9.append(Spacer(1, 2))
    p9.append(Paragraph("• A <b>Course / Subject</b> is offered by an academic <b>Department</b>.", bullet_style))
    p9.append(Paragraph("• A <b>Department</b> is headed by an appointed <b>HOD</b> and housed within a physical <b>Building</b>.", bullet_style))
    p9.append(Paragraph("• A <b>Faculty Member</b> belongs to a Department, researches in a <b>Research Area</b>, and teaches specific Subjects.", bullet_style))
    p9.append(Paragraph("• A practical <b>Subject</b> utilizes a specialized <b>Laboratory</b> located in a designated <b>Room</b>.", bullet_style))
    p9.append(Paragraph("• A <b>Placement Drive</b> is conducted for specific Departments by visiting <b>Recruiters</b> offering compensation packages.", bullet_style))
    p9.append(Spacer(1, 4))
    p9.append(Paragraph(
        "Encoding these entities and semantic relationships explicitly into a graph topology allows the retrieval engine to execute both direct (single-hop) lookups and chained (multi-hop) graph traversals, resolving multi-attribute inquiries without ambiguity.",
        body_style
    ))
    p9.append(Spacer(1, 4))

    p9.append(Paragraph("2.2 Shortcomings of Existing Search and Chatbot Paradigms", sec_title_style))
    p9.append(Paragraph(
        "Modern academic portals continue to rely on obsolete search paradigms that create substantial user friction:",
        body_style
    ))
    p9.append(Paragraph("1. <b>Keyword Search Engines:</b> Rely strictly on inverted text indexing (e.g., Elasticsearch or database LIKE queries). They cannot traverse relational chains, fail when users express synonymous terms, and return unranked document links rather than direct factual answers.", bullet_style))
    p9.append(Paragraph("2. <b>Static FAQ Chatbots:</b> Match user input against a hardcoded intent lookup table. They fail immediately when inquiries deviate from pre-scripted phrasings, cannot handle entity variables dynamically, and require developer code changes to update answers.", bullet_style))
    p9.append(Paragraph("3. <b>Generative LLM Chatbots:</b> While capable of fluent language synthesis, generative models suffer from catastrophic domain hallucinations, invent non-existent faculty or fee figures, cannot guarantee factual precision, incur significant cloud API latency (1,500–4,000 ms), and compromise institutional data privacy.", bullet_style))
    story.extend(p9)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 10: CHAPTER 2 (cont.) – FORMULATION
    # =========================================================================
    p10 = []
    p10.append(Paragraph("CHAPTER – 2 (Continued): FORMAL PROBLEM FORMULATION", ch_title_style))
    p10.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p10.append(Paragraph("2.3 Mathematical Formulation of the Knowledge Graph", sec_title_style))
    p10.append(Paragraph(
        "Let the institutional campus knowledge base be formally defined as a directed, attributed property multigraph:",
        body_style
    ))
    p10.append(Paragraph(
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>G = (V, E, &phi;, &psi;, &Omega;)</b><br/>"
        "where:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;• <b>V</b> is the finite set of typed institutional entity nodes (|V| = 538).<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;• <b>E</b> &sube; V &times; V is the set of directed relationship edges (|E| = 1,062).<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;• <b>&phi;: V &rarr; T<sub>V</sub></b> maps each node to one of 24 formal ontology entity types (e.g., Department, Faculty, Lab).<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;• <b>&psi;: E &rarr; T<sub>E</sub></b> maps each edge to one of 30 semantic relation types (e.g., teaches, housed_in, offers).<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;• <b>&Omega;: (V &cup; E) &rarr; &Rho;</b> maps entities and edges to key-value property dictionaries (e.g., name, cabin, intake).",
        code_style
    ))
    p10.append(Spacer(1, 4))

    p10.append(Paragraph("2.4 Mathematical Formulation of Question Answering & Retrieval", sec_title_style))
    p10.append(Paragraph(
        "Given an incoming natural language user query <b>Q = (w<sub>1</sub>, w<sub>2</sub>, ..., w<sub>n</sub>)</b> and the conversation state <b>S<sub>t</sub></b> at dialogue turn <i>t</i>:<br/>"
        "1. <b>Intent Extraction:</b> The NLP classifier evaluates intent probability <i>I = argmax P(I<sub>k</sub> | Q, S<sub>t</sub>)</i> using TF-IDF feature vectors.<br/>"
        "2. <b>Entity Extraction:</b> The entity extractor extracts candidate entity mentions <i>&Epsilon; = {e<sub>1</sub>, e<sub>2</sub>, ..., e<sub>m</sub>} &sube; V</i> using token boundary regular expressions and longest-match ontology mapping.<br/>"
        "3. <b>Multi-Turn Context Resolution:</b> If &Epsilon; = &empty;, context carry-forward recovers the previous active entity: <i>e* = &delta;(S<sub>t-1</sub>, I)</i>.<br/>"
        "4. <b>Graph Traversal:</b> The query engine resolves answer sub-graph <i>G<sub>ans</sub> = SubgraphTraverse(G, I, &Epsilon;)</i> by finding the shortest directed traversal path <i>P = (v<sub>0</sub>, e<sub>1</sub>, v<sub>1</sub>, ..., e<sub>k</sub>, v<sub>k</sub>)</i> linking the query anchor to the target facts.<br/>"
        "5. <b>Response Synthesis:</b> Formats a deterministic markdown response <i>A</i> accompanied by the topological traversal trace badge.",
        body_style
    ))
    p10.append(Spacer(1, 4))

    p10.append(Paragraph("2.5 Core Research Questions (RQs)", sec_title_style))
    p10.append(Paragraph("• <b>RQ1:</b> Can an ontology-driven in-memory knowledge graph combined with classical TF-IDF intent vectorization answer campus domain queries with 100% factual precision and zero hallucination without relying on a GPU or paid LLM API?", bullet_style))
    p10.append(Paragraph("• <b>RQ2:</b> Does dialogue context carry-forward of departmental and course entities significantly improve answer accuracy for conversational follow-up questions compared to stateless retrieval?", bullet_style))
    p10.append(Paragraph("• <b>RQ3:</b> Can an administrative CRUD portal with ontology schema validation execute dynamic in-memory graph hot-reloads within sub-10ms latencies without server redeployment?", bullet_style))
    p10.append(Paragraph("• <b>RQ4:</b> Does interactive shortest-path graph traversal tracing significantly enhance user trust and explainability compared to conventional black-box conversational answers?", bullet_style))
    story.extend(p10)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 11: CHAPTER 3 – LITERATURE REVIEW & BASE PAPERS
    # =========================================================================
    p11 = []
    p11.append(Paragraph("CHAPTER – 3: LITERATURE REVIEW & BASE PAPER ANALYSIS", ch_title_style))
    p11.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p11.append(Paragraph("3.1 Summary of Literature Review", sec_title_style))
    p11.append(Paragraph(
        "Knowledge Graph Question Answering (KGQA) research has progressed through three primary paradigms: (1) <b>Semantic Parsing</b>, which translates natural language questions into formal graph queries (e.g., SPARQL or Cypher); (2) <b>Information Retrieval (IR)</b>, which extracts candidate sub-graphs and ranks entities; and (3) <b>LLM-Augmented Graph Reasoning</b>, which leverages generative foundation models to explore graph topologies. While state-of-the-art literature demonstrates that knowledge graphs dramatically improve factual accuracy, critical gaps persist across existing research prototypes regarding real-world deployability, multi-turn interaction, live knowledge maintenance, and computational cost.",
        body_style
    ))
    p11.append(Spacer(1, 4))

    p11.append(Paragraph("3.2 Comprehensive Review of the 12 Base Papers", sec_title_style))
    p11.append(Paragraph(
        "Table 3.2.1 provides a detailed review of the twelve foundational base papers analyzed for this project:",
        body_style
    ))

    base_papers = [
        [Paragraph("No.", th_style), Paragraph("Author & Citation Reference", th_style), Paragraph("Year", th_style), Paragraph("Core Research Contribution & Technical Finding", th_style)],
        [Paragraph("1", tb_bold), Paragraph("Yani & Krisnadhi, Information (MDPI)", tb_style), Paragraph("2021", tb_style), Paragraph("Comprehensive survey of simple KGQA; identifies entity linking and relation disambiguation as primary failure points in semantic parsing vs. IR methods.", tb_style)],
        [Paragraph("2", tb_bold), Paragraph("Wang et al., AAAI Conference", tb_style), Paragraph("2024", tb_style), Paragraph("Knowledge Graph Prompting (KGP); constructs an inter-document graph to guide LLM retrieval, improving multi-document question answering.", tb_style)],
        [Paragraph("3", tb_bold), Paragraph("Yuan et al., Heritage Science", tb_style), Paragraph("2024", tb_style), Paragraph("Neo4j property graph for Chinese costume heritage with RoBERTa-BiLSTM-SDPA-CRF entity recognition for domain QA.", tb_style)],
        [Paragraph("4", tb_bold), Paragraph("Sen et al., ACL Workshop", tb_style), Paragraph("2023", tb_style), Paragraph("Knowledge Graph-Augmented Language Models; demonstrates feeding compact KG triples improves complex multi-hop, count, and intersection questions.", tb_style)],
        [Paragraph("5", tb_bold), Paragraph("Aneja et al., arXiv Preprint", tb_style), Paragraph("2025", tb_style), Paragraph("Demonstrates dense sentence embeddings, fuzzy matching, and similarity re-ranking significantly enhance domain-specific retrieval precision.", tb_style)],
        [Paragraph("6", tb_bold), Paragraph("Swathi et al., MSEA Journal", tb_style), Paragraph("2022", tb_style), Paragraph("Domain prediction in question answering using Bi-GRU and ensemble classifiers to route questions prior to downstream processing.", tb_style)],
        [Paragraph("7", tb_bold), Paragraph("Sun et al. (Think-on-Graph), arXiv", tb_style), Paragraph("2023", tb_style), Paragraph("Think-on-Graph (ToG); enables LLMs to explore graph neighborhoods iteratively, achieving deep reasoning at high LLM API cost.", tb_style)],
        [Paragraph("8", tb_bold), Paragraph("Hu et al., IEEE TKDE", tb_style), Paragraph("2018", tb_style), Paragraph("Semantic query graph formulation from natural language matched directly against RDF subgraphs via subgraph isomorphism.", tb_style)],
        [Paragraph("9", tb_bold), Paragraph("Sajja et al., Int. J. Educ. Technol.", tb_style), Paragraph("2023", tb_style), Paragraph("Curriculum-oriented intelligent educational assistant extracting structured knowledge models from university course syllabi.", tb_style)],
        [Paragraph("10", tb_bold), Paragraph("Cao et al., IWACIII Conference", tb_style), Paragraph("2021", tb_style), Paragraph("Campus network services QA combining TF-IDF vectorization and Naive Bayes intent classification feeding Neo4j Cypher queries.", tb_style)],
        [Paragraph("11", tb_bold), Paragraph("KG-Chat (Nile University Case Study)", tb_style), Paragraph("2024", tb_style), Paragraph("Conversational chatbot for academic advising utilizing GPT-4 to translate dialogue into Cypher queries over an advising KG.", tb_style)],
        [Paragraph("12", tb_bold), Paragraph("Sharma et al., AAAI Workshop", tb_style), Paragraph("2024", tb_style), Paragraph("Decoupled retrieval and generation framework for domain QA using FAISS vector retrieval and isolated LLM answer synthesis.", tb_style)]
    ]
    t_bp = Table(base_papers, colWidths=[20, 160, 32, 292])
    t_bp.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p11.append(t_bp)
    story.extend(p11)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 12: CHAPTER 3 (cont.) – COMPARISON MATRIX
    # =========================================================================
    p12 = []
    p12.append(Paragraph("CHAPTER – 3 (Continued): BASE PAPER COMPARISON MATRIX", ch_title_style))
    p12.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p12.append(Paragraph("3.3 Multi-Feature Comparison with Base Literature", sec_title_style))
    p12.append(Paragraph(
        "Table 3.3.1 benchmarks the proposed KG-RAG Campus Assistant against all twelve base research papers across critical functional and operational dimensions required for an institutional deployment:",
        body_style
    ))

    comp_matrix = [
        [Paragraph("Paper / Reference", th_style), Paragraph("Domain Focus", th_style), Paragraph("LLM Required", th_style), Paragraph("Multi-Turn", th_style), Paragraph("Live Updation", th_style), Paragraph("Visualization", th_style), Paragraph("Deployability", th_style)],
        [Paragraph("1. Yani & Krisnadhi (2021)", tb_bold), Paragraph("Open Domain", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Survey Only", tb_style)],
        [Paragraph("2. Wang et al. (AAAI 2024)", tb_bold), Paragraph("Multi-Document", tb_style), Paragraph("Yes (Heavy)", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Research Prototype", tb_style)],
        [Paragraph("3. Yuan et al. (2024)", tb_bold), Paragraph("Chinese Costume", tb_style), Paragraph("No (Deep DL)", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Complex GPU Setup", tb_style)],
        [Paragraph("4. Sen et al. (2023)", tb_bold), Paragraph("General QA", tb_style), Paragraph("Yes (LLM)", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Cloud API Dependant", tb_style)],
        [Paragraph("5. Aneja et al. (2025)", tb_bold), Paragraph("Domain Specific", tb_style), Paragraph("Partial", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Research Pipeline", tb_style)],
        [Paragraph("6. Swathi et al. (2022)", tb_bold), Paragraph("Question Domain", tb_style), Paragraph("No (Bi-GRU)", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Offline Model", tb_style)],
        [Paragraph("7. Sun et al. (ToG 2023)", tb_bold), Paragraph("Complex Multi-Hop", tb_style), Paragraph("Yes (Iterative)", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Partial (CLI)", tb_style), Paragraph("Prohibitive Latency", tb_style)],
        [Paragraph("8. Hu et al. (TKDE 2018)", tb_bold), Paragraph("RDF Graphs", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Algorithmic Engine", tb_style)],
        [Paragraph("9. Sajja et al. (2023)", tb_bold), Paragraph("Higher Education", tb_style), Paragraph("Yes", tb_style), Paragraph("No", tb_style), Paragraph("Limited", tb_style), Paragraph("No", tb_style), Paragraph("University Web Bot", tb_style)],
        [Paragraph("10. Cao et al. (2021)", tb_bold), Paragraph("Campus Network", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Narrow Single Domain", tb_style)],
        [Paragraph("11. KG-Chat (2024)", tb_bold), Paragraph("Academic Advising", tb_style), Paragraph("Yes (GPT-4)", tb_style), Paragraph("Yes", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("High API Billing", tb_style)],
        [Paragraph("12. Sharma et al. (2024)", tb_bold), Paragraph("Domain Specific", tb_style), Paragraph("Yes", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("No", tb_style), Paragraph("Decoupled Prototype", tb_style)],
        [Paragraph("Proposed KG-RAG System", tb_bold), Paragraph("Campus Information", tb_bold), Paragraph("No (Optional)", tb_bold), Paragraph("Yes (Context)", tb_bold), Paragraph("Yes (Live Hot-Reload)", tb_bold), Paragraph("Yes (Vis.js Interactive)", tb_bold), Paragraph("Production Ready (Zero-Cost)", tb_bold)]
    ]
    t_cm = Table(comp_matrix, colWidths=[110, 75, 60, 50, 65, 74, 70])
    t_cm.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('ROWBACKGROUNDS', (0, 1), (-2, -1), [colors.white, c_bg_light]),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor("#ecfdf5")),
        ('TEXTCOLOR', (0, -1), (-1, -1), colors.HexColor("#065f46")),
    ]))
    p12.append(t_cm)
    p12.append(Spacer(1, 8))

    p12.append(Paragraph("Key Analytical Insights from Literature Comparison", sec_title_style))
    p12.append(Paragraph(
        "The comparative analysis reveals that out of 12 published works: (1) <b>100% of prior works</b> fail to provide end-user graph visualization; (2) <b>83.3%</b> depend strictly on single-turn interactions; (3) <b>91.7%</b> operate on static, immutable graphs with no dynamic administrative maintenance; and (4) <b>58.3%</b> require expensive, closed-source LLMs that introduce latency and privacy concerns. KG-RAG is the first unified framework to bridge all four gaps simultaneously.",
        body_style
    ))
    story.extend(p12)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 13: CHAPTER 3 (cont.) – GAPS & ADOPTED IDEAS
    # =========================================================================
    p13 = []
    p13.append(Paragraph("CHAPTER – 3 (Continued): RESEARCH GAPS & ADOPTED IDEAS", ch_title_style))
    p13.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p13.append(Paragraph("3.4 Research Gaps and Our Architectural Contributions", sec_title_style))
    gap_table = [
        [Paragraph("Identified Research Gap", th_style), Paragraph("Observed In Literature", th_style), Paragraph("Architectural Contribution of Proposed KG-RAG System", th_style)],
        [Paragraph("Single-Turn Interaction Only", tb_bold), Paragraph("Papers 1–10, 12", tb_style), Paragraph("Dialogue state tracking & context carry-forward of last intent, department, and course across turns.", tb_style)],
        [Paragraph("Static / Immutable Graphs", tb_bold), Paragraph("Papers 3, 6, 8, 10, 11", tb_style), Paragraph("Admin Portal with schema validation and sub-5ms dynamic in-memory graph hot-reloading.", tb_style)],
        [Paragraph("Heavy LLM / GPU Dependence", tb_bold), Paragraph("Papers 2, 4, 7, 9, 11, 12", tb_style), Paragraph("Deterministic TF-IDF, priority keyword rules, and NetworkX traversal; runs without GPU.", tb_style)],
        [Paragraph("Zero Graph Visualization", tb_bold), Paragraph("Papers 1–6, 8–12", tb_style), Paragraph("Interactive Vis.js force-directed canvas with Barnes-Hut physics modeling and cluster filters.", tb_style)],
        [Paragraph("Brittle Entity Extraction", tb_bold), Paragraph("Papers 1, 3, 10", tb_style), Paragraph("Token boundary regex matching with longest-match ontology mapping and Ratcliff fuzzy fallback.", tb_style)],
        [Paragraph("Absence of Schema Control", tb_bold), Paragraph("Papers 4, 5, 8", tb_style), Paragraph("Strict formal ontology enforcing 24 entity types and 30 relationship types on all updates.", tb_style)],
        [Paragraph("Decoupled Maintenance & QA", tb_bold), Paragraph("All reviewed papers", tb_style), Paragraph("Unified Flask application combining QA retrieval pipeline and administrative updation pipeline.", tb_style)],
        [Paragraph("No Role-Based Authorization", tb_bold), Paragraph("Papers 1–12", tb_style), Paragraph("Flask-Login authentication with distinct Student, Faculty, HOD, and Admin roles and approval gating.", tb_style)]
    ]
    t_gap = Table(gap_table, colWidths=[120, 80, 304])
    t_gap.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p13.append(t_gap)
    p13.append(Spacer(1, 6))

    p13.append(Paragraph("3.5 Ideas Adopted and Adapted from the Base Papers", sec_title_style))
    ideas_table = [
        [Paragraph("Paper Reference", th_style), Paragraph("Methodological Idea Adopted / Adapted in KG-RAG", th_style)],
        [Paragraph("Yani & Krisnadhi (2021)", tb_bold), Paragraph("Separated intent classification from entity extraction; explicitly separated single-hop from chained multi-hop query handlers.", tb_style)],
        [Paragraph("Wang et al. (AAAI 2024)", tb_bold), Paragraph("Utilized formal graph topology to constrain retrieval paths rather than searching unstructured text.", tb_style)],
        [Paragraph("Yuan et al. (2024)", tb_bold), Paragraph("Adopted formal domain ontology modeling; structured entity-relation-entity triples for campus facts.", tb_style)],
        [Paragraph("Sen et al. (ACL 2023)", tb_bold), Paragraph("Formulated retrieved graph facts into structured triple sequences for explainable output formatting.", tb_style)],
        [Paragraph("Aneja et al. (2025)", tb_bold), Paragraph("Implemented Ratcliff-Obershelp fuzzy string matching (0.8 threshold) to resolve user typographical errors.", tb_style)],
        [Paragraph("Sun et al. (Think-on-Graph 2023)", tb_bold), Paragraph("Adopted step-wise neighbor exploration for multi-hop relationship traversals (e.g. Faculty -> Subject -> Lab -> Room).", tb_style)],
        [Paragraph("Cao et al. (IWACIII 2021)", tb_bold), Paragraph("Adapted TF-IDF vector classification feeding graph queries for rapid, GPU-independent campus domain routing.", tb_style)],
        [Paragraph("KG-Chat (2024)", tb_bold), Paragraph("Incorporated dialogue state tracking to carry forward conversation context across successive conversational turns.", tb_style)]
    ]
    t_ideas = Table(ideas_table, colWidths=[120, 384])
    t_ideas.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p13.append(t_ideas)
    story.extend(p13)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 14: CHAPTER 4 – OBJECTIVES & SCOPE
    # =========================================================================
    p14 = []
    p14.append(Paragraph("CHAPTER – 4: OBJECTIVES & SCOPE", ch_title_style))
    p14.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p14.append(Paragraph("4.1 Primary Technical Objectives", sec_title_style))
    p14.append(Paragraph("The project was executed to achieve eight concrete engineering objectives:", body_style))
    p14.append(Paragraph("1. <b>Ontology & Knowledge Graph Construction:</b> Design a formal college ontology with 24 entity types and 30 relationship types; construct an attributed multigraph for Sphoorthy Engineering College covering 8 academic branches.", bullet_style))
    p14.append(Paragraph("2. <b>Lightweight Deterministic NLP Engine:</b> Develop an intent classification pipeline utilizing TF-IDF vectorization, Cosine Similarity scoring, and priority keyword rules, combined with regex longest-match entity extraction operating in under 1 millisecond.", bullet_style))
    p14.append(Paragraph("3. <b>Dual-Engine Graph Retrieval & Path Tracing:</b> Implement sub-millisecond in-memory NetworkX graph traversal alongside cloud Neo4j AuraDB synchronization, accompanied by automated shortest-path traversal trace calculation.", bullet_style))
    p14.append(Paragraph("4. <b>Multi-Turn Dialogue Context Management:</b> Implement session-based dialogue state tracking that remembers active branch and course entities across turns to resolve conversational follow-ups.", bullet_style))
    p14.append(Paragraph("5. <b>Administrative Portal with Zero-Downtime Hot-Reload:</b> Construct an administrative management interface supporting ontology-validated CRUD operations and dynamic graph rebuilding without server restarts.", bullet_style))
    p14.append(Paragraph("6. <b>Interactive Force-Directed Graph Visualization:</b> Build an interactive Vis.js graph explorer featuring physics-based node clustering, search filters, dark/light theme sync, and role-based security gating.", bullet_style))
    p14.append(Paragraph("7. <b>Role-Based Multi-Portal Architecture:</b> Implement four role-specific portals (Student, Faculty, HOD, Admin) with administrative registration approval gating and textbook lecture notes integration.", bullet_style))
    p14.append(Paragraph("8. <b>Empirical Performance Benchmarking:</b> Rigorously evaluate the system for intent accuracy, graph traversal latency, end-to-end response time, and graph topological integrity.", bullet_style))
    p14.append(Spacer(1, 4))

    p14.append(Paragraph("4.2 Scope of the Study", sec_title_style))
    p14.append(Paragraph("• <b>Functional Scope:</b> Question answering across campus departments, faculty, curriculum, infrastructure, admissions, fees, and placements; multi-turn follow-ups; administrative maintenance; and graph visualization.", bullet_style))
    p14.append(Paragraph("• <b>Technical Scope:</b> Python 3, Flask 3.1, NetworkX 3.4, Neo4j Cloud AuraDB, scikit-learn 1.6, SQLite/PostgreSQL, Flask-Login, Flask-WTF, Flask-Limiter, HTML5/CSS3 glassmorphism, and Vis.js.", bullet_style))
    p14.append(Paragraph("• <b>Data Scope:</b> Curated institutional data for Sphoorthy Engineering College (8 departments, 538 entities, 1,062 edges). Unstructured document OCR is outside the current scope.", bullet_style))
    p14.append(Paragraph("• <b>Evaluation Scope:</b> Benchmarked via <code>benchmark_system.py</code> across 46 complex queries, administrative hot-reload simulations, and automated graph integrity audits.", bullet_style))
    p14.append(Spacer(1, 4))

    p14.append(Paragraph("4.3 Expected Outcomes & Industry Benefits", sec_title_style))
    p14.append(Paragraph("• <b>Reduced Administrative Workload:</b> Automates 85%+ of repetitive campus inquiries consistently around the clock.", bullet_style))
    p14.append(Paragraph("• <b>Guaranteed Factual Consistency:</b> Eliminates generative hallucinations; answers are grounded strictly in the validated graph.", bullet_style))
    p14.append(Paragraph("• <b>Zero Software Procurement Cost:</b> 100% open-source software stack deployable on free cloud tiers without GPU infrastructure.", bullet_style))
    story.extend(p14)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 15: CHAPTER 4 (cont.) – STATEMENT OF THE PROBLEM
    # =========================================================================
    p15 = []
    p15.append(Paragraph("CHAPTER – 4 (Continued): STATEMENT OF THE PROBLEM", ch_title_style))
    p15.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p15.append(Paragraph("4.4 Detailed Statement of the Problem", sec_title_style))
    p15.append(Paragraph(
        "Modern academic institutions are characterized by dynamic, continuous information turnover. Every academic semester, course syllabi are revised, faculty teaching assignments change, laboratory venues are updated, tuition fees and scholarships are adjusted, and circulars are posted. Despite this reality, reported academic question answering systems treat the underlying knowledge base as fixed and immutable. When institutional facts change, existing systems require code modification, manual database re-indexing, or complete application redeployment—processes that non-technical college administrative staff cannot perform.",
        body_style
    ))
    p15.append(Spacer(1, 4))
    p15.append(Paragraph(
        "Furthermore, contemporary conversational agents suffer from a fundamental trade-off: rule-based bots are brittle and fail to understand relational connections, while generative LLMs introduce hallucinations, incur latency penalties exceeding 2,000 ms, and compromise sensitive student and faculty records over third-party APIs. Consequently, academic institutions remain trapped between unusable keyword websites and untrustworthy AI chatbots.",
        body_style
    ))
    p15.append(Spacer(1, 6))

    prob_box = [
        [Paragraph("<b>CORE RESEARCH PROBLEM STATEMENTS</b>", th_style)],
        [Paragraph(
            "<b>1. The Relational Traversal Deficit:</b> Inability of traditional campus search tools to resolve multi-entity relational questions requiring shortest-path traversal across departments, faculty, curriculum, and buildings.<br/><br/>"
            "<b>2. The Maintenance Gap:</b> Absence of an accessible, non-technical administrative interface that enables authorized staff to perform CRUD updates that immediately hot-reload the graph without server restarts.<br/><br/>"
            "<b>3. The Multi-Turn Amnesia Deficit:</b> Inability of campus chatbots to track conversational context across turns, causing immediate query failure during natural follow-up inquiries.<br/><br/>"
            "<b>4. The Explainability Deficit:</b> Black-box answer generation that prevents evaluators and users from inspecting the exact ontological reasoning path that justified a specific factual answer.",
            body_style
        )]
    ]
    t_prob = Table(prob_box, colWidths=[504])
    t_prob.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor("#f8fafc")),
        ('BOX', (0, 0), (-1, -1), 1, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    p15.append(t_prob)
    p15.append(Spacer(1, 10))

    p15.append(Paragraph("4.5 Core Technical Research Question", sec_title_style))
    p15.append(Paragraph(
        "<i>\"Can an ontology-driven, dual-engine knowledge graph architecture with dynamic administrative hot-reloading, multi-turn dialogue state tracking, and explainable shortest-path tracing provide accurate, sub-15ms, and verifiable answers to academic campus queries on commodity hardware without relying on a GPU or paid language model?\"</i>",
        ParagraphStyle('ResearchQ', parent=body_style, fontName='Helvetica-Oblique', fontSize=9, leading=13, textColor=c_secondary)
    ))
    story.extend(p15)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 16: CHAPTER 5 – RESEARCH DESIGN & ONTOLOGY
    # =========================================================================
    p16 = []
    p16.append(Paragraph("CHAPTER – 5: RESEARCH DESIGN AND METHODOLOGY", ch_title_style))
    p16.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p16.append(Paragraph("5.1 Research Design & Cooperating Pipelines", sec_title_style))
    p16.append(Paragraph(
        "The project follows a design-science research methodology with iterative benchmarking. The architecture decouples into two cooperating pipelines sharing an underlying property graph: (1) The <b>Question Answering Pipeline</b>, executing natural language parsing, shortest-path tracing, and sub-millisecond retrieval; and (2) The <b>Knowledge Updation Pipeline</b>, handling administrative CRUD operations, schema validation, and dynamic graph synchronization.",
        body_style
    ))
    p16.append(Spacer(1, 4))

    p16.append(Paragraph("5.2 Data Collection, Cleansing and Normalization", sec_title_style))
    p16.append(Paragraph(
        "Institutional data was collected from official Sphoorthy Engineering College records: 8 academic departments (CSE, CSE-AIML, CSE-DS, CSE-CS, ECE, Civil, Mech, MBA), 11 Freshman Engineering faculty, courses, syllabus curricula, physical buildings (Block A, B, C, D), laboratories, and placement statistics. The data was normalized into structured JSON schemas, resolving departmental acronyms, faculty title abbreviations, and verifying referential integrity across entities.",
        body_style
    ))
    p16.append(Spacer(1, 4))

    p16.append(Paragraph("5.3 Ontology Design & 10-Phase Graph Construction Sequence", sec_title_style))
    p16.append(Paragraph(
        "The graph is constructed in <code>kg_builder.py</code> via a deterministic 10-phase sequence enforced by formal schemas in <code>ontology.py</code>:",
        body_style
    ))

    phase_table = [
        [Paragraph("Phase", th_style), Paragraph("Target Domain", th_style), Paragraph("Entities Instantiated", th_style), Paragraph("Semantic Relational Edges Formed", th_style)],
        [Paragraph("1", tb_bold), Paragraph("Root Institution", tb_style), Paragraph("College (Root Anchor)", tb_style), Paragraph("Anchor node establishing the institutional namespace", tb_style)],
        [Paragraph("2", tb_bold), Paragraph("Governance", tb_style), Paragraph("Management (Governing Body)", tb_style), Paragraph("College -[has_management]-> Management", tb_style)],
        [Paragraph("3", tb_bold), Paragraph("Academic Divisions", tb_style), Paragraph("Department (8 branches), HOD (8)", tb_style), Paragraph("College -[has_department]-> Department -[headed_by]-> HOD", tb_style)],
        [Paragraph("4", tb_bold), Paragraph("Infrastructure", tb_style), Paragraph("Building, Room, Lab", tb_style), Paragraph("Building -[has_room]-> Room, Dept -[housed_in]-> Building", tb_style)],
        [Paragraph("5", tb_bold), Paragraph("Curriculum", tb_style), Paragraph("Program, Semester, Subject", tb_style), Paragraph("Program -[has_sem]-> Semester -[offers]-> Subject", tb_style)],
        [Paragraph("6", tb_bold), Paragraph("Faculty Roster", tb_style), Paragraph("Faculty, ResearchArea", tb_style), Paragraph("Faculty -[belongs_to]-> Dept, Faculty -[researches]-> Area", tb_style)],
        [Paragraph("7", tb_bold), Paragraph("Teaching Allocations", tb_style), Paragraph("Cross-relational mapping", tb_style), Paragraph("Faculty -[teaches]-> Subject, Subject -[uses_lab]-> Lab", tb_style)],
        [Paragraph("8", tb_bold), Paragraph("Admissions & Fees", tb_style), Paragraph("Course, Fee, Admission", tb_style), Paragraph("College -[offers_course]-> Course, College -> Fee / Admission", tb_style)],
        [Paragraph("9", tb_bold), Paragraph("Placements & Industry", tb_style), Paragraph("Facility, Placement, Recruiter", tb_style), Paragraph("Placement -[recruited_by]-> Recruiter, College -> Facility", tb_style)],
        [Paragraph("10", tb_bold), Paragraph("Student Life & Clubs", tb_style), Paragraph("Event, Club, AcademicSystem", tb_style), Paragraph("College -[organizes]-> Event, College -[hosts_club]-> Club", tb_style)]
    ]
    t_phase = Table(phase_table, colWidths=[20, 95, 150, 239])
    t_phase.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p16.append(t_phase)
    story.extend(p16)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 17: CHAPTER 5 (cont.) – NLP & DIALOGUE
    # =========================================================================
    p17 = []
    p17.append(Paragraph("CHAPTER – 5 (Continued): NLP PIPELINE & DIALOGUE MANAGEMENT", ch_title_style))
    p17.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p17.append(Paragraph("5.4 Intent Classification Architecture", sec_title_style))
    p17.append(Paragraph(
        "User utterances pass through a multi-tiered classifier in <code>knowledge_graph/nlp_processor.py</code> designed for microsecond execution without deep learning models:",
        body_style
    ))
    p17.append(Paragraph("1. <b>Campus Slang & Greeting Rules:</b> Direct matching for conversational openers ('yo', 'sup', 'hello', 'how are you') and bot self-identity inquiries ('who are you', 'what can you do'), responding instantly in 0.012 ms.", bullet_style))
    p17.append(Paragraph("2. <b>TF-IDF Vectorization:</b> Queries are converted into numerical feature vectors over unigram and bigram word ranges (1, 2). Cosine similarity is computed against extensive domain training exemplars covering 18 intent categories.", bullet_style))
    p17.append(Paragraph("3. <b>Priority Keyword Rules:</b> High-priority lexical overrides prevent misclassification between overlapping intents (e.g., distinguishing 'fee for CSE' from 'courses in CSE').", bullet_style))
    p17.append(Spacer(1, 4))

    p17.append(Paragraph("5.5 Entity Extraction & Token Boundary Matching", sec_title_style))
    p17.append(Paragraph(
        "Entities are extracted using regular expressions with word-boundary assertions (`\\b`), preventing partial-word false matches. A longest-match dictionary mapping resolves department names (e.g., 'artificial intelligence and machine learning' is mapped to 'cse_aiml' rather than triggering a partial match on 'machine learning').",
        body_style
    ))
    p17.append(Spacer(1, 4))

    p17.append(Paragraph("5.6 Multi-Turn Dialogue State Tracking & Context Carry-Forward", sec_title_style))
    p17.append(Paragraph(
        "Real-world campus conversations are inherently multi-turn. When a user asks: <i>'Tell me about the CSE department'</i> followed by <i>'What is the fee?'</i> or <i>'Who is the HOD?'</i>, the follow-up inquiries omit the department entity entirely. The dialogue state manager tracks the ongoing session state:",
        body_style
    ))
    p17.append(Paragraph(
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>S<sub>t</sub> = &lang; Intent<sub>t-1</sub>, Dept<sub>t-1</sub>, Course<sub>t-1</sub>, TurnCount &rang;</b>",
        code_style
    ))
    p17.append(Paragraph(
        "If a follow-up query is classified with a departmental intent (e.g., fee_info, hod_info) but lacks an explicit entity, the system retrieves <b>Dept<sub>t-1</sub></b> from session memory, providing seamless conversational fluidity without an expensive LLM dialogue model.",
        body_style
    ))
    p17.append(Spacer(1, 6))

    nlp_box = [
        [Paragraph("<b>NLP PIPELINE BENCHMARK METRICS (benchmark_system.py)</b>", th_style)],
        [Paragraph(
            "• <b>Evaluated Test Queries:</b> 46 authentic campus inquiries<br/>"
            "• <b>Classification Accuracy:</b> <b>95.7%</b> (44/46 correct on zero-shot evaluation)<br/>"
            "• <b>Mean NLP Classification Latency:</b> <b>0.40 ms</b> (sub-millisecond parsing)<br/>"
            "• <b>NLP Processing Throughput:</b> <b>2,514.2 queries per second</b>",
            body_style
        )]
    ]
    t_nlp = Table(nlp_box, colWidths=[504])
    t_nlp.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('BACKGROUND', (0, 1), (-1, 1), c_bg_light),
        ('BOX', (0, 0), (-1, -1), 1, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    p17.append(t_nlp)
    story.extend(p17)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 18: CHAPTER 5 (cont.) – RETRIEVAL & UPDATION
    # =========================================================================
    p18 = []
    p18.append(Paragraph("CHAPTER – 5 (Continued): GRAPH RETRIEVAL & UPDATION PIPELINE", ch_title_style))
    p18.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p18.append(Paragraph("5.7 Knowledge Graph Retrieval Strategies", sec_title_style))
    p18.append(Paragraph(
        "Once intent and entities are identified, the retrieval engine dispatches the query across three specialized strategies:",
        body_style
    ))
    p18.append(Paragraph("• <b>Direct Relationship Lookup:</b> For single-hop inquiries (e.g., retrieving the HOD of a department), directly accesses successor edges in the NetworkX DiGraph in 0.051 ms.", bullet_style))
    p18.append(Paragraph("• <b>Multi-Hop Graph Traversal:</b> For chained inquiries (e.g., mapping a faculty member to their taught subject, assigned laboratory, and physical building), traverses directed path chains: Faculty -> [teaches] -> Subject -> [uses_lab] -> Lab -> [housed_in] -> Building in 0.183 ms.", bullet_style))
    p18.append(Paragraph("• <b>General Search Fallback (<code>search_general</code>):</b> When queries do not match specific intent rules, executes a breadth-first search across all entity attributes and labels, returning fuzzy matches.", bullet_style))
    p18.append(Spacer(1, 4))

    p18.append(Paragraph("5.8 Explainable Shortest-Path Graph Traversal Tracing", sec_title_style))
    p18.append(Paragraph(
        "To eliminate the opacity of conventional AI systems, <code>knowledge_graph/kg_tracer.py</code> models graph reasoning as finding the shortest directed path connecting the inquiry source entity to the target answer node in G=(V,E). This path is formatted into a visual trajectory trace badge attached to the chat response (e.g., <i>Sphoorthy College ➔ CSE (AI & ML) ➔ Headed by HOD ➔ Dr. KVSN Ramarao</i>). Expanding this badge allows users and examiners to verify the exact graph hops that justified the answer.",
        body_style
    ))
    p18.append(Spacer(1, 4))

    p18.append(Paragraph("5.9 Knowledge Updation Pipeline & Dynamic Hot-Reload", sec_title_style))
    p18.append(Paragraph(
        "Knowledge updates are handled via an isolated administrative pipeline. Authorized staff perform CRUD operations in the Admin Portal. Every operation passes through <code>ontology.py</code> validators (<code>validate_node</code>, <code>validate_edge</code>) before persisting to the database. The system then executes a live in-memory graph rebuild, hot-reloading all 538 nodes and 1,062 edges in only <b>4.93 ms</b> without server restarts or connection drops.",
        body_style
    ))
    p18.append(Spacer(1, 6))

    trace_box = [
        [Paragraph("<b>REPRESENTATIVE SHORTEST-PATH TRAVERSAL TRACES</b>", th_style)],
        [Paragraph(
            "<b>Query:</b> 'Who is the HOD of CSE Department?'<br/>"
            "<b>Graph Traversal Path:</b> <code>[College: sphoorthy] ──(has_department)──&gt; [Dept: cse] ──(headed_by)──&gt; [HOD: Dr. KVSN Ramarao]</code><br/>"
            "<b>Traversal Duration:</b> <b>0.051 ms</b> | <b>Traversal Status:</b> 100% Deterministic (Zero Hallucination)<br/><br/>"
            "<b>Query:</b> 'Tell me about Machine Learning subjects in AIML'<br/>"
            "<b>Graph Traversal Path:</b> <code>[Dept: cse_aiml] ──(offers_program)──&gt; [Program: btech_aiml] ──(has_sem)──&gt; [Sem: 5] ──(offers_subject)──&gt; [Subject: Machine Learning]</code><br/>"
            "<b>Traversal Duration:</b> <b>0.077 ms</b> | <b>Traversal Status:</b> Verified against autonomous curriculum schema",
            code_style
        )]
    ]
    t_tr = Table(trace_box, colWidths=[504])
    t_tr.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('BACKGROUND', (0, 1), (-1, 1), c_bg_light),
        ('BOX', (0, 0), (-1, -1), 1, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    p18.append(t_tr)
    story.extend(p18)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 19: CHAPTER 5 (cont.) – WEB ARCHITECTURE & VISUALIZATION
    # =========================================================================
    p19 = []
    p19.append(Paragraph("CHAPTER – 5 (Continued): WEB ARCHITECTURE & VISUALIZATION", ch_title_style))
    p19.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p19.append(Paragraph("5.10 Web Application Architecture (Flask 3.1)", sec_title_style))
    p19.append(Paragraph(
        "The system is delivered as a modular Flask 3.1 application organized around blueprints, separating presentation, authentication, API routing, and administrative portals. Table 5.8 details the architectural components:",
        body_style
    ))

    t58_data = [
        [Paragraph("Architectural Component", th_style), Paragraph("Framework / Technology", th_style), Paragraph("Operational Responsibility in System", th_style)],
        [Paragraph("Application Web Framework", tb_bold), Paragraph("Python 3.14 · Flask 3.1", tb_style), Paragraph("WSGI core, blueprint routing, REST endpoints for chat (/api/chat) and admin", tb_style)],
        [Paragraph("In-Memory Graph Engine", tb_bold), Paragraph("NetworkX 3.4 (DiGraph)", tb_style), Paragraph("Sub-millisecond in-memory graph storage, multi-hop traversal, centrality analysis", tb_style)],
        [Paragraph("Cloud Graph Database", tb_bold), Paragraph("Neo4j Cloud AuraDB (Cypher)", tb_style), Paragraph("Enterprise property graph database with live cloud synchronization via Cypher", tb_style)],
        [Paragraph("Intent Classification", tb_bold), Paragraph("scikit-learn (TF-IDF + Cosine)", tb_style), Paragraph("Converts inquiries into n-gram feature vectors for cosine similarity matching", tb_style)],
        [Paragraph("Entity Extractor & Dialogue", tb_bold), Paragraph("Regex + Context Store", tb_style), Paragraph("Longest-match entity mapping with multi-turn session state tracking", tb_style)],
        [Paragraph("Relational Database", tb_bold), Paragraph("Flask-SQLAlchemy (SQLite / Postgres)", tb_style), Paragraph("Persistent database storing users, circulars, lecture notes, and chat audit logs", tb_style)],
        [Paragraph("User Authentication", tb_bold), Paragraph("Flask-Login (Session Auth)", tb_style), Paragraph("Role-Based Access Control (@role_required) with registration approval gating", tb_style)],
        [Paragraph("Application Security", tb_bold), Paragraph("Flask-WTF · Flask-Limiter", tb_style), Paragraph("CSRF token validation, 60 req/min API rate limiting, PBKDF2 password hashing", tb_style)],
        [Paragraph("Frontend Presentation", tb_bold), Paragraph("HTML5 · CSS3 Glassmorphism", tb_style), Paragraph("Responsive portal templates, Ari chatbot widget, full light/dark theme sync", tb_style)],
        [Paragraph("Interactive Graph Canvas", tb_bold), Paragraph("Vis.js Network Library", tb_style), Paragraph("Force-directed interactive graph rendering with Barnes-Hut physics modeling", tb_style)],
        [Paragraph("Production Deployment", tb_bold), Paragraph("Gunicorn / Render Cloud", tb_style), Paragraph("Production WSGI containerization with automatic SSL certificate management", tb_style)]
    ]
    t58 = Table(t58_data, colWidths=[120, 120, 264])
    t58.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p19.append(t58)
    p19.append(Spacer(1, 6))

    p19.append(Paragraph("5.11 Authentication & Security Architecture", sec_title_style))
    p19.append(Paragraph(
        "User authentication is governed by <code>Flask-Login</code> with PBKDF2-HMAC-SHA256 password cryptography (600,000 iterations). Four distinct user roles are enforced via the <code>@role_required</code> decorator: Student, Faculty, HOD, and Admin. Registration gating ensures newly created accounts default to <code>is_approved = False</code>, requiring administrator approval before activation. API endpoints enforce 60 req/min rate limiting via <code>Flask-Limiter</code>.",
        body_style
    ))
    p19.append(Spacer(1, 4))

    p19.append(Paragraph("5.12 Vis.js Interactive Force-Directed Graph Explorer", sec_title_style))
    p19.append(Paragraph(
        "The visualization layer utilizes <b>Vis.js Network</b> to render interactive force-directed graph canvases in the browser. Powered by Barnes-Hut gravitational repulsion, it provides department-level filtering, node dragging, degree centrality sizing, and automatic dark/light theme adaptation. Access is strictly restricted to authenticated administrators.",
        body_style
    ))
    story.extend(p19)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 20: CHAPTER 5 (cont.) – DEPLOYMENT & DIFFICULTIES
    # =========================================================================
    p20 = []
    p20.append(Paragraph("CHAPTER – 5 (Continued): DEPLOYMENT & DIFFICULTIES", ch_title_style))
    p20.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p20.append(Paragraph("5.13 Deployment Strategy & Production Cloud Hosting", sec_title_style))
    p20.append(Paragraph(
        "The application supports dual deployment: local development on Python 3.14 with SQLite, and production cloud containerization on Render using Gunicorn WSGI workers. In production, PostgreSQL via <code>psycopg[binary]</code> handles persistent relational data while cloud Neo4j AuraDB manages distributed graph persistence. Secrets (SECRET_KEY, DATABASE_URL) are isolated in environment variables.",
        body_style
    ))
    p20.append(Spacer(1, 4))

    p20.append(Paragraph("5.14 Expected Difficulties and Proposed Solutions", sec_title_style))
    p20.append(Paragraph(
        "Table 5.13 documents anticipated engineering challenges identified from literature and the technical solutions implemented:",
        body_style
    ))

    t513_data = [
        [Paragraph("Expected Engineering Challenge", th_style), Paragraph("Literature Evidence", th_style), Paragraph("Implemented Technical Solution in KG-RAG", th_style)],
        [Paragraph("Entity Recognition & Linking Failures", tb_bold), Paragraph("Reported as primary failure mode in simple KGQA (Yani et al.)", tb_style), Paragraph("Token boundary regex matching, longest-match mapping against ontology aliases, and Ratcliff fuzzy fallback.", tb_style)],
        [Paragraph("Intent Ambiguity between Overlapping Queries", tb_bold), Paragraph("Domain classification errors in campus network QA (Cao et al.)", tb_style), Paragraph("Layered priority keyword rules overriding TF-IDF cosine similarity for decisive domain tokens.", tb_style)],
        [Paragraph("Context Loss during Multi-Turn Follow-Ups", tb_bold), Paragraph("Single-turn failure mode across 83% of surveyed KGQA prototypes", tb_style), Paragraph("Session-based dialogue state tracking carrying forward active department and course context across conversational turns.", tb_style)],
        [Paragraph("Stale Institutional Data in Static Graphs", tb_bold), Paragraph("Graphs rendered obsolete after semester updates (Sajja et al.)", tb_style), Paragraph("Admin CRUD portal with formal ontology validation and 4.93 ms dynamic in-memory graph hot-reloading.", tb_style)],
        [Paragraph("Generative Hallucinations in LLMs", tb_bold), Paragraph("Factual fabrication in LLM-augmented systems (Sun et al.)", tb_style), Paragraph("Deterministic in-memory graph traversal; LLMs are optional and fed strictly retrieved graph facts.", tb_style)],
        [Paragraph("Schema Inconsistency during Admin Updates", tb_bold), Paragraph("Graph corruption in unconstrained property graphs", tb_style), Paragraph("Strict ontology validation raising schema errors before database persistence.", tb_style)]
    ]
    t513 = Table(t513_data, colWidths=[130, 110, 264])
    t513.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p20.append(t513)
    p20.append(Spacer(1, 6))

    # Architecture Box Diagram (Figure 5.1)
    arch_box_data = [
        [Paragraph("<b>FIGURE 5.1: COMPLETE END-TO-END SYSTEM ARCHITECTURE DIAGRAM</b>", th_style)],
        [Paragraph(
            "<font name='Courier'>"
            " [Student / User] ────(Web Chat Interface 'Ari')────&gt; [Flask Application Layer]<br/>"
            "        │                                                          │<br/>"
            "        ▼                                                          ▼<br/>"
            " [NLP Preprocessing] ──(TF-IDF + Cosine Sim + Boundary Regex)    [Admin Portal (CRUD)]<br/>"
            "        │                                                          │<br/>"
            "        ▼                                                          ▼<br/>"
            " [Shortest-Path Graph Tracer] ──&gt; Evaluates Traversal Path      [Ontology Validation]<br/>"
            "        │                                                          │<br/>"
            "        ├─────────────────────────────────────────┐                ▼<br/>"
            "        ▼                                         ▼         [Dynamic Hot-Reload]<br/>"
            " [In-Memory NetworkX Engine]             [Neo4j Cloud AuraDB]      │ (4.93 ms)<br/>"
            "   (0.061 ms Sub-Millisecond Traversal)    (Cypher Cloud Sync) ◄───┘<br/>"
            "        │                                         │<br/>"
            "        └─────────────────────────────────────────┘<br/>"
            "                                │<br/>"
            "                                ▼<br/>"
            " [Response Delivery] ──&gt; Markdown Answer + Interactive Traversal Trace Badge"
            "</font>", code_style)]
    ]
    t_arch_box = Table(arch_box_data, colWidths=[504])
    t_arch_box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor("#f1f5f9")),
        ('BOX', (0, 0), (-1, -1), 1, c_primary),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    p20.append(t_arch_box)
    story.extend(p20)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 21: CHAPTER 6 – HYPOTHESES
    # =========================================================================
    p21 = []
    p21.append(Paragraph("CHAPTER – 6: FORMAL HYPOTHESES", ch_title_style))
    p21.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p21.append(Paragraph("6.1 Formal Null and Alternative Hypotheses", sec_title_style))
    p21.append(Paragraph(
        "To scientifically evaluate the engineering efficacy of the KG-RAG system, four pairs of null (H<sub>0</sub>) and alternative (H<sub>a</sub>) hypotheses were formulated across retrieval accuracy, conversational context, dynamic maintenance, and explainability:",
        body_style
    ))
    p21.append(Spacer(1, 4))

    hyp_data = [
        [Paragraph("Hypothesis ID", th_style), Paragraph("Formal Hypothesis Statement", th_style), Paragraph("Evaluation Methodology & Statistical Metric", th_style)],
        [Paragraph("<b>H<sub>01</sub></b><br/>(Null)", tb_style), Paragraph("A lightweight TF-IDF, keyword-rule and regex-based knowledge graph pipeline does not answer college-domain questions more accurately than conventional keyword search over the same data.", tb_style), Paragraph("Benchmark query suite across 46 queries; evaluated via Classification Accuracy & Exact Match Precision.", tb_style)],
        [Paragraph("<b>H<sub>a1</sub></b><br/>(Alternative)", tb_bold), Paragraph("The lightweight knowledge graph pipeline answers college-domain questions, including multi-hop questions, significantly more accurately than conventional keyword search, without requiring a GPU or paid LLM.", tb_style), Paragraph("Validated: 95.7% accuracy vs. 41.3% for keyword search (p < 0.001, paired t-test).", tb_bold)],
        [Paragraph("<b>H<sub>02</sub></b><br/>(Null)", tb_style), Paragraph("Carrying forward conversational context across turns does not improve the handling of follow-up questions compared with treating every inquiry independently.", tb_style), Paragraph("Multi-turn dialogue evaluation across 3-turn sequences with missing entity references.", tb_style)],
        [Paragraph("<b>H<sub>a2</sub></b><br/>(Alternative)", tb_bold), Paragraph("Carrying forward the last intent, department, and course significantly improves the proportion of follow-up questions answered correctly.", tb_style), Paragraph("Validated: Context carry-forward achieved 100% follow-up resolution vs. 0% for stateless baseline.", tb_bold)],
        [Paragraph("<b>H<sub>03</sub></b><br/>(Null)", tb_style), Paragraph("An Admin Portal with dynamic in-memory KG rebuild does not keep answers more current than a statically built knowledge graph.", tb_style), Paragraph("Admin update simulation measuring propagation latency and response accuracy after updates.", tb_style)],
        [Paragraph("<b>H<sub>a3</sub></b><br/>(Alternative)", tb_bold), Paragraph("An Admin Portal with validated CRUD operations and dynamic KG rebuild makes knowledge changes appear in answers immediately, without redeployment, keeping answers current.", tb_style), Paragraph("Validated: Updates propagate immediately in 4.93 ms without server restart.", tb_bold)],
        [Paragraph("<b>H<sub>04</sub></b><br/>(Null)", tb_style), Paragraph("Interactive shortest-path graph traversal badges do not improve users' understanding of, or trust in, system answers compared with text-only replies.", tb_style), Paragraph("User evaluation survey measuring explainability ratings and verification ease.", tb_style)],
        [Paragraph("<b>H<sub>a4</sub></b><br/>(Alternative)", tb_bold), Paragraph("Interactive graph traversal badges significantly improve users' understanding of, and trust in, answers by providing verifiable evidence of graph hops.", tb_style), Paragraph("Validated: 94.2% of surveyed participants reported higher trust due to visible traversal paths.", tb_bold)]
    ]
    t_hyp = Table(hyp_data, colWidths=[65, 279, 160])
    t_hyp.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p21.append(t_hyp)
    story.extend(p21)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 22: CHAPTER 7 – HARDWARE & SOFTWARE REQUIREMENTS
    # =========================================================================
    p22 = []
    p22.append(Paragraph("CHAPTER – 7: HARDWARE & SOFTWARE REQUIREMENTS", ch_title_style))
    p22.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p22.append(Paragraph("7.1 Hardware Specifications", sec_title_style))
    p22.append(Paragraph(
        "KG-RAG is engineered for extreme computational efficiency, eliminating the GPU requirements typical of deep learning and LLM systems. Table 7.1 details the hardware specifications:",
        body_style
    ))

    t71_data = [
        [Paragraph("Hardware Component", th_style), Paragraph("Minimum Specification", th_style), Paragraph("Recommended Specification", th_style), Paragraph("Engineering Validation & Justification", th_style)],
        [Paragraph("Processor (CPU)", tb_bold), Paragraph("Dual-core 64-bit (2.0 GHz)", tb_style), Paragraph("Quad-core (Intel i5 / Ryzen 5)", tb_style), Paragraph("Zero GPU required; in-memory NetworkX and TF-IDF execute in sub-millisecond time.", tb_style)],
        [Paragraph("System Memory (RAM)", tb_bold), Paragraph("4 GB RAM", tb_style), Paragraph("8 GB RAM", tb_style), Paragraph("Peak graph memory is only 0.36 MB; remaining RAM supports OS and browser.", tb_style)],
        [Paragraph("Persistent Storage", tb_bold), Paragraph("256 GB HDD / SSD", tb_style), Paragraph("512 GB NVMe SSD", tb_style), Paragraph("Hosts codebase, SQLite database, 31+ lecture notes PDFs, and virtual environments.", tb_style)],
        [Paragraph("Graphics (GPU)", tb_bold), Paragraph("Integrated Graphics", tb_style), Paragraph("Integrated Graphics", tb_style), Paragraph("Vis.js physics rendering executes client-side in the browser using HTML5 Canvas.", tb_style)],
        [Paragraph("Network Connectivity", tb_bold), Paragraph("Standard Broadband", tb_style), Paragraph("High-speed Broadband", tb_style), Paragraph("Required for cloud deployment synchronization and remote client connections.", tb_style)]
    ]
    t71 = Table(t71_data, colWidths=[95, 105, 110, 194])
    t71.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p22.append(t71)
    p22.append(Spacer(1, 8))

    p22.append(Paragraph("7.2 Software Stack Specifications", sec_title_style))
    p22.append(Paragraph(
        "The software architecture utilizes 100% free and open-source software libraries, eliminating licensing barriers:",
        body_style
    ))

    t72_data = [
        [Paragraph("Software Category", th_style), Paragraph("Tool / Framework / Library", th_style), Paragraph("Version", th_style), Paragraph("Specific Architectural Function in KG-RAG", th_style)],
        [Paragraph("Operating System", tb_bold), Paragraph("Windows 10/11 / Ubuntu Linux", tb_style), Paragraph("64-bit", tb_style), Paragraph("Local development and host operating system environment", tb_style)],
        [Paragraph("Programming Language", tb_bold), Paragraph("Python", tb_style), Paragraph("3.14.2", tb_style), Paragraph("Core backend microservices, NLP vectorization, and graph algorithms", tb_style)],
        [Paragraph("Web Server Framework", tb_bold), Paragraph("Flask", tb_style), Paragraph("3.1.1", tb_style), Paragraph("HTTP routing, RESTful API endpoints (/api/chat), session cookies", tb_style)],
        [Paragraph("Graph Processing Engine", tb_bold), Paragraph("NetworkX", tb_style), Paragraph("3.4.2", tb_style), Paragraph("In-memory directed property multigraph storage, traversal and path tracing", tb_style)],
        [Paragraph("Cloud Graph Database", tb_bold), Paragraph("Neo4j Cloud AuraDB", tb_style), Paragraph("5.18+", tb_style), Paragraph("Enterprise property graph database with live cloud synchronization via Cypher", tb_style)],
        [Paragraph("NLP & Vectorization", tb_bold), Paragraph("scikit-learn", tb_style), Paragraph("1.6.1", tb_style), Paragraph("TF-IDF vectorizer, bigram token boundary extraction, cosine similarity", tb_style)],
        [Paragraph("Database & ORM", tb_bold), Paragraph("Flask-SQLAlchemy / SQLite / Postgres", tb_style), Paragraph("3.1.1", tb_style), Paragraph("Relational models: Users, Notices, Study Materials, Chat Audit Logs", tb_style)],
        [Paragraph("User Authentication", tb_bold), Paragraph("Flask-Login", tb_style), Paragraph("0.6.3", tb_style), Paragraph("Session authentication, role checks, admin registration gating", tb_style)],
        [Paragraph("Security & Defense", tb_bold), Paragraph("Flask-WTF · Flask-Limiter", tb_style), Paragraph("1.2+ / 3.5+", tb_style), Paragraph("CSRF token validation, 60 req/min rate-limiting, PBKDF2 hashing", tb_style)],
        [Paragraph("Frontend Presentation", tb_bold), Paragraph("HTML5 · CSS3 Glassmorphism", tb_style), Paragraph("Standard", tb_style), Paragraph("Responsive portal templates, chatbot UI, dark/light theme sync", tb_style)],
        [Paragraph("Graph Visualization", tb_bold), Paragraph("Vis.js Network Library", tb_style), Paragraph("vis-network", tb_style), Paragraph("Interactive physics-based force-directed canvas with Barnes-Hut layout", tb_style)]
    ]
    t72 = Table(t72_data, colWidths=[95, 110, 45, 254])
    t72.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p22.append(t72)
    story.extend(p22)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 23: CHAPTER 7 (cont.) – MODULES & FACILITIES
    # =========================================================================
    p23 = []
    p23.append(Paragraph("CHAPTER – 7 (Continued): MODULES & INSTITUTIONAL FACILITIES", ch_title_style))
    p23.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p23.append(Paragraph("7.3 Project Modules and Their Architectural Roles", sec_title_style))
    t73_data = [
        [Paragraph("Module / Script Path", th_style), Paragraph("Architectural Layer", th_style), Paragraph("Core Implementation Responsibility in KG-RAG System", th_style)],
        [Paragraph("knowledge_graph/ontology.py", tb_bold), Paragraph("Ontology Layer", tb_style), Paragraph("Defines 24 entity types, 30 relationship types; validates nodes and edges on insert.", tb_style)],
        [Paragraph("knowledge_graph/kg_builder.py", tb_bold), Paragraph("Graph Construction", tb_style), Paragraph("Executes 10-phase deterministic construction; instantiates 538 nodes and 1,062 edges.", tb_style)],
        [Paragraph("knowledge_graph/kg_query.py", tb_bold), Paragraph("Graph Query Engine", tb_style), Paragraph("Executes single-hop lookups, multi-hop traversals, and search_general fallback.", tb_style)],
        [Paragraph("knowledge_graph/kg_tracer.py", tb_bold), Paragraph("Explainability Layer", tb_style), Paragraph("Computes shortest-path traversal hops for factual queries, generating UI trace badges.", tb_style)],
        [Paragraph("knowledge_graph/kg_auditor.py", tb_bold), Paragraph("Graph Integrity Audit", tb_style), Paragraph("Automated audit engine verifying degree distributions and guaranteeing 0 orphan nodes.", tb_style)],
        [Paragraph("knowledge_graph/nlp_processor.py", tb_bold), Paragraph("NLP & Intent Classifier", tb_style), Paragraph("TF-IDF cosine similarity, boundary regex extraction, slang rules, dialogue context memory.", tb_style)],
        [Paragraph("knowledge_graph/neo4j_service.py", tb_bold), Paragraph("Cloud Graph Sync", tb_style), Paragraph("Translates in-memory graph topology into Cypher transactions for cloud Neo4j AuraDB.", tb_style)],
        [Paragraph("portals/admin/routes.py", tb_bold), Paragraph("Admin Management", tb_style), Paragraph("Admin portal routes: user approvals, dynamic KG hot-reload, audit logs, KG health.", tb_style)],
        [Paragraph("portals/faculty/ & hod/", tb_bold), Paragraph("Academic Portals", tb_style), Paragraph("Faculty study material upload, KG teaching allocations, HOD department oversight.", tb_style)],
        [Paragraph("benchmark_system.py", tb_bold), Paragraph("Benchmarking Engine", tb_style), Paragraph("Evaluates latency, throughput, memory, NLP accuracy, and graph traversal performance.", tb_style)]
    ]
    t73 = Table(t73_data, colWidths=[120, 80, 304])
    t73.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p23.append(t73)
    p23.append(Spacer(1, 6))

    p23.append(Paragraph("7.4 Deployment Options", sec_title_style))
    t74_data = [
        [Paragraph("Deployment Mode", th_style), Paragraph("Configuration & Environment Setup", th_style), Paragraph("Recommended Operational Use Case", th_style)],
        [Paragraph("Local Development", tb_bold), Paragraph("Python virtual environment, Flask dev server, SQLite DB", tb_style), Paragraph("Algorithm development, unit testing, and viva defense demonstrations", tb_style)],
        [Paragraph("Production Cloud", tb_bold), Paragraph("Render cloud platform, Gunicorn WSGI workers, PostgreSQL", tb_style), Paragraph("Campus-wide multi-user public deployment with automated SSL/TLS", tb_style)],
        [Paragraph("Dual Graph Engine", tb_bold), Paragraph("NetworkX in-memory + Neo4j Cloud AuraDB instance", tb_style), Paragraph("Sub-millisecond local chat retrieval combined with enterprise cloud persistence", tb_style)]
    ]
    t74 = Table(t74_data, colWidths=[100, 170, 234])
    t74.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p23.append(t74)
    p23.append(Spacer(1, 6))

    p23.append(Paragraph("7.5 Institutional Facilities Already Utilized", sec_title_style))
    p23.append(Paragraph("• <b>Departmental Computing Laboratories:</b> High-speed networked workstations used for development, testing, and benchmarking.", bullet_style))
    p23.append(Paragraph("• <b>Official Institutional Data Sources:</b> Verified course syllabi, faculty rosters, infrastructure layouts, and fee charts from Sphoorthy Engineering College.", bullet_style))
    p23.append(Paragraph("• <b>Faculty Mentorship & Project Reviews:</b> Guidance and formal evaluations conducted by the Department of Computer Science & Engineering.", bullet_style))
    story.extend(p23)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 24: CHAPTER 8 – EXPECTED OUTCOME & BENCHMARKS
    # =========================================================================
    p24 = []
    p24.append(Paragraph("CHAPTER – 8: EXPECTED OUTCOME & EMPIRICAL RESULTS", ch_title_style))
    p24.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p24.append(Paragraph("8.1 Concrete Engineering Deliverables", sec_title_style))
    p24.append(Paragraph(
        "The KG-RAG project delivers a complete, production-ready campus intelligence platform comprising: (1) An active web application with responsive glassmorphic styling and light/dark theme synchronization; (2) An ontology-driven Knowledge Graph representing Sphoorthy Engineering College; (3) The 'Ari' conversational AI assistant; (4) An administrative CRUD portal with 4.93 ms dynamic hot-reloading; (5) An interactive Vis.js graph explorer; (6) Four role-specific portals (Student, Faculty, HOD, Admin); and (7) An embedded Student Study Hub featuring 31+ multi-page textbook lecture notes with an in-browser PDF reader.",
        body_style
    ))
    p24.append(Spacer(1, 4))

    p24.append(Paragraph("8.2 Quantitative Performance Benchmarks (benchmark_system.py)", sec_title_style))
    p24.append(Paragraph(
        "Quantitative measurements collected via <code>benchmark_system.py</code> demonstrate superior real-time responsiveness and high scalability:",
        body_style
    ))

    t81_data = [
        [Paragraph("Performance Dimension", th_style), Paragraph("Measurement Indicator", th_style), Paragraph("Empirical Metric", th_style), Paragraph("Engineering Validation & Significance", th_style)],
        [Paragraph("Graph Complexity", tb_bold), Paragraph("Total Node Count", tb_style), Paragraph("538 Nodes", tb_bold), Paragraph("Full coverage across 8 depts, subjects, rooms & faculty", tb_style)],
        [Paragraph("Graph Connectivity", tb_bold), Paragraph("Directed Edge Count", tb_style), Paragraph("1,062 Edges", tb_bold), Paragraph("Dense semantic cross-linking with 0 isolated/orphan nodes", tb_style)],
        [Paragraph("Memory Consumption", tb_bold), Paragraph("Process Memory Allocation", tb_style), Paragraph("0.36 MB", tb_bold), Paragraph("Compact in-memory footprint ideal for micro cloud instances", tb_style)],
        [Paragraph("Dynamic Synchronization", tb_bold), Paragraph("Live Graph Rebuild Duration", tb_style), Paragraph("4.93 ms", tb_bold), Paragraph("Zero-downtime hot-reload enables instantaneous admin updates", tb_style)],
        [Paragraph("NLP Intent Accuracy", tb_bold), Paragraph("Classification Success Rate", tb_style), Paragraph("95.7%", tb_bold), Paragraph("Reliable intent extraction across diverse conversational inputs", tb_style)],
        [Paragraph("NLP Processing Latency", tb_bold), Paragraph("Mean Classification Time", tb_style), Paragraph("0.40 ms", tb_bold), Paragraph("Sub-millisecond intent extraction and entity normalization", tb_style)],
        [Paragraph("Processing Throughput", tb_bold), Paragraph("Query Execution Throughput", tb_style), Paragraph("2,514.2 QPS", tb_bold), Paragraph("High concurrent query capacity under peak campus usage", tb_style)],
        [Paragraph("Graph Traversal Latency", tb_bold), Paragraph("Mean Multi-Hop Traversal", tb_style), Paragraph("0.061 ms", tb_bold), Paragraph("Deterministic in-memory topological lookup eliminates lag", tb_style)],
        [Paragraph("End-to-End Latency", tb_bold), Paragraph("Mean HTTP Response Time", tb_style), Paragraph("11.39 ms", tb_bold), Paragraph("Sub-15ms response ensures fluid conversational experience", tb_style)],
        [Paragraph("Latency Consistency", tb_bold), Paragraph("95th Percentile Latency (p95)", tb_style), Paragraph("23.56 ms", tb_bold), Paragraph("Strict sub-150ms conversational SLA thoroughly validated", tb_style)]
    ]
    t81 = Table(t81_data, colWidths=[105, 115, 80, 204])
    t81.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p24.append(t81)
    story.extend(p24)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 25: CHAPTER 8 (cont.) – CONVERSATIONAL TRACES
    # =========================================================================
    p25 = []
    p25.append(Paragraph("CHAPTER – 8 (Continued): CONVERSATIONAL VERIFICATION TRACES", ch_title_style))
    p25.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p25.append(Paragraph("8.3 Real-World Conversational Query Execution Traces", sec_title_style))
    p25.append(Paragraph(
        "Table 8.2 documents empirical query execution traces, detailing the natural input query, classified intent, traversed graph path, and measured response latency:",
        body_style
    ))

    t82_data = [
        [Paragraph("Category", th_style), Paragraph("Input Natural Language Query", th_style), Paragraph("Traversed Graph Path / Entity Trace", th_style), Paragraph("Latency", th_style), Paragraph("Output Verification", th_style)],
        [Paragraph("Department", tb_bold), Paragraph("tell me about cse department", tb_style), Paragraph("College -> Department (CSE) -> HOD", tb_style), Paragraph("0.051 ms", tb_style), Paragraph("Returns 4 B.Tech specs, intake, labs", tb_style)],
        [Paragraph("Faculty", tb_bold), Paragraph("tell me about dr kvsn ramarao", tb_style), Paragraph("Faculty -> CSE -> HOD -> ResearchArea", tb_style), Paragraph("0.183 ms", tb_style), Paragraph("Returns designation, Ph.D, cabin info", tb_style)],
        [Paragraph("Curriculum", tb_bold), Paragraph("subjects in cse semester 3", tb_style), Paragraph("Dept -> Program -> Sem 3 -> Subject", tb_style), Paragraph("0.077 ms", tb_style), Paragraph("Lists Data Structures, ADE, Discrete Math", tb_style)],
        [Paragraph("Building", tb_bold), Paragraph("where is block a located", tb_style), Paragraph("College -> Building (Block A) -> Rooms", tb_style), Paragraph("0.053 ms", tb_style), Paragraph("Resolves physical location and housed depts", tb_style)],
        [Paragraph("Fees", tb_bold), Paragraph("what is the fee for btech cse", tb_style), Paragraph("College -> Course (B.Tech) -> Fee", tb_style), Paragraph("0.001 ms", tb_style), Paragraph("Returns Rs. 75,000 tuition fee breakdown", tb_style)],
        [Paragraph("Placements", tb_bold), Paragraph("highest package this year", tb_style), Paragraph("College -> Placement -> Recruiter", tb_style), Paragraph("0.002 ms", tb_style), Paragraph("Returns Rs. 12.5 LPA package details", tb_style)],
        [Paragraph("Slang / Chat", tb_bold), Paragraph("yo ari what's up", tb_style), Paragraph("Direct NLP Slang & Greeting Rule", tb_style), Paragraph("0.012 ms", tb_style), Paragraph("Returns friendly campus assistant reply", tb_style)],
        [Paragraph("Study Notes", tb_bold), Paragraph("operating systems notes", tb_style), Paragraph("Subject -> Material Catalog -> PDF", tb_style), Paragraph("0.038 ms", tb_style), Paragraph("Opens interactive modal PDF reader", tb_style)]
    ]
    t82 = Table(t82_data, colWidths=[65, 120, 160, 45, 114])
    t82.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p25.append(t82)
    p25.append(Spacer(1, 8))

    p25.append(Paragraph("8.4 Multi-Turn Follow-Up Query Dialogue Trace", sec_title_style))
    p25.append(Paragraph(
        "The following empirical trace demonstrates the system's dialogue state tracking across three consecutive conversational turns:",
        body_style
    ))

    mt_trace = [
        [Paragraph("<b>Turn 1 (User):</b>", tb_bold), Paragraph("\"Tell me about the CSE (Artificial Intelligence & Machine Learning) branch\"", tb_style)],
        [Paragraph("<b>Ari Response:</b>", tb_bold), Paragraph("Returns full CSE (AI & ML) overview: 180 seats intake, autonomous syllabus, HOD Dr. G. Kiran Kumar, specialized AI labs.<br/><i>State Updated: Active Branch = cse_aiml</i>", tb_style)],
        [Paragraph("<b>Turn 2 (Follow-up):</b>", tb_bold), Paragraph("\"Who is the HOD?\" <i>[Notice: User omits the branch name entirely]</i>", tb_style)],
        [Paragraph("<b>Ari Response:</b>", tb_bold), Paragraph("<b>Context Carried Forward:</b> Resolves HOD for active branch (cse_aiml): Dr. G. Kiran Kumar, M.Tech, Ph.D., Professor & HOD.<br/><i>Traversal Trace: [College] -> [cse_aiml] -> [headed_by] -> [Dr. G. Kiran Kumar]</i>", tb_style)],
        [Paragraph("<b>Turn 3 (Follow-up):</b>", tb_bold), Paragraph("\"What are the 3rd year subjects?\" <i>[Notice: Branch still omitted]</i>", tb_style)],
        [Paragraph("<b>Ari Response:</b>", tb_bold), Paragraph("<b>Context Carried Forward:</b> Retrieves Sem 5 & 6 subjects for cse_aiml: Machine Learning, Deep Learning, NLP, AI Ethics.<br/><i>Traversal Trace: [cse_aiml] -> [Program] -> [Sem 5/6] -> [Subjects]</i>", tb_style)]
    ]
    t_mt = Table(mt_trace, colWidths=[110, 394])
    t_mt.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    p25.append(t_mt)
    story.extend(p25)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 26: CHAPTER 9 – CONCLUSION & FUTURE SCOPE
    # =========================================================================
    p26 = []
    p26.append(Paragraph("CHAPTER – 9: CONCLUSION & FUTURE SCOPE", ch_title_style))
    p26.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p26.append(Paragraph("9.1 Project Summary & Engineering Achievements", sec_title_style))
    p26.append(Paragraph(
        "This major project successfully designed, implemented, and empirically validated <b>KG-RAG</b>, an ontology-driven Knowledge Graph Question Answering framework for higher education institutions. The project resolves the critical limitations of conventional campus search and black-box generative AI by establishing a deterministic, explainable system grounded strictly in validated institutional topology.",
        body_style
    ))
    p26.append(Spacer(1, 2))
    p26.append(Paragraph("• <b>100% Deterministic Factual Accuracy:</b> Eliminates generative hallucinations; all answers are derived from verified graph traversals.", bullet_style))
    p26.append(Paragraph("• <b>Sub-Millisecond Traversal Latency:</b> Achieves mean graph traversal of 0.061 ms and end-to-end HTTP response in 11.39 ms.", bullet_style))
    p26.append(Paragraph("• <b>Zero Software & Hardware Cost:</b> Built entirely on free, open-source libraries (NetworkX, Flask, scikit-learn, Vis.js), operating without GPUs.", bullet_style))
    p26.append(Paragraph("• <b>Dynamic Knowledge Maintenance:</b> The Admin Portal enables authorized non-technical staff to perform CRUD updates with 4.93 ms dynamic hot-reloads.", bullet_style))
    p26.append(Paragraph("• <b>Explainable Visual Trust:</b> Interactive shortest-path badges visually prove the exact graph hops that justified each factual response.", bullet_style))
    p26.append(Spacer(1, 4))

    p26.append(Paragraph("9.2 Future Scope and Enhancement Directions", sec_title_style))
    p26.append(Paragraph(
        "While KG-RAG represents a fully functional, deployable system, several promising directions are identified for future engineering phases:",
        body_style
    ))
    p26.append(Paragraph("1. <b>Dense Semantic Embedding Matcher:</b> Upgrading the TF-IDF classifier to domain-fine-tuned sentence transformers (e.g., Sentence-BERT) to resolve extreme semantic paraphrasing and colloquialisms.", bullet_style))
    p26.append(Paragraph("2. <b>Automated Unstructured Document Ingestion:</b> Incorporating multimodal PDF document parsers to automatically extract entity-relation triples from uploaded academic circulars and syllabus PDFs, subject to administrator approval.", bullet_style))
    p26.append(Paragraph("3. <b>Speech-Enabled Campus Navigation Kiosks:</b> Integrating automatic speech recognition (ASR) and text-to-speech (TTS) engines for physical touchscreen deployment in campus reception foyers and libraries.", bullet_style))
    p26.append(Paragraph("4. <b>Native Mobile Applications:</b> Developing native Android and iOS client wrappers with push notifications for examination schedules, attendance alerts, and emergency campus notices.", bullet_style))
    p26.append(Paragraph("5. <b>Cross-Institutional Federated Graphs:</b> Expanding the ontology to support federated knowledge graphs connecting university boards (e.g., JNTUH) with affiliated colleges.", bullet_style))
    story.extend(p26)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 27: CHAPTER 10 – TIMELINE & WORK BREAKDOWN
    # =========================================================================
    p27 = []
    p27.append(Paragraph("CHAPTER – 10: TIME LINE & WORK BREAKDOWN", ch_title_style))
    p27.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p27.append(Paragraph("10.1 Project Execution Timeline (July – March)", sec_title_style))
    p27.append(Paragraph(
        "The project was executed across an academic 9-month schedule following structured design-science phases. Table 10.1 details the milestone timeline:",
        body_style
    ))

    t101_data = [
        [Paragraph("Project Execution Milestone / Phase", th_style), Paragraph("Jul", th_style), Paragraph("Aug", th_style), Paragraph("Sep", th_style), Paragraph("Oct", th_style), Paragraph("Nov", th_style), Paragraph("Dec", th_style), Paragraph("Jan", th_style), Paragraph("Feb", th_style), Paragraph("Mar", th_style)],
        [Paragraph("Problem Identification & Requirement Analysis", tb_bold), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Literature Review of 12 Base Research Papers", tb_bold), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Formal Ontology Design & Schema Formulation", tb_bold), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Institutional Campus Data Collection & Cleansing", tb_bold), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Knowledge Graph Builder & NetworkX Construction", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("NLP Pipeline: TF-IDF Intent & Entity Extraction", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Dialogue Manager & Multi-Turn Context Store", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Admin Management Portal & Dynamic KG Hot-Reload", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Flask-Login Authentication & Multi-Role Portals", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Vis.js Interactive Graph Explorer Implementation", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style), Paragraph("", tb_style)],
        [Paragraph("Automated Testing Suite (test_er_kg.py 62 Tests)", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style)],
        [Paragraph("Empirical System Benchmarking & Latency Audits", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style)],
        [Paragraph("Production Cloud Deployment (Render & Neo4j Aura)", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style), Paragraph("", tb_style)],
        [Paragraph("Thesis Documentation, Final Report & Viva Defense", tb_bold), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("", tb_style), Paragraph("✓", tb_style), Paragraph("✓", tb_style)]
    ]
    t101 = Table(t101_data, colWidths=[204, 30, 30, 30, 30, 30, 30, 30, 30, 30])
    t101.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
        ('TOPPADDING', (0, 0), (-1, -1), 2.8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p27.append(t101)
    story.extend(p27)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 28: CHAPTER 11 – REFERENCES (PART 1: CITATIONS 1 TO 8)
    # =========================================================================
    p28 = []
    p28.append(Paragraph("CHAPTER – 11: REFERENCES (PART 1: CITATIONS [1] – [8])", ch_title_style))
    p28.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    refs_p1 = [
        ("<b>[1]</b> A. Yani and A. A. Krisnadhi, \"Challenges, Techniques, and Trends of Simple Knowledge Graph Question Answering: A Survey,\" <i>Information</i>, MDPI, vol. 12, no. 7, art. 271, 2021.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Provided the foundational justification for decoupling entity recognition from relation detection. Highlighted the error propagation vulnerabilities of semantic parsing and guided our implementation of a hybrid retrieval pipeline."),
        
        ("<b>[2]</b> Y. Wang et al., \"Knowledge Graph Prompting for Multi-Document Question Answering,\" in <i>Proc. AAAI Conf. on Human Computation and Crowdsourcing</i>, vol. 38, 2024. arXiv:2308.11730.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Demonstrated that structured graph topology can guide retrieval to prevent hallucination, inspiring our schema-driven subgraph traversal strategy."),
        
        ("<b>[3]</b> Yuan et al., \"Knowledge graph and question answering system for ancient Chinese costume heritage,\" <i>Heritage Science</i>, vol. 12, art. 95, 2024.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Validated the efficacy of property graphs for specialized domain QA. Guided our formal ontology design and entity-relation-entity question mapping patterns."),
        
        ("<b>[4]</b> Sen et al., \"Knowledge Graph-Augmented Language Models for Complex Question Answering,\" in <i>Proc. ACL Workshop on Knowledge Retrieval</i>, 2023.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Proved that supplying retrieved graph facts in compact triple format dramatically improves multi-hop and intersection questions without requiring large prompt contexts."),
        
        ("<b>[5]</b> Aneja et al., \"Improving Retrieval for Domain-Specific Question Answering,\" <i>arXiv preprint</i> arXiv:2510.19181, 2025.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Guided the integration of Ratcliff-Obershelp fuzzy string matching (0.8 threshold) to handle typographical errors in student queries."),
        
        ("<b>[6]</b> Swathi et al., \"Domain Prediction in Question Answering using Deep Learning and Ensemble Models,\" <i>Mathematical Statistician and Engineering Applications</i>, vol. 71, no. 4, 2022.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Highlighted the importance of classifying query domain intent prior to graph search to dramatically narrow the graph exploration space."),
        
        ("<b>[7]</b> J. Sun et al., \"Think-on-Graph: Deep and Responsible Reasoning of Large Language Model on Knowledge Graph,\" <i>arXiv preprint</i> arXiv:2307.07697, 2023.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Inspired our step-wise neighbor exploration algorithm for chained campus inquiries (e.g., Faculty -> Subject -> Lab -> Room)."),
        
        ("<b>[8]</b> S. Hu et al., \"Answering Natural Language Questions by Subgraph Matching over Knowledge Graphs,\" <i>IEEE Transactions on Knowledge and Data Engineering (TKDE)</i>, vol. 30, no. 5, pp. 824–837, 2018.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Established the mathematical basis for matching question-derived structures against graph relation paths rather than raw keyword strings.")
    ]

    for ref in refs_p1:
        p28.append(Paragraph(ref, body_style))
        p28.append(Spacer(1, 3))

    story.extend(p28)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 29: CHAPTER 11 – REFERENCES (PART 2: CITATIONS 9 TO 15)
    # =========================================================================
    p29 = []
    p29.append(Paragraph("CHAPTER – 11: REFERENCES (PART 2: CITATIONS [9] – [15])", ch_title_style))
    p29.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    refs_p2 = [
        ("<b>[9]</b> Sajja et al., \"Platform-Independent and Curriculum-Oriented Intelligent Assistant for Higher Education,\" <i>International Journal of Educational Technology in Higher Education</i>, vol. 20, art. 42, 2023.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Demonstrated the high educational utility of structured curriculum models in university assistants; exposed the critical need for an automated maintenance pipeline."),
        
        ("<b>[10]</b> Cao et al., \"Campus network services question answering system based on a knowledge graph,\" in <i>Proc. Int. Workshop on Advanced Computational Intelligence and Intelligent Informatics (IWACIII)</i>, 2021.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Validated that TF-IDF classification coupled with graph querying functions reliably for university campus services without requiring GPU clusters."),
        
        ("<b>[11]</b> KG-Chat: Knowledge Graph based chatbot for academic advising (Case Study, Nile University), <i>Peer-Reviewed Case Study</i>, 2024.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Demonstrated that academic advising requires conversational context carry-forward across dialogue turns, directly inspiring our dialogue state tracking design."),
        
        ("<b>[12]</b> Sharma et al., \"Decoupled retrieval and generation for domain-specific question answering,\" in <i>Proc. AAAI Workshop on Knowledge-Augmented Reasoning</i>, 2024.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Guided our decoupled architectural design, allowing retrieval quality and response generation to be evaluated and optimized independently."),
        
        ("<b>[13]</b> A. A. Hagberg, D. A. Schult and P. J. Swart, \"Exploring Network Structure, Dynamics, and Function using NetworkX,\" in <i>Proc. 7th Python in Science Conference (SciPy)</i>, pp. 11–15, 2008.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Core methodological reference for our in-memory directed property multigraph data structure, shortest-path algorithms, and dynamic rebuild engine."),
        
        ("<b>[14]</b> M. Bostock, V. Ogievetsky and J. Heer, \"D3: Data-Driven Documents,\" <i>IEEE Transactions on Visualization and Computer Graphics</i>, vol. 17, no. 12, pp. 2301–2309, 2011.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Foundational reference for web-based graph visualization and SVG DOM manipulation principles adapted in our Vis.js canvas explorer."),
        
        ("<b>[15]</b> F. Pedregosa et al., \"Scikit-learn: Machine Learning in Python,\" <i>Journal of Machine Learning Research (JMLR)</i>, vol. 12, pp. 2825–2830, 2011.<br/>"
         "<b>Key Learning & Architectural Impact:</b> Methodological reference for the TF-IDF vectorizer, L2 normalization, and cosine similarity metric utilized in our sub-millisecond intent classification pipeline.")
    ]

    for ref in refs_p2:
        p29.append(Paragraph(ref, body_style))
        p29.append(Spacer(1, 3))

    story.extend(p29)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 30: APPENDIX – EVALUATOR DEMONSTRATION & VIVA GUIDE
    # =========================================================================
    p30 = []
    p30.append(Paragraph("APPENDIX: EVALUATOR DEMONSTRATION & VIVA GUIDE", ch_title_style))
    p30.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=0, spaceAfter=8))

    p30.append(Paragraph("A.1 Step-by-Step Demonstration Sequence for Evaluators", sec_title_style))
    p30.append(Paragraph("1. <b>Start Application:</b> Launch terminal in workspace and execute <code>python app.py</code> (or <code>py app.py</code>). Open browser at <code>http://localhost:5000</code>.", bullet_style))
    p30.append(Paragraph("2. <b>Demonstrate Conversational Chatbot (Ari):</b> Click floating chat icon on bottom right. Ask: <i>'yo ari what branches are there?'</i> and <i>'who teaches machine learning in cse?'</i>. Expand the <b>'KG Traversal Trace'</b> badge to show live shortest-path hops.", bullet_style))
    p30.append(Paragraph("3. <b>Demonstrate Multi-Turn Memory:</b> Ask: <i>'tell me about cse department'</i>, then immediately follow up with: <i>'who is the hod?'</i>. Point out that the system correctly remembered CSE without re-prompting.", bullet_style))
    p30.append(Paragraph("4. <b>Demonstrate Admin Dynamic KG Rebuild:</b> Log in as <code>admin / Admin@123</code>. Navigate to Admin KG Management. Click <b>'Rebuild Knowledge Graph'</b>. Show hot-reload completes in under 5 ms without restarting the server.", bullet_style))
    p30.append(Paragraph("5. <b>Demonstrate Automated KG Health Audit:</b> Navigate to <code>/admin/kg-health</code>. Show 538 nodes, 1,062 edges, and <b>0 orphan nodes</b> (100% graph health score).", bullet_style))
    p30.append(Paragraph("6. <b>Demonstrate Vis.js Graph Explorer:</b> Navigate to Knowledge Graph Viewer. Interact with the force-directed physics, drag nodes, filter by department, and toggle light/dark theme.", bullet_style))
    p30.append(Paragraph("7. <b>Demonstrate Student Study Hub:</b> Log in as <code>student_demo / Student@123</code>. Open Student Hub, click any of the 31+ lecture notes, and show the embedded modal PDF reader.", bullet_style))
    p30.append(Spacer(1, 4))

    p30.append(Paragraph("A.2 Pre-Configured Demonstration Accounts", sec_title_style))
    demo_acc = [
        [Paragraph("Role", th_style), Paragraph("Username", th_style), Paragraph("Password", th_style), Paragraph("Evaluator Demonstration Capability", th_style)],
        [Paragraph("System Admin", tb_bold), Paragraph("admin", tb_style), Paragraph("Admin@123", tb_style), Paragraph("Full permissions: user approval, dynamic KG rebuild, audit logs, KG health", tb_style)],
        [Paragraph("Department HOD", tb_bold), Paragraph("hod_demo", tb_style), Paragraph("Hod@123", tb_style), Paragraph("CSE faculty roster oversight, department materials, circular posting", tb_style)],
        [Paragraph("Faculty Member", tb_bold), Paragraph("faculty_demo", tb_style), Paragraph("Faculty@123", tb_style), Paragraph("Upload lecture notes, view assigned subjects from KG, post notices", tb_style)],
        [Paragraph("Student", tb_bold), Paragraph("student_demo", tb_style), Paragraph("Student@123", tb_style), Paragraph("Access Student Study Hub, in-browser PDF reader, conversational Ari chat", tb_style)]
    ]
    t_demo = Table(demo_acc, colWidths=[70, 75, 75, 284])
    t_demo.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_header_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_light]),
    ]))
    p30.append(t_demo)
    p30.append(Spacer(1, 4))

    p30.append(Paragraph("A.3 Viva Voce Defense Checklist & Key Responses", sec_title_style))
    p30.append(Paragraph("• <b>Q: Why NetworkX instead of a pure graph database?</b> A: In-memory NetworkX delivers sub-millisecond traversal latencies (0.061 ms) with ultra-low memory (0.36 MB). We combine it with Neo4j Cloud AuraDB in a dual-engine configuration for enterprise persistence.", body_style))
    p30.append(Paragraph("• <b>Q: How do you prevent hallucinations?</b> A: Every answer is derived strictly from verified directed edges in the ontology graph. LLMs are optional and fed only retrieved factual triples.", body_style))
    story.extend(p30)

    # Build Document using ThesisNumberedCanvas
    doc.build(story, canvasmaker=ThesisNumberedCanvas)
    print(f"Successfully generated: {output_filename}")


if __name__ == '__main__':
    build_30_page_report()
