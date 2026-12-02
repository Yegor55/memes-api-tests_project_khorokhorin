import requests
import allure

from endpoints.endpoint import Endpoint


class GetMemes(Endpoint):

    @allure.step('Get all memes')
    def get_all_memes(self, token):
        self.response = requests.get(
            f'{self.url}/meme',
            headers=self.get_headers(token),
            timeout=self.timeout
        )
        self.parse_response_json()

    @allure.step('Check memes response structure')
    def check_memes_structure(self):
        assert isinstance(self.response_json, dict)
        assert 'data' in self.response_json
        assert isinstance(self.response_json['data'], list)

    @allure.step('Check meme fields')
    def check_meme_fields(self):
        required_fields = [
            'id',
            'text',
            'url',
            'tags',
            'info',
            'updated_by'
        ]

        for meme in self.response_json['data']:
            assert isinstance(meme, dict)

            for field in required_fields:
                assert field in meme, (
                    f'Missing field "{field}" in meme: {meme}'
                )
