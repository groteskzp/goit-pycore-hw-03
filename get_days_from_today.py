import datetime

def get_days_from_today(date_str):
    """ return delta days from today to date_str"""
    try:
        today = datetime.datetime.today().date()
        date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
        return (today - date).days
    except(TypeError, ValueError):
        return 'input date in YYYY-mm-dd format'
