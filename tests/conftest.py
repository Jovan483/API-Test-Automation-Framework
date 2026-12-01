import pytest
from clients.booking_client import BookingClient

@pytest.fixture
def client():
    return BookingClient()


@pytest.fixture
def all_bookings_response(client):
    
    return client.get_all_bookings()

@pytest.fixture
def bookings_id(all_bookings_response):
    
    return all_bookings_response.json()[0]["bookingid"]
    
@pytest.fixture
def json_for_id(client,bookings_id):
    response=client.get_bookings_by_id(bookings_id)
    booking=response.json()
    return  booking

@pytest.fixture
def auth_token(client):

    auth_data = {
        "username": "admin",
        "password": "password123"
          }
    
    response=client.create_token(auth_data)

    token=response.json()["token"]

    return token

@pytest.fixture
def test_booking(client,auth_token):

    booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-01",
                "checkout": "2026-12-05"
        },
            "additionalneeds": "Breakfast"
        }

    response=client.create_booking(booking_data)

    assert response.status_code == 200

    booking_id=response.json()["bookingid"]

    yield booking_id

    client.delete_booking(auth_token,booking_id)

@pytest.fixture
def test_post_booking(client,auth_token):
     booking_data = {
                "firstname": "Marko",
                "lastname": "Markovic",
                "totalprice": 150,
                "depositpaid": True,
                "bookingdates": {
                    "checkin": "2026-12-01",
                    "checkout": "2026-12-05"
            },
                "additionalneeds": "Breakfast"
            }
     response=client.create_booking(booking_data)

     assert response.status_code==200

     booking_id=response.json()["bookingid"]

     yield response,booking_id,booking_data
    
     

    
@pytest.fixture
def new_booking(client):

    booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-01",
                "checkout": "2026-12-05"
        },
            "additionalneeds": "Breakfast"
        }

    response=client.create_booking(booking_data)

    assert response.status_code==200
    
    booking_id=response.json()["bookingid"]

    return booking_id
    
    