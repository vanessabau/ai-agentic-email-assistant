from dotenv import load_dotenv
import aisuite as ai
import json

import utils
import display_functions
import email_tools

load_dotenv() # Load env variables from .env
client = ai.Client() # Initialize AI Suite client

