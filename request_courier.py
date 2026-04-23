import data
import configuration
import requests

# создаем новый заказ
def post_create_order():
    req = requests.post(configuration.URL + configuration.CREATE_ORDER, json=data.order_body)
    return req
# получаем информацию о заказе по трек-номеру
def get_track_order(track_number):
    req = requests.get(configuration.URL + configuration.TRACK_ORDER + str(track_number))
    return req