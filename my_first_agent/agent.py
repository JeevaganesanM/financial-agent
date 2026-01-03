from google.adk.agents.llm_agent import Agent

def get_exchange_rate(from_currency: str, to_currency: str) -> dict:
    """Returns a mocked exchange rate between two currencies.

    Args:
        from_currency (str): The source currency code (e.g., 'USD').
        to_currency (str): The target currency code (e.g., 'EUR').

    Returns:
        dict: status and result or error msg.
    """
    # Mocked rates (in real use, you'd call an API like ExchangeRate-API or Alpha Vantage)
    mock_rates = {
        # Major USD pairs
        ("USD", "EUR"): 0.93,
        ("USD", "JPY"): 148.50,
        ("USD", "GBP"): 0.79,
        ("USD", "CHF"): 0.88,
        ("USD", "CAD"): 1.37,
        ("USD", "AUD"): 1.52,
        ("USD", "NZD"): 1.65,
        ("USD", "CNY"): 7.25,
        ("USD", "INR"): 83.10,
        ("USD", "MXN"): 17.40,
        ("USD", "BRL"): 5.10,
        ("USD", "ZAR"): 18.70,
        ("USD", "SGD"): 1.35,
        ("USD", "HKD"): 7.82,
        ("USD", "KRW"): 1340.00,

        # EUR pairs
        ("EUR", "USD"): 1.075,
        ("EUR", "GBP"): 0.85,
        ("EUR", "JPY"): 159.50,
        ("EUR", "CHF"): 0.95,
        ("EUR", "CAD"): 1.47,
        ("EUR", "AUD"): 1.63,

        # GBP pairs
        ("GBP", "USD"): 1.27,
        ("GBP", "EUR"): 1.18,
        ("GBP", "JPY"): 187.60,
        ("GBP", "CAD"): 1.73,

        # Cross pairs
        ("CAD", "USD"): 0.73,
        ("AUD", "USD"): 0.66,
        ("CHF", "USD"): 1.14,
        ("JPY", "USD"): 0.00673,  # ≈ 1 / 148.50
        ("INR", "USD"): 0.01203,  # ≈ 1 / 83.10
    }

    key = (from_currency.upper(), to_currency.upper())
    if key in mock_rates:
        rate = mock_rates[key]
        return {
            "status": "success",
            "report": f"1 {from_currency.upper()} = {rate} {to_currency.upper()}",
        }
    else:
        return {
            "status": "error",
            "error_message": f"Exchange rate from {from_currency} to {to_currency} is not available.",
        }


# Create the root agent and register the tool
root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge. Use the provided tools when asked about currency exchange rates.',
    tools=[get_exchange_rate],  # Register the function as a tool
)