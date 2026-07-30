from config import vector_db
from langchain_core.documents import Document

def populate_cve_database():
    print("[*] Ingesting security vulnerability & CVE records into RAG vector database...")
    
    # Comprehensive CVE knowledge base for port scanner RAG lookup
    cve_data = [
        {
            "text": "CVE-2020-1938 (Ghostcat): Apache Tomcat AJP Connector vulnerability on port 8009 allows remote code execution and arbitrary file reading in versions 9.0.0.M1 to 9.0.30, 8.5.0 to 8.5.50, and 7.0.0 to 7.0.99.",
            "source": "Apache Tomcat / Port 8009"
        },
        {
            "text": "CVE-2021-41773: Apache HTTP Server 2.4.49 path traversal vulnerability allowing unauthenticated attackers to map URLs to files outside the document root and execute arbitrary code if CGI scripts are enabled.",
            "source": "Apache HTTPd / Port 80, 443"
        },
        {
            "text": "CVE-2021-44228 (Log4j / Log4Shell): Apache Log4j2 JNDI features used in configuration, log messages, and parameters do not protect against attacker-controlled LDAP and other JNDI related endpoints on ports 8080, 8443, etc.",
            "source": "Apache Log4j / Java Web Apps"
        },
        {
            "text": "CVE-2024-6387 (regreSSHion): Signal handler race condition in OpenSSH's server (sshd) on port 22 allows unauthenticated remote code execution with root privileges on glibc-based Linux systems (OpenSSH 8.5p1 to 9.7p1).",
            "source": "OpenSSH / Port 22"
        },
        {
            "text": "CVE-2014-0160 (Heartbleed): Information disclosure flaw in OpenSSL 1.0.1 through 1.0.1f on TLS/DTLS ports (443, 8443) allowing theft of private keys and session tokens.",
            "source": "OpenSSL / Port 443"
        },
        {
            "text": "CVE-2017-0144 (EternalBlue): SMBv1 remote code execution vulnerability in Microsoft Windows (port 445) exploited by WannaCry and NotPetya ransomware.",
            "source": "SMB / Port 445"
        },
        {
            "text": "CVE-2023-38545: SOCKS5 heap buffer overflow in curl and libcurl when resolving hostnames, affecting versions 7.69.0 to 8.3.0.",
            "source": "cURL / SOCKS Proxy"
        },
        {
            "text": "Redis Remote Execution (Port 6379): Unauthenticated Redis instances exposed on port 6379 allow attackers to overwrite authorized_keys or create arbitrary cron jobs for full root server compromise.",
            "source": "Redis / Port 6379"
        },
        {
            "text": "MySQL Unauthenticated Access / Weak Auth (Port 3306): Exposed MySQL databases without firewall restrictions are vulnerable to brute-force attacks and CVE-2012-2122 auth bypass.",
            "source": "MySQL / Port 3306"
        }
    ]

    docs = [
        Document(page_content=item["text"], metadata={"source": item["source"]})
        for item in cve_data
    ]

    vector_db.add_documents(docs)
    print(f"[+] Successfully added {len(cve_data)} CVE records to local Chroma DB.")

if __name__ == "__main__":
    populate_cve_database()