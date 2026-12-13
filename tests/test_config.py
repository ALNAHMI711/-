import base64

import pytest

from app.config import Settings


def test_youtube_upload_session_key_uses_decoded_hex_master_key():
    master_key = bytes(range(32))
    settings = Settings(credential_vault_master_key=master_key.hex())

    derived = settings.youtube_upload_session_key()

    assert derived is not None
    assert len(derived) == 32
    assert derived == Settings(
        credential_vault_master_key=base64.urlsafe_b64encode(master_key).decode()
    ).youtube_upload_session_key()


def test_youtube_upload_session_key_rejects_short_master_key():
    settings = Settings(credential_vault_master_key="abcd")

    with pytest.raises(ValueError, match="at least 32 bytes"):
        settings.youtube_upload_session_key()


def test_youtube_upload_session_key_is_absent_without_master_key():
    assert Settings(credential_vault_master_key="").youtube_upload_session_key() is None
