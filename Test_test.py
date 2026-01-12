def test_login(login2):
    assert "app" in login2.current_url
