import pytest
from fastapi import status

def test_create_calculation_add(client):
    response = client.post(
        "/calculations",
        json={
            "operation": "add",
            "operand1": 5.0,
            "operand2": 3.0
        }
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["result"] == 8.0
    assert data["operation"] == "add"

def test_create_calculation_divide(client):
    response = client.post(
        "/calculations",
        json={
            "operation": "divide",
            "operand1": 10.0,
            "operand2": 2.0
        }
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["result"] == 5.0

def test_divide_by_zero(client):
    response = client.post(
        "/calculations",
        json={
            "operation": "divide",
            "operand1": 10.0,
            "operand2": 0.0
        }
    )
    assert response.status_code == 400
    assert "Cannot divide by zero" in response.json()["detail"]

def test_browse_calculations(client):
    # Create some calculations
    client.post("/calculations", json={"operation": "add", "operand1": 1.0, "operand2": 2.0})
    client.post("/calculations", json={"operation": "multiply", "operand1": 3.0, "operand2": 4.0})
    
    response = client.get("/calculations")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

def test_read_calculation(client):
    # Create a calculation
    create_response = client.post(
        "/calculations",
        json={"operation": "subtract", "operand1": 10.0, "operand2": 3.0}
    )
    calc_id = create_response.json()["id"]
    
    # Read it
    response = client.get(f"/calculations/{calc_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == calc_id
    assert data["result"] == 7.0

def test_update_calculation(client):
    # Create a calculation
    create_response = client.post(
        "/calculations",
        json={"operation": "add", "operand1": 5.0, "operand2": 3.0}
    )
    calc_id = create_response.json()["id"]
    
    # Update it
    response = client.put(
        f"/calculations/{calc_id}",
        json={"operation": "multiply", "operand1": 5.0, "operand2": 3.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["result"] == 15.0
    assert data["operation"] == "multiply"

def test_delete_calculation(client):
    # Create a calculation
    create_response = client.post(
        "/calculations",
        json={"operation": "add", "operand1": 1.0, "operand2": 1.0}
    )
    calc_id = create_response.json()["id"]
    
    # Delete it
    response = client.delete(f"/calculations/{calc_id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    # Verify it's gone
    response = client.get(f"/calculations/{calc_id}")
    assert response.status_code == 404
