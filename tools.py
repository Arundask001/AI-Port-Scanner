import socket
import json
import sqlite3
import subprocess
from langchain_core.tools import tool
from config import vector_db, DB_PATH

@tool
def run_port_scan(target: str, ports: str = "21,22,25,53,80,110,143,443,445,3306,5432,6379,8009,8080,27017") -> str:
    """Scans TCP ports on a target IP or domain to check which ports are open and attempts basic service banner grabbing."""
    open_ports_info = []
    
    try:
        target_ip = socket.gethostbyname(target)
    except Exception as e:
        return json.dumps({"error": f"Failed to resolve host '{target}': {str(e)}"})

    port_list = [int(p.strip()) for p in ports.split(",") if p.strip().isdigit()]
    
    for port in port_list:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.2)
        res = sock.connect_ex((target_ip, port))
        if res == 0:
            banner = ""
            try:
                # Try receiving initial server banner
                sock.settimeout(0.8)
                banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
            except Exception:
                pass
            open_ports_info.append({"port": port, "banner": banner if banner else "No banner received"})
        sock.close()
        
    return json.dumps({"target": target, "target_ip": target_ip, "open_ports": open_ports_info})

@tool
def run_nmap_service_detection(target: str, port: int) -> str:
    """Executes Nmap service detection (-sV) on a target port to determine exact software version. Falls back to banner grabbing if Nmap is not installed."""
    try:
        cmd = ["nmap", "-sV", "-p", str(port), target]
        output = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True, timeout=15)
        return output
    except FileNotFoundError:
        # Nmap binary not installed on user's PC, fall back to socket banner grabbing
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2.0)
            sock.connect((target, int(port)))
            # Send HTTP HEAD request if web port, else wait for banner
            if int(port) in [80, 443, 8080, 8009]:
                sock.sendall(b"HEAD / HTTP/1.1\r\nHost: " + target.encode() + b"\r\n\r\n")
            banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
            sock.close()
            return f"[Nmap not found on PC - Fallback Socket Service Inspection for Port {port}]:\nBanner: {banner}"
        except Exception as err:
            return f"[Nmap not found - Socket fallback error on Port {port}]: {str(err)}"
    except Exception as e:
        return f"Error running Nmap service detection: {str(e)}"

@tool
def query_vulnerability_db(query: str) -> str:
    """Queries the RAG vector knowledge base for known vulnerabilities (CVEs), advisories, and exploits matching a software/service version or port."""
    docs = vector_db.similarity_search(query, k=3)
    if not docs:
        return "No matching security vulnerabilities found in local RAG knowledge base."
    
    results = []
    for d in docs:
        source = d.metadata.get("source", "CVE Knowledge Base")
        results.append(f"[{source}]\n{d.page_content}")
        
    return "\n\n".join(results)

@tool
def recall_target_history(target: str) -> str:
    """Retrieves long-term memory scan history and notes stored in SQLite database for a specific target host."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT timestamp, summary FROM scan_history WHERE target = ? ORDER BY timestamp DESC LIMIT 5", 
        (target,)
    )
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        return f"No prior long-term scan history found for target '{target}'."
    
    history_entries = [f"[{r[0]}] {r[1]}" for r in rows]
    return f"Long-Term Memory History for {target}:\n" + "\n".join(history_entries)

@tool
def save_scan_summary(target: str, summary: str) -> str:
    """Persists scan summary and vulnerability findings into long-term SQLite memory for future reference."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO scan_history (target, summary) VALUES (?, ?)", 
        (target, summary)
    )
    conn.commit()
    conn.close()
    return f"Successfully stored scan summary for '{target}' in long-term SQLite memory."