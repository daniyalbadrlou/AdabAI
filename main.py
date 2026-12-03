import argparse
import json

from core.analyzer import AdabAIAnalyzer, AnalyzerError


def print_result(result):

    print("\n" + "=" * 50)
    print("                 AdabAI")
    print("=" * 50)

    print("\nOriginal:")
    print(result.original_text)

    print("\nCleaned:")
    print(result.cleaned_text)

    print("\nModified:", result.was_modified)

    if result.detected_items:

        print("\nDetected Items:")

        for index, item in enumerate(
            result.detected_items, start=1
        ):
            print(f"\n[{index}]")
            print("Original:", item.original)
            print("Replacement:", item.replacement)
            print("Category:", item.category)
            print("Reason:", item.reason)

    else:
        print("\nNo offensive language detected.")

    print("\n" + "=" * 50)


def main():

    parser = argparse.ArgumentParser(
        description="AdabAI - Context-aware Persian text sanitization"
    )

    parser.add_argument(
        "text",
        nargs="?",
        help="Text to analyze"
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Return JSON output"
    )

    args = parser.parse_args()

    text = args.text

    if not text:
        print("AdabAI - Enter your text below:")
        text = input("> ")

    try:

        analyzer = AdabAIAnalyzer()
        result = analyzer.analyze(text)

        if args.json:

            print(
                json.dumps(
                    result.model_dump(),
                    ensure_ascii=False,
                    indent=4
                )
            )

        else:
            print_result(result)

    except AnalyzerError as error:

        print(f"\n[AdabAI Error] {error}")

    except KeyboardInterrupt:

        print("\nOperation cancelled.")

    except Exception as error:

        print(
            f"\n[Unexpected Error] "
            f"{type(error).__name__}: {error}"
        )
if __name__ == "__main__":
    main()