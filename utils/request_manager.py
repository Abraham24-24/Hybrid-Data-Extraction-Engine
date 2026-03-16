import requests
import time
import random


class RequestManager:

    def __init__(self, retries=3, delay=1, proxy=None):
        self.retries = retries
        self.delay = delay
        self.proxy = proxy

        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
            "Mozilla/5.0 (X11; Linux x86_64)",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)",
            "Mozilla/5.0 (iPad; CPU OS 15_0 like Mac OS X)"
        ]

    def random_headers(self):

        return {
            "User-Agent": random.choice(self.user_agents),
            "Accept-Language": "en-US,en;q=0.9"
        }

    def get(self, url):

        for attempt in range(self.retries):

            try:

                response = requests.get(
                    url,
                    headers=self.random_headers(),
                    timeout=10,
                    proxies={"http": self.proxy, "https": self.proxy} if self.proxy else None
                )

                response.raise_for_status()

                return response

            except Exception as e:

                print(f"Request failed (attempt {attempt+1}): {e}")

                time.sleep(self.delay + random.uniform(1, 3))

        print("All retries failed.")
        return None