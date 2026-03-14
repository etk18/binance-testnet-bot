# Binance Futures Testnet Trading Bot

A lightweight, modular Python CLI application for executing trades on the Binance Futures Testnet (USDT-M). This bot provides a clean interface for placing Market, Limit, and Stop-Limit orders, featuring an interactive terminal menu, built-in input validation, and comprehensive logging.

## Project Structure
This project is structured to separate API communication, order execution logic, input validation, and the command-line interface:

* `bot/client.py`: Handles authentication and connection to the Binance Testnet.
* `bot/orders.py`: Contains the core logic for constructing and executing trades.
* `bot/validators.py`: Ensures all user inputs are formatted correctly before hitting the API.
* `bot/cli.py`: The command-line entry point featuring an interactive prompt and argument parsing.
* `bot/logging_config.py`: Standardized logging configuration for terminal output and file storage.

## Setup Instructions

1.  **Clone the repository:**
    ```bash
    git clone <your-github-repo-url>
    cd trading_bot
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables:**
    The application securely reads your Binance Testnet API credentials from your environment. You must set these before running the bot.
    
    *On macOS/Linux:*
    ```bash
    export BINANCE_TESTNET_KEY="your_testnet_api_key_here"
    export BINANCE_TESTNET_SECRET="your_testnet_secret_key_here"
    ```
    *On Windows (Command Prompt):*
    ```cmd
    set BINANCE_TESTNET_KEY="your_testnet_api_key_here"
    set BINANCE_TESTNET_SECRET="your_testnet_secret_key_here"
    ```

## How to Run (Examples)

You can run the bot in either Interactive Mode or CLI Argument Mode. All API interactions and errors are automatically logged to `trading_bot.log` in the root directory.

### 1. Interactive Menu Mode (Recommended)
Simply run the module without any arguments to trigger the interactive terminal prompts:
```bash
python -m bot.cli