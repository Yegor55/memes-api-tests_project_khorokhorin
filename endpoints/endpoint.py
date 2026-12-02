import allure
import requests


class Endpoint:
    url = 'http://memesapi.course.qa-practice.com'
    timeout = 10

    def __init__(self):
        self.response = None
        self.response_json = None

    @staticmethod
    def get_headers(token):
        if token is None:
            return {}
        return {'Authorization': token}

    def parse_response_json(self):
        try:
            self.response_json = self.response.json()
        except requests.exceptions.JSONDecodeError:
            self.response_json = None

    @allure.step('Check response status code')
    def check_status_code(self, expected_code):
        assert self.response.status_code == expected_code, (
            f'Expected {expected_code}, '
            f'but got {self.response.status_code}'
        )

    @allure.step('Check response contains expected text')
    def check_response_text(self, expected_text):
        assert expected_text in self.response.text, (
            f'Expected text "{expected_text}" '
            f'not found in response: {self.response.text}'
        )
