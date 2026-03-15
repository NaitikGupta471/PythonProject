from plyer import notification as no
import time
import random
l1 = ['Please have some water and refresh your mind',"Drink a glass of water","Wet your mouth with a glass of calorie-free drinking water","Enough Work! Drink a glass full of water","A Glass of water gives you energy"]

# def notify():
#     no.notify(
#     title = 'Water Reminder',
#     message = l1[0],
#     app_icon = None,
#     timeout = 6,
# )
while True:
    randomno = random.randint(0,4)
    no.notify(
    title = 'Water Reminder',
    message = l1[randomno],
    app_icon = None,
    timeout = 6,
    )
    # notify()
    time.sleep(3600)