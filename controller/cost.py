def estimate_monthly_cost(
    requests: int,
    input_tokens: int,
    output_tokens: int,
    request_cost: float = 0.0002,
    input_token_cost_per_million: float = 2.50,
    output_token_cost_per_million: float = 10.00,
) -> float:
    return round(
        requests * request_cost
        + (input_tokens / 1_000_000) * input_token_cost_per_million
        + (output_tokens / 1_000_000) * output_token_cost_per_million,
        4,
    )
