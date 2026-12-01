import pytest

#   POST TEST - NEGATIV
xfail_500 = pytest.mark.xfail(
    reason="API returns 500 instead of expected 400",
    strict=True
)

xfail_200 = pytest.mark.xfail(
    reason="API returns 200 instead of expected 400",
    strict=True
)
xfail_405= pytest.mark.xfail(
reason="API returns 405 instead of expected 404"
)
@xfail_500
def test_create_invalid_booking(client):
    booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": {
                
                "checkout": "2026-12-05"
        },
            "additionalneeds": "Breakfast"
        }

    response=client.create_booking(booking_data)
    
    assert response.status_code==400


#   POST TEST - NEGATIV 
@xfail_500
def test_create_invalid_type_booking(client):
    booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": None,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-01",
                "checkout": "2026-12-05"
        },
            "additionalneeds": "Breakfast"
        }
    
    response=client.create_booking(booking_data)

    assert response.status_code==400
   


#   POST TEST - NEGATIV 
@xfail_500
def test_noinsert_required_field(client):
    booking_data = {
            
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
    

    assert response.status_code==400
    

#   POST TEST - NEGATIV
@xfail_500
def test_no_bookingdates(client):
    booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
           
            "additionalneeds": "Breakfast"
        }
    response=client.create_booking(booking_data)


    assert response.status_code==400
    

#   POST TEST - NEGATIV
@xfail_500
def test_no_lastname(client):
     booking_data = {
            "firstname": "Marko",
            
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-01",
                "checkout": "2026-12-05"
        },
            "additionalneeds": "Breakfast"
        }
     response=client.create_booking(booking_data)

     assert response.status_code==400
     

#   POST TEST - NEGATIV
@xfail_200
def test_invalid_type_depositpaid(client):
    booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": "abc",
            "bookingdates": {
                "checkin": "2026-12-01",
                "checkout": "2026-12-05"
        },
            "additionalneeds": "Breakfast"
        }
    response=client.create_booking(booking_data)


    assert response.status_code==400
    assert response.json()["booking"]["depositpaid"] is True


#   POST TEST - NEGATIV
@xfail_200
def test_invalid_bookingdates(client):
     booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "abh",
                "checkout": "cca"
        },
            "additionalneeds": "Breakfast"
        }
     response=client.create_booking(booking_data)
     

     booking = response.json()["booking"]

     assert response.status_code==400
     assert booking["bookingdates"]["checkin"] == "0NaN-aN-aN"
     assert booking["bookingdates"]["checkout"] == "0NaN-aN-aN"

#   POST TEST - NEGATIV
@xfail_500
def test_invalid_type_bookingdates(client):
    booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": "aasdd"
        ,
            "additionalneeds": "Breakfast"
        }
    response=client.create_booking(booking_data)

    
    assert response.status_code == 400
    

#   POST TEST - NEGATIV
@xfail_500
def test_none_bookingdates(client):
        booking_data = {
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": None,
            
                "additionalneeds": "Breakfast"
            }
        response=client.create_booking(booking_data)
    
        assert response.status_code == 400

# PUT TEST - negativ
def test_put_invalid_token(client,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()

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

    response=client.update_booking("",test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code==403
    assert response2.status_code==200
    assert response2.json()== original_data
    

# PUT TEST - negativ
@xfail_405
def test_put_invalid_bookingid(client,auth_token):
     
     booking_id=(99999999)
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

     response=client.update_booking(auth_token,booking_id,update_data)
     get_response=client.get_bookings_by_id(booking_id)

     assert response.status_code==404
     assert get_response.status_code==404
     
# PUT TEST - negativ
def test_put_empty_body(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data={}

    response=client.update_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code==400
    assert response2.status_code==200
    assert original_data==response2.json()

# PUT TEST - negativ
@xfail_200
def test_put_invalid_totalprice(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                "firstname": "Petar",
                "lastname": "Petrovic",
                "totalprice": "abc",
                "depositpaid": False,
                "bookingdates": {
                    "checkin": "2026-12-10",
                    "checkout": "2026-12-15"
                },
                "additionalneeds": "Lunch"
                }
    
    response=client.update_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code==400
    assert response2.status_code==200
    assert original_data==response2.json()

# PUT TEST - negativ
def test_put_missing_firstname(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                    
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
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code==400
    assert response2.json()==original_data
    assert response2.status_code == 200


# PUT TEST - negativ
@xfail_200
def test_put_empty_firstname(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                    "firstname": "",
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
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code==400
    assert response2.json()==original_data

# PUT TEST - negativ
@xfail_200
def test_invalid_depositpaid(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                    "firstname": "Petar",
                    "lastname": "Petrovic",
                    "totalprice": 250,
                    "depositpaid": "abc",
                    "bookingdates": {
                        "checkin": "2026-12-10",
                        "checkout": "2026-12-15"
                    },
                    "additionalneeds": "Lunch"
                    }

    response=client.update_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    
    assert response.status_code==400
    assert response2.status_code==200
    assert response2.json()==original_data

# PUT TEST - negativ
@xfail_200
def test_invalid_checkin(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                    "firstname": "Petar",
                    "lastname": "Petrovic",
                    "totalprice": 250,
                    "depositpaid": True,
                    "bookingdates": {
                        "checkin": "abc",
                        "checkout": "2026-12-15"
                    },
                    "additionalneeds": "Lunch"
                    }

    response=client.update_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PUT TEST - negativ
@xfail_200
def test_invalid_checkin_format(client, auth_token, test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                    "firstname": "Petar",
                    "lastname": "Petrovic",
                    "totalprice": 250,
                    "depositpaid": True,
                    "bookingdates": {
                        "checkin": "15-12-2026",
                        "checkout": "2026-12-15"
                    },
                    "additionalneeds": "Lunch"
                    }

    response=client.update_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data


# PUT TEST - negativ
@xfail_200
def test_invalid_checkout_format(client, auth_token, test_booking): 

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                   
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-01",
                "checkout": "05-12-2026"
        },
            "additionalneeds": "Breakfast"
    }

    response=client.update_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PUT TEST - negativ
def test_invalid_missing_bookingdates(client, auth_token, test_booking): 

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
                   
            "firstname": "Marko",
            "lastname": "Markovic",
            "totalprice": 150,
            "depositpaid": True,
           
            "additionalneeds": "Breakfast"
    }

    response=client.update_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)


    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PATCH TEST - negativ
def test_patch_booking_invalid_token(client,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()

    update_data = {
        "firstname": "Petar"
                }

    reposnse=client.patch_booking("",test_booking,update_data)
    reposnse2=client.get_bookings_by_id(test_booking)

    assert reposnse.status_code==403
    assert reposnse2.status_code == 200
    assert reposnse2.json()==original_data


# PATCH TEST - negativ
@xfail_405
def test_patch_invalid_bookingid(client,auth_token,):
    update_data = {
            "firstname": "Petar"
        }
   
    response=client.patch_booking(auth_token,9999999,update_data)
    get_response = client.get_bookings_by_id(9999999)

    assert get_response.status_code == 404
    assert response.status_code==404
    

# PATCH TEST - negativ
def test_patch_empty_body(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()

    update_data={}

    response=client.patch_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code==200
    assert response2.status_code==200
    assert response2.json()==original_data

# PATCH TEST - negativ
@xfail_200
def test_patch_invalid_totalprice(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {"totalprice": "abc"}

    response=client.patch_booking(auth_token,test_booking,update_data)

    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data


# PATCH TEST - negativ
@xfail_200
def test_patch_empty_firstname(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {"firstname": ""}

    response=client.patch_booking(auth_token,test_booking,update_data)

    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PATCH TEST - negativ
@xfail_200
def test_patch_invalid_deposit(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {"depositpaid": "abc"}

    response=client.patch_booking(auth_token,test_booking,update_data)

    response2=client.get_bookings_by_id(test_booking)


    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PATCH TEST - negativ
@xfail_200
def test_patch_invalid_bookingdates_data(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
            "bookingdates": {
            "checkin": "abc"
            }
            }

    response=client.patch_booking(auth_token,test_booking,update_data)

    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PATCH TEST - negativ
@xfail_200
def test_patch_none_firstname(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
            "firstname": None
            }

    response=client.patch_booking(auth_token,test_booking,update_data)

    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PATCH TEST - negativ
@xfail_200
def test_patch_none_depositpaid(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data =  {
            "depositpaid": None
            }

    response=client.patch_booking(auth_token,test_booking,update_data)

    response2=client.get_bookings_by_id(test_booking)


    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PATCH TEST - negativ
@xfail_200
def test_patch_none_totalprice(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {
            "totalprice": None
            }

    response=client.patch_booking(auth_token,test_booking,update_data)

    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 400
    assert response2.status_code == 200
    assert response2.json() == original_data

# PATCH TEST - negativ
def test_patch_insert_unknown_key(client,auth_token,test_booking):

    original_data=client.get_bookings_by_id(test_booking).json()
    update_data = {"unknownfield": "test"}


    response=client.patch_booking(auth_token,test_booking,update_data)
    response2=client.get_bookings_by_id(test_booking)

    assert response.status_code == 200
    assert response2.status_code == 200
    assert response2.json() == original_data