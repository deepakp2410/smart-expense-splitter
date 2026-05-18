# System Architecture

## 1. AI Layer
- Gemini API used for natural language parsing
- Converts unstructured text → structured JSON

## 2. API Layer (FastAPI)
- Handles users, groups, expenses
- Validates AI output
- Stores data in DB

## 3. Database Layer
- Users
- Groups
- Expenses
- Expense Shares

## 4. Balance Engine
- Calculates net balance per user
- Formula:
  paid - owed

## 5. Settlement Engine
- Greedy algorithm
- Matches highest creditors with debtors
- Minimizes number of transactions

---

## Data Flow

User Input → AI → Backend Validation → DB → Balance Engine → UI

---

## Design Decisions

### Why Gemini?
- Fast
- Free tier
- Good structured output

### Why Greedy Algorithm?
- Optimal for minimizing transactions
- Simple + efficient (O(n log n))

### Why FastAPI?
- High performance
- Easy API structure
- Async support

---

## Tradeoffs
- No authentication (for simplicity)
- No real-time updates (future improvement)
