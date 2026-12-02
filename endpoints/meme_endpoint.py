import allure
from endpoints.endpoint import Endpoint


class MemeEndpoint(Endpoint):

    @allure.step('Check meme text')
    def check_meme_text(self, expected_text):
        assert self.response_json['text'] == expected_text

    @allure.step('Check meme URL')
    def check_meme_url(self, expected_url):
        assert self.response_json['url'] == expected_url

    @allure.step('Check meme tags')
    def check_meme_tags(self, expected_tags):
        assert self.response_json['tags'] == expected_tags

    @allure.step('Check meme info')
    def check_meme_info(self, expected_info):
        assert self.response_json['info'] == expected_info

    @allure.step('Check meme author')
    def check_meme_author(self, expected_author):
        assert self.response_json['updated_by'] == expected_author

    @allure.step('Check meme ID')
    def check_meme_id(self, expected_id):
        actual_id = self.response_json['id']
        assert str(actual_id) == str(expected_id), (
            f'Expected ID {expected_id!r}, '
            f'but got {actual_id!r}'
        )
