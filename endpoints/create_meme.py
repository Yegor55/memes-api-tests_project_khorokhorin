import requests
import allure
from endpoints.meme_endpoint import MemeEndpoint


class CreateMeme(MemeEndpoint):

    @allure.step('Create a new meme')
    def create_meme(self, token, body):
        self.response = requests.post(
            f'{self.url}/meme',
            headers=self.get_headers(token),
            json=body,
            timeout=self.timeout
        )

        self.parse_response_json()

    @allure.step('Check created meme ID')
    def check_meme_id_exists(self):
        assert isinstance(self.response_json['id'], int)
        assert self.response_json['id'] > 0
