from datetime import datetime


def test_get_all_bookings_status_code(all_bookings_response):
    
    assert all_bookings_response.status_code==200


def test_get_all_bookings_returns_list(all_bookings_response):
    
    assert isinstance(all_bookings_response.json(),list)



def test_get_all_bookings_returns_dict_items(all_bookings_response):
    bookings=all_bookings_response.json()
    for i in bookings:

        assert isinstance(i ,dict)



def test_get_all_bookings_contains_bookingid(all_bookings_response):

    bookings =all_bookings_response.json()
    for i in bookings:
        
        assert "bookingid" in i

def test_get_all_bookings_value_type(all_bookings_response):
    
    booking=all_bookings_response.json()
    for i in booking:
        assert isinstance(i["bookingid"],int)

        
def test_get_booking_by_id(client, bookings_id):
    response = client.get_bookings_by_id(bookings_id)
    
    assert isinstance(response.json(),dict)
    assert response.status_code == 200

    expected_keys = [
     "firstname",
     "lastname",
     "totalprice",
     "depositpaid",
     "bookingdates",
    ]

    for key in expected_keys:
            assert key in response.json()

def test_booking_field_types(client,bookings_id,):

    response=client.get_bookings_by_id(bookings_id)
    booking=response.json()


    assert response.status_code==200
    assert isinstance(booking["firstname"], str)
    assert isinstance(booking["lastname"], str)
    assert isinstance(booking["totalprice"], int)
    assert isinstance(booking["depositpaid"], bool)
    assert isinstance(booking["bookingdates"], dict)
    if "additionalneeds" in booking:
        assert isinstance(booking["additionalneeds"], str)

def test_booking_dates(client, bookings_id):

    response=client.get_bookings_by_id(bookings_id)
    booking = response.json()

    assert response.status_code==200
    assert "checkin" in response.json()["bookingdates"]
    assert "checkout" in response.json()["bookingdates"]

    assert isinstance(response.json()["bookingdates"]["checkin"],str)
    assert isinstance(response.json()["bookingdates"]["checkout"],str)

    assert datetime.strptime(booking["bookingdates"]["checkin"], "%Y-%m-%d")
    assert datetime.strptime(booking["bookingdates"]["checkout"], "%Y-%m-%d")

def test_no_id(client):

    response=client.get_bookings_by_id(999999)

    assert response.status_code==404
    assert response.text=="Not Found"


#   POST - positive test
def test_create_booking(test_post_booking):

    response,booking_id,booking_data=test_post_booking

    
    assert response.status_code == 200
    assert isinstance(booking_id, int)
    assert isinstance(response.json()["bookingid"], int)
    assert response.json()["bookingid"] == booking_id
    assert response.json()["booking"] == booking_data


#  PUT TEST - POSITIV

def test_update_booking(auth_token,client,test_booking):
    update_data = {
    "firstname": "Petar",
    "lastname": "Petrovic",
    "totalprice": 250,
    "depositpaid": False,
    "bookingdates": {
        "checkin": "2026-12-10",
        "checkout": "2026-12-15"
    },
    "additionalneeds": "Lunch"
    }

    response=client.update_booking(auth_token,test_booking,update_data)


    assert response.status_code==200
    assert response.json()==update_data
    

    response2=client.get_bookings_by_id(test_booking)

    assert response2.status_code==200
    assert response2.json()==update_data

# DELETE TEST - positiv
def test_delete_booking(client,auth_token,new_booking):

    response=client.delete_booking(auth_token,new_booking)

    assert response.status_code==201

    response=client.get_bookings_by_id(new_booking)

    assert response.status_code==404


# PUT TEST - positiv
def test_put_alternative_checkin_format(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                    "firstname": "Petar",
                    "lastname": "Petrovic",
                    "totalprice": 250,
                    "depositpaid": True,
                    "bookingdates": {
                        "checkin": "12-1-2006",
                        "checkout": "2026-12-15"
                    },
                    "additionalneeds": "Lunch"
                    }

    response=client.update_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 200
    assert response2.status_code == 200
    assert response2.json()["bookingdates"]["checkin"] == "2006-12-01"


# PATCH TEST - positiv
def test_patch_booking(client,test_booking,auth_token):

    original_data=client.get_bookings_by_id(test_booking).json()

    expected_data = original_data.copy()
    expected_data["firstname"]="Petar"

    update_data = {
    "firstname": "Petar"
            }

    response=client.patch_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code==200
    assert response2.status_code==200
    assert expected_data==response2.json()
    

# PATCH TEST - positiv
def test_patch_partial_update_preserves_other_fields(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data =  {
            "additionalneeds": "Lunch"
            }

    response=client.patch_booking(auth_token,test_booking,update_data)

    response2=client.get_bookings_by_id(test_booking)

    expected_data=original_data.copy()
    expected_data["additionalneeds"]="Lunch"

    assert response.status_code == 200
    assert response2.status_code == 200
    assert response2.json() == expected_data

