from django.shortcuts import render


# Create your views here.

def hello_world(request):
    if request.method == "GET":
        return render(request, "hello.html", {"message" : "hello world"})


def fetch_data(request):
    import requests
    from django.http import HttpResponse
    response = requests.get('http://127.0.0.1:8000/my-page?message=something%20else')
    # Optionally, print for debugging
    print(response.status_code)
    print(response.text)
    # Return status and response text
    return HttpResponse(f"Status Code: {response.status_code}, Response: {response.text}")


