
import pickle

# Function to store user history
def store_user_history(username, image, caption):
    history = load_user_history()
    user_history = history.get(username, [])
    user_history.append({"image": image, "caption": caption})
    history[username] = user_history
    save_user_history(history)

# Function to load user history
def load_user_history():
    try:
        with open("user_history.pkl", "rb") as f:
            history = pickle.load(f)
    except (FileNotFoundError, EOFError):
        history = {}
    return history

# Function to save user history
def save_user_history(history):
    with open("user_history.pkl", "wb") as f:
        pickle.dump(history, f)