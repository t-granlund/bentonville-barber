-- Dolt schema for Bentonville Barber Company static site content, goals, and acceptance criteria.
-- Run with: dolt sql < schema.sql

CREATE TABLE goals (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(128) NOT NULL,
    description TEXT NOT NULL,
    priority ENUM('critical','high','medium','low') NOT NULL DEFAULT 'medium',
    owner VARCHAR(64),
    status ENUM('backlog','in_progress','done','cut') NOT NULL DEFAULT 'backlog',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE judges (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(128) NOT NULL,
    description TEXT NOT NULL,
    criterion_type ENUM('visual','functional','accessibility','security','performance','content','legal') NOT NULL,
    threshold VARCHAR(255),
    test_command VARCHAR(255),
    status ENUM('backlog','in_progress','passed','failed','blocked') NOT NULL DEFAULT 'backlog',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE content (
    id INT PRIMARY KEY AUTO_INCREMENT,
    section VARCHAR(64) NOT NULL,
    key_name VARCHAR(128) NOT NULL,
    value TEXT NOT NULL,
    source VARCHAR(255),
    notes TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY section_key (section, key_name)
);

CREATE TABLE assets (
    id INT PRIMARY KEY AUTO_INCREMENT,
    type ENUM('image','font','icon','data','audio','video') NOT NULL,
    filename VARCHAR(255) NOT NULL,
    source_url VARCHAR(500),
    local_path VARCHAR(255) NOT NULL,
    alt_text VARCHAR(255),
    `usage` VARCHAR(255),
    status ENUM('needed','sourced','placeholder','final','cut') NOT NULL DEFAULT 'needed',
    notes TEXT,
    UNIQUE KEY local_path_unique (local_path)
);
