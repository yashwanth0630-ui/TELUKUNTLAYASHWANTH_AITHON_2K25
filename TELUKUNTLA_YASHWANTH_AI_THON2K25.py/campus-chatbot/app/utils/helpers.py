def format_response(response):
    return {"response": response}

def validate_query(query):
    return isinstance(query, str) and len(query) > 0

def extract_keywords(query):
    return query.lower().split()