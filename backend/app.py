"""
KG-RAG: Multi-Role Intelligent Campus Knowledge Management System
Sphoorthy Engineering College — Flask Application Server
Phase 1: Foundation (KG + DB + Auth + Admin Portal)
"""
import os
import json
from flask import Flask, render_template, request, jsonify, redirect, abort, session
from flask_login import LoginManager, current_user, login_required
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

from config import Config
from models.database import init_db
from models import db, User
from knowledge_graph.kg_builder import KnowledgeGraphBuilder
from knowledge_graph.kg_query import KnowledgeGraphQuery
from knowledge_graph.nlp_processor import NLPProcessor
from knowledge_graph.neo4j_service import Neo4jService
from knowledge_graph.rag_pipeline import (
    KGRAGPipeline,
    build_documents_from_graph,
    build_documents_from_db,
)
from auth.decorators import role_required
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address


def create_app():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    template_dir = os.path.join(base_dir, 'frontend', 'templates')
    static_dir = os.path.join(base_dir, 'frontend', 'static')

    app = Flask(
        __name__,
        template_folder=template_dir if os.path.exists(template_dir) else os.path.join(base_dir, 'templates'),
        static_folder=static_dir if os.path.exists(static_dir) else os.path.join(base_dir, 'static')
    )
    app.config.from_object(Config)

    # ── Database ─────────────────────────────────────────────────────────────
    init_db(app)

    # ── Production Security: CSRF & Rate Limiting ────────────────────────────
    csrf = CSRFProtect()
    csrf.init_app(app)
    app.csrf = csrf

    limiter = Limiter(
        get_remote_address,
        app=app,
        default_limits=[app.config.get('RATELIMIT_DEFAULT', '300 per hour; 60 per minute')],
        storage_uri=app.config.get('RATELIMIT_STORAGE_URI', 'memory://')
    )
    app.limiter = limiter

    # ── Security Response Headers ────────────────────────────────────────────
    @app.after_request
    def add_security_headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        return response

    # ── Flask-Login ──────────────────────────────────────────────────────────
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth_bp.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'warning'

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # ── Knowledge Graph (Dual-Engine: Neo4j Cloud + NetworkX Fallback) ───────
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'college_data.json')
    if not os.path.exists(data_path):
        data_path = os.path.join(base_dir, 'backend', 'data', 'college_data.json')
    if not os.path.exists(data_path):
        data_path = os.path.join(base_dir, 'data', 'college_data.json')
    kg_builder = KnowledgeGraphBuilder(data_path)
    kg_builder.build_graph()
    graph = kg_builder.get_graph()
    kg_query = KnowledgeGraphQuery(graph)
    nlp_processor = NLPProcessor()

    # Initialize Neo4j Service
    neo4j_service = Neo4jService(
        uri=app.config.get('NEO4J_URI'),
        user=app.config.get('NEO4J_USERNAME', 'neo4j'),
        password=app.config.get('NEO4J_PASSWORD'),
        database=app.config.get('NEO4J_DATABASE', 'neo4j')
    )

    # Initialize Semantic RAG Pipeline (Vector DB + Gemini Embeddings + LLM)
    rag_pipeline = KGRAGPipeline(
        vector_db_path=app.config.get('VECTOR_DB_PATH'),
        gemini_api_key=app.config.get('GEMINI_API_KEY'),
        embedding_model=app.config.get('GEMINI_EMBEDDING_MODEL', 'gemini-embedding-001'),
        embedding_dim=app.config.get('GEMINI_EMBEDDING_DIM', 768),
        llm_model=app.config.get('GEMINI_MODEL', 'gemini-2.5-flash'),
        prefer_gemini_embeddings=bool(app.config.get('GEMINI_API_KEY')),
    )

    # Store on app for global access from blueprints
    app.kg_builder = kg_builder
    app.kg_query = kg_query
    app.nlp_processor = nlp_processor
    app.neo4j_service = neo4j_service
    app.rag_pipeline = rag_pipeline


    # Load raw college data for templates
    with open(data_path, 'r', encoding='utf-8') as f:
        college_data = json.load(f)
    app.college_data = college_data

    # ── Blueprints ────────────────────────────────────────────────────────────
    from auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from portals.admin import admin_bp
    app.register_blueprint(admin_bp)

    from portals.faculty import faculty_bp
    app.register_blueprint(faculty_bp)

    from portals.hod import hod_bp
    app.register_blueprint(hod_bp)

    # ── Context Processors ────────────────────────────────────────────────────
    @app.context_processor
    def inject_globals():
        return dict(
            college=college_data.get('college', {}),
            college_name=college_data.get('college', {}).get('name', 'Sphoorthy Engineering College'),
            current_user=current_user,
        )

    # ── Error Handlers ─────────────────────────────────────────────────────────
    @app.errorhandler(403)
    def forbidden(e):
        return render_template('errors/403.html'), 403

    @app.errorhandler(404)
    def not_found(e):
        return render_template('errors/404.html'), 404

    # ── Website Routes ─────────────────────────────────────────────────────────

    @app.route('/')
    def index():
        return render_template(
            'index.html',
            departments=college_data.get('departments', []),
            placements=college_data.get('placements', {}),
            facilities=college_data.get('facilities', [])
        )

    @app.route('/departments')
    def departments():
        return render_template('departments.html', departments=college_data.get('departments', []))

    @app.route('/admissions')
    def admissions():
        return render_template(
            'admissions.html',
            admissions=college_data.get('admissions', {}),
            fees=college_data.get('fees', {}),
            courses=college_data.get('courses', [])
        )

    @app.route('/placements')
    def placements():
        return render_template('placements.html', placements=college_data.get('placements', {}))

    @app.route('/facilities')
    def facilities():
        return render_template('facilities.html', facilities=college_data.get('facilities', []))

    @app.route('/contact')
    def contact():
        return render_template(
            'contact.html',
            contact=college_data.get('college', {}),
            management=college_data.get('management', {})
        )

    @app.route('/management')
    def management():
        return render_template(
            'management.html',
            management=college_data.get('management', {}),
            departments=college_data.get('departments', [])
        )

    @app.route('/faculty')
    def faculty():
        return render_template('faculty.html')

    @app.route('/about')
    def about():
        return render_template('about.html')

    @app.route('/clubs')
    def clubs():
        return render_template('clubs.html')

    @app.route('/gallery')
    def gallery():
        return redirect('https://www.sphoorthyengg.ac.in/photo-gallery')

    @app.route('/student')
    @login_required
    def student_hub():
        return render_template('student_hub.html')

    # ── Interactive Knowledge Graph Explorer (Admin Only — Neo4j / Vis.js) ───
    @app.route('/graph')
    @login_required
    @role_required('admin')
    def graph_viewer():
        return render_template('graph_viewer.html', active_page='graph')

    @app.route('/api/kg/graph-data')
    @login_required
    @role_required('admin')
    def get_kg_graph_data():
        limit = request.args.get('limit', 500, type=int)
        data = neo4j_service.get_graph_visual_data(
            fallback_nx_graph=app.kg_builder.get_graph(),
            limit=limit
        )
        return jsonify(data)



    # ── API: Campus Communication & Resource Hub ──────────────────────────────
    @app.route('/api/notices', methods=['GET'])
    def get_notices():
        from models.notice import Notice
        notices = Notice.query.order_by(Notice.created_at.desc()).limit(20).all()
        return jsonify([{'id': n.id, 'title': n.title, 'content': n.content, 'department': n.department, 'date': n.created_at.strftime('%Y-%m-%d')} for n in notices])

    @app.route('/api/materials', methods=['GET'])
    def get_materials():
        from models.material import StudyMaterial
        query = StudyMaterial.query
        dept = request.args.get('dept')
        sem = request.args.get('sem')
        q = request.args.get('q')

        if dept:
            query = query.filter(StudyMaterial.department.ilike(f"%{dept}%"))
        if sem:
            try:
                query = query.filter(StudyMaterial.semester == int(sem))
            except ValueError:
                pass
        if q:
            query = query.filter(
                (StudyMaterial.title.ilike(f"%{q}%")) | 
                (StudyMaterial.subject.ilike(f"%{q}%"))
            )

        materials = query.order_by(StudyMaterial.created_at.desc()).limit(50).all()
        return jsonify([{
            'id': m.id, 
            'title': m.title, 
            'subject': m.subject, 
            'department': m.department, 
            'semester': m.semester,
            'description': m.description,
            'file_path': m.file_path, 
            'date': m.created_at.strftime('%Y-%m-%d') if m.created_at else ''
        } for m in materials])

    @app.route('/api/upload-material', methods=['POST'])
    @login_required
    def upload_material():
        from models.material import StudyMaterial
        from werkzeug.utils import secure_filename
        import uuid

        title = request.form.get('title')
        subject = request.form.get('subject')
        department = request.form.get('department')
        semester = request.form.get('semester')
        description = request.form.get('description', '')
        file_url = request.form.get('file_url', '')

        if not title or not subject or not department:
            return jsonify({'status': 'error', 'message': 'Title, subject, and department are required.'}), 400

        file_path = file_url
        if 'file' in request.files:
            file = request.files['file']
            if file and file.filename != '':
                sec_name = secure_filename(file.filename)
                unique_name = f"{uuid.uuid4().hex[:8]}_{sec_name}"
                upload_dir = os.path.join(app.static_folder, 'uploads', 'materials')
                os.makedirs(upload_dir, exist_ok=True)
                dest = os.path.join(upload_dir, unique_name)
                file.save(dest)
                file_path = f"/static/uploads/materials/{unique_name}"

        uploader_id = current_user.id if current_user.is_authenticated else 1
        mat = StudyMaterial(
            title=title,
            subject=subject,
            department=department,
            semester=int(semester) if semester and semester.isdigit() else None,
            description=description,
            file_path=file_path if file_path else "#",
            uploaded_by=uploader_id
        )
        db.session.add(mat)
        db.session.commit()
        return jsonify({'status': 'ok', 'material_id': mat.id})

    # Dynamic automated graph synchronization is handled via the admin portal now.


    # ── API: Chat ─────────────────────────────────────────────────────────────
    @app.route('/api/chat', methods=['POST'])
    @limiter.limit("60 per minute")
    @csrf.exempt
    def chat():
        data = request.json
        message = data.get('message', '').strip()
        context = data.get('context', {})

        if not message:
            return jsonify({'response': 'Please ask a question!', 'intent': 'unknown'})

        import time
        start = time.time()

        # Multi-turn dialogue state management via Flask session
        if 'chat_context' not in session:
            session['chat_context'] = {}

        merged_context = {**session['chat_context'], **context}

        # NLP → KG Query + Semantic Vector RAG Pipeline
        nlp_result = nlp_processor.process(message, merged_context)
        intent = nlp_result['intent']
        entities = nlp_result['entities']
        kg_response = _route_intent(intent, entities, college_data, kg_query)

        # Retrieve semantic + lexical sources from Vector DB and build citations
        citations = []
        retrieved_docs = []
        retrieval_mode = 'kg_only'
        answer_mode = 'kg_deterministic'
        response = kg_response

        trivial_intents = {'greeting', 'farewell', 'thanks', 'bot_identity'}
        if intent not in trivial_intents and getattr(app, 'rag_pipeline', None) is not None:
            try:
                top_k = app.config.get('RAG_TOP_K', 5)
                retrieved_docs = app.rag_pipeline.retrieve(message, top_k=top_k, mode='hybrid')
                citations = app.rag_pipeline.format_citations(retrieved_docs)
                emb_provider = getattr(app.rag_pipeline.embedder, 'provider_name', 'tfidf')
                retrieval_mode = f"hybrid_{emb_provider}+kg"

                if app.config.get('ENABLE_RAG_LLM', True):
                    response, answer_mode = app.rag_pipeline.generate_answer(
                        query=message,
                        citations=citations,
                        retrieved_docs=retrieved_docs,
                        kg_answer=kg_response,
                        intent=intent,
                    )
            except Exception as rag_err:
                app.logger.warning(f"RAG pipeline fallback to KG answer: {rag_err}")
                response = kg_response
                answer_mode = 'kg_deterministic'

        # Update dialogue state across turns
        if 'department' in entities:
            session['chat_context']['department'] = entities['department']
            session['chat_context']['lastDept'] = entities['department']
        if 'course' in entities:
            session['chat_context']['course'] = entities['course']
            session['chat_context']['lastCourse'] = entities['course']
        session['chat_context']['last_intent'] = intent
        session['chat_context']['lastIntent'] = intent
        session.modified = True

        elapsed_ms = int((time.time() - start) * 1000)

        # Log chat to DB
        try:
            from models.chat import ChatMessage
            msg = ChatMessage(
                session_id=context.get('sessionId', 'anon'),
                user_message=message,
                bot_response=response,
                intent=intent,
                entities=json.dumps(entities),
                response_time_ms=elapsed_ms
            )
            db.session.add(msg)
            db.session.commit()
        except Exception:
            pass  # Don't break chat if DB logging fails

        # Generate KG Traversal Path Trace
        try:
            from knowledge_graph.kg_tracer import generate_graph_trace
            graph_trace = generate_graph_trace(app.kg_builder.get_graph(), intent, entities)
        except Exception:
            graph_trace = None

        return jsonify({
            'response': response,
            'intent': intent,
            'entities': entities,
            'graph_trace': graph_trace,
            'citations': citations,
            'retrieval_mode': retrieval_mode,
            'answer_mode': answer_mode,
            'response_time_ms': elapsed_ms
        })

    # ── API: Semantic Vector RAG & Evaluation ─────────────────────────────────
    @app.route('/api/rag/status', methods=['GET'])
    def rag_status():
        return jsonify(app.rag_pipeline.status())

    @app.route('/api/rag/search', methods=['POST'])
    @csrf.exempt
    def rag_search():
        data = request.get_json(silent=True) or {}
        query = (data.get('query') or '').strip()
        if not query:
            return jsonify({'error': 'query is required'}), 400
        top_k = max(1, min(int(data.get('top_k', 5)), 20))
        mode = data.get('mode', 'hybrid')
        if mode not in ('semantic', 'lexical', 'hybrid'):
            mode = 'hybrid'
        source_type = data.get('source_type') or None
        hits = app.rag_pipeline.retrieve(
            query=query,
            top_k=top_k,
            mode=mode,
            source_type=source_type,
        )
        return jsonify({
            'query': query,
            'mode': mode,
            'top_k': top_k,
            'embedding_provider': getattr(app.rag_pipeline.embedder, 'provider_name', None),
            'results': app.rag_pipeline.format_citations(hits),
        })

    @app.route('/api/rag/reindex', methods=['POST'])
    @login_required
    @role_required('admin')
    @csrf.exempt
    def rag_reindex():
        data = request.get_json(silent=True) or {}
        force = bool(data.get('force', False))
        docs = build_documents_from_graph(app.kg_builder.get_graph())
        docs.extend(build_documents_from_db(app))
        summary = app.rag_pipeline.index_documents(docs, force_rebuild=force)
        return jsonify({'status': 'ok', 'summary': summary})

    @app.route('/api/rag/evaluate', methods=['GET'])
    @login_required
    @role_required('admin')
    def rag_evaluate():
        from evaluation.retrieval_eval import run_evaluation
        report = run_evaluation(app.rag_pipeline, k_values=(1, 3, 5))
        return jsonify(report)

    # ── API: Feedback ─────────────────────────────────────────────────────────
    @app.route('/api/feedback', methods=['POST'])
    @csrf.exempt
    def feedback():
        data = request.json
        try:
            from models.chat import Feedback
            fb = Feedback(
                chat_message_id=data.get('message_id'),
                rating=data.get('rating'),
                comment=data.get('comment', '')
            )
            db.session.add(fb)
            db.session.commit()
            return jsonify({'status': 'ok'})
        except Exception as e:
            return jsonify({'status': 'error', 'message': str(e)}), 500

    # Create admin user on first run if no users exist, then index Vector DB
    with app.app_context():
        db.create_all()
        _seed_admin(app)
        try:
            rag_docs = build_documents_from_graph(app.kg_builder.get_graph())
            rag_docs.extend(build_documents_from_db(app))
            app.rag_pipeline.index_documents(rag_docs, force_rebuild=False)
        except Exception as exc:
            app.logger.warning(f"Initial RAG vector indexing warning: {exc}")

    return app


def _seed_admin(app):
    """Create default accounts, circulars, and study materials on first run."""
    from models import User
    from models.material import StudyMaterial
    from models.notice import Notice

    if User.query.count() == 0:
        admin = User(
            username='admin',
            email='admin@sphoorthyengg.ac.in',
            role='admin',
            is_approved=True,
            is_active=True
        )
        admin.set_password('Admin@123')
        db.session.add(admin)

        hod = User(
            username='hod_demo',
            email='hod.cse@sphoorthyengg.ac.in',
            role='hod',
            department='CSE',
            is_approved=True,
            is_active=True
        )
        hod.set_password('Hod@123')
        db.session.add(hod)

        faculty = User(
            username='faculty_demo',
            email='faculty.cse@sphoorthyengg.ac.in',
            role='faculty',
            department='CSE',
            is_approved=True,
            is_active=True
        )
        faculty.set_password('Faculty@123')
        db.session.add(faculty)

        student = User(
            username='student_demo',
            email='student@sphoorthyengg.ac.in',
            role='student',
            department='CSE',
            is_approved=True,
            is_active=True
        )
        student.set_password('Student@123')
        db.session.add(student)
        db.session.commit()
        print("  Default admin, HOD, faculty, and student accounts created!")

    if Notice.query.count() == 0:
        admin = User.query.filter_by(role='admin').first()
        admin_id = admin.id if admin else 1
        notices = [
            ("Autonomous End Semester Examination Schedule 2026", "The end-semester regular and supplementary theory examinations for B.Tech & MBA will commence from 15th November 2026. Hall tickets available on examination portal.", "All", admin_id),
            ("Campus Placement Drive: TCS Digital & Infosys", "Online registration is open for eligible 2026 batch candidates from CSE, AIML, DS, CS, and ECE. Minimum CGPA required: 6.5 with no active backlogs.", "All", admin_id),
            ("Annual Technical Symposium 'TECH-SPHOORTHY 2026'", "Department of Computer Science & Engineering invites project models and research paper presentations for the annual national fest. Exciting cash prizes!", "CSE", admin_id),
            ("Central Library Extended Study Hours", "The Central Digital and Reference Library will remain open until 8:00 PM on all working days to support exam preparation.", "All", admin_id)
        ]
        for title, content, dept, uid in notices:
            db.session.add(Notice(title=title, content=content, department=dept, author_id=uid, is_approved=True))
        db.session.commit()

    if StudyMaterial.query.count() == 0:
        try:
            from models.materials_catalog import NOTES_CATALOG
            admin = User.query.filter_by(role='admin').first()
            admin_id = admin.id if admin else 1
            for item in NOTES_CATALOG:
                web_url = f"/static/uploads/materials/{item['filename']}"
                mat = StudyMaterial(
                    title=item["title"],
                    subject=item["subject"],
                    department=item["department"],
                    semester=item["semester"],
                    description=item["description"],
                    file_path=web_url,
                    uploaded_by=admin_id
                )
                db.session.add(mat)
            db.session.commit()
            print("  Seeded 31 study materials into database.")
        except Exception as e:
            print(f"  Note seeder error: {e}")


def _route_intent(intent, entities, college_data, kg_query):
    """Route intent to KG query and return response string."""
    if intent == 'department_info':
        if 'department' in entities:
            return kg_query.query_department(entities['department'])
        return "We have CSE, CSE (AI&ML), CSE (DS), CSE (CS), ECE, Civil, Mechanical, and MBA. Which one?"

    elif intent == 'course_info':
        if 'course' in entities:
            return kg_query.query_course(entities['course'])
        return "We offer B.Tech (4 yrs), M.Tech (2 yrs), and MBA (2 yrs). Which course?"

    elif intent == 'fee_info':
        return kg_query.query_fees(entities.get('course'), dept_name=entities.get('department'))

    elif intent == 'admission_info':
        return kg_query.query_admission(entities.get('course'))

    elif intent == 'placement_info':
        return kg_query.query_placements()

    elif intent == 'facility_info':
        return kg_query.query_facilities()

    elif intent == 'scholarship_info':
        return kg_query.query_scholarships()

    elif intent == 'event_info':
        return kg_query.query_events()

    elif intent == 'contact_info':
        return kg_query.query_contact()

    elif intent == 'college_info':
        return kg_query.query_college_info()

    elif intent == 'management_info':
        return kg_query.query_management()

    elif intent == 'hod_info':
        if 'department' in entities:
            return kg_query.query_hod(entities['department'])
        return "Please specify a department. Example: 'Who is the HOD of CSE?'"

    elif intent == 'club_info':
        return kg_query.query_clubs()

    # ── NEW intents ────────────────────────────────────────────────────────
    elif intent == 'building_info':
        if 'building' in entities:
            return kg_query.query_building(entities['building'])
        return kg_query.query_campus_infrastructure()

    elif intent == 'faculty_profile':
        if 'faculty_name' in entities:
            return kg_query.query_faculty_profile(entities['faculty_name'])
        return "Please specify a faculty member's name. Example: 'Tell me about Dr. KVSN Ramarao'"

    elif intent == 'subject_info':
        if 'subject' in entities:
            return kg_query.query_subject_details(entities['subject'])
        if 'department' in entities:
            if 'semester' in entities:
                return kg_query.query_subjects_by_semester(entities['department'], entities['semester'])
            return kg_query.query_subjects_by_department(entities['department'])
        return "Please specify a department or subject name. Example: 'What subjects are in CSE?' or 'Tell me about Operating Systems'"

    # ── Study Materials & Notices Intents ──────────────────────────────────
    elif intent == 'material_info':
        from models.material import StudyMaterial
        query = StudyMaterial.query
        dept = entities.get('department')
        sem = entities.get('semester')
        subj = entities.get('subject')

        if dept:
            query = query.filter(StudyMaterial.department.ilike(f"%{dept}%"))
        if sem:
            query = query.filter(StudyMaterial.semester == int(sem))
        if subj:
            query = query.filter(
                (StudyMaterial.subject.ilike(f"%{subj}%")) | 
                (StudyMaterial.title.ilike(f"%{subj}%")) | 
                (StudyMaterial.description.ilike(f"%{subj}%"))
            )

        materials = query.order_by(StudyMaterial.created_at.desc()).limit(5).all()
        # Fallback if specific multi-filter returned 0 results
        if not materials and (dept or subj or sem):
            query_fb = StudyMaterial.query
            if subj:
                materials = query_fb.filter(
                    (StudyMaterial.subject.ilike(f"%{subj}%")) | 
                    (StudyMaterial.title.ilike(f"%{subj}%"))
                ).limit(5).all()
            if not materials and dept:
                materials = query_fb.filter(StudyMaterial.department.ilike(f"%{dept}%")).limit(5).all()

        if materials:
            res = "📚 **Found Verified Academic Lecture Notes & Study Materials:**\n\n"
            for m in materials:
                file_link = m.file_path if m.file_path else f"/static/uploads/materials/{m.id}.pdf"
                sem_str = f" [Sem {m.semester}]" if m.semester else ""
                res += f"• **{m.title}** ({m.subject} - {m.department.upper()}{sem_str})\n  👁️ [View Notes Online]({file_link}) &nbsp;|&nbsp; 📥 [Download PDF]({file_link})\n\n"
            res += f"You can also explore all 30+ notes on the [Student Study Hub](/student)."
            return res
        return "📚 You can access and download all branch lecture notes directly on the [Student Study Hub](/student)!"

    elif intent == 'notice_info':
        from models.notice import Notice
        notices = Notice.query.order_by(Notice.created_at.desc()).limit(4).all()
        if notices:
            res = "📢 **Recent Campus Circulars & Official Notices:**\n\n"
            for n in notices:
                d_str = n.created_at.strftime('%d %b %Y') if n.created_at else "Recent"
                dept_str = f"[{n.department.upper()}] " if n.department else "[Campus] "
                res += f"• **{dept_str}{n.title}** ({d_str})\n  {n.content[:140]}...\n\n"
            res += "View the complete notice stream on the [Student Study Hub](/student)."
            return res
        return "📢 Check out all official college notifications and exam circulars on the [Student Study Hub](/student)!"

    elif intent == 'bot_identity':
        return (
            "👋 Hi! I'm **Ari**, your intelligent AI Campus Assistant for Sphoorthy Engineering College!\n\n"
            "Here is what I can help you with:\n"
            "• 📚 Finding lecture notes & study materials\n"
            "• 🏢 Locating faculty cabins & department blocks\n"
            "• 📢 Checking official circulars & notices\n"
            "• 🎓 Admissions, courses, fee structures & placements\n"
            "• 🧠 Exploring the campus Knowledge Graph\n\n"
            "Feel free to ask me anything about the campus!"
        )

    elif intent == 'greeting':
        name = college_data.get('college', {}).get('name', 'Sphoorthy Engineering College')
        return (
            f"Hello! I am **Ari**, your AI Campus Assistant for **{name}**! 👋\n\n"
            "I'm here to help you navigate campus life! Feel free to ask me:\n"
            "• 📚 **Study Notes** & lecture PDFs\n"
            "• 🏢 **Faculty Cabins** & department locations\n"
            "• 📢 **Latest Circulars** & exam notifications\n"
            "• 🎓 **Courses, Fees & Admissions**\n"
            "• 💼 **Placements & Packages**"
        )

    elif intent == 'farewell':
        return "Goodbye! Feel free to come back anytime. Have a great day!"

    elif intent == 'thanks':
        return "You're welcome! Let me know if there's anything else I can help with."

    else:
        return kg_query.search_general(
            ' '.join(str(v) for v in entities.values()) if entities else 'general'
        )


# ── Entry Point ────────────────────────────────────────────────────────────────
app = create_app()

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("  KG-RAG Campus Assistant — Phase 1")
    print("  Running at: http://localhost:5000")
    print("  Admin portal: http://localhost:5000/admin")
    print("  Login: http://localhost:5000/auth/login")
    print("=" * 60 + "\n")
    app.run(host='0.0.0.0', port=5000, debug=True)
