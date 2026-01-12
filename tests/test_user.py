import pytest
from app.user import UserStore


def test_register_and_login_success():
    store = UserStore()
    ok, msg = store.register_user('alice', 'secret')
    assert ok and msg == 'registered'

    ok, msg = store.login_user('alice', 'secret')
    assert ok and msg == 'ok'


def test_register_duplicate():
    store = UserStore()
    store.register_user('bob', 'pw')
    ok, msg = store.register_user('bob', 'pw2')
    assert not ok and 'exists' in msg


def test_login_invalid():
    store = UserStore()
    ok, msg = store.register_user('carol', 'pw')
    assert ok
    ok, msg = store.login_user('carol', 'wrong')
    assert not ok and 'invalid' in msg

    ok, msg = store.login_user('unknown', 'pw')
    assert not ok and 'unknown' in msg
