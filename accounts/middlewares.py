from django.http import HttpResponse, JsonResponse
def request_logging(get_response):
    #isme hame request ka middleware banana haii
    return HttpResponse("this is request logging middleware")