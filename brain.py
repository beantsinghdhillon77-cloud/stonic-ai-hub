
import os
import json
import urllib.request
import urllib.error


class StonicBrain:
    def __init__(self):
        self.name = "STONIC AI"
        self.status = "Ready"
        self.mode = "auto"
        self.provider = "groq"

    def get_status(self):
        return {
            "assistant": self.name,
            "status": self.status,
            "mode": self.mode,
            "provider": self.provider,
            "message": "Stonic Multi-Brain System is ready!"
        }
    def check_connection(self, provider="groq"):
        if provider == "groq":
            api_key = os.getenv("GROQ_API_KEY")
            url = "https://api.groq.com/openai/v1/models"
        elif provider == "openrouter":
            api_key = os.getenv("OPENROUTER_API_KEY")
            url = "https://openrouter.ai/api/v1/models"
        else:
            return {"connected": False, "message": "Unknown provider"}

        if not api_key:
            return {"connected": False, "message": "API Key not configured"}

        request = urllib.request.Request(
            url,
            headers={
                "Authorization": "Bearer " + api_key,
                "User-Agent": "StonicAI/1.0"
            }
        )

        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                return {
                    "connected": response.status == 200,
                    "message": provider.upper() + " Connected"
                }
        except urllib.error.HTTPError as error:
            return {"connected": False, "message": "API Error: " + str(error.code)}
        except Exception:
            return {"connected": False, "message": "Connection unavailable"}

    def set_mode(self, mode="auto", provider="groq"):
        if mode in ("auto", "manual"):
            self.mode = mode

        if provider in ("groq", "openrouter"):
            self.provider = provider

    def offline_response(self, message):
        return (
            "STONIC AI Offline Mode:\n"
            "अभी Online AI उपलब्ध नहीं है। "
            "कृपया इंटरनेट या API configuration जाँचें।\n\n"
            "आपका संदेश: " + message
        )

    def ask_provider(self, message, provider):
        if provider == "groq":
            api_key = os.getenv("GROQ_API_KEY")
            url = "https://api.groq.com/openai/v1/chat/completions"
            model = os.getenv(
                "GROQ_MODEL",
                "llama-3.3-70b-versatile"
            )

        elif provider == "openrouter":
            api_key = os.getenv("OPENROUTER_API_KEY")
            url = "https://openrouter.ai/api/v1/chat/completions"
            model = os.getenv(
                "OPENROUTER_MODEL",
                "openai/gpt-oss-20b:free"
            )

        else:
            return None

        if not api_key:
            return None

        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are STONIC AI, a helpful assistant. "
                        "Reply in the language used by the user."
                    )
                },
                {"role": "user", "content": message}
            ],
            "temperature": 0.7
        }

        data = json.dumps(payload).encode("utf-8")

        request = urllib.request.Request(
            url,
            data=data,
            headers={
    "Authorization": "Bearer " + api_key,
    "Content-Type": "application/json",
    "User-Agent": "StonicAI/1.0"
},
            method="POST"
        )

        with urllib.request.urlopen(request, timeout=25) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["choices"][0]["message"]["content"].strip()

    def respond(self, message, mode=None, provider=None):
        message = message.strip()

        if not message:
            return "सर, कृपया अपना संदेश लिखिए।"

        selected_mode = mode or self.mode
        selected_provider = provider or self.provider

        if selected_mode == "manual":
            providers = [selected_provider]
        else:
            providers = ["groq", "openrouter"]

        for current_provider in providers:
            try:
                answer = self.ask_provider(message, current_provider)
                if answer:
                    self.status = "Online - " + current_provider
                    return answer
            except Exception:
                continue

        self.status = "Offline"
        return self.offline_response(message)


brain = StonicBrain()
