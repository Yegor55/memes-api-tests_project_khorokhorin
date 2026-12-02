import pytest
import allure
from endpoints.create_meme import CreateMeme
from test_data.meme_data import get_meme_data


pytestmark = [
    allure.epic('Memes API'),
    allure.feature('Memes CRUD'),
    allure.story('Create meme')
]


@allure.title('Create a meme with valid data')
@allure.severity(allure.severity_level.CRITICAL)
def test_create_meme(auth_token, meme_cleanup):
    meme = CreateMeme()
    body = get_meme_data()

    meme.create_meme(auth_token, body)
    meme_cleanup(meme.response_json)

    meme.check_status_code(200)
    meme.check_meme_id_exists()
    meme.check_meme_text(body['text'])
    meme.check_meme_url(body['url'])
    meme.check_meme_tags(body['tags'])
    meme.check_meme_info(body['info'])
    meme.check_meme_author('Egor')


@allure.title('Create a meme without required field: {missing_field}')
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize('missing_field', ['text', 'url', 'tags', 'info'])
def test_create_meme_without_required_field(
        auth_token, meme_cleanup, missing_field
):
    meme = CreateMeme()
    body = get_meme_data()
    body.pop(missing_field)

    meme.create_meme(auth_token, body)
    meme_cleanup(meme.response_json)

    meme.check_status_code(400)


@allure.title('Create a meme with invalid field type: {field}')
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize('field, invalid_value', [
    ('text', 123),
    ('url', True),
    ('tags', 'automation'),
    ('info', ['author', 'Egor'])
])
def test_create_meme_with_invalid_field_type(
        auth_token, meme_cleanup, field, invalid_value
):
    meme = CreateMeme()
    body = get_meme_data()
    body[field] = invalid_value

    meme.create_meme(auth_token, body)
    meme_cleanup(meme.response_json)

    meme.check_status_code(400)
