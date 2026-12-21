
# =====================================================
# AI TEXT SUMMARIZER
# SkillNexis GenAI Internship - Mini Project 1
# =====================================================

from transformers import pipeline
import csv
import os

# Step 1: Load AI Summarization Model

print("=" * 55)
print("             AI TEXT SUMMARIZER")
print("=" * 55)

print("\nLoading AI model. Please wait...")

summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

print("AI model loaded successfully!")


# Step 2: Summary Generation Function

def summarize_text(text, summary_length="short"):

    if not text or not text.strip():
        return "Error: Please enter some text."

    if len(text) > 10000:
        return "Error: Text is too long. Maximum 10000 characters allowed."

    length_settings = {
        "short": {"min_length": 10, "max_length": 45},
        "medium": {"min_length": 20, "max_length": 80},
        "long": {"min_length": 30, "max_length": 120}
    }

    if summary_length not in length_settings:
        return "Error: Invalid summary length."

    settings = length_settings[summary_length]

    try:
        result = summarizer(
            text,
            min_length=settings["min_length"],
            max_length=settings["max_length"],
            do_sample=False,
            truncation=True
        )

        return result[0]["summary_text"]

    except Exception as error:
        return f"Summary generation failed: {error}"


# Step 3: Save Results to CSV

def save_result(input_text, summary, length):

    output_folder = "outputs"
    os.makedirs(output_folder, exist_ok=True)

    file_path = os.path.join(
        output_folder,
        "summary_results.csv"
    )

    file_exists = os.path.exists(file_path)

    with open(file_path, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Input Text",
                "Summary Length",
                "Generated Summary"
            ])

        writer.writerow([
            input_text,
            length,
            summary
        ])

    print("\nResult saved to:", file_path)


# Step 4: Five Sample Test Examples

test_examples = [
    (
        "Artificial Intelligence",
        "Artificial Intelligence enables computers to perform tasks "
        "that normally require human intelligence. It is used in "
        "healthcare, education, banking and transportation. "
        "AI systems analyze data and recognize patterns."
    ),

    (
        "Machine Learning",
        "Machine Learning is a branch of Artificial Intelligence. "
        "It allows computers to learn from data and improve their "
        "performance. It is used in fraud detection and recommendation systems."
    ),

    (
        "Education",
        "Technology has transformed modern education. Students can "
        "attend online classes and access digital books. Teachers use "
        "technology to explain concepts and monitor student performance."
    ),

    (
        "Environment",
        "Environmental pollution is a major global problem. Air pollution, "
        "water pollution and plastic waste affect human health and wildlife. "
        "Recycling and renewable energy help protect the environment."
    ),

    (
        "Healthcare",
        "Artificial Intelligence supports healthcare professionals. "
        "AI systems help analyze medical images, identify possible diseases "
        "and manage patient information. Doctors remain responsible for "
        "diagnosis and treatment."
    )
]


def run_five_examples():

    print("\n" + "=" * 55)
    print("          FIVE SAMPLE SUMMARIZATION TESTS")
    print("=" * 55)

    for title, text in test_examples:

        print("\nExample:", title)

        summary = summarize_text(text, "short")

        print("Summary:", summary)

        save_result(text, summary, "short")


# Step 5: Main Application Menu

def main():

    while True:

        print("\n" + "=" * 55)
        print("1. Summarize Your Own Text")
        print("2. Run Five Sample Examples")
        print("3. Exit")
        print("=" * 55)

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":

            print("\nEnter your text below:")
            user_text = input("> ")

            print("\nSelect Summary Length:")
            print("1. Short")
            print("2. Medium")
            print("3. Long")

            length_choice = input("Enter choice: ")

            if length_choice == "1":
                length = "short"
            elif length_choice == "2":
                length = "medium"
            elif length_choice == "3":
                length = "long"
            else:
                print("Invalid summary length!")
                continue

            summary = summarize_text(user_text, length)

            print("\n" + "=" * 55)
            print("GENERATED SUMMARY")
            print("=" * 55)
            print(summary)

            if not summary.startswith("Error:"):
                save_result(user_text, summary, length)

        elif choice == "2":

            run_five_examples()

        elif choice == "3":

            print("\nThank you for using AI Text Summarizer!")
            break

        else:

            print("Invalid choice. Please try again.")


# Step 6: Start Application

if __name__ == "__main__":
    main()

