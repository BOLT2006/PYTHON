def http_status(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        
        case 500:
            return "Internal Server Error"
        
        case _:
            return "Unknown status"
        
status = http_status(2)
print(status)