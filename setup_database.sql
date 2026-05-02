-- ============================================================
--  Library Management System — Database Setup
--  Run this script once in MySQL before launching the app.
-- ============================================================

CREATE DATABASE IF NOT EXISTS mydata;
USE mydata;

-- ── Users / Registration table ──────────────────────────────
CREATE TABLE IF NOT EXISTS register (
    fname      VARCHAR(100)  NOT NULL,
    lname      VARCHAR(100),
    contact    VARCHAR(15),
    email      VARCHAR(150)  NOT NULL UNIQUE,
    securityQ  VARCHAR(100),
    securityA  VARCHAR(100),
    password   VARCHAR(255)  NOT NULL
);

-- ── Library membership / borrowing records table ─────────────
CREATE TABLE IF NOT EXISTS library (
    Member         VARCHAR(50),
    PRN_NO         VARCHAR(50)  PRIMARY KEY,
    ID             VARCHAR(50),
    FirstName      VARCHAR(100),
    LastName       VARCHAR(100),
    Address1       VARCHAR(200),
    Address2       VARCHAR(200),
    Post_ID        VARCHAR(20),
    Mobile         VARCHAR(15),
    BookId         VARCHAR(50),
    BookTitle      VARCHAR(200),
    Author         VARCHAR(150),
    DateBorrowed   VARCHAR(20),
    DateDue        VARCHAR(20),
    DaysOfBook     VARCHAR(10),
    LateReturnFine VARCHAR(30),
    DateOverDue    VARCHAR(20),
    FinalPrice     VARCHAR(30)
);

