class ModelBasedReflexAgent:
    def __init__(self, desired_temperature):
        self.desired_temperature = desired_temperature
        self.previous_action = None   
    def perceive(self, current_temperature):
        return current_temperature
    def act(self, current_temperature):
        if current_temperature < self.desired_temperature:
            action = "Turn on heater"
        else:
            action = "Turn off heater"
        if action == self.previous_action:
            return f"No action needed (Heater already {'ON' if 'on' in action else 'OFF'})"
        self.previous_action = action
        return action
rooms = {
    "Living Room": 18,
    "Bedroom": 22,
    "Kitchen": 20,
    "Bathroom": 24
}
desired_temperature = 22
agent = ModelBasedReflexAgent(desired_temperature)
for room, temperature in rooms.items():
    action = agent.act(temperature)
    print(f"{room}: Current temperature = {temperature}°C. {action}.")
