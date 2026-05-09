import os
from dotenv import load_dotenv
from langchain_community.utilities import GoogleSerperAPIWrapper

load_dotenv()

def get_llm():
    from langchain_groq import ChatGroq
    return ChatGroq(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        temperature=0.7,
        api_key=os.getenv("GROQ_API_KEY"),
    )

def run_agent(topic: str, tone: str, length: str) -> dict:
    try:
        llm = get_llm()
        steps = []

        # Step 1: Web search
        steps.append({"step": 1, "tool": "web_search", "input": topic, "result_preview": "Searching..."})
        try:
            search = GoogleSerperAPIWrapper(serper_api_key=os.getenv("SERPER_API_KEY"))
            research = search.run(f"{topic} 2025 latest trends")
            steps[0]["result_preview"] = research[:200]
        except Exception as e:
            research = f"No search results: {e}"
            steps[0]["result_preview"] = research

        # Step 2: Generate script
        steps.append({"step": 2, "tool": "script_writer", "input": topic, "result_preview": "Writing script..."})
        script_prompt = f"""You are an expert YouTube scriptwriter.
Write a complete, engaging YouTube script for the topic: "{topic}"
Tone: {tone}
Target video length: {length}

Recent research context:
{research}

Structure the script with these exact sections:
1. HOOK [0:00] - First 30 seconds, grab attention immediately with a shocking fact or question
2. INTRO [0:30] - Briefly tell viewers what they will learn
3. MAIN CONTENT - 4 sections with timestamps like [02:00], each with a clear header
4. CALL TO ACTION - Ask viewers to like, subscribe, comment
5. OUTRO - Short energetic close

Make it conversational, engaging, and optimised for viewer retention.
Use the research to include real facts and current trends."""

        response = llm.invoke(script_prompt)
        script = response.content
        steps[1]["result_preview"] = script[:200]

        # Step 3: Generate titles
        steps.append({"step": 3, "tool": "title_generator", "input": topic, "result_preview": "Generating titles..."})
        title_prompt = f"""Generate 5 high-CTR YouTube video titles for: "{topic}"
Rules:
- Use power words (shocking, secret, revealed, ultimate)
- Keep each title under 60 characters
- Mix question-style and statement-style
- Include numbers where natural
Also suggest 2 thumbnail text ideas (max 4 bold words each)
Format as a numbered list."""

        title_response = llm.invoke(title_prompt)
        titles = title_response.content
        steps[2]["result_preview"] = titles[:200]

        full_output = f"{script}\n\n---\n\n## 🎯 Title Ideas\n\n{titles}"
        return {"script": full_output, "steps": steps, "error": None}

    except Exception as e:
        import traceback
        return {"script": "", "steps": [], "error": f"{e}\n{traceback.format_exc()}"}
