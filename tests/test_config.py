import pytest
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from app.config import Settings


def test_youtube_upload_session_key_derives_from_documented_hex_master_key():
    master_key = bytes(range(32))
    settings = Settings(credential_vault_master_key=master_key.hex())

    derived = settings.youtube_upload_session_key()
    expected = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b"mashahid/youtube-upload-session/v1",
    ).derive(master_key)

    assert derived == expected
    assert len(derived) == 32


def test_youtube_upload_session_key_is_disabled_when_master_key_is_empty():
    assert Settings(credential_vault_master_key="").youtube_upload_session_key() is None


@pytest.mark.parametrize("value", ["not-hex", "ab" * 31, "ab" * 33])
def test_youtube_upload_session_key_rejects_invalid_master_key(value):
    with pytest.raises(ValueError, match="CREDENTIAL_VAULT_MASTER_KEY"):
        Settings(credential_vault_master_key=value).youtube_upload_session_key()
