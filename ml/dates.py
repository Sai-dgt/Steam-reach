from datetime import datetime,timezone

date_format = [

 "%b %d, %Y",
 "%d %b, %Y",
 "%B %d, %Y",
 "%d %B, %Y",
 

]

def parse_date(text):
    if not text:
        return None
    for fmt in date_format:
        try:
            return datetime.strptime(text.strip(), fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            pass
    return None  # Return None if no format matched
