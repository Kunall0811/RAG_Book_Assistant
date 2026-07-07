# (clean version of your original)

from dotenv import load_dotenv
from src.database import create_vector_database

load_dotenv()

file_path = "document loaders/deeplearning.pdf"

create_vector_database(file_path)

print("Vector database created successfully!")