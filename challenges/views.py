from django.http import HttpResponseRedirect
from django.urls import reverse
from django.http import HttpResponse, HttpResponseNotFound

monthly_challenges = {
    "january": "Deep Work Reset",
    "february": "Heart-Healthy Movement",
    "march": "Mindful Consumption",
    "april": "Creative Sprint",
    "may": "Digital Minimalism",
    "june": "Hydration & Vitality",
    "july": "Outdoor Exploration",
    "august": "Learning Lab",
    "september": "Routine Refinement",
    "october": "Gratitude Journaling",
    "november": "No-Spend Month",
    "december": "Connection & Kindness",
}

months = list(monthly_challenges.keys())


def response_not_found():
    return HttpResponseNotFound("<h1>Invalid Month!</h1>")


def index(request):

    list_items = "".join(
        [
            f'<li><a href = "{reverse("challenges:month-challenges", args=[month])}">{month.capitalize()}</a></li>'
            for month in months
        ]
    )

    return HttpResponse(f"<ul>{list_items}</ul>")


def monthly_challenge_by_number(request, month):

    if month < 1 or month > len(months):
        return response_not_found()

    redirect_month = months[month - 1]

    return HttpResponseRedirect(
        reverse("challenges:month-challenges", args=[redirect_month])
    )


def monthly_challenge(request, month):
    challenge_text = monthly_challenges.get(month.lower())

    if not challenge_text:
        return response_not_found()

    return HttpResponse(f"<h1>{challenge_text}</h1>")
