from core.brain import ShreeBrain
from core.config import APP_NAME, VERSION


def main():

    print("=" * 45)
    print(f"             {APP_NAME}")
    print(f"              v{VERSION}")
    print("       Personal Intelligent Assistant")
    print("=" * 45)

    shree = ShreeBrain()

    while True:

        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            response = shree.respond(user_input)

            print(f"SHREE: {response}")

            if "going offline" in response:
                break

        except KeyboardInterrupt:
            print("\nSHREE: Goodbye.")
            break

        except Exception as error:
            print(f"SHREE: System error: {error}")


if __name__ == "__main__":
    main()
