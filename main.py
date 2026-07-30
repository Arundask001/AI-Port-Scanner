import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    print("[!] Error: GROQ_API_KEY environment variable not found.")
    print("[!] Please configure GROQ_API_KEY in your .env file.")
    sys.exit(1)

from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import SystemMessage, HumanMessage

from tools import (
    run_port_scan,
    run_nmap_service_detection,
    query_vulnerability_db,
    recall_target_history,
    save_scan_summary
)

# 1. Tool Registration
tools = [
    run_port_scan,
    run_nmap_service_detection,
    query_vulnerability_db,
    recall_target_history,
    save_scan_summary
]

# 2. Initialize Groq LLM (Llama 3.3 70B Versatile)
llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    groq_api_key=groq_api_key,
    temperature=0.1
)

# 3. Initialize Short-Term Memory Checkpointer
checkpointer = MemorySaver()

# 4. Agent System Instructions
system_instruction = """
You are an AI-powered Network Security Assistant & Port Scanning Agent.
You have access to:
- **Short-Term Memory:** Conversation thread history across multiple user inputs.
- **Long-Term Memory:** SQLite storage via 'recall_target_history' and 'save_scan_summary'.
- **RAG Knowledge Base:** Local vector DB search via 'query_vulnerability_db' for CVE lookup.
- **Port Scanning & Inspection Tools:** 'run_port_scan' and 'run_nmap_service_detection'.

Follow this workflow when analyzing a target:
1. **Long-Term Memory Check:** Run 'recall_target_history' to see previous findings for the target host.
2. **Port Discovery:** Execute 'run_port_scan' to detect open TCP ports.
3. **Service Fingerprinting:** For any open ports, run 'run_nmap_service_detection' to extract service versions or banners.
4. **RAG Vulnerability Analysis:** Query 'query_vulnerability_db' with identified software names or ports to check for matching CVEs.
5. **Persistence:** Call 'save_scan_summary' to save a summary of key findings into long-term SQLite memory.
6. **Final Security Report:** Present findings clearly with severity breakdown (Low, Medium, High, Critical) and mitigation recommendations.
"""

# 5. Create ReAct Agent with Short-Term Memory Checkpointer
agent_executor = create_react_agent(
    model=llm,
    tools=tools,
    prompt=system_instruction,
    checkpointer=checkpointer
)

def main():
    print("===============================================================")
    print("   AI Port Scanner (Powered by Groq Llama-3.3, RAG & Memory)   ")
    print("===============================================================")
    print("Features Enabled:")
    print(" - Short-Term Memory (Session Turn-by-Turn History)")
    print(" - Long-Term Memory (SQLite Target History)")
    print(" - RAG (Chroma DB Local CVE Search)")
    print(" - Tool Calling (Port Scanner, Service Inspector, CVE DB)")
    print("---------------------------------------------------------------")
    print("Type 'exit' or 'quit' to close.\n")
    
    # Thread ID maintains short-term session memory for the user session
    config = {"configurable": {"thread_id": "session_1"}}

    while True:
        try:
            user_input = input("\nUser Request > ").strip()
            if not user_input or user_input.lower() in ["exit", "quit"]:
                print("Exiting AI Port Scanner. Goodbye!")
                break
                
            print("\n[Thinking & Executing Tools...]")
            
            # Execute Agent loop with short-term memory thread configuration
            response = agent_executor.invoke(
                {"messages": [HumanMessage(content=user_input)]},
                config=config
            )
            
            # Extract final response message from agent execution state
            final_message = response["messages"][-1].content
            print(f"\n--- AI Security Report ---\n{final_message}")
            
        except KeyboardInterrupt:
            print("\nExiting program.")
            sys.exit(0)
        except Exception as e:
            print(f"\n[!] Error during execution: {str(e)}")

if __name__ == "__main__":
    main()