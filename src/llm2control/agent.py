from anthropic import Anthropic

class ClaudeAgent:
    def __init__(self, api_key):
        self.client = Anthropic(api_key=api_key)

    def get_maneuver_plan(self, user_prompt):
        """Calls Claude to get MPC weights and timing."""
        response = self.client.messages.create(
            model="claude-3-5-sonnet-20240620",
            max_tokens=1024,
            tools=[{
                "name": "translation_skill",
                "description": "Set MPC weights and total simulation time for a maneuver.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "target": {"type": "array", "items": {"type": "number"}, "description": "[x, y, z]"},
                        "weights": {
                            "type": "object",
                            "properties": {
                                "Q": {"type": "array", "items" :{"type": "number"}, "description": "Position weight"},
                                "R": {"type": "array", "items" :{"type": "number"}, "description": "Control effort weight"}
                            }
                        },
                        "sim_time": {"type": "number", "description": "Total time in seconds to run this maneuver"}
                    },
                    "required": ["target", "weights", "sim_time"]
                }
            }],
            tool_choice={"type": "tool", "name": "translation_skill"},
            messages=[{"role": "user", "content": user_prompt}]
        )
        # Returns the raw tool input (JSON)
        return response.content[0].input
    

if __name__ == "__main__":
    pass