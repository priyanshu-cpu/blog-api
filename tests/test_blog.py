def test_create_blog(client, auth_headers, post_data, registered_user):

    response = client.post("/blogs",json= post_data,headers=auth_headers)

    assert response.status_code == 201

    blog = response.json()

    assert isinstance(blog["id"], int)

    assert blog["title"] == post_data["title"]
    assert blog["content"] == post_data["content"]
    assert blog["author"] == post_data["author"]