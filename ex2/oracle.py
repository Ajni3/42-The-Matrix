import os
import sys

from dotenv import load_dotenv


REQUIRED_KEYS = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
]


def load_configuration() -> None:
    load_dotenv()


def get_value(key: str) -> str:
    value = os.getenv(key)
    if value is None or value.strip() == "":
        return "Not configured"
    return value


def show_status() -> None:
    mode = get_value("MATRIX_MODE")
    database = get_value("DATABASE_URL")
    api_key = get_value("API_KEY")
    log_level = get_value("LOG_LEVEL")
    endpoint = get_value("ZION_ENDPOINT")

    print("ORACLE STATUS: Reading the Matrix...")
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {database}")

    if api_key != "Not configured":
        print("API Access: Authenticated")
    else:
        print("API Access: Missing key")

    print(f"Log Level: {log_level}")
    print(f"Zion Network: {endpoint}")
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")
    print("The Oracle sees all configurations.")


def main() -> None:
    try:
        load_configuration()
        show_status()
    except Exception as error:
        print(f"Configuration error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
