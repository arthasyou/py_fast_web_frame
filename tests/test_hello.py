"""
Test hello endpoint.
"""
import pytest
from fastapi import status


def test_say_hello(client):
    """Test hello endpoint."""
    response = client.get("/api/v1/hello/hello")
    
    assert response.status_code == status.HTTP_200_OK
    
    data = response.json()
    assert data["message"] == "Hello from v1!"