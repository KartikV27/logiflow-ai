# 📦 LogiFlow AI — Complete Project Reference
> **PURPOSE**: Read this single file to fully understand the entire project without re-analysis.  
> **Last Updated**: 2026-06-10 | **Project Root**: `d:\TRY NEW PROJECT\AI chat bot\`

---

## 1. PROJECT OVERVIEW

| Field | Value |
|-------|-------|
| **Project Name** | LogiFlow AI / Logistics AI Chat |
| **Type** | Full-Stack AI Chatbot Web App |
| **Domain** | Logistics & Supply Chain |
| **Purpose** | AI assistant for logistics ops — shipments, invoices, bookings |
| **Status** | MVP / Active Development |

### What it does
- Users register/login to a secure portal
- They chat with an AI assistant (Google Gemini) about logistics topics
- The AI uses RAG (Retrieval-Augmented Generation) from a ChromaDB vector store populated with domain knowledge documents
- All chat sessions and audit logs are persisted in MongoDB
- The UI is a sidebar + chat-area layout (like ChatGPT)

---

## 2. TECH STACK

| Layer | Technology | Version |
|-------|-----------|---------|
| **Frontend** | Angular | v21 |
| **Backend** | FastAPI (Python) | Latest |
| **Database** | MongoDB (via Motor async driver) | Local `localhost:27017` |
| **AI / LLM** | Google Gemini Pro (`gemini-pro`) | via `langchain-google-genai` |
| **Embeddings** | Google `models/embedding-001` | via `langchain-google-genai` |
| **Vector Store** | ChromaDB | persisted at `backend/chroma_db/` |
| **Auth** | JWT (HS256) via `python-jose` + `bcrypt` | 60min token expiry |
| **ORM/Validation** | Pydantic v2 | `pydantic-settings` for config |
| **HTTP Client** | Angular `HttpClient` with JWT Interceptor | |
| **SSR** | Angular SSR (`@angular/ssr`) | Express server |

---

## 3. PROJECT FILE STRUCTURE

```
AI chat bot/
├── README.md
├── .gitignore
├── PROJECT_REFERENCE.md          ← THIS FILE
│
├── backend/
│   ├── main.py                   ← FastAPI app entry point
│   ├── requirements.txt          ← Python dependencies
│   ├── .env                      ← Environment variables (gitignored)
│   ├── ingest_knowledge.py       ← Script to load docs into ChromaDB
│   ├── register_admin.py         ← Script to create admin user
│   ├── debug_user.py             ← Debug utility
│   ├── update_user.py            ← User update utility
│   ├── check_routes.py           ← Route verification
│   ├── test_llm.py               ← LLM test script
│   ├── test_config.py            ← Config test
│   ├── verify_routes.py          ← Route verification
│   ├── routes.json / routes_final.json / routes_ping.json  ← API route exports
│   │
│   ├── chroma_db/                ← Persisted ChromaDB vector store (auto-generated)
│   │
│   ├── knowledge_base/           ← Source documents for RAG ingestion
│   │   ├── test_domain.txt       ← Sample domain data (delivery zones, etc.)
│   │   └── user_sample_data.txt  ← Sample user scenario data
│   │
│   └── app/
│       ├── __init__.py
│       ├── api/
│       │   └── v1/
│       │       ├── api.py        ← Combines all routers → prefix /api/v1
│       │       ├── deps.py       ← JWT → get_current_user dependency
│       │       └── endpoints/
│       │           ├── auth.py   ← POST /auth/login, POST /auth/register
│       │           └── chat.py   ← GET /chat/ping, POST /chat/message, GET /chat/conversations, GET /chat/conversations/{id}
│       ├── core/
│       │   ├── config.py         ← Settings (pydantic-settings, reads .env)
│       │   ├── database.py       ← MongoDB async connection (Motor)
│       │   └── security.py       ← JWT creation, bcrypt password hashing
│       ├── models/               ← MongoDB document models (Pydantic)
│       │   ├── user.py           ← User, UserInDB, UserCreate, UserRole, PyObjectId
│       │   ├── chat.py           ← ChatSession, ChatMessage, MessageRole
│       │   └── audit.py          ← AuditLog, AuditAction
│       ├── schemas/              ← API Request/Response schemas (Pydantic)
│       │   ├── token.py          ← Token, TokenPayload
│       │   ├── user.py           ← UserLogin, UserResponse
│       │   └── chat.py           ← MessageRequest, MessageResponse, ConversationSummary, UnreadMessages
│       ├── services/             ← Business logic layer
│       │   ├── auth_service.py   ← create_user(), authenticate_user()
│       │   ├── chat_service.py   ← process_message(), get_user_conversations(), get_messages()
│       │   ├── llm_service.py    ← LangChain + Gemini Pro integration, tool binding
│       │   ├── rag_service.py    ← ChromaDB vector store query + ingest_data()
│       │   └── audit_service.py  ← log_event() → writes to audit_logs collection
│       └── utils/
│           └── __init__.py       ← (empty, placeholder)
│
└── frontend/
    ├── package.json              ← Angular 21 deps
    ├── angular.json              ← Angular CLI config
    ├── tsconfig.json
    └── src/
        ├── index.html
        ├── main.ts               ← Bootstrap (client)
        ├── main.server.ts        ← Bootstrap (SSR)
        ├── server.ts             ← Express SSR server
        ├── styles.css            ← Global styles (minimal)
        └── app/
            ├── app.ts            ← Root component
            ├── app.html          ← Root template (<router-outlet />)
            ├── app.routes.ts     ← Route definitions
            ├── app.config.ts     ← App config (providers, interceptors)
            ├── core/
            │   ├── auth/
            │   │   ├── auth.service.ts   ← Login, register, logout, JWT storage
            │   │   └── auth.guard.ts     ← Route guard (checks localStorage token)
            │   ├── interceptors/
            │   │   └── jwt.interceptor.ts ← Adds Authorization: Bearer <token> to API calls
            │   └── models/               ← (empty, placeholder)
            ├── features/
            │   ├── auth/
            │   │   ├── login/
            │   │   │   ├── login.component.ts   ← Reactive form, calls AuthService.login()
            │   │   │   ├── login.component.html
            │   │   │   └── login.component.css
            │   │   └── register/
            │   │       ├── register.ts          ← Reactive form, calls AuthService.register()
            │   │       ├── register.html
            │   │       └── register.css
            │   ├── chat/
            │   │   ├── components/
            │   │   │   └── chat-main/
            │   │   │       ├── chat-main.component.ts   ← Main chat UI logic
            │   │   │       ├── chat-main.component.html ← Sidebar + Chat area layout
            │   │   │       └── chat-main.component.css  ← Full chat UI styles
            │   │   └── services/
            │   │       └── chat.service.ts    ← sendMessage(), getConversations(), getMessages()
            │   └── dashboard/               ← (empty, placeholder)
            └── shared/
                ├── components/              ← (empty, placeholder)
                └── pipes/                   ← (empty, placeholder)
```

---

## 4. ENVIRONMENT VARIABLES (backend/.env)

```env
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=logistics_ai_db
SECRET_KEY=CHANGE_THIS_IN_PRODUCTION
ACCESS_TOKEN_EXPIRE_MINUTES=60
ALGORITHM=HS256
GEMINI_API_KEY=AIzaSyCrZrLOO7-4N0kOf3M68ZoBgrJP_bL94co
```
> ⚠️ `GEMINI_API_KEY` is hardcoded in `config.py` as fallback — should only come from `.env` in prod.

---

## 5. API ENDPOINTS

**Base URL**: `http://localhost:8000`  
**API Prefix**: `/api/v1`

### Auth Routes (`/api/v1/auth`)

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/auth/login` | ❌ | OAuth2 form-data (username=email, password). Returns `{access_token, token_type}` |
| POST | `/auth/register` | ❌ | JSON body: `{email, full_name, password, role, is_active}`. Returns `UserResponse` |

### Chat Routes (`/api/v1/chat`)

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/chat/ping` | ❌ | Health check, returns `{status: "ok"}` |
| POST | `/chat/message` | ✅ JWT | Body: `{content, conversation_id?}`. Sends message, returns `MessageResponse` with AI reply |
| GET | `/chat/conversations` | ✅ JWT | Returns list of user's conversations (summaries) |
| GET | `/chat/conversations/{id}` | ✅ JWT | Returns all messages in a specific conversation |

---

## 6. DATA MODELS (MongoDB Collections)

### `users` collection
```python
{
  _id: ObjectId,
  email: EmailStr,          # unique
  full_name: str | None,
  role: "admin" | "operator" | "viewer",   # UserRole enum
  is_active: bool,
  hashed_password: str,     # bcrypt
  created_at: datetime,
  last_login: datetime | None
}
```

### `chat_sessions` collection
```python
{
  _id: ObjectId,
  user_id: ObjectId,        # ref to users
  title: str,               # first 30 chars of first message
  summary: str | None,
  created_at: datetime,
  updated_at: datetime,
  is_archived: bool
}
```

### `chat_messages` collection
```python
{
  _id: ObjectId,
  session_id: ObjectId,     # ref to chat_sessions
  role: "user" | "assistant" | "system",   # MessageRole enum
  content: str,
  timestamp: datetime,
  metadata: dict | None,
  context_snapshot: dict | None
}
```

### `audit_logs` collection
```python
{
  _id: ObjectId,
  timestamp: datetime,
  user_id: ObjectId,
  action: "LOGIN" | "CHAT_QUERY" | "VIEW_DOCUMENT" | "EXPORT_DATA",   # AuditAction enum
  resource_id: str | None,  # e.g. session_id for CHAT_QUERY
  ip_address: str | None,
  details: dict | None
}
```

---

## 7. KEY SERVICE LOGIC

### AuthService (backend)
- **`create_user()`**: Hashes password with bcrypt → checks email uniqueness → inserts into `users`
- **`authenticate_user()`**: Looks up by email → verifies bcrypt hash → logs `LOGIN` audit event → returns JWT

### ChatService (backend) — `process_message()` flow:
1. **Get/Create Session**: Uses `conversation_id` from request or creates new session
2. **Audit Log**: Logs `CHAT_QUERY` event
3. **Save User Message**: Inserts `ChatMessage(role=user)` into DB
4. **Load History**: Fetches last 10 messages of session for context
5. **RAG Query**: Calls `rag_service.query(content)` → gets relevant docs from ChromaDB
6. **LLM Call**: Sends history + system prompt + RAG context to `llm_service.get_chat_response()`
7. **Save AI Response**: Inserts `ChatMessage(role=assistant)` into DB
8. **Update Session**: Bumps `updated_at` on session
9. **Return**: `MessageResponse` with AI reply

### LLMService (backend)
- Uses `langchain_google_genai.ChatGoogleGenerativeAI` with `gemini-pro`
- Temperature: `0.7`
- Has one defined tool: `get_server_location()` → returns "Mumbai, India"
- Tool execution is simplified (non-agent loop) — returns tool result directly
- Accepts: `messages[]` (history), `system_prompt`, `context` (RAG)

### RAGService (backend)
- Embeddings: `GoogleGenerativeAIEmbeddings` with `models/embedding-001`
- Vector store: ChromaDB persisted at `./chroma_db/`
- **`ingest_data(source_dir)`**: Loads `.txt` / `.pdf` files → splits (1000 chars, 200 overlap) → embeds → stores
- **`query(text, k=4)`**: Returns top-4 similar document chunks as string

### AuditService (backend)
- **`log_event()`**: Creates `AuditLog` doc → inserts into `audit_logs`
- Falls back to `print()` if DB write fails

---

## 8. FRONTEND ARCHITECTURE

### Routing (`app.routes.ts`)
```
/auth/login     → LoginComponent     (public)
/auth/register  → RegisterComponent  (public, lazy loaded)
/               → ChatMainComponent  (protected by AuthGuard)
/**             → redirect to /
```

### Auth Flow (Frontend)
1. `LoginComponent` submits form via `AuthService.login()` as `multipart/form-data` (OAuth2 standard)
2. On success: JWT stored in `localStorage['token']`, user object in `localStorage['currentUser']`
3. `JwtInterceptor` auto-appends `Authorization: Bearer <token>` to all `/api` requests
4. `AuthGuard` checks `localStorage['token']` existence to protect routes
5. `AuthService.logout()` clears localStorage + redirects to `/auth/login`

### ChatMainComponent (frontend)
- **State**: `conversations[]`, `messages[]`, `currentConversationId`, `newMessage`, `loading`
- **On Init**: Calls `getConversations()` to populate sidebar
- **Send Message**:
  1. Adds optimistic temp user message to UI
  2. Calls `ChatService.sendMessage(content, conversationId?)`
  3. On response: appends AI message, updates `currentConversationId` if new chat
  4. Refreshes conversations list if new chat was created
- **UI**: Left sidebar (conversations list) + right chat area (messages + input)
- **Loading indicator**: Three bouncing dots animation while awaiting AI response

### Services (Frontend)
| Service | API URL | Methods |
|---------|---------|---------|
| `AuthService` | `http://localhost:8000/api/v1/auth` | `login()`, `register()`, `logout()`, `getToken()`, `isAuthenticated()` |
| `ChatService` | `http://localhost:8000/api/v1/chat` | `sendMessage()`, `getConversations()`, `getMessages()` |

---

## 9. DEPENDENCIES

### Backend (`requirements.txt` key packages)
```
fastapi
uvicorn
motor                        # async MongoDB driver
pydantic[email]
pydantic-settings
python-jose[cryptography]    # JWT
bcrypt
langchain
langchain-google-genai       # Gemini LLM + Embeddings
langchain-community          # DirectoryLoader, Chroma
langchain-text-splitters
chromadb                     # Vector store
pypdf                        # PDF loading
```

### Frontend (`package.json` key packages)
```
@angular/core ^21.0.0
@angular/router ^21.0.0
@angular/forms ^21.0.0
@angular/common ^21.0.0
@angular/ssr ^21.0.4        # Server-side rendering
rxjs ~7.8.0
express ^5.1.0              # SSR server
typescript ~5.9.2
```

---

## 10. HOW TO RUN

### Backend
```powershell
cd "d:\TRY NEW PROJECT\AI chat bot\backend"
# Install deps:  pip install -r requirements.txt
# Start server:
uvicorn main:app --reload --port 8000
# API Docs: http://localhost:8000/docs
```

### Frontend
```powershell
cd "d:\TRY NEW PROJECT\AI chat bot\frontend"
# Install deps:  npm install
# Start dev server:
npm start
# Runs at: http://localhost:4200
```

### Knowledge Base Ingestion (run once or when docs change)
```powershell
cd "d:\TRY NEW PROJECT\AI chat bot\backend"
python ingest_knowledge.py
# Reads from: ./knowledge_base/ → embeds → saves to ./chroma_db/
```

---

## 11. KNOWN ISSUES / TODO (from code comments)

| Area | Issue |
|------|-------|
| **Auth (Frontend)** | After login, user object is a hardcoded mock (`id: 'temp-id'`). Should decode JWT or call `/api/v1/auth/me` to get real user |
| **Chat History** | Only last 10 messages passed to LLM (not a proper sliding window or token budget) |
| **Tool Execution** | LLM tool loop is simplified — only handles `get_server_location`, no full agent loop |
| **Markdown Rendering** | Chat uses `[innerHTML]` which is XSS-unsafe. Comment says "use markdown pipe in prod" |
| **Error Handling** | Chat errors go to `console.error()` — no user-facing toast/notification yet |
| **Dashboard Feature** | `/features/dashboard/` directory is empty — not implemented |
| **Shared Components** | `/shared/components/` and `/shared/pipes/` are empty |
| **Core Models (Frontend)** | `/core/models/` is empty — interfaces currently co-located in services |
| **CORS** | Only allows `http://localhost:4200` — needs update for production |
| **Security** | `SECRET_KEY` has placeholder default in config.py |
| **RAG** | If `chroma_db/` doesn't exist yet, RAG returns empty string (graceful fallback) |

---

## 12. KNOWLEDGE BASE (RAG Documents)

Located in `backend/knowledge_base/`:

### `test_domain.txt`
```
The Logistics AI Chatbot was built by the Deepmind team.
The secret safe code for the Mumbai warehouse is BLUE-77.
Standard delivery time for Zone A is 24 hours.
Standard delivery time for Zone B is 48 hours.
```

### `user_sample_data.txt`
- Contains sample user scenario data for testing RAG

---

## 13. ARCHITECTURE DIAGRAM

```
[Angular 21 Frontend :4200]
        │
        │ HTTP + JWT Bearer Token
        ▼
[FastAPI Backend :8000]
        │
        ├──► [MongoDB :27017] 
        │    Collections: users, chat_sessions, chat_messages, audit_logs
        │
        ├──► [ChromaDB] (local file: ./chroma_db/)
        │    Vector store for RAG context retrieval
        │    Populated by: ingest_knowledge.py
        │
        └──► [Google Gemini API] (gemini-pro)
             Accessed via LangChain (langchain-google-genai)
             Also used for embeddings (models/embedding-001)
```

### Request Flow for Chat Message:
```
User types message
    → Angular ChatMainComponent.sendMessage()
    → ChatService.sendMessage() [POST /api/v1/chat/message]
    → JWT interceptor adds Authorization header
    → FastAPI chat endpoint → get_current_user() [decode JWT, fetch user from DB]
    → ChatService.process_message()
        → Create/get ChatSession in MongoDB
        → Log CHAT_QUERY audit event
        → Save user message to MongoDB
        → Fetch recent history from MongoDB
        → RAGService.query() → ChromaDB similarity search → return context chunks
        → LLMService.get_chat_response() → Gemini Pro via LangChain
        → Save AI response to MongoDB
        → Update session updated_at
    → Return MessageResponse (AI reply)
    → Angular appends message to UI
```

---

## 14. USER ROLES

| Role | Value | Purpose |
|------|-------|---------|
| Admin | `"admin"` | Full access |
| Operator | `"operator"` | Operational access |
| Viewer | `"viewer"` | Read-only (default for new users) |

> ⚠️ Role-based access control (RBAC) is defined in the data model but **not yet enforced** at the API endpoint level — all authenticated users can access all endpoints.

---

## 15. SECURITY NOTES

- **JWT**: HS256, 60-minute expiry, stored in `localStorage` (not httpOnly cookie — XSS risk)
- **Passwords**: bcrypt hashed (via `bcrypt` library)
- **CORS**: Currently only `http://localhost:4200` allowed
- **API Key**: Gemini API key in `.env` and hardcoded fallback in `config.py`
- **Audit Trail**: Every login and chat query is logged to `audit_logs` collection

---

*This file is your single source of truth for the LogiFlow AI project. Update it whenever significant changes are made.*
