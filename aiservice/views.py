from django.shortcuts import render
from .ai import ask_gpt
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response

@api_view(["POST"])
def ai_chat(request):
    prompt = request.data.get("prompt","").strip()

    if not prompt:
        return Response({"msg": "promt bush"},status=status.HTTP_400_BAD_REQUEST)
    answear = ask_gpt(prompt=prompt)
    return Response({"answear": answear},status=status.HTTP_200_OK)




