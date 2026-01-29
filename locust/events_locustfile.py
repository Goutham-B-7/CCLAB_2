from locust import FastHttpUser, task, between


class EventsUser(FastHttpUser):
    wait_time = between(1, 2)
    # reuse endpoint and params to avoid repeated string concatenation
    endpoint = "/events"
    params = {"user": "locust_user"}

    @task
    def view_events(self):
        # use the `name` argument to group requests in reports and pass params
        self.client.get(self.endpoint, params=self.params, name="/events")
