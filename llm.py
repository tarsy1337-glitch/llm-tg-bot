import requests, json

class MyLLM:

    def __init__(self, ai_token, completion_url, initial_messages=None):
        self._token = ai_token
        self._completion_url = completion_url
        self._messages = [
            {
                "role": "system",
                "content": "Ты отвечаешь коротко, дружелюбно",
            },
            *(initial_messages or [])
        ]

    def _send_request(self, messages, tools = None):
        resp = requests.post(
            self._completion_url,
            headers={
                "Authorization": f"Bearer {self._token}"
            },
            json={
                "model": "glm-5.3-flash",
                "messages": messages,
                "tools": tools or [],
                "temperature": 0
            }
        )
        resp.raise_for_status()
        return resp.json()

    def send_message(self, text):
        self._messages.append(
            {
                "role": "user",
                "content": text,
            }
        )

        for _ in range(100):
            data = self._send_request(self._messages)
            if len(data["choices"]) < 1:
                return None

            choice = data["choices"][0]
            message = choice["message"]

            self._messages.append(message)

            # if message["content"]:
            #     return message["content"]

            if choice["finish_reason"] == "stop":
                break

            if choice["finish_reason"] == "tool_calls":
                break
            else:
                print("ЧТО-ТО НЕ ТАК", data)
                break

            return message

    