"""APIs, JSON, requests, asyncio, and httpx.

Install dependencies from the project root first:
    python -m pip install -r requirements.txt

Run from the project root:
    python lessons/05_apis_json_async.py

The examples request public sample posts from JSONPlaceholder.
"""

import asyncio
import json

import httpx
import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"


def requests_example():
    """Synchronous HTTP request: code waits for response before continuing."""
    print("=== requests: aik post ===")
    try:
        response = requests.get(f"{API_URL}/1", timeout=10)
        response.raise_for_status()  # 4xx/5xx response par exception raise hoti hai.
        post = response.json()  # JSON response ko Python dictionary banata hai.
        print("Title:", post["title"])
        print("Body:", post["body"][:80], "...")

        # Python dict ko JSON text banana (serialization).
        json_text = json.dumps(post, indent=2)
        print("JSON text ka chhota hissa:", json_text[:100], "...")
    except requests.RequestException as error:
        print("Request mein masla:", error)
    except (ValueError, KeyError) as error:
        print("JSON/data samajhne mein masla:", error)


async def fetch_post(client, post_id):
    """Async request: await response aane tak doosra kaam ho sakta hai."""
    response = await client.get(f"{API_URL}/{post_id}")
    response.raise_for_status()
    return response.json()


async def httpx_async_example():
    """Multiple HTTP requests concurrently bhejna with asyncio + httpx."""
    print("\n=== asyncio + httpx: kai posts ===")
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            # gather teen requests ko concurrency mein chalata hai.
            posts = await asyncio.gather(
                fetch_post(client, 1),
                fetch_post(client, 2),
                fetch_post(client, 3),
            )

        for post in posts:
            print(f"{post['id']}: {post['title']}")
    except (httpx.HTTPError, KeyError, ValueError) as error:
        print("Async request/data mein masla:", error)


async def main():
    # Synchronous function async main ke andar bhi chal sakta hai,
    # magar yeh khud asynchronous nahi hota.
    requests_example()
    await httpx_async_example()


if __name__ == "__main__":
    asyncio.run(main())
