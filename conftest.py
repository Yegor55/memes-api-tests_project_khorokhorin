import pytest
from pathlib import Path

from endpoints.authorize import Authorize
from endpoints.check_token import CheckToken
from endpoints.create_meme import CreateMeme
from endpoints.delete_meme import DeleteMeme
from test_data.meme_data import get_meme_data


TOKEN_FILE = Path(__file__).parent / 'token.txt'


@pytest.fixture(scope='session')
def auth_token():
    if TOKEN_FILE.exists():
        token = TOKEN_FILE.read_text().strip()

        if token:
            check = CheckToken()
            check.check_token(token)

            if check.response.status_code == 200:
                if check.response.text.strip() == (
                    'Token is alive. Username is Egor'
                ):
                    return token

    auth = Authorize()
    token = auth.generate_token('Egor')

    auth.check_status_code(200)

    assert isinstance(token, str) and token.strip(), (
        'Authorization token is missing or invalid'
    )

    auth.check_username('Egor')

    TOKEN_FILE.write_text(token)

    return token


@pytest.fixture()
def new_meme(auth_token):
    body = get_meme_data()

    meme = CreateMeme()
    meme.create_meme(auth_token, body)
    meme.check_status_code(200)

    meme_id = meme.response_json['id']

    yield meme_id, body

    delete = DeleteMeme()
    delete.delete_meme(auth_token, meme_id)

    if delete.response.status_code != 404:
        delete.check_status_code(200)


@pytest.fixture()
def meme_cleanup(auth_token):
    meme_ids = []

    def register_meme(response_json):
        if isinstance(response_json, dict):
            registered_id = response_json.get('id')

            if registered_id is not None:
                meme_ids.append(registered_id)

    yield register_meme

    delete = DeleteMeme()

    for meme_id in meme_ids:
        delete.delete_meme(auth_token, meme_id)

        if delete.response.status_code != 404:
            delete.check_status_code(200)


@pytest.fixture()
def deleted_meme_id(auth_token, new_meme):
    meme_id, _ = new_meme

    delete = DeleteMeme()
    delete.delete_meme(auth_token, meme_id)
    delete.check_status_code(200)

    return meme_id
