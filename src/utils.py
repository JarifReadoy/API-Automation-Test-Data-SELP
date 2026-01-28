import random
from datetime import datetime, timedelta
from faker import Faker

def generate_bangladeshi_phone():
    # +880 1x xxx-xxxxx or 01x...
    # Common prefixes: 13, 14, 15, 16, 17, 18, 19
    prefix = random.choice(['13', '14', '15', '16', '17', '18', '19'])
    rest = ''.join([str(random.randint(0, 9)) for _ in range(8)])
    return f"0{prefix}{rest}"

def generate_dob_16_to_25():
    today = datetime.now()
    min_age_days = 16 * 365
    max_age_days = 25 * 365
    random_days = random.randint(min_age_days, max_age_days)
    dob = today - timedelta(days=random_days)
    return dob.strftime("%Y-%m-%dT%H:%M:%S.000Z")

def generate_exact_past_date(days=7):
    today = datetime.utcnow()
    date = today - timedelta(days=days)
    return date.strftime("%Y-%m-%dT%H:%M:%S.000Z")

def generate_random_name():
    first_names = ["Md.", "Abdul", "Rahim", "Karim", "Fatima", "Ayesha", "Sumaiya", "Tanjil", "Zishtaan", "Nusrat"]
    last_names = ["Islam", "Rahman", "Ahmed", "Hossain", "Chowdhury", "Khan", "Sarker", "Uddin"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

def generate_date_may_sept_2025():
    start_date = datetime(2025, 5, 1)
    end_date = datetime(2025, 9, 30)
    
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    
    random_number_of_days = random.randrange(days_between_dates)
    random_date = start_date + timedelta(days=random_number_of_days)
    
    # Add random time
    random_date = random_date + timedelta(
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59),
        seconds=random.randint(0, 59)
    )
    
    return random_date.strftime("%Y-%m-%dT%H:%M:%S.000Z")

def generate_bangladeshi_girl_name():
    first_names = ["Fatima", "Ayesha", "Sumaiya", "Tanjil", "Nusrat", "Jannatul", "Sadia", "Mariya", "Riya", "Sanjida"]
    last_names = ["Akter", "Begum", "Khatun", "Islam", "Jahan", "Sultana", "Chowdhury", "Khan"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

def generate_dob_14_to_17():
    today = datetime.now()
    # Age 14 to 17
    min_age_days = 14 * 365
    max_age_days = 17 * 365
    random_days = random.randint(min_age_days, max_age_days)
    dob = today - timedelta(days=random_days)
    return dob.strftime("%Y-%m-%dT%H:%M:%S.000Z")

def generate_bangladeshi_male_name():
    first_names = ["Md.", "Abdul", "Rahim", "Karim", "Zishtaan", "Rafiq", "Jabbar", "Salam"]
    last_names = ["Islam", "Rahman", "Ahmed", "Hossain", "Chowdhury", "Khan", "Sarker", "Uddin"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

def generate_16_digit_id():
    return ''.join([str(random.randint(0, 9)) for _ in range(16)])
