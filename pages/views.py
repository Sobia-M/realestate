from django.shortcuts import render

def home(request):
    return render(request, "realestate/home.html")

def listings(request):
    return render(request, "realestate/listings.html")

def about(request):
    return render(request, "realestate/about.html")


def listings(request):
    query = request.GET.get('q')

    properties = [
        {
            "title": "Luxury Villa",
            "city": "Chennai",
            "price": "$850,000"
        },
        {
            "title": "City Apartment",
            "city": "Bangalore",
            "price": "$420,000"
        },
        {
            "title": "Beach House",
            "city": "Chennai",
            "price": "$1,200,000"
        },
    ]

    if query:
        properties = [
            p for p in properties
            if query.lower() in p["title"].lower()
            or query.lower() in p["city"].lower()
        ]

    return render(
        request,
        "realestate/listings.html",
        {
            "properties": properties,
            "query": query
        }
    )
