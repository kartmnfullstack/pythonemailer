from datetime import datetime as dt 
def schedule():
    h = dt.now().hour
    m = dt.now().min

    return h == 8 and m == 36