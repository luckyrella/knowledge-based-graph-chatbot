-- ============================================================================
-- SPHOORTHY ENGINEERING COLLEGE — CAMPUS KNOWLEDGE BASE (MySQL DDL SCHEMA)
-- Compatible with MySQL 8.0+ and MariaDB 10.5+
-- ============================================================================

CREATE DATABASE IF NOT EXISTS campus_kg
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE campus_kg;

-- ----------------------------------------------------------------------------
-- 1. Users Table (Role-based access: admin, faculty, hod, student)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(256) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'student',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_users_role (role),
    INDEX idx_users_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 2. Knowledge Graph Entities Table
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS kg_entities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    entity_type VARCHAR(64) NOT NULL,
    name VARCHAR(128) NOT NULL,
    data LONGTEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_by INT NULL,
    INDEX idx_entity_type (entity_type),
    INDEX idx_entity_name (name),
    CONSTRAINT fk_kg_entities_user FOREIGN KEY (created_by)
        REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 3. Knowledge Graph Relationships Table
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS kg_relationships (
    id INT AUTO_INCREMENT PRIMARY KEY,
    source_entity_id INT NOT NULL,
    target_entity_id INT NOT NULL,
    relationship_type VARCHAR(64) NOT NULL,
    weight FLOAT DEFAULT 1.0,
    metadata LONGTEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_rel_source (source_entity_id),
    INDEX idx_rel_target (target_entity_id),
    INDEX idx_rel_type (relationship_type),
    CONSTRAINT fk_rel_source FOREIGN KEY (source_entity_id)
        REFERENCES kg_entities(id) ON DELETE CASCADE,
    CONSTRAINT fk_rel_target FOREIGN KEY (target_entity_id)
        REFERENCES kg_entities(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 4. Chat Messages History Table
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS chat_messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NULL,
    session_id VARCHAR(64) NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user',
    content LONGTEXT NOT NULL,
    graph_entities_used LONGTEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_chat_user (user_id),
    INDEX idx_chat_session (session_id),
    CONSTRAINT fk_chat_user FOREIGN KEY (user_id)
        REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 5. User Feedback Table
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS feedbacks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NULL,
    message_id INT NULL,
    rating INT NOT NULL,
    comment TEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_feedback_rating (rating),
    CONSTRAINT fk_feedback_user FOREIGN KEY (user_id)
        REFERENCES users(id) ON DELETE SET NULL,
    CONSTRAINT fk_feedback_msg FOREIGN KEY (message_id)
        REFERENCES chat_messages(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 6. Campus Notices & Announcements Table
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS notices (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content LONGTEXT NOT NULL,
    department VARCHAR(50) NOT NULL,
    created_by INT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_notices_dept (department),
    CONSTRAINT fk_notice_author FOREIGN KEY (created_by)
        REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 7. Placement Records Table
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS placement_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(120) NOT NULL,
    roll_number VARCHAR(20) NOT NULL,
    department VARCHAR(50) NOT NULL,
    company VARCHAR(100) NOT NULL,
    package FLOAT NOT NULL,
    academic_year VARCHAR(10) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_placement_dept (department),
    INDEX idx_placement_year (academic_year),
    INDEX idx_placement_company (company)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 8. Study Materials & Notes Table
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS study_materials (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    subject VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    semester INT NOT NULL,
    file_path VARCHAR(300) NOT NULL,
    uploaded_by INT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_mat_dept (department),
    INDEX idx_mat_sem (semester),
    INDEX idx_mat_subject (subject),
    CONSTRAINT fk_material_uploader FOREIGN KEY (uploaded_by)
        REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- 9. Default Administrator Seed
-- Password: admin123 (Werkzeug scrypt hash)
-- ----------------------------------------------------------------------------
INSERT IGNORE INTO users (id, username, email, password_hash, role)
VALUES (
    1,
    'admin',
    'admin@sphoorthyengg.ac.in',
    'scrypt:32768:8:1$7t9f1Yp0g7n3wFvC$5a7d5cb18e9eb368cb189a695e2632b7ea6ef1b6bc93ce35d1f0412351eb8bc88022a10d9be85a069df2b2b10ec871c530eeb8cbba5832a8dd93bc437b01d2ca',
    'admin'
);
