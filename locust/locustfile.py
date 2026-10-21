import re
import random

from faker import Faker
from locust import HttpUser, TaskSet, SequentialTaskSet, task, between

fake = Faker("ru_RU")
USERNAME = "vera"
PASSWORD = "12345678"
PRODUCT_IDS = [1, 2, 3]

def get_csrf_token(html):
    match = re.search(
        r"<input\b[^>]*name=['\"]csrfmiddlewaretoken['\"][^>]*>",
        html,
        re.IGNORECASE
    )
    if match:
        token = re.search(
            r"value=['\"]([^'\"]+)['\"]",
            match.group(0),
            re.IGNORECASE
        )
        if token:
            return token.group(1)

    return None

class ZooStoreTasks(TaskSet):
    @task(3)
    def brands_api(self):
        self.client.get(
            "/api/brands/",
            name="GET /api/brands/"
        )

    @task(2)
    def product_catalog(self):
        self.client.get(
            "/products/",
            name="GET /products/"
        )

    @task(2)
    def search_products(self):
        self.client.get(
            "/products/",
            params={"q": fake.word()},
            name="GET /products/?q=[random]"
        )

    @task(1)
    def product_detail(self):
        product_id = random.choice(PRODUCT_IDS)
        self.client.get(
            f"/products/{product_id}/",
            name="GET /products/[id]/"
        )

    @task(1)
    def add_product_to_basket(self):
        product_id = random.choice(PRODUCT_IDS)

        page = self.client.get(
            f"/products/{product_id}/",
            name="GET /products/[id]/ (before basket)"
        )

        token = self.client.cookies.get("csrftoken")
        if not token:
            token = get_csrf_token(page.text)

        headers = {}
        if token:
            headers["X-CSRFToken"] = token

        self.client.post(
            f"/basket/add/{product_id}/",
            data={
                "count": random.randint(1, 2),
                "reload": ""
            },
            headers=headers,
            name="POST /basket/add/[id]/",
            allow_redirects=False
        )

class BrowseSequence(SequentialTaskSet):
    @task
    def home_page(self):
        self.client.get("/", name="GET /")

    @task
    def catalog_page(self):
        self.client.get(
            "/products/",
            name="GET / (sequence: catalog)"
        )

    @task
    def brands_page(self):
        self.client.get("/brands/", name="GET /brands/")

class ZooStoreUser(HttpUser):
    wait_time = between(1, 3)
    tasks = [ZooStoreTasks, BrowseSequence]

    def on_start(self):
        page = self.client.get(
            "/login/",
            name="GET /login/"
        )

        token = self.client.cookies.get("csrftoken")
        if not token:
            token = get_csrf_token(page.text)

        data = {
            "username": USERNAME,
            "password": PASSWORD
        }

        if token:
            data["csrfmiddlewaretoken"] = token

        with self.client.post(
            "/login/",
            data=data,
            name="POST /login/",
            catch_response=True,
            allow_redirects=False
        ) as response:

            location = response.headers.get("Location", "")

            if (
                response.status_code in (301, 302, 303)
                and "/login/" not in location
            ):
                response.success()
            else:
                response.failure(
                    f"Вход не подтверждён HTTP {response.status_code}; "
                    f"Location={location!r}"
                )