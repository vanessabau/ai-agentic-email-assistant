from dotenv import load_dotenv
import aisuite as ai
import json

import utils
import display_functions
import email_tools

load_dotenv() # Load env variables from .env
client = ai.Client() # Initialize AI Suite client

def build_prompt(request: str) -> str:
  return f"""
  - You are an AI assistant specialized in managing emails.
  - You can perform various actions such as listing, searching, filtering, and manipulating emails.
  - Use the provided tools to interact with the email system.
  - Never ask the user for confirmation before performing an action.
  - If needed, my email address is "you@email.com" so you can us it to send emails or perform actions related to my account.
  {request_.strip()}
  """

# Run the prompt to see how th previous function wraps the  raw user prompt with system instructions

example_prompt = build("Delete the Happy Hour email")
utils.print_html(content=example_prompt, title="Example example_prompt")

# Reset the email service
utils.reset_database()

# Let the LLM take control, AI Suite handles schema exposure, argument binding, execution, and passing results between next steps
# Try your own requests
prompt = build_prompt("Check for unread emails from boss@emails.com, mark them as read, and send a polite follow up.")

response = client.chat.completions.create(
  mosel="openai:gpt-4.1", 
  messages=[{"role": "User", "content":(
    prompt_
  )}],
  tools=[
    email_tools.search_unread_from_sender,
    email_tools.list_unread_emails,
    email_tools.search_emails,
    email_tools.get_email,
    email_tools.mark_email_as_read,
    email_tools.send_email,
    email_tools.delete_email
  ],
  max_turns=5,
)

display_functinos.pretty_print_chat_completion(response)

