import os

from dotenv import load_dotenv

# to load the environment variables into our project.
load_dotenv()


def main():
    print("Hello World!")
    print(os.getenv("OPENAI_API_KEY"))
    print(os.getenv("GOOGLE_API_KEY"))


if __name__ == "__main__":
    main()
