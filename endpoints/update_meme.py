import requests
import allure
from endpoints.meme_endpoint import MemeEndpoint


class UpdateMeme(MemeEndpoint):

    @allure.step('Update meme by ID')
    def update_meme(self, token, meme_id, body):
        self.response = requests.put(
            f'{self.url}/meme/{meme_id}',
            headers=self.get_headers(token),
            json=body,
            timeout=self.timeout
        )

        self.parse_response_json()
