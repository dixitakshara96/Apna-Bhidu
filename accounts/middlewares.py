def request_logging(get_response):
    #isme hame request ka middleware banana haii
    # Django calls this once at startup; it must return a function that handles each request.
    def middleware(request):
        print(f"[request] {request.method} {request.path}")
        response = get_response(request)
        print(f"[response] {request.method} {request.path} -> {response.status_code}")
        return response

    return middleware
