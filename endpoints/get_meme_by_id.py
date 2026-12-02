import requests
import allure
from endpoints.meme_endpoint import MemeEndpoint


class GetMeme(MemeEndpoint):

    @allure.step('Get meme by ID')
    def get_meme(self, token, meme_id):
        self.response = requests.get(
            f'{self.url}/meme/{meme_id}',
            headers=self.get_headers(token),
            timeout=self.timeout
        )

        self.parse_response_json()
