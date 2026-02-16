import os
from utils.file_reader import read_file
from utils.classifier import classify_document
from utils.report_generator import generate_pdf_report
from utils.logger import setup_logger
from datetime import datetime

logger = setup_logger()

INPUT_FOLDER = "input_documents"
SUMMARY_FOLDER = "output/summaries"
CATEGORY_FOLDER = "output/categories"
REPORT_FOLDER = "output/reports"

os.makedirs(SUMMARY_FOLDER, exist_ok=True)
os.makedirs(CATEGORY_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)

def process_documents():
    for file_name in os.listdir(INPUT_FOLDER):
        file_path = os.path.join(INPUT_FOLDER, file_name)
        try:
            text = read_file(file_path)

            category = classify_document(text)

            words = text.split()
            word_count = len(words)
            char_count = len(text)

            summary = " ".join(words[:80])

            summary_file = os.path.join(SUMMARY_FOLDER, file_name + "_summary.txt")
            with open(summary_file, "w", encoding="utf-8") as f:
                f.write(summary)

            category_file = os.path.join(CATEGORY_FOLDER, file_name + "_category.txt")
            with open(category_file, "w") as f:
                f.write(category)

            pdf_path = os.path.join(REPORT_FOLDER, file_name + ".pdf")
            generate_pdf_report(
                pdf_path,
                file_name,
                category,
                summary,
                word_count,
                char_count
            )

            logger.info(f"{file_name} | {category} | SUCCESS")

        except Exception as e:
            logger.error(f"{file_name} | ERROR | {str(e)}")

if __name__ == "__main__":
    process_documents()
