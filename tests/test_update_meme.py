import pytest
import allure
from endpoints.update_meme import UpdateMeme
from endpoints.get_meme_by_id import GetMeme
from test_data.meme_data import get_updated_meme_data


pytestmark = [
    allure.epic('Memes API'),
    allure.feature('Memes CRUD'),
    allure.story('Update meme')
]


@allure.title('Update an existing meme with valid data')
@allure.severity(allure.severity_level.CRITICAL)
def test_update_meme(auth_token, new_meme):
    meme_id, body = new_meme
    meme = UpdateMeme()
    updated_body = get_updated_meme_data(meme_id)

    meme.update_meme(auth_token, meme_id, updated_body)

    meme.check_status_code(200)
    meme.check_meme_id(meme_id)
    meme.check_meme_text(updated_body['text'])
    meme.check_meme_url(updated_body['url'])
    meme.check_meme_tags(updated_body['tags'])
    meme.check_meme_info(updated_body['info'])
    meme.check_meme_author('Egor')

    get_meme = GetMeme()
    get_meme.get_meme(auth_token, meme_id)

    get_meme.check_status_code(200)
    get_meme.check_meme_id(meme_id)
    get_meme.check_meme_text(updated_body['text'])
    get_meme.check_meme_url(updated_body['url'])
    get_meme.check_meme_tags(updated_body['tags'])
    get_meme.check_meme_info(updated_body['info'])
    get_meme.check_meme_author('Egor')


@allure.title('Update a nonexistent meme')
@allure.severity(allure.severity_level.NORMAL)
def test_update_nonexistent_meme(
        auth_token, deleted_meme_id, meme_cleanup
):
    meme = UpdateMeme()
    body = get_updated_meme_data(deleted_meme_id)

    meme.update_meme(auth_token, deleted_meme_id, body)
    meme_cleanup(meme.response_json)

    meme.check_status_code(404)


@allure.title('Update a meme without required field: {missing_field}')
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    'missing_field', ['id', 'text', 'url', 'tags', 'info']
)
def test_update_meme_without_required_field(
        auth_token, new_meme, missing_field
):
    meme_id, body = new_meme
    meme = UpdateMeme()
    updated_body = get_updated_meme_data(meme_id)

    updated_body.pop(missing_field)

    meme.update_meme(auth_token, meme_id, updated_body)
    meme.check_status_code(400)


@allure.title('Update a meme with invalid field type: {field}')
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize('field, invalid_value', [
    ('id', 'invalid_id'),
    ('text', 123),
    ('url', True),
    ('tags', 'automation'),
    ('info', ['author', 'Egor'])
])
def test_update_meme_with_invalid_field_type(
        auth_token, new_meme, field, invalid_value
):
    meme_id, body = new_meme
    meme = UpdateMeme()
    updated_body = get_updated_meme_data(meme_id)

    updated_body[field] = invalid_value

    meme.update_meme(auth_token, meme_id, updated_body)
    meme.check_status_code(400)
