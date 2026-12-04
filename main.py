import json
import logging

from pathlib import Path

from regions import REGIONS
from sources import SOURCES

from analyzer import create_analyzer


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_evidence():

    file_path = Path("data/sample_data.json")

    if not file_path.exists():

        raise FileNotFoundError(
            "Evidence file not found"
        )

    with file_path.open("r", encoding="utf-8") as file:

        return json.load(file)


def generate_report():

    try:

        logging.info("Starting Sankranthi analysis")

        evidence = load_evidence()

        chain = create_analyzer()

        response = chain.invoke({

            "regions": json.dumps(
                REGIONS,
                ensure_ascii=False
            ),

            "sources": json.dumps(
                SOURCES,
                ensure_ascii=False
            ),

            "evidence": json.dumps(
                evidence,
                ensure_ascii=False
            ),

            "period": "January 2027"

        })

        output_directory = Path("output")

        output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        output_file = (
            output_directory /
            "sentiment_report.json"
        )

        with output_file.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                response.model_dump(),
                file,
                indent=4,
                ensure_ascii=False
            )

        logging.info("Report generated successfully")

        print(json.dumps(
            response.model_dump(),
            indent=4,
            ensure_ascii=False
        ))

    except FileNotFoundError as e:

        logging.error(str(e))

    except Exception:

        logging.exception(
            "Failed to generate sentiment report"
        )


if __name__ == "__main__":

    generate_report()