import yaml
import os
import time

from dotenv import load_dotenv

from src.providers.groq_provider import GroqProvider
from src.providers.openai_provider import OpenAIProvider
from src.utils.token_counter import count_tokens
from src.utils.cost_calculator import calculate_cost
from src.logger import log_usage

load_dotenv()

MAX_PROMPT_TOKENS = 50  # Prompt optimization threshold


def load_providers():
    with open("providers.yaml", "r") as f:
        config = yaml.safe_load(f)

    provider_instances = []

    for p in config["providers"]:
        api_key = os.getenv(f"{p['name'].upper()}_API_KEY")

        if p["name"] == "groq":
            provider_instances.append(
                GroqProvider(
                    name=p["name"],
                    model=p["model"],
                    api_key=api_key,
                    cost_per_1k_tokens=p["cost_per_1k_tokens"],
                    timeout=p["timeout"],
                )
            )

        elif p["name"] == "openai":
            provider_instances.append(
                OpenAIProvider(
                    name=p["name"],
                    model=p["model"],
                    api_key=api_key,
                    cost_per_1k_tokens=p["cost_per_1k_tokens"],
                    timeout=p["timeout"],
                )
            )

    # Sort providers by cost (cheapest first)
    provider_instances.sort(key=lambda x: x.cost_per_1k)

    return provider_instances


async def route_request(prompt: str):
    providers = load_providers()

    # -------- Prompt Optimization --------
    prompt_tokens = count_tokens(prompt)
    trimmed = False

    if prompt_tokens > MAX_PROMPT_TOKENS:
        prompt = prompt[:2000]  # Simple character trim
        trimmed = True

    # -------- Routing Logic --------
    for provider in providers:
        start_time = time.time()

        try:
            response_text, response_tokens = await provider.generate(prompt)

            latency = round(time.time() - start_time, 3)

            # If provider does not return token count, estimate
            if response_tokens is None:
                total_tokens = count_tokens(prompt + response_text)
            else:
                total_tokens = response_tokens

            cost = calculate_cost(total_tokens, provider.cost_per_1k)

            # Log success
            log_usage({
                "provider": provider.name,
                "prompt": prompt[:200],
                "tokens": total_tokens,
                "cost": cost,
                "timeTaken": latency,
                "status": "success",
                "prompt_trimmed": trimmed
            })

            return {
                "modelUsed": provider.name,
                "tokens": total_tokens,
                "cost": cost,
                "response": response_text,
                "promptOptimized": trimmed
            }

        except Exception as e:
            latency = round(time.time() - start_time, 3)

            # Log failure
            log_usage({
                "provider": provider.name,
                "prompt": prompt[:200],
                "status": "failed",
                "error": str(e),
                "timeTaken": latency,
                "prompt_trimmed": trimmed
            })

            continue  # Fallback to next provider

    # If all providers fail
    return {
        "error": "All providers failed"
    }
