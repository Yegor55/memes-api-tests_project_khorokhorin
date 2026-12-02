import allure
from endpoints.get_memes import GetMemes
from endpoints.get_meme_by_id import GetMeme
from endpoints.create_meme import CreateMeme
from endpoints.update_meme import UpdateMeme
from endpoints.delete_meme import DeleteMeme
from test_data.meme_data import get_meme_data, get_updated_meme_data


pytestmark = [
    allure.epic('Memes API'),
    allure.feature('Access Control')
]


INVALID_TOKEN = 'invalid_token_12345'


@allure.story('Missing authorization')
@allure.title('Get all memes without authorization')
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_memes_without_authorization():
    meme = GetMemes()
    meme.get_all_memes(None)
    meme.check_status_code(401)


@allure.story('Missing authorization')
@allure.title('Get a meme by ID without authorization')
@allure.severity(allure.severity_level.CRITICAL)
def test_get_meme_without_authorization(new_meme):
    meme_id, body = new_meme
    meme = GetMeme()
    meme.get_meme(None, meme_id)
    meme.check_status_code(401)


@allure.story('Missing authorization')
@allure.title('Create a meme without authorization')
@allure.severity(allure.severity_level.CRITICAL)
def test_create_meme_without_authorization(meme_cleanup):
    meme = CreateMeme()
    body = get_meme_data()

    meme.create_meme(None, body)
    meme_cleanup(meme.response_json)

    meme.check_status_code(401)


@allure.story('Missing authorization')
@allure.title('Update a meme without authorization')
@allure.severity(allure.severity_level.CRITICAL)
def test_update_meme_without_authorization(new_meme):
    meme_id, body = new_meme
    meme = UpdateMeme()
    updated_body = get_updated_meme_data(meme_id)

    meme.update_meme(None, meme_id, updated_body)
    meme.check_status_code(401)


@allure.story('Missing authorization')
@allure.title('Delete a meme without authorization')
@allure.severity(allure.severity_level.CRITICAL)
def test_delete_meme_without_authorization(new_meme):
    meme_id, body = new_meme
    meme = DeleteMeme()

    meme.delete_meme(None, meme_id)
    meme.check_status_code(401)


@allure.story('Invalid token')
@allure.title('Get all memes with an invalid token')
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_memes_with_invalid_token():
    meme = GetMemes()
    meme.get_all_memes(INVALID_TOKEN)
    meme.check_status_code(401)


@allure.story('Invalid token')
@allure.title('Get a meme by ID with an invalid token')
@allure.severity(allure.severity_level.CRITICAL)
def test_get_meme_with_invalid_token(new_meme):
    meme_id, body = new_meme
    meme = GetMeme()
    meme.get_meme(INVALID_TOKEN, meme_id)
    meme.check_status_code(401)


@allure.story('Invalid token')
@allure.title('Create a meme with an invalid token')
@allure.severity(allure.severity_level.CRITICAL)
def test_create_meme_with_invalid_token(meme_cleanup):
    meme = CreateMeme()
    body = get_meme_data()

    meme.create_meme(INVALID_TOKEN, body)
    meme_cleanup(meme.response_json)

    meme.check_status_code(401)


@allure.story('Invalid token')
@allure.title('Update a meme with an invalid token')
@allure.severity(allure.severity_level.CRITICAL)
def test_update_meme_with_invalid_token(new_meme):
    meme_id, body = new_meme
    meme = UpdateMeme()
    updated_body = get_updated_meme_data(meme_id)

    meme.update_meme(INVALID_TOKEN, meme_id, updated_body)
    meme.check_status_code(401)


@allure.story('Invalid token')
@allure.title('Delete a meme with an invalid token')
@allure.severity(allure.severity_level.CRITICAL)
def test_delete_meme_with_invalid_token(new_meme):
    meme_id, body = new_meme
    meme = DeleteMeme()

    meme.delete_meme(INVALID_TOKEN, meme_id)
    meme.check_status_code(401)
