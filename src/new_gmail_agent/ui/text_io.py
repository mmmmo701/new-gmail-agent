from new_gmail_agent.ui.ui import UI

class TextIO(UI):
    def display_msg(self, message: str):
        print(message)

    def display_err(self, error: str):
        print(f"Error: {error}")

    def prompt_input(self, prompt: str) -> str:
        return input(prompt)

    def prompt_choice(self, prompt: str, choices: list[str]) -> int:
        print(prompt)
        for i, choice in enumerate(choices):
            print(f"{i + 1}: {choice}")
        
        while True:
            try:
                selection = int(input("Enter the number of your choice: "))
                if 1 <= selection <= len(choices):
                    return selection - 1
                else:
                    print(f"Please enter a number between 1 and {len(choices)}.")
            except ValueError:
                print("Invalid input. Please enter a number.")