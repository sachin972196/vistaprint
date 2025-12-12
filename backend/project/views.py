# views.py
import secrets
import base64
import hashlib
from urllib.parse import urlencode

import requests
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import redirect


# ✅ Add this function
def generate_pkce_pair():
    """
    Generates a PKCE code_verifier and code_challenge (S256)
    """
    code_verifier = secrets.token_urlsafe(64)
    code_challenge = base64.urlsafe_b64encode(
        hashlib.sha256(code_verifier.encode()).digest()
    ).rstrip(b'=').decode('utf-8')
    return code_verifier, code_challenge


def canva_login(request):
    code_verifier, code_challenge = generate_pkce_pair()
    request.session['canva_code_verifier'] = code_verifier

    # Dynamic redirect URI
    base_url = settings.BASE_URL
    redirect_uri = f"{base_url}/canva/callback/"

    params = {
        "response_type": "code",
        "client_id": settings.CANVA_CLIENT_ID,
        "redirect_uri": redirect_uri,
        "scope": "designs:read designs:write assets:write",
        "code_challenge": code_challenge,
        "code_challenge_method": "S256",
    }
    auth_url = f"https://www.canva.com/apps/oauth/authorize?{urlencode(params)}"
    return redirect(auth_url)


def canva_callback(request):
    code = request.GET.get("code")
    code_verifier = request.session.get("canva_code_verifier")
    product_id = request.session.get("product_id")

    if not code or not code_verifier:
        return JsonResponse({"error": "Missing code or code_verifier"}, status=400)

    redirect_uri = "http://127.0.0.1:8000/canva/callback/"

    token_url = "https://api.canva.com/rest/v1/oauth/token"

    data = {
        "grant_type": "authorization_code",
        "client_id": settings.CANVA_CLIENT_ID,
        "client_secret": settings.CANVA_CLIENT_SECRET,
        "redirect_uri": redirect_uri,
        "code": code,
        "code_verifier": code_verifier,
    }

    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    response = requests.post(token_url, data=data, headers=headers)
    token_data = response.json()

    access_token = token_data.get("access_token")

    # ✅ AB DIRECT CANVA EDITOR OPEN KARAO (NEW DESIGN)
    editor_url = "https://www.canva.com/design/create"

    return redirect(editor_url)
