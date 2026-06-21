import os
import sys
from dotenv import load_dotenv
from google import genai

# Load API key safely from .env
load_dotenv()

# Initialize the official Google GenAI Client
client = genai.Client()

# --- MULTI-AGENT PIPELINE ---
def run_exam_agent_pipeline(raw_notes: str):
    print("\n🤖 [Agent 1: The Teacher] is analyzing your materials...")
    
    teacher_prompt = (
        f"You are an expert college professor. Read these study notes and distill them "
        f"into the 5 most critical core concepts needed to pass an upcoming exam:\n\n{raw_notes}"
    )
    
    response_1 = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=teacher_prompt,
    )
    core_concepts = response_1.text
    print("✨ Agent 1 successfully extracted the core concepts!")
    
    print("\n🤖 [Agent 2: The Quizmaster] is creating exam questions...")
    
    quizmaster_prompt = (
        f"Take these core concepts:\n{core_concepts}\n\n"
        f"Generate 3 tricky, high-quality practice exam questions and flashcards for each concept. "
        f"Format the entire output beautifully using Markdown headers with paragraphs detailing everything."
    )
    
    response_2 = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=quizmaster_prompt,
    )
    
    # Python explicitly handles the writing here, stripping away the agent's choice
    full_guide_content = response_2.text
    
    with open("exam_study_guide.md", "w", encoding="utf-8") as f:
        f.write(full_guide_content)
        
    print("✅ Success: exam_study_guide.md created with the full text!")

if __name__ == "__main__":
    # Windows Terminal Auto-Launcher
    if sys.platform == "win32" and "PROMPT" not in os.environ:
        os.system(f'start cmd /k "python \"{__file__}\""')
        sys.exit()

    # Sample data to build the quiz
    sample_notes = (
        "Operating Systems Principles: CPU scheduling decides which process gets CPU time. "
        "First-Come-First-Served (FCFS) can cause a convoy effect. Shortest Job First (SJF) is optimal "
        "but hard to predict. Round Robin (RR) uses time quantums and is great for interactive systems. "
        "Deadlocks happen when 4 conditions are met: Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait."
    )
    
    run_exam_agent_pipeline(sample_notes)