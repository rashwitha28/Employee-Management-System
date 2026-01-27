from django.http import HttpResponse
class empMiddleware(object):
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self, request):
        response=self.get_response(request)
        return response
    
    def process_exception(self, request, exception):
        return HttpResponse("<h1>currently we are facing technical issue,visit after sometime</h1>")