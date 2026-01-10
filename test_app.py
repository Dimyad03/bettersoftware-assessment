import json
from app import app

def test_add_comment():
    client = app.test_client()
    res = client.post(
        '/tasks/1/comments',
        data=json.dumps({"content": "Test comment"}),
        content_type='application/json'
    )
    assert res.status_code == 201

def test_edit_comment():
    client = app.test_client()
    res = client.put(
        '/comments/1',
        data=json.dumps({"content": "Updated comment"}),
        content_type='application/json'
    )
    assert res.status_code == 200

def test_delete_comment():
    client = app.test_client()
    res = client.delete('/comments/1')
    assert res.status_code == 200
