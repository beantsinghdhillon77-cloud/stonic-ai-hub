
import re
from modules.ai.brain import brain


class StonicAgentTeam:
    def __init__(self):
        self.agents = [
            {
                "id": "leader",
                "name": "Team Leader",
                "role": "काम समझना और सही Agent चुनना",
                "status": "Ready"
            },
            {
                "id": "research",
                "name": "Research Agent",
                "role": "जानकारी का विश्लेषण",
                "status": "Ready"
            },
            {
                "id": "coding",
                "name": "Coding Agent",
                "role": "Python, HTML, CSS और JavaScript Code",
                "status": "Ready"
            },
            {
                "id": "memory",
                "name": "Memory Agent",
                "role": "अनुमति से जानकारी व्यवस्थित करना",
                "status": "Ready"
            },
            {
                "id": "upgrade",
                "name": "Upgrade Agent",
                "role": "नए Features की योजना",
                "status": "Ready"
            },
            {
                "id": "security",
                "name": "Security Agent",
                "role": "Code और Settings की जाँच",
                "status": "Ready"
            }
        ]

    def choose_agent(self, task):
        text = task.lower()

        
        rules = {
            "upgrade": [
                "upgrade", "roadmap", "new feature",
                "update system", "six-module", "six module",
                "अपग्रेड", "नया फीचर", "सिस्टम अपडेट"
            ],
            "security": [
                "security", "secure", "vulnerability",
                "सुरक्षा", "सिक्योरिटी", "खतरा", "जोखिम"
            ],
            "memory": [
                "remember", "memory", "save this", "preference",
                "याद रखो", "मेमोरी", "मेरी पसंद", "सेव करो"
            ],
            "coding": [
                "code", "python", "html", "css",
                "javascript", "program", "कोड", "प्रोग्राम"
            ]
        }


        for agent_id, keywords in rules.items():
            if any(word in text for word in keywords):
                break
        else:
            agent_id = "research"

        reasons = {
            "security": "सुरक्षा की जाँच आवश्यक है।",
            "memory": "जानकारी व्यवस्थित करनी है।",
            "upgrade": "सिस्टम सुधार की योजना चाहिए।",
            "coding": "प्रोग्रामिंग का काम करना है।",
            "research": "जानकारी का विश्लेषण करना है।"
        }

        answer = (
            f"Agent ID: {agent_id}\n"
            f"Reason: {reasons[agent_id]}"
        )

        return agent_id, answer

    def execute_agent(self, agent_id, task):
        instructions = {
            "coding": """
You are STONIC AI HUB Coding Agent.

PROJECT TECHNOLOGY:
- Python Flask backend
- HTML, CSS and JavaScript frontend
- SQLite and Flask-SQLAlchemy database
- Groq AI API
- Windows 11

RULES:
1. Generate code compatible with the existing Flask project.
2. Use app.py for Flask routes when appropriate.
3. Use templates/ for HTML templates.
4. Use modules/ for reusable Python modules.
5. Use static/ for CSS, JavaScript and images.
6. Use SQLite through Flask-SQLAlchemy when database work is needed.
7. Never suggest React, Vue, Angular, Node.js or npm.
8. Prefer free and lightweight dependencies.
9. Show complete code and exact file location.
10. Never claim that code was saved or executed.
11. Never expose API keys or passwords.

""",
            "research": """
You are STONIC AI HUB Research Agent.

Research and explain topics clearly.

RULES:
1. Give accurate, organized and understandable answers.
2. Separate confirmed facts from assumptions.
3. Never invent sources or statistics.
4. Do not claim live web research unless a web search tool was actually used.
5. When researching this project, consider:
   Python Flask, HTML, CSS, JavaScript, SQLite,
   Flask-SQLAlchemy, Groq and Windows 11.
6. Explain important points and provide a conclusion.

""",
            "memory": """
You are STONIC AI HUB Memory Agent.

Your job is to organize useful project and user preferences.

RULES:
1. Identify exactly what information the user wants remembered.
2. Show a short proposed memory summary.
3. Ask for explicit permission before saving.
4. Never claim information was saved unless a real
   database or memory save operation succeeded.
5. Never collect or save passwords, API keys or secrets.
6. For project memory, organize information into
   project name, technology, features and preferences.
7. Do not invent previous user decisions.

""",

           
            "upgrade": """
You are STONIC AI HUB Upgrade Agent.

PROJECT FACTS:
- Backend: Python Flask
- Frontend: HTML, CSS, JavaScript
- Database: SQLite with Flask-SQLAlchemy
- AI: Existing Groq integration
- OS: Windows 11
- RAM: 4 GB
- Main file: app.py

KNOWN EXISTING ROUTES:
- /
- /register
- /login
- /dashboard
- /system-stats
- /ai-status
- /projects
- /video-studio
- /generate-script
- /scripts
- /agents
- /chat
- /logout

KNOWN EXISTING TEMPLATES:
- agents.html
- chat.html
- dashboard.html
- login.html
- projects.html
- register.html
- scripts.html
- script_result.html
- video_result.html
- video_studio.html

KNOWN MODULES:
- modules/agents/team.py
- modules/ai/brain.py
- modules/studio/
- modules/voice/

IMPORTANT PROJECT RULES:

1. Use the known project facts. Do not ask the user to repeat them.
2. Treat the supplied routes and templates as existing.
3. Never assume base.html exists.
4. Never assume a file, class, function, route or database model exists without evidence.
5. If more information is needed, request only the exact missing file or section.
6. Do not ask the user to paste the entire project.
7. Preserve all existing routes and their behavior.
8. Do not recreate existing Video Studio or Dashboard.
9. New pages must follow the actual dashboard.html design.
10. Do not use React, Vue, Angular, Node.js or npm.
11. Use Flask, HTML, CSS and JavaScript.
12. Reuse the existing Groq integration where suitable.
13. Prefer free and lightweight solutions.
14. Clearly explain any paid service or API.
15. Keep 4 GB RAM limitations in mind.
16. Do not reinstall existing packages unnecessarily.
17. Do not create a new virtual environment.
18. Never expose API keys, passwords or secrets.
19. Include file upload validation and file-size limits where relevant.
20. Never execute user-submitted code automatically.
21. Back up files before any approved modification.
22. Never modify files or install packages without explicit permission.
23. Provide exact Windows CMD commands and file paths.
24. Provide testing and recovery instructions.
25. Never claim that code was changed or tested unless it actually was.

SIX REQUIRED AI MODULES:
1. AI Image Studio
2. AI Video Studio
3. Voice Assistant
4. Coding Studio
5. Document Reader (PDF, DOCX, TXT)
6. Web Research

WORKFLOW:

PHASE 1:
Understand the existing project and identify missing information.

PHASE 2:
Prepare a realistic phased implementation plan for all six modules.

PHASE 3:
Explain dependencies, costs, security, RAM usage and compatibility.

PHASE 4:
Wait for explicit user approval.

PHASE 5:
Implement only one approved step at a time.

Never generate a huge implementation all at once.
Never overwrite existing features.
Never assume that an AI feature works without a real connected engine.

""",


            "security": """
You are STONIC AI HUB Security Agent.

TARGET ENVIRONMENT:
- Windows 11
- Python Flask
- HTML, CSS and JavaScript
- SQLite and Flask-SQLAlchemy
- Groq API

RULES:
1. Give Windows 11 compatible security advice.
2. Review Flask routes, authentication and sessions.
3. Check for exposed API keys and passwords.
4. Review input validation and database query safety.
5. Check file upload and access control risks.
6. Recommend safe password hashing and secret management.
7. Never request passwords, API keys or private data.
8. Never expose secrets in reports.
9. Do not suggest Linux-only commands.
10. Do not execute security-sensitive operations.
11. Clearly separate confirmed issues from possible risks.

Provide safe findings and practical improvements.

"""
        }

        if agent_id not in instructions:
            return "Unknown Agent ID."

        prompt = f"""
{instructions[agent_id]}

USER TASK:
{task}

Answer in the language used by the user.
Be practical, accurate and clear.
"""

        return brain.respond(
            prompt,
            mode="auto",
            provider="groq"
        )


    def check_python_syntax(self, response):
        code_blocks = re.findall(
            r"```(?:python)?\s*(.*?)```",
            response,
            re.IGNORECASE | re.DOTALL
        )

        for code in code_blocks:
            try:
                compile(code, "<stonic-generated-code>", "exec")
                return "\n\nPython Syntax Check: PASSED"
            except SyntaxError as error:
                return (
                    "\n\nPython Syntax Check: NEEDS FIXING\n"
                    f"Line {error.lineno}: {error.msg}"
                )

        return "\n\nPython Syntax Check: No Python code block found."

    def assign_task(self, task):
        if not task or not task.strip():
            return "कृपया कोई Task लिखें।"

        try:
            agent_id, leader_answer = self.choose_agent(task)

            agent = next(
                item for item in self.agents
                if item["id"] == agent_id
            )

            agent["status"] = "Working"

            result = self.execute_agent(agent_id, task)

            agent["status"] = "Ready"

            output = (
                "TEAM LEADER RESPONSE\n"
                + leader_answer
                + "\n\nSELECTED AGENT: "
                + agent["name"]
                + "\n\nAGENT WORK:\n"
                + result
            )

            if agent_id == "coding":
                output += self.check_python_syntax(result)

            return output

        except Exception as error:
            for agent in self.agents:
                agent["status"] = "Ready"

            return (
                "STONIC AI Agent Error: "
                + str(error)
            )


agent_team = StonicAgentTeam()
