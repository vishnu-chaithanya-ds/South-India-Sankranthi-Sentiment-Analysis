from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import ChatPromptTemplate

from config import GOOGLE_API_KEY, GEMINI_MODEL

from schemas import FinalReport

from prompts import SYSTEM_PROMPT


def create_analyzer():

    try:

        llm = ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=GOOGLE_API_KEY
        )

        structured_llm = llm.with_structured_output(
            FinalReport,
            method="json_schema"
        )

        prompt = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT),
            (
                "human",
                """
                Analyze the following information.

                Region Information:
                {regions}

                Available Sources:
                {sources}

                Collected Evidence:
                {evidence}

                Analysis Period:
                {period}

                Generate the consolidated report.
                """
            )
        ])

        chain = prompt | structured_llm

        return chain

    except Exception as e:

        raise RuntimeError(
            f"Analyzer initialization failed: {e}"
        )