from uipath_langchain.chat.models import UiPathAzureChatOpenAI
from dotenv import load_dotenv

load_dotenv()


def main():
    llm = UiPathAzureChatOpenAI(
        model="gpt-4o-mini",
    )


if __name__ == "__main__":
    main()
