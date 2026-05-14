from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate
import json

@csrf_exempt
def register(request):
    if request.method != "POST":
        return JsonResponse({"code": 400, "msg": "仅支持POST"})

    data = json.loads(request.body)
    username = data.get("username")
    password = data.get("password")
    email = data.get("email", "")

    if not username or not password:
        return JsonResponse({"code": 400, "msg": "用户名或密码不能为空"})

    from user.models import User
    if User.objects.filter(username=username).exists():
        return JsonResponse({"code": 400, "msg": "用户名已存在"})

    user = User.objects.create_user(username=username, password=password, email=email)

    return JsonResponse({
        "code": 200,
        "msg": "注册成功",
        "user": {
            "id": user.id,
            "username": user.username,
            "nickname": user.nickname or user.username
        }
    })

@csrf_exempt
def login(request):
    if request.method != "POST":
        return JsonResponse({"code": 400, "msg": "仅支持POST"})

    data = json.loads(request.body)
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return JsonResponse({"code": 400, "msg": "用户名或密码不能为空"})

    from user.models import User
    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return JsonResponse({"code": 400, "msg": "用户名或密码错误"})

    if not user.check_password(password):
        return JsonResponse({"code": 400, "msg": "用户名或密码错误"})

    import jwt
    import datetime
    from django.conf import settings

    payload = {
        'user_id': user.id,
        'username': user.username,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24),
        'iat': datetime.datetime.utcnow()
    }
    token = jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')

    return JsonResponse({
        "code": 200,
        "msg": "登录成功",
        "token": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "nickname": user.nickname or user.username
        }
    })
