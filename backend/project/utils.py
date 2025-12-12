from django.shortcuts import redirect
from django.conf import settings
from .utils import generate_code_verifier, generate_code_challenge


def canva_login(request):
    # 1️⃣ PKCE values generate
    code_verifier = generate_code_verifier()
    code_challenge = generate_code_challenge(code_verifier)

    # 2️⃣ Session में secure save
    request.session["canva_code_verifier"] = code_verifier

    # 3️⃣ Canva Authorization URL
    url = (
        "https://www.canva.com/api/oauth/authorize"
        f"?response_type=code"
        f"&client_id={settings.CANVA_CLIENT_ID}"
        f"&redirect_uri=http://127.0.0.1:8000/canva/callback/"
        f"&scope=designs:read designs:write assets:write"
        f"&code_challenge={code_challenge}"
        f"&code_challenge_method=S256"
    )

    return redirect(url)
