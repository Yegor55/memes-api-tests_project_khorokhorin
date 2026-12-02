import allure
from endpoints.get_meme_by_id import GetMeme


pytestmark = [
    allure.epic('Memes API'),
    allure.feature('Memes CRUD'),
    allure.story('Get memes')
]


@allure.title('Get an existing meme by ID')
@allure.severity(allure.severity_level.CRITICAL)
def test_get_meme_by_id(auth_token, new_meme):
    meme_id, body = new_meme
    meme = GetMeme()

    meme.get_meme(auth_token, meme_id)

    meme.check_status_code(200)
    meme.check_meme_id(meme_id)
    meme.check_meme_text(body['text'])
    meme.check_meme_url(body['url'])
    meme.check_meme_tags(body['tags'])
    meme.check_meme_info(body['info'])
    meme.check_meme_author('Egor')


@allure.title('Get a nonexistent meme by ID')
@allure.severity(allure.severity_level.NORMAL)
def test_get_nonexistent_meme(auth_token, deleted_meme_id):
    meme = GetMeme()

    meme.get_meme(auth_token, deleted_meme_id)

    meme.check_status_code(404)
    meme.check_response_text('Not Found')
