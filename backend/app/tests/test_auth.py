def test_register_login(client):
    register_payload = {
        'first_name': 'Test',
        'last_name': 'User',
        'email': 'test@example.com',
        'phone': '+12345678999',
        'password': 'Password123',
    }
    r = client.post('/api/v1/auth/register', json=register_payload)
    assert r.status_code == 200

    login = client.post('/api/v1/auth/login', json={'email': 'test@example.com', 'password': 'Password123'})
    assert login.status_code == 200
    assert 'access_token' in login.json()
