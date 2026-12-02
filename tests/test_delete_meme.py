import allure
from endpoints.delete_meme import DeleteMeme
from endpoints.get_meme_by_id import GetMeme


pytestmark = [
    allure.epic('Memes API'),
    allure.feature('Memes CRUD'),
    allure.story('Delete meme')
]


@allure.title('Delete an existing meme')
@allure.severity(allure.severity_level.CRITICAL)
def test_delete_meme(auth_token, new_meme):
    meme_id, body = new_meme
    meme = DeleteMeme()

    meme.delete_meme(auth_token, meme_id)

    meme.check_status_code(200)
    meme.check_deletion_message(meme_id)

    get_meme = GetMeme()
    get_meme.get_meme(auth_token, meme_id)

    get_meme.check_status_code(404)
    get_meme.check_response_text('Not Found')


@allure.title('Delete an already deleted meme')
@allure.severity(allure.severity_level.NORMAL)
def test_delete_nonexistent_meme(auth_token, new_meme):
    meme_id, body = new_meme
    meme = DeleteMeme()

    meme.delete_meme(auth_token, meme_id)
    meme.check_status_code(200)

    meme.delete_meme(auth_token, meme_id)
    meme.check_status_code(404)
