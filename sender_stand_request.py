import requests
import configuration
import data

def post_new_user(body):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                        json=body,
                        headers=data.headers)

def post_new_client_kit (kit_body, auth_token):
    current_headers = data.headers.copy()
    current_headers['Authorization'] = 'Bearer ' + auth_token
    return requests.post(configuration.URL_SERVICE + configuration.KITS_PATH,
                        json=kit_body,
                        headers=current_headers)

respuesta_post_new_user = post_new_user(data.user_body)


extract_token = respuesta_post_new_user.json() ["authToken"]

respuesta = post_new_client_kit(data.kit_body, extract_token)

print(respuesta.status_code)
print(respuesta.json())