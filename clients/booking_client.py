import requests
from config.config import BASE_URL

class BookingClient:
    def get_all_bookings(self):
        response=requests.get(BASE_URL + "/booking")
        return response

    def get_bookings_by_id(self,booking_id):
        
        response=requests.get(BASE_URL + "/booking/" + str(booking_id) )
        return response

    def create_booking(self,insert_data):

        response=requests.post(BASE_URL +"/booking" , json=insert_data)

        return response

    def create_token(self,auth_data):

        response=requests.post(BASE_URL + "/auth" , json = auth_data)

        return response

    def update_booking(self,auth_token,booking_id,update_data):

        headers = {
                    "Cookie": "token=" + auth_token
                    }
        
        response=requests.put(BASE_URL + "/booking/"  +str(booking_id),
                              
                            json=update_data,

                            headers=headers)

        return response

    def delete_booking(self,auth_token,booking_id):
        headers = {
                "Cookie": "token=" + auth_token
                }

        response=requests.delete(BASE_URL + "/booking/" + str(booking_id), headers=headers )

        return response

    def patch_booking(self,auth_token,booking_id,update_data):

        headers = {
                     "Cookie": "token=" + auth_token
                    }

        response=requests.patch(BASE_URL + "/booking/" + str(booking_id),
                                
                                json=update_data,

                                headers=headers)

        return response
