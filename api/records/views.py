from django.http import HttpResponse, JsonResponse
from PIL import Image

from records.crypto import decrypt_field


def patient_photo(request, patient_id):
    image = Image.open(request.FILES["photo"])  # decodes untrusted uploads
    image.thumbnail((256, 256))
    return HttpResponse(status=204)


def patient_detail(request, patient_id):
    return JsonResponse({"id": patient_id, "notes": decrypt_field(request.GET["blob"])})
