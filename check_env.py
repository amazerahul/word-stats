import os
from dotenv import load_dotenv

load_dotenv()

if os.getenv("DUMMY_KEY"):
    print("DUMMMY KEY found")
else:
    print("DUMMY_KEY not found")