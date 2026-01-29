from locust import FastHttpUser, task, between


class MyEventsUser(FastHttpUser):
    wait_time = between(1, 2)
    endpoint = "/my-events"
    params = {"user": "locust_user"}

    @task
    def view_my_events(self):
        with self.client.get(self.endpoint, params=self.params, name="/my-events", catch_response=True) as resp:
            if resp.status_code != 200:
                resp.failure(f"unexpected status: {resp.status_code}")
