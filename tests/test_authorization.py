import pytest
import allure
from endpoints.authorize import Authorize
from endpoints.check_token import CheckToken


pytestmark = [
    allure.epic('Memes API'),
    allure.feature('Authorization')
]


@allure.story('Generate token')
@allure.title('Generate token with a valid username')
@allure.severity(allure.severity_level.BLOCKER)
def test_successful_authorization():
    auth = Authorize()
    auth.generate_token('Egor')
    auth.check_status_code(200)
    auth.check_token_exists()
    auth.check_username('Egor')


@allure.story('Generate token')
@allure.title('Generate token without username')
@allure.severity(allure.severity_level.NORMAL)
def test_authorization_without_name():
    auth = Authorize()
    auth.generate_token(body={})
    auth.check_status_code(400)
    auth.check_response_text('Invalid parameters')


@allure.story('Generate token')
@allure.title('Generate token with invalid username: {invalid_name}')
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize('invalid_name', [123, True, None, [], {}])
def test_authorization_with_invalid_name_type(invalid_name):
    auth = Authorize()
    auth.generate_token(body={'name': invalid_name})
    auth.check_status_code(400)
    auth.check_response_text('Invalid parameters')


@allure.story('Validate token')
@allure.title('Validate an active authorization token')
@allure.severity(allure.severity_level.CRITICAL)
def test_valid_authorization_token(auth_token):
    check = CheckToken()
    check.check_token(auth_token)
    check.check_status_code(200)
    check.check_response_text('Token is alive')


@allure.story('Validate token')
@allure.title('Validate a nonexistent authorization token')
@allure.severity(allure.severity_level.CRITICAL)
def test_invalid_authorization_token():
    check = CheckToken()
    check.check_token('invalid_token_12345')
    check.check_status_code(404)
    check.check_response_text('Token not found')
