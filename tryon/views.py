from django.shortcuts import render

# Create your views here.
import requests
from django.http import JsonResponse
from django.conf import settings
from .models import TryOnJob
import mimetypes

def send_to_ai(request):

    if request.method == "GET":
        return render(request, "tryon.html")

        
    if request.method == "POST":
        user_image = request.FILES.get("user_image")
        product_image = request.FILES.get("product_image")

        if not user_image or not product_image:
            return JsonResponse({"error": "Both images required"}, status=400)

        try:
            user_ct = getattr(user_image, "content_type", None) or mimetypes.guess_type(user_image.name)[0] or "application/octet-stream"
            product_ct = getattr(product_image, "content_type", None) or mimetypes.guess_type(product_image.name)[0] or "application/octet-stream"
            response = requests.post(
                settings.AI_SERVICE_URL,
                files={
                    "user_image": (user_image.name, user_image.file, user_ct),
                    "product_image": (product_image.name, product_image.file, product_ct)
                },
                timeout=30
            )
            

            response.raise_for_status()
            data = response.json()
            TryOnJob.objects.create(
                job_id=data.get("job_id", ""),
                status="completed"
            )
            return render(request, "result.html", {
    "data": data,
    "result_image_url": f"http://127.0.0.1:8001/result/{data['job_id']}"
})

        except requests.exceptions.RequestException as e:
            return JsonResponse({"error": str(e)}, status=500)
