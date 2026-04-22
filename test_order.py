# Залина Нурлубаева, 42-я когорта — Финальный проект. Инженер по тестированию плюс
 
import request_courier
import data
import configuration

def test_get_an_order_by_its_number_success():
    track = request_courier.post_create_order().json()["track"] # получаем номер заказа
    get_order = request_courier.get_track_order(track)

    assert get_order.status_code == 200