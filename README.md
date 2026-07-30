# 🛡️ AI Port Scanner & Network Vulnerability Agent

An intelligent, agentic AI Network Port Scanner built with **Groq Llama-3.3-70B**, **LangChain**, **LangGraph**, **Chroma Vector DB (RAG)**, and **SQLite (Long-Term Memory)**.

---

## 🌟 Key Features

1. **Groq API Integration**: Powered by Groq's high-speed `llama-3.3-70b-versatile` LLM model for fast, intelligent security analysis.
2. **Short-Term Memory**: Conversation session memory enabled via LangGraph `MemorySaver` checkpointer. Remembers context within your chat session across multiple commands.
3. **Long-Term Memory**: Persistent target history recorded in a local SQLite database (`scan_memory.db`). Recalls prior scan results when re-scanning a target host.
4. **RAG (Retrieval-Augmented Generation)**: Local vector database built with Chroma DB and `sentence-transformers/all-MiniLM-L6-v2` embeddings. Enables offline, cost-free retrieval of security advisories and CVE details.
5. **Tool Calling & Fallbacks**: Native LLM tool execution:
   - TCP Socket Port Scanning with banner grabbing.
   - Nmap service version detection (with automated fallback to socket inspection if Nmap is not installed).
   - RAG vulnerability lookup.
   - Memory storage and recall tools.

---

## 📁 Repository Structure

```text
ai_port_scanner/
├── config.py          # Database & local HuggingFace embedding configuration
├── cve_ingest.py      # Ingests CVE vulnerability data into RAG vector store
├── main.py            # Interactive CLI agent entry point with session memory
├── tools.py           # Scanning, RAG, and memory tools
├── requirements.txt   # Required Python dependencies
├── .env.example       # Template for environment variables
└── README.md          # Project documentation & setup instructions
```

---

## 🚀 Step-by-Step Execution Guide for your PC

Follow these steps to set up and run the project on Windows, macOS, or Linux.

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/ai_port_scanner.git
cd ai_port_scanner
```

### Step 2: Create and Activate a Virtual Environment
- **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure your Groq API Key
1. Get a free API Key from [Groq Console](https://console.groq.com/).
2. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env   # macOS/Linux
   copy .env.example .env # Windows Command Prompt / PowerShell
   ```
3. Open `.env` and paste your Groq API key:
   ```ini
   GROQ_API_KEY=your_groq_api_key_here
   ```

### Step 5: Ingest CVE Knowledge Base (RAG Setup)
Run the ingestion script to create the local vector store (`chroma_cve_db`):
```bash
python cve_ingest.py
```
*Output should show:* `[+] Successfully added CVE records to local Chroma DB.`

### Step 6: Launch the AI Port Scanner
Run the main agent application:
```bash
python main.py
```

---

## 💡 Example Usage Commands

Once inside the interactive CLI:

- **Scan a target:**
  ```text
  User Request > Scan scanme.nmap.org for open ports and check for vulnerabilities
  ```
- **Test Short-Term Memory:**
  ```text
  User Request > What open ports did you find in our previous prompt?
  ```
- **Query RAG Vulnerability Database:**
  ```text
  User Request > Check the vulnerability database for Apache Tomcat Ghostcat port 8009
  ```
- **Test Long-Term Memory Recall:**
  ```text
  User Request > Recall prior scan history for target scanme.nmap.org
  ```

---

## 🔧 Technical Requirements & Notes

- **Python**: 3.10 or higher.
- **Nmap (Optional)**: If Nmap is installed on your operating system, the agent will use `nmap -sV` for service version fingerprinting. If Nmap is not installed, the tool gracefully falls back to native socket banner grabbing!
- **Embeddings**: Uses HuggingFace `sentence-transformers/all-MiniLM-L6-v2` locally. No OpenAI key is required!

---

## 📜 License
MIT License - Open for personal and security research use.
