import allure
from endpoints.get_memes import GetMemes


@allure.epic('Memes API')
@allure.feature('Memes CRUD')
@allure.story('Get memes')
@allure.title('Get all memes with a valid token')
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_memes(auth_token):
    memes = GetMemes()
    memes.get_all_memes(auth_token)
    memes.check_status_code(200)
    memes.check_memes_structure()
    memes.check_meme_fields()
