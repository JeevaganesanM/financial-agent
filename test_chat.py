import requests

# Define the server URL
url = "http://127.0.0.1:8000/chat"

# Function to send a message and get a response
def send_message(message):
    payload = {"message": message}
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json().get("response", "No response received.")
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

# Example usage
if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Chatbot: Goodbye!")
            break
        bot_response = send_message(user_input)
        print(f"Bot: {bot_response}")