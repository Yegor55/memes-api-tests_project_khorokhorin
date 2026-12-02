import allure
import requests

from endpoints.endpoint import Endpoint


class DeleteMeme(Endpoint):
    @allure.step('Delete meme')
    def delete_meme(self, token, meme_id):
        self.response = requests.delete(
            f'{self.url}/meme/{meme_id}',
            headers=self.get_headers(token),
            timeout=self.timeout
        )

    @allure.step('Check successful meme deletion message')
    def check_deletion_message(self, meme_id):
        expected_message = f'Meme with id {meme_id} successfully deleted'

        assert self.response.text == expected_message, (
            f'Expected: {expected_message}, '
            f'but got: {self.response.text}'
        )
