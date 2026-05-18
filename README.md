# Smart Expense Splitter 🤖💸

## Overview
A full-stack expense splitting system with AI-powered bill parsing, group expense tracking, balance calculation, and automatic settlement.

---

## Features

### 👥 User & Group Management
- Create users
- Create groups
- Add users to groups

### 💰 Expense Management
- Add manual expenses
- AI-based expense parsing (Gemini)
- Equal split logic

### 🤖 AI Feature
- Natural language input:
  "I paid 2400 for dinner with Aman and Priya"
- Converts into structured JSON

### 📊 Balance System
- Calculates who owes whom
- Real-time balance tracking

### 🔄 Settlement Engine
- Greedy algorithm for minimum transactions
- Optimized debt resolution

---

## Tech Stack
- FastAPI (Backend)
- SQLite / PostgreSQL (DB)
- Gemini AI (LLM)
- HTML, CSS, JavaScript (Frontend)

---

## How to Run

```bash
uvicorn app.main:app --reload
